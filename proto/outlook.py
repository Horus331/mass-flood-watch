"""7-day storm OUTLOOK for MassDOT District 3 (Live tab): daily rain, WPC Excessive Rainfall Outlook, NWS alerts, storm verdicts, health.

    python proto/outlook.py fetch --out raw.json                      # the network part (NBM or GFS rain, WPC ERO days 1-5, NWS alerts)
    python proto/outlook.py build --raw raw.json --status docs/site/data/forecast_status.json --out docs/site/data/outlook.json
                                  [--prev docs/site/data/outlook.json] [--workflow .github/workflows/forecast.yml]
    python proto/outlook.py run   --out outlook.json [--status ...]   # fetch + build in one go (manual test workflow)
    python proto/outlook.py selftest

The flood model (proto/forecast.py, forecast.yml) only looks 48 h ahead on the HRRR.  This outlook looks 7 local days ahead, rain only:
  rain   NOAA NBM (National Blend of Models, 2.5 km, AWS noaa-nbm-grib2-pds) deterministic QPF in 6 h buckets; fallback GFS 0.25 deg APCP
         (AWS noaa-gfs-bdp-pds).  Per District 3 town the maximum over the grid points inside it (nearest point for small towns), as the gate.
  ERO    NWS WPC Excessive Rainfall Outlook days 1-5 (GeoJSON; fallback the NOAA mapservices wpc_precip_hazards MapServer), highest category
         touching a District 3 town.
  alerts api.weather.gov active alerts for MA touching a District 3 town (any event; flood-related ones flagged).
Schema, verdict rules and caveats: docs/proto/forecast/OUTLOOK.md.  Written by forecast.yml in the same commit as forecast_status.json.
"""
import os, sys, re, json, time, random, argparse, datetime as dt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE)

SCHEMA = 'outlook/1'
TZ = 'America/New_York'
NDAYS = 7
GATE_6H_MM = float(os.environ.get('GATE_6H_MM', '25'))       # the flood-model gate (proto/forecast.py, GATE.md)
GATE_24H_MM = float(os.environ.get('GATE_24H_MM', '40'))
RAIN_MM = 10.0        # town-max daily total from which a day counts as a rain day (storm day)
LIGHT_MM = 2.0        # below: quiet
STALE_H = 7.0         # the viewer calls the outlook stale when it is older than this (6 h cycle + Actions delay)
UA = {'User-Agent': 'mass-flood-watch research (github.com/Horus331/mass-flood-watch)', 'Accept': 'application/geo+json, application/json, */*'}
NBM = 'https://noaa-nbm-grib2-pds.s3.amazonaws.com'
GFS = 'https://noaa-gfs-bdp-pds.s3.amazonaws.com'
ERO_GEOJSON = 'https://www.wpc.ncep.noaa.gov/exper/eromap/geojson/Day{n}_Latest.geojson'
ERO_MAPSERVER = 'https://mapservices.weather.noaa.gov/vector/rest/services/hazards/wpc_precip_hazards/MapServer'
ERO_LEVELS = ['none', 'marginal', 'slight', 'moderate', 'high']
FLOOD_WORDS = ('flood', 'hurricane', 'tropical storm', 'excessive rain')
# ECMWF IFS ensemble (51 members, 0.25 deg) probabilities of 24 h rain >= 25 / 50 mm, open data on AWS: a second, independent model and days 8-10
ECMWF = 'https://ecmwf-forecasts.s3.eu-central-1.amazonaws.com'
EC_MIRRORS = ['https://storage.googleapis.com/ecmwf-open-data', ECMWF]   # 18 Dec: AWS answers 503 SlowDown since 17 Dec; the Google Cloud mirror has the same paths, so it goes first
EC_PARAMS = ('tpg25', 'tpg50')
EC_DAYS = 10
EC_FLAG25 = float(os.environ.get('EC_FLAG25', '50'))   # heads-up: P(>= 25 mm in 24 h) >= 50 % in a town, or
EC_FLAG50 = float(os.environ.get('EC_FLAG50', '10'))   #           P(>= 50 mm in 24 h) >= 10 % (starting values, not yet scored: OUTLOOK.md)


def log(*a): print(*a, flush=True, file=sys.stderr)


def utcnow(): return dt.datetime.now(dt.timezone.utc).replace(microsecond=0, tzinfo=None)


def iso(d): return None if d is None else d.strftime('%Y-%m-%dT%H:%MZ')


def parse_utc(s):
    if not s: return None
    try:
        d = dt.datetime.fromisoformat(str(s).replace('Z', '+00:00'))
    except ValueError:
        return None
    return d.astimezone(dt.timezone.utc).replace(tzinfo=None) if d.tzinfo else d


def tz():
    from zoneinfo import ZoneInfo
    return ZoneInfo(TZ)


def to_local(d): return d.replace(tzinfo=dt.timezone.utc).astimezone(tz())


def local_midnight_utc(date):
    """UTC (naive) of local midnight starting `date`."""
    return dt.datetime(date.year, date.month, date.day, tzinfo=tz()).astimezone(dt.timezone.utc).replace(tzinfo=None)


def http(url, params=None, headers=None, timeout=60, tries=3, method='GET'):
    import requests
    for k in range(tries):
        try:
            r = requests.request(method, url, params=params, headers={**UA, **(headers or {})}, timeout=timeout)
            if r.status_code in (200, 206): return r
            if r.status_code in (400, 403, 404): return None
            log('  HTTP', r.status_code, url[:140])
            if r.status_code in (429, 503) and k < tries - 1:   # rate-limited: back off 5, 10, 20 s with jitter
                time.sleep(5 * 2 ** k + random.uniform(0, 2)); continue
        except Exception as e:
            log('  error', url[:140], repr(e)[:160])
        time.sleep(2 + 3 * k)
    return None


# ------------------------------------------------------------------ District 3 points on a model grid
class Points:
    """Grid points around District 3 and the town each belongs to (as proto/forecast.Gate: points inside a town polygon, else the nearest)."""
    def __init__(self, lat, lon, towns=None):
        from matplotlib.path import Path
        import forecast as FC
        lon = np.where(lon > 180, lon - 360, lon)
        towns = towns or FC.d3_towns(); self.names = [n.title() for n, _, _ in towns]
        allx = np.concatenate([r[:, 0] for _, _, rr in towns for r in rr]); ally = np.concatenate([r[:, 1] for _, _, rr in towns for r in rr])
        pad = 0.3
        m = (lat > ally.min() - pad) & (lat < ally.max() + pad) & (lon > allx.min() - pad) & (lon < allx.max() + pad)
        self.mask = m; P = np.c_[lon[m], lat[m]]; self.lon, self.lat = P[:, 0], P[:, 1]
        self.town_pts = []; inside = np.zeros(len(P), bool); owner = np.full(len(P), -1)
        for i, (n, lab, rings) in enumerate(towns):
            k = np.zeros(len(P), bool)
            for r in rings: k |= Path(r).contains_points(P)
            idx = np.nonzero(k)[0]
            if not len(idx): idx = np.array([int(np.argmin((P[:, 0] - lab[0]) ** 2 + (P[:, 1] - lab[1]) ** 2))])
            self.town_pts.append(idx); inside[idx] = True; owner[idx] = np.where(owner[idx] < 0, i, owner[idx])
        self.inside = inside; self.owner = owner

    def cut(self, v): return np.asarray(v)[self.mask].astype(np.float32)

    def town_max(self, v):
        """v (n points) -> per-town maxima (n towns)."""
        return np.array([float(v[idx].max()) for idx in self.town_pts])


# ------------------------------------------------------------------ GRIB QPF (NBM / GFS) by byte ranges
ACC = re.compile(r'^(\d+)-(\d+) (hour|day) acc')


class Grib:
    """One model cycle on AWS: .idx inventories and byte-range reads of the deterministic APCP buckets."""
    def __init__(self, name, init):
        self.name, self.init = name, init; self._idx = {}; self._fields = {}; self.points = None; self.files = set(); self._pop = {}

    def url(self, fh):
        t = self.init
        if self.name == 'NBM': return f'{NBM}/blend.{t:%Y%m%d}/{t:%H}/core/blend.t{t:%H}z.core.f{fh:03d}.co.grib2'
        return f'{GFS}/gfs.{t:%Y%m%d}/{t:%H}/atmos/gfs.t{t:%H}z.pgrb2.0p25.f{fh:03d}'

    def idx(self, fh):
        """{(a, b) hours: (start byte, end byte or '')} of the deterministic APCP buckets in file fh."""
        if fh in self._idx: return self._idx[fh]
        r = http(self.url(fh) + '.idx', timeout=60); out = {}
        if r is not None:
            L = [ln.split(':') for ln in r.text.strip().split('\n') if ln.count(':') >= 5]
            for i, p in enumerate(L):
                if p[3] != 'APCP' or p[4] != 'surface': continue
                m = ACC.match(p[5])
                if not m: continue
                extra = ':'.join(p[6:]).strip(': ').lower()
                if extra and 'prob >0.254' in extra:           # NBM PoP: probability of >= 0.254 mm (0.01 in)
                    f_ = 24 if m.group(3) == 'day' else 1; st_ = int(p[1]); en_ = next((int(q[1]) - 1 for q in L[i + 1:] if int(q[1]) > st_), '')
                    self._pop.setdefault(fh, {})[(int(m.group(1)) * f_, int(m.group(2)) * f_)] = (st_, en_); continue
                if extra and any(w in extra for w in ('prob', 'std', '%', 'perc', 'ens')): continue
                f = 24 if m.group(3) == 'day' else 1; a, b = int(m.group(1)) * f, int(m.group(2)) * f
                st = int(p[1]); en = next((int(q[1]) - 1 for q in L[i + 1:] if int(q[1]) > st), '')
                if (a, b) not in out or not extra: out[(a, b)] = (st, en)
        self._idx[fh] = out
        return out

    def pop12(self, b):
        """NBM 12 h probability of measurable rain (%) ending at forecast hour b on the District 3 points, or None."""
        self.idx(b); e = (self._pop.get(b) or {}).get((b - 12, b))
        if not e or self.points is None: return None
        r = http(self.url(b), headers={'Range': f'bytes={e[0]}-{e[1]}'}, timeout=120)
        if r is None: return None
        import pygrib
        x = np.ma.filled(pygrib.fromstring(r.content).values, 0).astype(np.float32); x[~np.isfinite(x)] = 0
        return self.points.cut(x)

    def field(self, a, b):
        """Rain (mm) from init + a to init + b h on the District 3 points, from the files' buckets (recursively split), or None."""
        if (a, b) in self._fields: return self._fields[(a, b)]
        inv = self.idx(b); v = None
        cs = sorted(c for (c, e) in inv if e == b and c >= a)          # the longest bucket ending at b that starts at or after a
        if cs:
            c = cs[0]; st, en = inv[(c, b)]
            r = http(self.url(b), headers={'Range': f'bytes={st}-{en}'}, timeout=180)
            if r is not None:
                import pygrib
                msg = pygrib.fromstring(r.content)
                if self.points is None:
                    la, lo = msg.latlons(); self.points = Points(la, lo)
                x = np.ma.filled(msg.values, 0).astype(np.float32); x[~np.isfinite(x)] = 0; x[x < 0] = 0
                v = self.points.cut(x); self.files.add(b)
                if c > a:
                    w = self.field(a, c); v = None if w is None else v + w
        self._fields[(a, b)] = v
        return v


NBM_LONG_HOURS = (1, 7, 13, 19)   # NBM refreshes its long range only in these cycles; e.g. the 24 Dec 12-18Z bucket is byte-identical in the 01-06Z cycles of 20 Dec


def find_cycle(name, now, need_fh=168, back_h=30):
    """Newest cycle of the model whose f<need_fh> is posted (NBM: any hour; GFS: 00/06/12/18z)."""
    for h in range(0, back_h + 1):
        t = (now - dt.timedelta(hours=h)).replace(minute=0, second=0)
        if name == 'GFS' and t.hour % 6: continue
        if name == 'NBM' and t.hour not in NBM_LONG_HOURS: continue   # 20 Dec 2026: other NBM cycles copy the last long-range run past ~day 3
        g = Grib(name, t)
        r = http(g.url(need_fh) + '.idx', timeout=30, tries=2, method='HEAD')
        if r is not None: return g
    return None


def fetch_rain(now, model=None):
    """6 h buckets of rain on the District 3 points from the newest NBM cycle (fallback GFS) out to the end of local day 7."""
    from concurrent.futures import ThreadPoolExecutor
    end = local_midnight_utc(to_local(now).date() + dt.timedelta(days=NDAYS))
    errs = []
    for name in ([model] if model else ['NBM', 'GFS']):
        try:
            g = find_cycle(name, now)
            if g is None: errs.append(f'{name}: no cycle with f168 in the last 30 h'); continue
            log(f'{name} cycle {g.init:%Y-%m-%d %H}z')
            # bucket ends: 6-hourly at 00/06/12/18z valid time (a whole number of 6 h after the first synoptic hour after init)
            first = 6 - (g.init.hour % 6) if g.init.hour % 6 else 6
            ends = [fh for fh in range(first, 265, 6) if g.init + dt.timedelta(hours=fh - 6) < end]
            with ThreadPoolExecutor(8) as ex: list(ex.map(g.idx, ends))
            starts = [max(0, e - 6) for e in ends]
            g.field(starts[0], ends[0])                                   # sets up the points serially once
            with ThreadPoolExecutor(6) as ex: F = list(ex.map(lambda ab: g.field(*ab), zip(starts, ends)))
            ok = [(a, b, v) for a, b, v in zip(starts, ends, F) if v is not None]
            if len(ok) < 8: errs.append(f'{name} {g.init:%Y-%m-%dT%H}Z: only {len(ok)} of {len(ends)} 6 h buckets'); continue
            # stop at the first gap (a later bucket after a missing one would be mis-assigned)
            keep = []
            for a, b, v in ok:
                if keep and a != keep[-1][1]: break
                keep.append((a, b, v))
            P = g.points
            # finer buckets for the first days (NBM: hourly files to f036, 3-hourly to f072), for the 2-hour bars on the Forecast tab
            fine = []
            if name == 'NBM':
                fhs = [fh for fh in list(range(1, 37)) + list(range(39, FINE_H + 1, 3)) if g.init + dt.timedelta(hours=fh - 1) < end]
                with ThreadPoolExecutor(8) as ex: list(ex.map(g.idx, fhs))
                pairs = list(zip([0] + fhs[:-1], fhs))
                with ThreadPoolExecutor(6) as ex: FF = list(ex.map(lambda ab: g.field(*ab), pairs))
                for (a, b), v in zip(pairs, FF):
                    if v is None: break                                   # stop at the first gap
                    fine.append((a, b, v))
                edges = {b for _, b, _ in keep}                            # end the fine part on a 6 h bucket edge, so 6 h buckets follow with no gap
                while fine and fine[-1][1] not in edges: fine.pop()
            pop12 = []
            if name == 'NBM':
                ends12 = [fh for fh in range(12, keep[-1][1] + 1) if (g.init + dt.timedelta(hours=fh)).hour in (0, 12)]
                with ThreadPoolExecutor(6) as ex: PP = list(ex.map(g.pop12, ends12))
                pop12 = [(b, v) for b, v in zip(ends12, PP) if v is not None]
            return dict(ok=True, model=name, run=g.init.strftime('%Y-%m-%dT%HZ'), source=('NOAA NBM v4 deterministic QPF (2.5 km), AWS noaa-nbm-grib2-pds'
                        if name == 'NBM' else 'NOAA GFS 0.25 deg APCP, AWS noaa-gfs-bdp-pds'), resolution_km=2.5 if name == 'NBM' else 25,
                        horizon_h=keep[-1][1], files=len(g.files), missing_buckets=len(ends) - len(keep), n_points=int(P.inside.sum()),
                        buckets=[[iso(g.init + dt.timedelta(hours=a)), iso(g.init + dt.timedelta(hours=b))] for a, b, _ in keep],
                        fine_buckets=[[iso(g.init + dt.timedelta(hours=a)), iso(g.init + dt.timedelta(hours=b))] for a, b, _ in fine],
                        pop12_end=[iso(g.init + dt.timedelta(hours=b)) for b, _ in pop12], _P12=np.stack([v for _, v in pop12]) if pop12 else None,
                        _R=np.stack([v for _, _, v in keep]), _RF=np.stack([v for _, _, v in fine]) if fine else None, _P=P, notes=errs)
        except Exception as e:
            log(name, 'failed', repr(e)[:300]); errs.append(f'{name}: {repr(e)[:200]}')
    return dict(ok=False, error='; '.join(errs) or 'no rain source')


# ------------------------------------------------------------------ hourly rain for the week table (Open-Meteo, NOAA NBM)
OM = 'https://api.open-meteo.com/v1/forecast'


def fetch_hourly(now):
    """Hourly rain (mm) at every District 3 town's label point from Open-Meteo's NOAA NBM CONUS model, for the Forecast tab's week table
    (2-hour columns, as iOS Weather). NBM is hourly to ~36 h; Open-Meteo serves it hourly beyond that by spreading the 3/6-hour totals.
    Display only: the flood gate and the day levels stay on the NBM GRIB buckets above."""
    import forecast as FC
    towns = FC.d3_towns()
    lat = ','.join(f'{lab[1]:.4f}' for _, lab, _ in towns); lon = ','.join(f'{lab[0]:.4f}' for _, lab, _ in towns)
    r = http(OM, params=dict(latitude=lat, longitude=lon, hourly='precipitation,precipitation_probability', models='ncep_nbm_conus', timezone='UTC', forecast_days=8, past_days=1), timeout=60)   # past_days: the running 24 h total is complete from midnight (8 Nov: the line jumped at noon)
    if r is None: return dict(ok=False, error='Open-Meteo request failed')
    J = r.json(); J = J if isinstance(J, list) else [J]
    if not J or 'hourly' not in J[0]: return dict(ok=False, error=str(J)[:200])
    times = J[0]['hourly']['time']
    mm = [[None if v is None else round(float(v), 2) for v in j['hourly']['precipitation']] for j in J]
    pop = [[None if v is None else int(v) for v in (j['hourly'].get('precipitation_probability') or [])] for j in J]
    return dict(ok=True, source='Open-Meteo (open-meteo.com, CC BY 4.0), NOAA NBM CONUS, hourly precipitation at the 73 town label points',
                fetched=iso(now), times=[t + 'Z' if not t.endswith('Z') else t for t in times], towns=[n.title() for n, _, _ in towns], mm=mm,
                pop=pop if any(any(v is not None for v in r) for r in pop) else None)


def day_pop12(d, rain, raw):
    """NBM chance of measurable rain for the day (%): the higher of the 12 h windows centred in this local day, at the wettest grid point."""
    E, P = rain.get('pop12_end') or [], raw.get('pop12')
    if not E or not P: return None
    v = [max(row) for e, row in zip(E, P) if to_local(parse_utc(e) - dt.timedelta(hours=6)).date() == d]
    return int(max(v)) if v else None


def day_hourly2(d, H):
    """12 two-hour columns of the local day d from the hourly town series: [district mean mm, wettest town mm] or None where missing."""
    if not H or not H.get('ok'): return None
    T = [parse_utc(t) for t in H['times']]; M = np.array([[np.nan if v is None else v for v in row] for row in H['mm']], np.float32)   # towns x hours
    s = local_midnight_utc(d); out = []; got = False
    for k in range(12):
        a, b = s + dt.timedelta(hours=2 * k), s + dt.timedelta(hours=2 * k + 2)
        ix = [i for i, t in enumerate(T) if a < t <= b]                 # hourly totals are for the hour ending at t
        if len(ix) < 2 or np.isnan(M[:, ix]).all(): out.append(None); continue
        v = np.nansum(M[:, ix], axis=1); out.append([round(float(np.nanmean(v)), 2), round(float(np.nanmax(v)), 1)]); got = True
    if not got: return None
    ix = [i for i, t in enumerate(T) if s < t <= s + dt.timedelta(hours=24)]
    tot = np.nansum(M[:, ix], axis=1)
    pop = None
    if H.get('pop'):
        Pp = np.array([[np.nan if v is None else v for v in row] for row in H['pop']], np.float32)
        if Pp.shape == M.shape and not np.isnan(Pp[:, ix]).all(): pop = int(round(float(np.nanmax(Pp[:, ix]))))   # highest hourly chance in any town (as the bars: wettest town)
    # running 24 h total at the end of each column, per town, then the wettest town (the flood model's 24 h rule, GATE.md, is per town):
    # the Forecast tab draws it as a line over the bars, the top of the strip being the 24 h limit
    cum = []
    for k in range(12):
        e = s + dt.timedelta(hours=2 * k + 2)
        jx = [i for i, t in enumerate(T) if e - dt.timedelta(hours=24) < t <= e]
        if len(jx) < 20 or np.isnan(M[:, jx]).all(): cum.append(None); continue
        cum.append(round(float(np.nanmax(np.nansum(M[:, jx], axis=1))), 1))
    return dict(cols=out, mean_mm=round(float(np.nanmean(tot)), 1), town_max_mm=round(float(np.nanmax(tot)), 1), pop=pop, cum24=cum,
                town_mm=[None if np.isnan(v) else round(float(v), 1) for v in tot])   # per town, order of outlook['towns'] (the Forecast map)


def hourly2_guard(h2, d3_mean_mm, partial, hi=1.35, lo=0.65, floor_mm=5.0, gap_mm=5.0, hi2=1.2, lo2=0.8):
    """OUTLOOK_SEAM1 (27 Dec 2026): Open-Meteo's hourly NBM can put a whole 6 h total into the last hour where NBM goes from hourly to 6-hourly
    (27 Dec 12:35Z fetch: Monday 84.5 mm mean against 55.9 from the NBM GRIB, 18Z-00Z counted nearly twice). The 2-hour bars are display only;
    on a full day, drop them so the page shows the NBM bars and the GRIB totals instead when either (a) their day total is off the GRIB day
    total by more than 35 % with at least 5 mm of GRIB rain, or (b, 28 Dec: the 00:39Z outlook had Monday 76.2 vs 59.6, ratio 1.28, and Tuesday
    11.7 vs 4.0 under the 5 mm floor) they differ by at least 5 mm and by more than 20 %. -> (h2 or None, note or None)"""
    if not h2 or partial or d3_mean_mm is None: return h2, None
    b = h2['mean_mm']; g = d3_mean_mm
    r = b / g if g > 0 else (float('inf') if b > 0 else 1.0)
    a = g >= floor_mm and (r > hi or r < lo)
    c = abs(b - g) >= gap_mm and (r > hi2 or r < lo2)
    if a or c: return None, f"2-hour bars dropped: their day total {b} mm is {r:.2f} x the NBM GRIB total {g} mm (OUTLOOK_SEAM1)"
    return h2, None


# ------------------------------------------------------------------ WPC Excessive Rainfall Outlook
def ero_category(props):
    """Highest ERO level named in a feature's properties (dn 1-4 or text Marginal/Slight/Moderate/High, MRGL/SLGT/MDT/HIGH)."""
    best = 0
    for k, v in props.items():
        if k.lower() in ('dn', 'category_num') and isinstance(v, (int, float)) and 0 < v <= 4: best = max(best, int(v)); continue
        if not isinstance(v, str): continue
        s = v.upper()
        for lev, words in ((4, ('HIGH',)), (3, ('MODERATE', 'MDT')), (2, ('SLIGHT', 'SLGT')), (1, ('MARGINAL', 'MRGL'))):
            if k.lower() in ('outlook', 'category', 'cat', 'label', 'name', 'risk', 'snippet') and any(w in s for w in words):
                best = max(best, lev); break
    return best


def ero_times(props):
    """(issued, start, end) UTC from feature properties when present (keys vary between the GeoJSON and the MapServer)."""
    P = {k.lower(): v for k, v in props.items()}
    out = []
    for keys in (('issue_time', 'issued', 'issue'), ('start_time', 'valid_start', 'start'), ('end_time', 'valid_end', 'end', 'expire_time')):
        v = next((P[k] for k in keys if P.get(k)), None); d = None
        if isinstance(v, (int, float)): d = dt.datetime.utcfromtimestamp(v / 1000 if v > 1e11 else v)
        elif isinstance(v, str):
            s = v.strip(); d = parse_utc(s)
            for fmt in ('%Y-%m-%d %H:%M:%S', '%Y-%m-%d %H:%M', '%Y%m%d%H%M', '%m/%d/%Y %H:%M', '%Y%m%d %H%M'):
                if d: break
                try: d = dt.datetime.strptime(s, fmt)
                except ValueError: pass
        out.append(d)
    return tuple(out)


def ero_period(n, now):
    """Default valid period of ERO day n: the 12z-12z period containing now is day 1."""
    t = now.replace(hour=12, minute=0, second=0)
    if now < t: t -= dt.timedelta(days=1)
    return t + dt.timedelta(days=n - 1), t + dt.timedelta(days=n)


def fetch_ero(now):
    from shapely.geometry import shape
    import storm_archive as SA
    D = SA.d3(); U = D['union']; bx = U.bounds
    days, errs, src = [], [], None
    layers = None
    for n in range(1, 6):
        feats, used = None, None
        r = http(ERO_GEOJSON.format(n=n), timeout=60)
        if r is not None:
            try: feats = r.json().get('features') or []; used = 'geojson'
            except Exception as e: errs.append(f'day {n} geojson unreadable: {repr(e)[:80]}')
        if feats is None:                       # fallback: the NOAA mapservices layer for this day
            try:
                if layers is None:
                    j = http(ERO_MAPSERVER, params={'f': 'json'}, timeout=60); layers = (j.json().get('layers') if j is not None else None) or []
                lid = next((l['id'] for l in layers if re.search(rf'excessive.*day\s*_?{n}\b', l.get('name', ''), re.I)), None)
                if lid is not None:
                    q = http(f'{ERO_MAPSERVER}/{lid}/query', params=dict(where='1=1', geometry=f'{bx[0]},{bx[1]},{bx[2]},{bx[3]}', geometryType='esriGeometryEnvelope',
                                                                       inSR=4326, outSR=4326, spatialRel='esriSpatialRelIntersects', outFields='*', f='geojson'), timeout=60)
                    if q is not None: feats = q.json().get('features') or []; used = 'mapserver'
            except Exception as e: errs.append(f'day {n} mapserver: {repr(e)[:80]}')
        if feats is None: errs.append(f'day {n}: no ERO from WPC or mapservices'); days.append(dict(day=n, ok=False)); continue
        src = src or used
        lev, towns, iss, t0, t1 = 0, set(), None, None, None
        for f in feats:
            p = f.get('properties') or {}
            a, b, c = ero_times(p); iss = iss or a; t0 = t0 or b; t1 = t1 or c
            if not f.get('geometry'): continue
            try: g = shape(f['geometry']).buffer(0)
            except Exception: continue
            if not g.intersects(U): continue
            L = ero_category(p)
            if L > lev: lev = L; towns = {nm for nm, t in D['towns'] if t.intersects(g)}
            elif L == lev and L: towns |= {nm for nm, t in D['towns'] if t.intersects(g)}
        d0, d1 = ero_period(n, now)
        if not (t0 and t1 and dt.timedelta(hours=12) <= t1 - t0 <= dt.timedelta(hours=36)): t0, t1 = d0, d1
        days.append(dict(day=n, ok=True, category=ERO_LEVELS[lev], level=lev, valid=[iso(t0), iso(t1)], issued=iso(iss), towns=sorted(towns),
                         n_features=len(feats), via=used))
    good = [d for d in days if d['ok']]
    return dict(ok=len(good) == 5, partial=0 < len(good) < 5, source='NWS WPC Excessive Rainfall Outlook, days 1-5 (' +
                ('www.wpc.ncep.noaa.gov/exper/eromap/geojson' if src == 'geojson' else 'mapservices.weather.noaa.gov wpc_precip_hazards' if src else 'unavailable') + ')',
                days=days, errors=errs)


# ------------------------------------------------------------------ NWS alerts
def fetch_alerts(now):
    from shapely.geometry import shape
    from shapely.ops import unary_union
    import storm_archive as SA
    r = http('https://api.weather.gov/alerts/active', params={'area': 'MA'}, timeout=60, tries=4)
    if r is None: return dict(ok=False, error='api.weather.gov/alerts/active unavailable')
    feats = r.json().get('features') or []; rows, zc = [], {}
    for f in feats:
        p = f.get('properties') or {}
        g = f.get('geometry')
        try:
            if g: geom = shape(g)
            else:
                parts = []
                for z in p.get('affectedZones') or []:
                    if z not in zc:
                        zr = http(z, timeout=40, tries=2); zc[z] = shape(zr.json()['geometry']) if zr is not None and zr.json().get('geometry') else None
                    if zc[z] is not None: parts.append(zc[z])
                if not parts: continue
                geom = unary_union(parts)
            hit, towns, _ = SA._d3_hit(geom)
        except Exception as e:
            log('alert geometry', repr(e)[:120]); continue
        if not hit: continue
        ev = p.get('event') or ''
        rows.append(dict(event=ev, flood=any(w in ev.lower() for w in FLOOD_WORDS), severity=p.get('severity'), urgency=p.get('urgency'),
                         headline=(p.get('headline') or '')[:240], onset=iso(parse_utc(p.get('onset') or p.get('effective'))),
                         ends=iso(parse_utc(p.get('ends'))) if p.get('ends') else None, expires=iso(parse_utc(p.get('expires'))) if p.get('expires') else None,
                         open_ended=not p.get('ends'),      # WARN_END1 (31 Dec 2026): no end from NWS = 'until further notice', not the message's expiry
                         sent=iso(parse_utc(p.get('sent'))), towns_n=len(towns), towns=towns[:15],
                         id=p.get('id') or f.get('id')))
    rows.sort(key=lambda a: (not a['flood'], a['onset'] or ''))
    return dict(ok=True, source='api.weather.gov/alerts/active?area=MA (touching a District 3 town)', fetched=iso(now), n_ma=len(feats), alerts=rows)


# ------------------------------------------------------------------ fetch everything
# ------------------------------------------------------------------ ECMWF ensemble heavy-rain probabilities (days 1-10)
def ec_base(t, mirror=ECMWF): return f'{mirror}/{t:%Y%m%d}/{t:%H}z/ifs/0p25/enfo/{t:%Y%m%d%H}0000-240h-enfo-ep'


def ec_select(text):
    """ECMWF .index (one JSON per line) -> {(param, a, b): (offset, length)} for the 24 h rain probabilities."""
    out = {}
    for ln in text.splitlines():
        try: x = json.loads(ln)
        except ValueError: continue
        st = str(x.get('step', ''))
        if x.get('param') in EC_PARAMS and re.fullmatch(r'\d+-\d+', st):
            a, b = (int(v) for v in st.split('-'))
            if b - a == 24: out[(x['param'], a, b)] = (int(x['_offset']), int(x['_length']))
    return out


def fetch_ecmwf(now, back=4):
    """Newest 00z/12z IFS ensemble run with its 'ep' file: P(24 h rain >= 25 / 50 mm) per 24 h window (12 h apart, to +240 h) on the District 3 points.
    18 Dec 2026: tries each mirror in EC_MIRRORS per run (index and grib from the same mirror), 3 threads, and one serial retry of failed messages."""
    from concurrent.futures import ThreadPoolExecutor
    import pygrib
    errs = []; t0 = now.replace(minute=0, second=0); t0 = t0.replace(hour=12 if t0.hour >= 12 else 0)
    for k in range(back):
        t = t0 - dt.timedelta(hours=12 * k)
        for mirror in EC_MIRRORS:
            host = mirror.split('//')[1].split('/')[0]; tag = f'{t:%Y-%m-%dT%H}Z {host}'; base = ec_base(t, mirror)
            r = http(base + '.index', timeout=60, tries=4)
            if r is None: errs.append(f'{tag}: no index'); continue
            sel = ec_select(r.text); wins = sorted({(a, b) for _, a, b in sel if all((p, a, b) in sel for p in EC_PARAMS)})
            if len(wins) < 10: errs.append(f'{tag}: only {len(wins)} windows'); continue
            pts = {}
            def get(key, base=base, sel=sel, pts=pts):
                o, n = sel[key]; q = http(base + '.grib2', headers={'Range': f'bytes={o}-{o + n - 1}'}, timeout=120, tries=4)
                if q is None or len(q.content) != n: return key, None
                m = pygrib.fromstring(q.content)
                if 'P' not in pts:
                    la, lo = m.latlons(); pts['P'] = Points(la, lo)
                x = np.ma.filled(m.values, np.nan).astype(np.float32); return key, x
            keys = [(p,) + w for p in EC_PARAMS for w in wins]
            first = get(keys[0])
            with ThreadPoolExecutor(3) as ex: got = dict([first] + list(ex.map(get, keys[1:])))
            for key in [kk for kk in keys if got.get(kk) is None]:   # one more try, one at a time
                time.sleep(2); got[key] = get(key)[1]
            P = pts.get('P')
            if P is None or any(got.get(kk) is None for kk in keys):
                errs.append(f'{tag}: {sum(got.get(kk) is None for kk in keys)} messages unreadable'); continue
            prob = {p: np.stack([np.clip(np.nan_to_num(P.cut(got[(p,) + w]), nan=0.0), 0, 100) for w in wins]) for p in EC_PARAMS}
            return dict(ok=True, model='ECMWF IFS ensemble (51 members, 0.25 deg)', run=t.strftime('%Y-%m-%dT%HZ'), source=f'ECMWF open data, {host} (enfo ep)',
                        params={p: f'P(24 h rain >= {p[3:]} mm), %' for p in EC_PARAMS}, n_points=int(P.inside.sum()), notes=errs,
                        windows=[[iso(t + dt.timedelta(hours=a)), iso(t + dt.timedelta(hours=b))] for a, b in wins], _prob=prob, _P=P)
    return dict(ok=False, error='; '.join(errs) or 'no ECMWF run')


def ec_days(raw, dates):
    """{date: ECMWF record}: per local day the 24 h windows overlapping it by >= 12 h; per town the highest probability over them."""
    E = (raw or {}).get('ecmwf') or {}
    if not E.get('ok') or not (raw or {}).get('ecmwf_prob'): return {}
    G = raw['ecmwf_grid']; TP = [np.asarray(ix, int) for ix in G['town_pts']]; names = G['towns']
    W = [(parse_utc(a), parse_utc(b)) for a, b in E['windows']]
    PR = {p: np.asarray(v, np.float32) for p, v in raw['ecmwf_prob'].items()}
    out = {}
    for d in dates:
        s, e = local_midnight_utc(d), local_midnight_utc(d + dt.timedelta(days=1))
        iw = [i for i, (a, b) in enumerate(W) if (min(b, e) - max(a, s)).total_seconds() >= 12 * 3600]
        if not iw: continue
        rec = dict(run=E['run'], windows=[E['windows'][i] for i in iw])
        for p in EC_PARAMS:
            tm = np.array([max(float(PR[p][i][ix].max()) for i in iw) for ix in TP]); j = int(np.argmax(tm)); k = 'p' + p[3:]
            rec[k] = int(round(tm[j])); rec[k + '_town'] = names[j] if tm[j] >= 1 else None
            rec[k + '_mean'] = int(round(float(np.mean([PR[p][i].mean() for i in iw]))))
        lim = {'p25': EC_FLAG25, 'p50': EC_FLAG50}
        rec['towns_flag'] = sorted({names[t] for t, ix in enumerate(TP) for p in EC_PARAMS
                                    if max(float(PR[p][i][ix].max()) for i in iw) >= lim['p' + p[3:]]})
        rec['flag'] = bool(rec['p25'] >= EC_FLAG25 or rec['p50'] >= EC_FLAG50)
        out[d] = rec
    return out


def ec_text(r):
    """One line for a flagged day: '45% chance of 25 mm+ in 24 h (Fitchburg), 12% of 50 mm+'."""
    t = f"{r['p25']}% chance of 25 mm+ in 24 h" + (f" ({r['p25_town']})" if r.get('p25_town') else '')
    if r['p50'] >= 5: t += f", {r['p50']}% of 50 mm+"
    return 'ECMWF ensemble: ' + t


def cmd_fetch(a, now=None):
    now = now or (parse_utc(a.now) if getattr(a, 'now', None) else utcnow())
    t_ = time.time(); rain = fetch_rain(now, getattr(a, 'model', None)); log('rain', rain.get('model'), rain.get('run'), rain.get('error', ''), f'{time.time() - t_:.0f} s')
    try: hourly = fetch_hourly(now)
    except Exception as e: hourly = dict(ok=False, error=repr(e)[:200])
    log('hourly', hourly.get('ok'), hourly.get('error', ''), len(hourly.get('times') or []))
    try: ero = fetch_ero(now)
    except Exception as e: ero = dict(ok=False, error=repr(e)[:200])
    log('ero', [(d['day'], d.get('category')) for d in ero.get('days', [])], ero.get('errors') or ero.get('error') or '')
    try: al = fetch_alerts(now)
    except Exception as e: al = dict(ok=False, error=repr(e)[:200])
    log('alerts', len(al.get('alerts', [])), al.get('error', ''))
    try: ec = fetch_ecmwf(now)
    except Exception as e: ec = dict(ok=False, error=repr(e)[:200])
    log('ecmwf', ec.get('run'), ec.get('error', ''), len(ec.get('windows') or []), 'windows')
    raw = dict(fetched=iso(now), fetch_s=round(time.time() - t_), ero=ero, alerts=al, hourly=hourly)
    if ec.get('ok'):
        PE, PRB = ec.pop('_P'), ec.pop('_prob')
        raw['ecmwf_grid'] = dict(towns=PE.names, town_pts=[[int(np.searchsorted(np.nonzero(PE.inside)[0], i)) for i in idx] for idx in PE.town_pts])
        raw['ecmwf_prob'] = {p: np.round(v[:, PE.inside]).astype(int).tolist() for p, v in PRB.items()}
    raw['ecmwf'] = ec
    if rain.get('ok'):
        R, P, RF, P12 = rain.pop('_R'), rain.pop('_P'), rain.pop('_RF', None), rain.pop('_P12', None)
        if P12 is not None: raw['pop12'] = np.round(P12[:, P.inside]).astype(int).tolist()
        if RF is not None: raw['rain_fine_mm'] = np.round(RF[:, P.inside], 2).tolist()
        raw['grid'] = dict(towns=P.names, town_pts=[[int(np.searchsorted(np.nonzero(P.inside)[0], i)) for i in idx] for idx in P.town_pts])
        raw['rain_mm'] = np.round(R[:, P.inside], 1).tolist()            # (buckets, points inside District 3)
    raw['rain'] = rain
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)) or '.', exist_ok=True); json.dump(raw, open(a.out, 'w'), separators=(',', ':'))
    return raw


# ------------------------------------------------------------------ build outlook.json
FINE_H = 72


def day_bars(d, s, e, rain, R, raw, tmax):
    """Bars for one local day on the Forecast tab: 2-hour blocks where the model has hourly rain (1 h buckets merged in pairs on even local
    hours), 3-hour blocks where it has 3-hourly rain, then the 6-hour buckets. Each bar: [start iso, hours, district mean mm, wettest town mm].
    Nothing is interpolated: a bar is always one model bucket (or two hourly buckets summed)."""
    out = []
    FB = [(parse_utc(a), parse_utc(b)) for a, b in rain.get('fine_buckets') or []]
    RF = np.asarray(raw.get('rain_fine_mm'), np.float32) if raw.get('rain_fine_mm') is not None and FB else None
    fine_end = None
    if RF is not None:
        idx = [i for i, (a, b) in enumerate(FB) if to_local(a + (b - a) / 2).date() == d]
        k = 0
        while k < len(idx):
            i = idx[k]; a, b = FB[i]; v = RF[i]
            if (b - a) == dt.timedelta(hours=1) and to_local(a).hour % 2 == 0 and k + 1 < len(idx):
                j = idx[k + 1]; a2, b2 = FB[j]
                if a2 == b and (b2 - a2) == dt.timedelta(hours=1): b = b2; v = v + RF[j]; k += 1
            out.append([iso(a), int(round((b - a).total_seconds() / 3600)), round(float(v.mean()), 2), round(float(tmax(v).max()), 1)]); fine_end = b; k += 1
    for i, (a, b) in enumerate(rain['buckets']):
        a, b = parse_utc(a), parse_utc(b)
        if to_local(a + (b - a) / 2).date() != d or (fine_end is not None and a < fine_end): continue      # the day of its mid-point, as the totals
        out.append([iso(a), int(round((b - a).total_seconds() / 3600)), round(float(R[i].mean()), 2), round(float(tmax(R[i]).max()), 1)])
    return out

def cron_times(workflow):
    """(cron string, [(hour, minute) UTC]) of forecast.yml's schedule."""
    cr = '40 2,8,14,20 * * *'
    try:
        m = re.search(r"cron:\s*['\"]([^'\"]+)['\"]", open(workflow).read())
        if m: cr = m.group(1)
    except Exception: pass
    mi, hr = cr.split()[:2]
    hs = list(range(24)) if hr == '*' else [int(h) for h in hr.split(',')] if '/' not in hr else list(range(0, 24, int(hr.split('/')[1])))
    ms = [int(x) for x in mi.split(',')] if mi != '*' else [0]
    return cr, sorted((h, m_) for h in hs for m_ in ms)


def next_run(now, times):
    for k in range(0, 2):
        d = (now + dt.timedelta(days=k)).date()
        for h, m in times:
            t = dt.datetime(d.year, d.month, d.day, h, m)
            if t > now: return t
    return None


def build(raw, status=None, workflow=None, prev=None, now=None):
    now = now or utcnow()
    wf = workflow or os.path.join(ROOT, '.github', 'workflows', 'forecast.yml'); cr, times = cron_times(wf)
    today = to_local(now).date(); dates = [today + dt.timedelta(days=k) for k in range(NDAYS)]
    S = status or {}
    v0, v1 = (parse_utc(x) for x in (S.get('valid') or [None, None]))
    gate = S.get('gate') or {}
    rain = (raw or {}).get('rain') or dict(ok=False, error='no fetch result (the outlook fetch job failed or did not run)')
    ero = (raw or {}).get('ero') or dict(ok=False, error='no fetch result'); al = (raw or {}).get('alerts') or dict(ok=False, error='no fetch result')
    problems = []
    if not rain.get('ok'): problems.append('rain: ' + str(rain.get('error', 'missing'))[:200])
    if not ero.get('ok'): problems.append('ERO: ' + '; '.join(ero.get('errors') or [str(ero.get('error', 'missing'))])[:200])
    if not al.get('ok'): problems.append('alerts: ' + str(al.get('error', 'missing'))[:200])
    ec = (raw or {}).get('ecmwf') or dict(ok=False, error='no fetch result')
    ECD = ec_days(raw, [today + dt.timedelta(days=k) for k in range(EC_DAYS)])
    # ---- rain per local day
    days = []
    R = np.asarray(raw.get('rain_mm'), np.float32) if rain.get('ok') else None
    if R is not None:
        G = raw['grid']; TP = [np.asarray(ix, int) for ix in G['town_pts']]; names = G['towns']
        B = [(parse_utc(a), parse_utc(b)) for a, b in rain['buckets']]
        mid_date = [to_local(a + (b - a) / 2).date() for a, b in B]
        R24 = np.stack([R[max(0, i - 3):i + 1].sum(0) for i in range(len(B))])     # running 24 h (4 buckets, fewer at the start) ending with bucket i
        def tmax(v): return np.array([float(v[ix].max()) for ix in TP])
        T6 = np.stack([tmax(R[i]) for i in range(len(B))]); T24 = np.stack([tmax(R24[i]) for i in range(len(B))])
        # each running 24 h window (buckets i-3..i) counts, per town, in the local day of its wettest 6 h bucket for that town
        W24 = np.array([[mid_date[max(0, i - 3) + int(np.argmax(T6[max(0, i - 3):i + 1, t]))] for t in range(len(names))] for i in range(len(B))], dtype=object)
        def max24(dset):
            v = [T24[i, t] for i in range(len(B)) for t in range(len(names)) if W24[i, t] in dset]
            return round(float(max(v)), 1) if v else 0.0
    for k, d in enumerate(dates):
        s, e = local_midnight_utc(d), local_midnight_utc(d + dt.timedelta(days=1))
        day = dict(day=k + 1, date=d.isoformat(), label=d.strftime('%a %-d %b'), start=iso(s), end=iso(e))
        if R is not None:
            ib = [i for i, md in enumerate(mid_date) if md == d]
            hrs = sum((B[i][1] - B[i][0] for i in ib), dt.timedelta(0))                 # bucket lengths (the first NBM bucket can be 3 h)
            day['hours'] = int(round(hrs.total_seconds() / 3600)) if ib else 0; day['partial'] = day['hours'] < 22   # 23 / 25 h on DST days
            if ib:
                tot = R[ib].sum(0); tt = tmax(tot); j = int(np.argmax(tt))
                o6 = sorted({names[t] for i in ib for t in np.nonzero(T6[i] >= GATE_6H_MM)[0]})
                o24 = sorted({names[t] for i in range(len(B)) for t in np.nonzero(T24[i] >= GATE_24H_MM)[0] if W24[i, t] == d})
                day['rain'] = dict(d3_mean_mm=round(float(tot.mean()), 1), town_max_mm=round(float(tt[j]), 1), town_max=names[j] if tt[j] >= 0.1 else None,
                                   max6h_mm=round(float(T6[ib].max()), 1), max24h_mm=max24({d}),
                                   six_hourly_mean_mm=[round(float(R[i].mean()), 1) for i in ib], six_hourly_max_mm=[round(float(T6[i].max()), 1) for i in ib],
                                   six_hourly_start=[rain['buckets'][i][0] for i in ib], bars=day_bars(d, s, e, rain, R, raw, tmax),
                                   hourly2=day_hourly2(d, (raw or {}).get('hourly')), pop=day_pop12(d, rain, raw))
                h2, note = hourly2_guard(day['rain'].get('hourly2'), day['rain']['d3_mean_mm'], day['partial'])
                day['rain']['hourly2'] = h2
                if note: day['rain']['hourly2_note'] = note; log(d, note)
                day['towns_over'] = sorted(set(o6) | set(o24)); day['towns_over_6h'] = o6; day['towns_over_24h'] = o24
            else: day['rain'] = None; day['towns_over'] = []
        else: day['rain'] = None; day['towns_over'] = []; day['hours'] = 0; day['partial'] = True
        # ERO: the period whose mid-point (00z) falls in this local day
        er = None
        for x in ero.get('days') or []:
            if not x.get('ok'): continue
            a_, b_ = parse_utc(x['valid'][0]), parse_utc(x['valid'][1])
            if to_local(a_ + (b_ - a_) / 2).date() == d: er = dict(day=x['day'], category=x['category'], level=x['level'], valid=x['valid'], towns=x.get('towns', [])[:20])
        day['ero'] = er
        # alerts in force during the day
        acts = alerts_in(al.get('alerts') or [], s, e, now)
        day['alerts'] = sorted({x['event'] for x in acts})
        floodal = [x for x in acts if x['flood']]
        # HRRR flood-model window
        touch = bool(v0 and v1 and s < v1 and e > v0)
        # OUTLOOK_WIN1 (22 Dec 2026): the day counts as inside the HRRR window only if the window covers its end, or holds 80 % or more of
        # the day's NBM rain; a window that only reaches the start of the day (e.g. one hour) is a partial window with its own verdict
        inwin, frac = touch, None
        if touch and v1 < e:
            rr_ = day.get('rain') or {}; st6, m6 = rr_.get('six_hourly_start') or [], rr_.get('six_hourly_mean_mm') or []
            tot6 = sum(m6); frac = (sum(m for a6, m in zip(st6, m6) if v0 <= parse_utc(a6) < v1) / tot6) if tot6 > 0 else (1.0 if (v1 - max(s, v0)) >= 0.8 * (e - s) else 0.0)
            inwin = frac >= 0.8
        partial = touch and not inwin
        day['flood_model'] = dict(in_window=inwin, partial_window=partial, window_end=iso(v1) if partial else None, rain_share_in_window=None if frac is None else round(frac, 2),
                                  state=S.get('state') if inwin else None, trigger=bool(gate.get('trigger')) if inwin else None)
        r_ = day.get('rain') or {}; tmx = r_.get('town_max_mm') or 0; el = (er or {}).get('level', 0)
        heavy = bool(day['towns_over']) or el >= 2 or any(('watch' in x['event'].lower() or 'warning' in x['event'].lower()) for x in floodal)
        # OUTLOOK_RAN1 (23 Dec 2026, docs/proto/forecast/OUTLOOK_RAN1.md): the flood-model result goes on the day(s) of the 48 h window that hold
        # its rain, set after this loop; here every day first gets its rain verdict, so a dry day inside the window reads as dry
        win_share = (frac if frac is not None else 1.0) if touch else 0.0
        day['_win_mm'] = round(float(tmx) * win_share, 1); day['_why'] = None
        if heavy:
            why = ([f"{len(day['towns_over'])} town{'s' if len(day['towns_over']) != 1 else ''} over the flood-model threshold"] if day['towns_over'] else []) + \
                  ([f"WPC {er['category']} risk of excessive rain"] if el >= 2 else []) + list(dict.fromkeys(x['event'] for x in floodal if 'watch' in x['event'].lower() or 'warning' in x['event'].lower()))[:2]
            if alert_only_day(day['towns_over'], el, tmx, floodal):   # ALERT_BADGE1 (25 Dec 2026) / OPEN_SPAN1: flagged by an NWS alert alone
                ev = list(dict.fromkeys(x['event'] for x in floodal if 'watch' in x['event'].lower() or 'warning' in x['event'].lower()))
                lev, verdict, det = 3, f"NWS {' and '.join(ev[:2])} in force, little or no rain expected", '; '.join(why) + '.'
                day['alert_only'] = True   # ALERT_SPAN1: such a day does not join or extend a storm
            elif partial:
                lev, verdict, det = 3, f"Heavy rain possible: the 48 h forecast reaches only the start (to {to_local(v1):%a %-I %p})", '; '.join(why) + '. The flood model runs as the storm comes into range.'
            elif inwin: lev, verdict, det = 3, 'Heavy rain possible, below the flood-model threshold in the 48 h forecast', '; '.join(why) + '. The 48 h HRRR forecast stays under the gate.'
            else: lev, verdict, det = 3, 'Heavy rain possible: flood model runs when within 48 h', '; '.join(why) + '.'
        elif tmx >= RAIN_MM or el == 1:
            lev, verdict, det = 2, 'Rain, below flood threshold', f"up to {tmx:.0f} mm in a town" + (', WPC marginal risk of excessive rain' if el == 1 else '')
        elif tmx >= LIGHT_MM:
            lev, verdict, det = 1, 'Light rain', f"up to {tmx:.0f} mm in a town"
        elif R is None and not er:
            lev, verdict, det = None, 'No data', 'rain forecast unavailable'
        else:
            lev, verdict, det = 0, 'Quiet', 'little or no rain'
        if heavy: day['_why'] = '; '.join(why)
        day.update(level=lev, verdict=verdict, detail=det)
        # ECMWF ensemble: a second opinion beside the NBM verdict (it does not change the level; OUTLOOK.md 'ECMWF heads-up')
        er_ = ECD.get(d); day['ecmwf'] = er_
        if er_ and er_['flag'] and (lev or 0) < 3: day['ecmwf_note'] = ec_text(er_)
        days.append(day)
    # OUTLOOK_RAN1: place the model result. Model days = days the window touches with 2 mm or more (town max) inside the window; if none
    # (the HRRR gate fired on rain the NBM does not show), fall back to the days fully inside the window (the old rule)
    ran_state = S.get('state') if (S and S.get('state') in ('run', 'error') and not (S.get('gate') or {}).get('forced')) else None
    if ran_state:
        md = [x for x in days if (x['flood_model']['in_window'] or x['flood_model']['partial_window']) and x['_win_mm'] >= LIGHT_MM] or \
             [x for x in days if x['flood_model']['in_window']]
        for x in md:
            base = 'Flood model ran' if ran_state == 'run' else 'Flood model run failed'
            if x['flood_model']['partial_window']:
                end_ = to_local(parse_utc(x['flood_model']['window_end']))
                x.update(level=4, verdict=f"{base} on the start of the storm (to {end_:%a %-I %p})",
                         detail=(S.get('headline') or '') + f". Rain after {end_:%a %-I %p} is not in this run yet" + (f"; {x['_why']}" if x.get('_why') else '') + '.')
            else: x.update(level=4, verdict=base, detail=S.get('headline') or '')
            x['flood_model']['result_here'] = True; x['flood_model']['state'] = ran_state; x.pop('ecmwf_note', None)
    for x in days: x.pop('_win_mm', None); x.pop('_why', None)
    # ---- storms: runs of consecutive days at level >= 2
    storms, cur = [], []
    for day in days + [None]:
        if day is not None and (day['level'] or 0) >= 2 and not day.get('alert_only'): cur.append(day); continue
        if cur:
            pk = max(cur, key=lambda x: ((x['level'] or 0), (x.get('rain') or {}).get('town_max_mm') or 0))
            st = dict(id=f's{len(storms) + 1}', start_date=cur[0]['date'], end_date=cur[-1]['date'], days=[x['day'] for x in cur], peak_day=pk['day'], peak_date=pk['date'],
                      level=max(x['level'] for x in cur), verdict=pk['verdict'], ero_max=ERO_LEVELS[max(((x['ero'] or {}).get('level', 0) for x in cur))],
                      alerts=sorted({e for x in cur for e in x['alerts']}), towns_over=sorted({t for x in cur for t in x['towns_over']}))
            if R is not None:
                ib = [i for i, md in enumerate(mid_date) if cur[0]['date'] <= md.isoformat() <= cur[-1]['date']]
                if ib:
                    tot = R[ib].sum(0); tt = tmax(tot); j = int(np.argmax(tt)); wet = [i for i in ib if T6[i].max() >= 1.0] or ib
                    st.update(start=rain['buckets'][wet[0]][0], end=rain['buckets'][wet[-1]][1], d3_mean_mm=round(float(tot.mean()), 1), town_max_mm=round(float(tt[j]), 1),
                              town_max=names[j], max6h_mm=round(float(T6[ib].max()), 1),
                              max24h_mm=max24({dt.date.fromisoformat(x['date']) for x in cur}))
            else: st.update(start=cur[0]['start'], end=cur[-1]['end'])
            storms.append(st); cur = []
    # ---- days 8-10: ECMWF ensemble only (the NBM rain stops at day 7)
    extended = []
    for k in range(NDAYS, EC_DAYS):
        d = today + dt.timedelta(days=k); er_ = ECD.get(d)
        if not er_: continue
        extended.append(dict(day=k + 1, date=d.isoformat(), label=d.strftime('%a %-d %b'), start=iso(local_midnight_utc(d)),
                             end=iso(local_midnight_utc(d + dt.timedelta(days=1))), ecmwf=er_, heads_up=er_['flag'], note=ec_text(er_) if er_['flag'] else None))
    # ---- headline
    def span(s): return days[s['days'][0] - 1]['label'].split()[0] + ('' if len(s['days']) == 1 else '–' + days[s['days'][-1] - 1]['label'].split()[0])
    if R is None and not any(d['ero'] for d in days): headline = 'Week outlook unavailable (rain forecast missing)'
    elif not storms: headline = f'No storm in District 3 in the next {NDAYS} days'
    else:
        s0 = max(storms, key=lambda s: (s['level'], s.get('town_max_mm') or 0)); amt = f", up to {s0['town_max_mm']:.0f} mm in a town" if s0.get('town_max_mm') is not None else ''
        headline = {4: f"Flood model run for the storm {span(s0)}: see the Forecast map", 3: f"Heavy rain possible {span(s0)}{amt}"}.get(s0['level'], f"Rain {span(s0)}{amt}, below the flood threshold")
        fw = [a_ for a_ in s0.get('alerts') or [] if 'watch' in a_.lower() or 'warning' in a_.lower()]
        if s0['level'] == 3 and not s0.get('towns_over') and ERO_LEVELS.index(s0.get('ero_max') or 'none') < 2 and fw:
            headline = f"NWS {fw[0]} {span(s0)}{amt}, below the flood-model threshold"   # level 3 only because of an NWS alert: do not call 12 mm heavy rain
        if len(storms) > 1: headline += f" ({len(storms)} rain spells this week)"
    ao = [x for x in days if x.get('alert_only')]
    if ao and R is not None:   # ALERT_SPAN1 (25 Dec 2026): alert-only days are named in the headline, never folded into a storm
        tail = alert_tail(al.get('alerts') or [], sorted({e for x in ao for e in x['alerts']}))
        headline += tail
    if not storms and (R is not None or any(d['ero'] for d in days)):
        hu = [x for x in days if x.get('ecmwf_note')] + [x for x in extended if x['heads_up']]
        if hu: headline += f"; the ECMWF ensemble hints at heavy rain {hu[0]['label'].rsplit(' ', 1)[0]}"
    # ---- health
    status_ = 'failed' if not rain.get('ok') else 'ok' if not problems else 'partial'
    nx = next_run(now, times)
    run_url = (f"{os.environ['GITHUB_SERVER_URL']}/{os.environ['GITHUB_REPOSITORY']}/actions/runs/{os.environ['GITHUB_RUN_ID']}"
               if os.environ.get('GITHUB_RUN_ID') and os.environ.get('GITHUB_REPOSITORY') else None)
    out = dict(schema=SCHEMA, issued=iso(now), tz=TZ, headline=headline,
               thresholds=dict(max6h_mm=GATE_6H_MM, max24h_mm=GATE_24H_MM, rain_day_mm=RAIN_MM, light_mm=LIGHT_MM, basis='docs/proto/forecast/GATE.md'),
               days=days, extended=extended, storms=storms, alerts=(al.get('alerts') or [])[:20], towns=((raw or {}).get('hourly') or {}).get('towns'),
               sources=dict(rain={k: v for k, v in rain.items() if not k.startswith('_') and k != 'buckets'},
                            ero={k: v for k, v in ero.items() if k != 'days'} | dict(days=[{k: v for k, v in x.items() if k != 'towns'} for x in ero.get('days') or []]),
                            alerts={k: v for k, v in al.items() if k != 'alerts'},
                            ecmwf={k: v for k, v in ec.items() if not k.startswith('_') and k != 'windows'} | dict(n_windows=len(ec.get('windows') or []),
                                   flag=dict(p25=EC_FLAG25, p50=EC_FLAG50)),
                            hourly={k: v for k, v in ((raw or {}).get('hourly') or {}).items() if k not in ('mm', 'times', 'towns', 'pop')}),
               health=dict(status=status_, problems=problems, notes=([] if ec.get('ok') else ['ECMWF ensemble: ' + str(ec.get('error', 'missing'))[:200]]), issued=iso(now), fetched=(raw or {}).get('fetched'), rain_run=rain.get('run'),
                           next_update=iso(nx), schedule_cron=cr, schedule_utc=[f'{h:02d}:{m:02d}' for h, m in times], typical_delay_min=[10, 60],
                           stale_after_h=STALE_H, workflow='.github/workflows/forecast.yml', run_url=run_url,
                           forecast_cycle=dict(issued=S.get('issued'), built=S.get('built'), state=S.get('state'), headline=S.get('headline'), valid=S.get('valid')) if S else None),
               method=('Daily rain: NOAA NBM deterministic QPF (fallback GFS) in 6 h buckets, each bucket counted in the local day holding its mid-point '
                       '(so a day runs about 02:00-02:00 EDT / 01:00-01:00 EST); per town the maximum over the grid points inside it. Over-threshold towns '
                       'use the flood-model gate (6 h >= 25 mm, 24 h >= 40 mm) on these 6 h buckets. ERO: WPC days 1-5, the period whose 00z mid-point falls in '
                       'the local day. ECMWF: IFS ensemble probability of 24 h rain >= 25 / 50 mm, per local day the 24 h windows overlapping it by 12 h or more, '
                       'per town the highest over its grid points; a heads-up only, it does not set the level. Week-ahead rain is uncertain and smoothed; '
                       'the flood model itself runs only on the 48 h HRRR (docs/proto/forecast/OUTLOOK.md).'))
    if status_ == 'failed' and prev and prev.get('days'):          # keep the last good days, flagged, so the strip is not empty
        out['days_from_previous'] = prev.get('issued'); out['previous'] = dict(issued=prev.get('issued'), headline=prev.get('headline'), days=prev.get('days'), storms=prev.get('storms'))
    return out


def cmd_build(a, raw=None):
    raw = raw if raw is not None else (json.load(open(a.raw)) if a.raw and os.path.exists(a.raw) else None)
    S = json.load(open(a.status)) if a.status and os.path.exists(a.status) else None
    prev = None
    if a.prev and os.path.exists(a.prev):
        try: prev = json.load(open(a.prev))
        except Exception: prev = None
    O = build(raw, S, a.workflow, prev, parse_utc(a.now) if getattr(a, 'now', None) else None)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)) or '.', exist_ok=True); json.dump(O, open(a.out, 'w'), separators=(',', ':'))
    log(f"outlook {O['health']['status']}: {O['headline']}")
    for d in O['days']:
        r = d.get('rain') or {}
        log(f"  {d['label']:<11} {str(r.get('d3_mean_mm', '-')):>5} / {str(r.get('town_max_mm', '-')):>5} mm  6h {str(r.get('max6h_mm', '-')):>5}  ERO {(d['ero'] or {}).get('category', '-'):<9} "
            f"{','.join(d['alerts'])[:30]:<30} L{d['level']} {d['verdict']}" + (f"  EC p25 {d['ecmwf']['p25']}% p50 {d['ecmwf']['p50']}%" if d.get('ecmwf') else ''))
    for d in O.get('extended') or []:
        log(f"  {d['label']:<11} ECMWF p25 {d['ecmwf']['p25']}% p50 {d['ecmwf']['p50']}%" + ('  heads-up' if d['heads_up'] else ''))
    for p in O['health']['problems']: log('  problem:', p)
    return O


def cmd_run(a):
    raw = cmd_fetch(argparse.Namespace(out=a.raw, now=a.now, model=a.model))
    return cmd_build(argparse.Namespace(raw=None, status=a.status, prev=a.prev, workflow=a.workflow, out=a.out, now=a.now), raw=raw)



def alert_only_day(towns_over, el, tmx, floodal):
    """ALERT_BADGE1 (25 Dec 2026): a day flagged by an NWS alert alone, with no town over the gate and WPC level under 2, is shown as the
    alert and does not join a storm when it has little rain (under LIGHT_MM).  OPEN_SPAN1 (1 Jan 2027): an open-ended river Flood Warning
    now runs through all 7 days (WARN_END1), so when the day's only flood alerts are river Flood Warnings (no watch, no Flash Flood
    Warning), the alert-only rule holds up to RAIN_MM: a river already in flood is no storm on a day of light rain."""
    if towns_over or el >= 2: return False
    if tmx < LIGHT_MM: return True
    river_only = bool(floodal) and all(x['event'].lower() == 'flood warning' for x in floodal)
    return river_only and tmx < RAIN_MM

def alerts_in(alerts, s, e, now):
    """Alerts in force at some time in [s, e): onset before e and end after s; an open-ended one (WARN_END1, no end from NWS) has no end."""
    return [x for x in alerts if (parse_utc(x.get('onset')) or now) < e and (parse_utc(x.get('ends')) or e) > s]


def alert_tail(alerts, ev):
    """ALERT_SPAN1 headline tail.  WARN_END1 (31 Dec 2026): when any flood warning is open-ended the warnings run 'until further notice';
    otherwise the latest end of all flood warnings, with minutes when they are not :00."""
    fw_ = [x for x in alerts if x.get('flood') and 'warning' in x['event'].lower()]
    ends = [e for e in (parse_utc(x.get('ends')) for x in fw_ if x.get('ends')) if e]
    lt = lambda t: f"{t:%a %-I:%M %p}" if t.minute else f"{t:%a %-I %p}"
    return f"; NWS {' and '.join(ev[:2])} in force" + (' until further notice' if any(x.get('open_ended') for x in fw_) else f" to {lt(to_local(max(ends)))}" if ends else '')


def selftest_warn_end1():
    """WARN_END1 checks (docs/proto/forecast/WARN_END1.md): the five flood alerts of outlook.json 31 Dec 03:58Z, open-ended where NWS gave no end."""
    now = parse_utc('2026-12-31T04:00Z')
    A = [dict(event='Flood Warning', flood=True, onset='2026-12-30T16:24Z', ends=None, expires='2026-12-31T04:30Z', open_ended=True),
         dict(event='Flood Warning', flood=True, onset='2026-12-30T16:27Z', ends='2027-01-01T12:00Z', open_ended=False),
         dict(event='Flood Warning', flood=True, onset='2026-12-30T16:27Z', ends='2027-01-01T16:30Z', open_ended=False),
         dict(event='Flood Warning', flood=True, onset='2026-12-30T20:38Z', ends=None, expires='2026-12-31T08:45Z', open_ended=True),
         dict(event='Flood Watch', flood=True, onset='2027-01-01T12:00Z', ends=None, expires='2026-12-31T18:00Z', open_ended=True)]
    assert sum(1 for a in A if a['ends']) == 2 and sum(a['open_ended'] for a in A) == 3
    for a in A: assert not a['ends'] or parse_utc(a['ends']) >= parse_utc(a['onset']), a            # (3) no end before start
    d1 = alerts_in(A, parse_utc('2027-01-01T05:00Z'), parse_utc('2027-01-02T05:00Z'), now)          # (2) the watch shows on 1 Jan
    assert any(x['event'] == 'Flood Watch' for x in d1), d1
    assert alert_tail(A, ['Flood Warning']) == '; NWS Flood Warning in force until further notice'
    B = [a for a in A if not a['open_ended']]
    assert alert_tail(B, ['Flood Warning']) == '; NWS Flood Warning in force to Fri 11:30 AM', alert_tail(B, ['Flood Warning'])


def selftest():
    selftest_warn_end1()
    FW, FFW, FA = dict(event='Flood Warning'), dict(event='Flash Flood Warning'), dict(event='Flood Watch')     # OPEN_SPAN1
    assert alert_only_day([], 0, 2.1, [FW]) and alert_only_day([], 0, 0.5, [FA]) and not alert_only_day([], 0, 12.0, [FW])
    assert not alert_only_day([], 0, 2.1, [FW, FA]) and not alert_only_day([], 0, 2.1, [FFW]) and not alert_only_day(['Worcester'], 0, 2.1, [FW])
    assert not alert_only_day([], 2, 2.1, [FW])
    # OUTLOOK_SEAM1: a doubled day is dropped, a normal one kept, partial and small days left alone
    assert hourly2_guard(dict(mean_mm=84.5), 55.9, False)[0] is None and hourly2_guard(dict(mean_mm=57.0), 55.9, False)[0] is not None
    assert hourly2_guard(dict(mean_mm=10.6), 8.0, False)[0] is not None and hourly2_guard(dict(mean_mm=9.0), 3.0, False)[0] is None and hourly2_guard(dict(mean_mm=6.0), 3.0, False)[0] is not None
    assert hourly2_guard(dict(mean_mm=76.2), 59.6, False)[0] is None and hourly2_guard(dict(mean_mm=11.7), 4.0, False)[0] is None and hourly2_guard(dict(mean_mm=62.0), 59.6, False)[0] is not None
    assert hourly2_guard(dict(mean_mm=90.0), 55.9, True)[0] is not None and hourly2_guard(dict(mean_mm=32.1), 15.8, False)[0] is None
    """Synthetic raw input: day assignment, gate exceedances, verdicts, storms, health; no network."""
    now = dt.datetime(2026, 10, 29, 3, 0)
    names = ['Worcester', 'Leominster', 'Tiny']; TP = [[0, 1], [2, 3], [4]]
    t0 = dt.datetime(2026, 10, 29, 0, 0); nb = 4 * 8
    B = [[iso(t0 + dt.timedelta(hours=6 * i)), iso(t0 + dt.timedelta(hours=6 * i + 6))] for i in range(nb)]
    R = np.zeros((nb, 5), np.float32)
    R[9, 0] = 30.0                      # 2026-10-31T06-12Z: Worcester 30 mm / 6 h -> local day Oct 31 (mid-point 09Z = 05 EDT)
    R[10, 0] = 8.0; R[8, 2] = 12.0      # Oct 31: Leominster 12 mm (00-06Z mid 03Z = 23 EDT Oct 30!)
    R[18, 1] = 4.0                        # Nov 2 light
    raw = dict(fetched=iso(now), rain=dict(ok=True, model='NBM', run='2026-10-29T00Z', buckets=B), grid=dict(towns=names, town_pts=TP), rain_mm=R.tolist(),
               ero=dict(ok=True, days=[dict(day=n, ok=True, category=ERO_LEVELS[2 if n == 3 else 0], level=2 if n == 3 else 0,
                                            valid=[iso(dt.datetime(2026, 10, 28, 12) + dt.timedelta(days=n - 1)), iso(dt.datetime(2026, 10, 29, 12) + dt.timedelta(days=n - 1))]) for n in range(1, 6)]),
               alerts=dict(ok=True, alerts=[dict(event='Flood Watch', flood=True, onset='2026-10-31T00:00Z', ends='2026-11-01T00:00Z')]))
    S = dict(state='quiet', issued='2026-10-29T00:00Z', built='2026-10-29T02:50Z', valid=['2026-10-29T00:00Z', '2026-10-31T00:00Z'], gate=dict(trigger=False), headline='No road closures')
    O = build(raw, S, now=now)
    D = {d['date']: d for d in O['days']}
    # 03Z on 29 Oct is 23:00 EDT on 28 Oct: day 1 is 28 Oct
    assert O['days'][0]['date'] == '2026-10-28', O['days'][0]['date']
    o31 = D['2026-10-31']; o30 = D['2026-10-30']
    assert o31['rain']['town_max_mm'] == 38.0 and o31['rain']['town_max'] == 'Worcester', o31['rain']
    assert o31['towns_over_6h'] == ['Worcester'] and o31['level'] == 3, o31
    assert o30['rain']['town_max_mm'] == 12.0 and o30['level'] >= 2, o30          # ERO day 3 (30-31 Oct 12z) -> local 30 Oct slight
    assert o30['ero']['category'] == 'slight', o30['ero']
    # OUTLOOK_WIN1: the 48 h window ends 31 Oct 00Z (30 Oct 8 PM local); the day's rain (Leominster, 31 Oct 00-06Z) falls after it -> partial
    assert o30['flood_model']['partial_window'] and o30['verdict'].startswith('Heavy rain possible: the 48 h forecast reaches only the start'), o30['verdict']
    O2 = build(raw, dict(S, valid=['2026-10-29T00:00Z', '2026-11-01T00:00Z']), now=now); o30b = {d['date']: d for d in O2['days']}['2026-10-30']
    assert o30b['flood_model']['in_window'] and o30b['verdict'].startswith('Heavy rain possible, below'), o30b['verdict']   # day fully inside: old wording
    assert o30b['detail'].count('Flood Watch') <= 1, o30b['detail']
    assert D['2026-11-02']['level'] == 1 and D['2026-11-03']['level'] == 0
    R2 = np.zeros_like(R); R2[9:11, 0] = 25.0                     # 50 mm on Oct 31 (06-18Z), 0 after: only Oct 31 is over 24 h
    O2 = build(dict(raw, rain_mm=R2.tolist(), ero=dict(ok=True, days=[]), alerts=dict(ok=True, alerts=[])), dict(S, valid=None), now=now)
    D2 = {d['date']: d for d in O2['days']}
    R3 = np.zeros_like(R); R3[10, 0] = 30.0; R3[11, 0] = 15.0         # 45 mm Oct 31 12-24Z (18-24Z mid-point 17 EDT): Nov 1 stays clear
    D3_ = {d['date']: d for d in build(dict(raw, rain_mm=R3.tolist(), ero=dict(ok=True, days=[]), alerts=dict(ok=True, alerts=[])), dict(S, valid=None), now=now)['days']}
    assert D3_['2026-10-31']['towns_over_24h'] == ['Worcester'] and D3_['2026-11-01']['level'] == 0, D3_['2026-11-01']
    assert D2['2026-10-31']['towns_over_24h'] == ['Worcester'] and D2['2026-11-01']['towns_over'] == [] and D2['2026-11-01']['level'] == 0, (D2['2026-10-31'], D2['2026-11-01'])
    assert len(O['storms']) == 1 and O['storms'][0]['days'] == [3, 4] and O['storms'][0]['peak_date'] == '2026-10-31', O['storms']
    assert O['health']['status'] == 'ok' and O['health']['next_update'] == '2026-10-29T08:40Z', O['health']
    S2 = dict(S, state='run', gate=dict(trigger=True), headline='3 road segments likely closed')
    assert build(raw, S2, now=now)['days'][1]['verdict'] == 'Flood model ran'   # no rain inside the window: fallback, days fully inside
    # OUTLOOK_RAN1: window 29 Oct 00Z to 31 Oct 00Z holds the dry 29 Oct (fully inside) and only the start of 30 Oct's rain (Worcester 6 mm
    # 18-24Z inside; Leominster 12 mm 00-06Z after) -> the result goes on 30 Oct, marked partial; 29 Oct reads as dry; 31 Oct is outside
    R4 = np.array(R); R4[7, 0] = 6.0
    O4 = build(dict(raw, rain_mm=R4.tolist()), dict(S2, valid=['2026-10-29T00:00Z', '2026-10-31T00:00Z']), now=now); D4 = {d['date']: d for d in O4['days']}
    assert D4['2026-10-29']['level'] == 0 and D4['2026-10-29']['verdict'] == 'Quiet', D4['2026-10-29']           # dry day inside the window reads as dry
    assert D4['2026-10-30']['level'] == 4 and D4['2026-10-30']['verdict'].startswith('Flood model ran on the start of the storm (to '), D4['2026-10-30']
    assert D4['2026-10-30']['detail'].startswith('3 road segments likely closed. Rain after'), D4['2026-10-30']['detail']
    assert not D4['2026-10-31']['flood_model'].get('result_here') and D4['2026-10-31']['level'] == 3, D4['2026-10-31']
    assert O4['storms'][0]['start_date'] == '2026-10-30', O4['storms']
    assert not any(k.startswith('_') for d in O4['days'] for k in d), 'helper keys leaked'
    F = build(dict(fetched=iso(now), rain=dict(ok=False, error='x'), ero=raw['ero'], alerts=raw['alerts']), S, prev=O, now=now)
    assert F['health']['status'] == 'failed' and F['previous']['days'], F['health']
    P = build(dict(raw, alerts=dict(ok=False, error='down')), S, now=now); assert P['health']['status'] == 'partial'
    # ECMWF ensemble heads-up: a second opinion that never changes the level; days 8-10 from ECMWF alone
    te = dt.datetime(2026, 10, 28, 12); wins = [(12 * i, 12 * i + 24) for i in range(19)]
    E25 = np.zeros((19, 5), int); E50 = np.zeros((19, 5), int)
    E25[11, 4] = 60                     # window 3 Nov 00Z-4 Nov 00Z (19 h of local 3 Nov EST), town Tiny
    E50[17, 2] = 15                     # window 6 Nov 00Z-7 Nov 00Z: day 10, Leominster
    E25[2, 0] = 90                      # 29 Oct 12Z-30 Oct 12Z: overlaps local 29 Oct by 16 h and 30 Oct by 8 h
    rawE = dict(raw, ecmwf=dict(ok=True, run='2026-10-28T12Z', windows=[[iso(te + dt.timedelta(hours=a)), iso(te + dt.timedelta(hours=b))] for a, b in wins]),
                ecmwf_grid=dict(towns=names, town_pts=TP), ecmwf_prob=dict(tpg25=E25.tolist(), tpg50=E50.tolist()))
    OE = build(rawE, S, now=now); DE = {d['date']: d for d in OE['days']}
    assert DE['2026-11-03']['ecmwf']['p25'] == 60 and DE['2026-11-03']['ecmwf']['p25_town'] == 'Tiny' and DE['2026-11-03']['level'] == 0, DE['2026-11-03']
    assert DE['2026-11-03']['ecmwf_note'].startswith('ECMWF ensemble: 60% chance of 25 mm+ in 24 h (Tiny)'), DE['2026-11-03'].get('ecmwf_note')
    assert DE['2026-11-02']['ecmwf']['p25'] == 0 and 'ecmwf_note' not in DE['2026-11-02'], DE['2026-11-02']
    assert DE['2026-10-29']['ecmwf']['p25'] == 90 and DE['2026-10-30']['ecmwf']['p25'] == 0, (DE['2026-10-29']['ecmwf'], DE['2026-10-30']['ecmwf'])
    assert [x['date'] for x in OE['extended']] == ['2026-11-04', '2026-11-05', '2026-11-06'] and [x['heads_up'] for x in OE['extended']] == [False, False, True], OE['extended']
    assert OE['extended'][2]['ecmwf']['p50_town'] == 'Leominster' and OE['extended'][2]['ecmwf']['towns_flag'] == ['Leominster'], OE['extended'][2]
    assert [d['level'] for d in OE['days']] == [d['level'] for d in O['days']] and OE['headline'] == O['headline'], (OE['headline'], O['headline'])
    assert O['extended'] == [] and O['days'][0]['ecmwf'] is None and O['health']['notes'], O['health']
    Q = build(dict(rawE, rain_mm=np.zeros_like(R).tolist(), ero=dict(ok=True, days=[]), alerts=dict(ok=True, alerts=[])), dict(S, valid=None), now=now)
    assert Q['headline'] == 'No storm in District 3 in the next 7 days; the ECMWF ensemble hints at heavy rain Thu 29', Q['headline']
    assert ec_select('{"param":"tpg25","step":"12-36","_offset":5,"_length":7}\n{"param":"tpg25","step":"36","_offset":1,"_length":2}\n'
                     '{"param":"tp","step":"0-24","_offset":1,"_length":2}\nnot json') == {('tpg25', 12, 36): (5, 7)}
    assert ero_category({'dn': 2}) == 2 and ero_category({'OUTLOOK': 'Marginal (At Least 5%)'}) == 1 and ero_category({'outlook': 'MDT'}) == 3
    print('outlook selftest ok:', O['headline'])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); sp = ap.add_subparsers(dest='cmd')
    p = sp.add_parser('fetch'); p.add_argument('--out', required=True); p.add_argument('--now'); p.add_argument('--model', choices=['NBM', 'GFS'])
    for nm in ('build', 'run'):
        p = sp.add_parser(nm); p.add_argument('--out', required=True); p.add_argument('--status'); p.add_argument('--prev'); p.add_argument('--now')
        p.add_argument('--workflow', default=os.path.join(ROOT, '.github', 'workflows', 'forecast.yml'))
        if nm == 'build': p.add_argument('--raw')
        else: p.add_argument('--raw'); p.add_argument('--model', choices=['NBM', 'GFS'])
    sp.add_parser('selftest')
    a = ap.parse_args()
    {'fetch': cmd_fetch, 'build': cmd_build, 'run': cmd_run, 'selftest': lambda a: selftest()}.get(a.cmd, lambda a: ap.print_help())(a)
