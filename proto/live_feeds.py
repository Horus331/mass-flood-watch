"""Live feeds for MassDOT District 3 -> small JSON summaries in docs/site/data/live/ (docs/proto/live/LIVE_FEEDS.md).

    python proto/live_feeds.py rain        # MRMS observed rain now: RadarOnly QPE 1 h / 3 h (2-min), MultiSensor QPE Pass1 1 h / 3 h, PrecipRate
    python proto/live_feeds.py nowcast     # EXPERIMENTAL 0-2 h nowcast: last PrecipRate frames advected (pysteps Lucas-Kanade, else phase correlation)
    python proto/live_feeds.py flash       # MRMS FLASH: CREST max unit streamflow, QPE/FFG ratio 1/3/6 h; per-town flags
    python proto/live_feeds.py nwm         # NWM short-range (18 h) streamflow at mapped culverts vs their HDS-5 capacity at the road crest
    python proto/live_feeds.py snow        # NOHRSC SNODAS daily snow depth / SWE (NSIDC G02158)
    python proto/live_feeds.py validation  # MassDOT roadway events + SeeClickFix flood-type issues -> docs/proto/live/archive/YYYY-MM.jsonl
    python proto/live_feeds.py workzones   # MassDOT work zones (CWZ GeoJSON; key MASSDOT_WZDX_KEY; staging server) inside District 3
    python proto/live_feeds.py run [--feeds rain,nowcast,...] [--force] [--github-output $GITHUB_OUTPUT]   # all feeds + commit decision
    python proto/live_feeds.py map-comids  # one-off: culverts -> NHDPlus v2 COMID (= NWM feature_id) via USGS NLDI -> docs/proto/live/crossing_comids.json
    python proto/live_feeds.py nowcast-check --at 2023-09-11T20:00Z,...   # nowcast vs the radar rain that followed -> docs/proto/live/nowcast_check.json
    python proto/live_feeds.py selftest    # offline checks (synthetic grids)

Every feed is independent: an exception in one is recorded in docs/site/data/live/status.json (state 'failed', the error, the last success)
and its previous output file is left untouched.  `run` decides whether the outputs are worth a commit (see decide()): at most one commit per
run, immediately when an alert level changes, otherwise only when something material changed and the last commit is >= 3 h old, plus a
24 h heartbeat.  Nothing here feeds the flood model; these are context layers and (validation) future scoring material.
"""
import os, sys, re, io, json, gzip, math, time, tarfile, hashlib, argparse, traceback, datetime as dt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'docs', 'site', 'data', 'live')
ARCH = os.path.join(ROOT, 'docs', 'proto', 'live', 'archive')
COMID_MAP = os.path.join(ROOT, 'docs', 'proto', 'live', 'crossing_comids.json')
LAT, LON = (41.98, 42.75), (-72.25, -71.25)          # District 3 box (as proto/ground_state.py)
UA = {'User-Agent': 'mass-flood-watch research (github.com/Horus331/mass-flood-watch)'}
MRMS = 'https://noaa-mrms-pds.s3.amazonaws.com'
NWM_S3 = 'https://noaa-nwm-pds.s3.amazonaws.com'
NWPS = 'https://api.water.noaa.gov/nwps/v1/reaches/{rid}/streamflow?series=short_range'
NLDI = ['https://api.water.usgs.gov/nldi/linked-data', 'https://labs.waterdata.usgs.gov/api/nldi/linked-data']
SNODAS = 'https://noaadata.apps.nsidc.org/NOAA/G02158/masked/{d:%Y}/{d:%m_%b}/SNODAS_{d:%Y%m%d}.tar'
EVENTS = 'http://events.massdot.evbg.net/'
SCF = 'https://seeclickfix.com/api/v2/issues'
FEEDS = ('rain', 'nowcast', 'flash', 'nwm', 'snow', 'validation', 'workzones')
# MassDOT Work Zones API (CWZ v01.00). The key from the developer portal (marked STAGING) works on the staging server only
# (production answers 401, checked 24 Nov 2026); the staging feed carries current District 3 work zones, updated daily.
WZ_URL = 'https://staging-api.massdot-swzm.com/api/v1/cwz/work-zone-feed'
# Alert levels (fixed in advance, not tuned): 1 h rain max >= 10 / 25 / 50 mm (NWS heavy-rain rates ~ 0.4 / 1 / 2 in/h)
RAIN_LEVELS = (10.0, 25.0, 50.0)
FLASH_UNITQ = 2.0      # m3 s-1 km-2 (CREST max unit streamflow; flash-flood guidance in the FLASH literature: > 2 likely, > 5 significant)
FLASH_RATIO = 1.0      # QPE / FFG as a fraction (MRMS stores percent; converted on read)
CADENCE_H, HEARTBEAT_H = 3.0, 24.0


def log(*a): print(*a, flush=True)


def utcnow(): return dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)


def iso(t): return t.strftime('%Y-%m-%dT%H:%MZ') if t else None


class HTTPErr(RuntimeError): pass


def http_get(url, params=None, timeout=90, tries=3, headers=None, ok404=False):
    import requests
    last = None
    for k in range(tries):
        try:
            r = requests.get(url, params=params, timeout=timeout, headers=dict(UA, **(headers or {})))
            if r.status_code == 200: return r
            nobucket = r.status_code == 404 and 'NoSuchBucket' in (r.text or '')[:2000]   # 21 Dec: a whole-bucket outage is transient, not a missing file
            if r.status_code == 404 and ok404 and not nobucket: return None
            last = HTTPErr(f'HTTP {r.status_code} {r.reason} for {r.url[:200]}: {r.text[:160]!r}')
            if r.status_code < 500 and r.status_code != 429 and not nobucket: break
        except Exception as e: last = e
        time.sleep(3 * (k + 1))
    raise last


# ------------------------------------------------------------------------------------------------ towns on a grid
_TOWNS = None


def towns():
    global _TOWNS
    if _TOWNS is None:
        sys.path.insert(0, HERE); import forecast
        _TOWNS = forecast.d3_towns()
    return _TOWNS


_TIDX = {}


def town_index(lat1d, lon1d):
    """[(name, flat indices)] of the grid points (lat1d x lon1d, row-major) inside each District 3 town; the nearest point for towns smaller
    than a cell; plus the union mask (the district)."""
    key = (lat1d.size, lon1d.size, round(float(lat1d[0]), 5), round(float(lon1d[0]), 5))
    if key in _TIDX: return _TIDX[key]
    from matplotlib.path import Path
    LO, LA = np.meshgrid(lon1d, lat1d); P = np.c_[LO.ravel(), LA.ravel()]; out = []; union = np.zeros(len(P), bool)
    for n, lab, rings in towns():
        k = np.zeros(len(P), bool)
        for r in rings:
            bb = (P[:, 0] >= r[:, 0].min()) & (P[:, 0] <= r[:, 0].max()) & (P[:, 1] >= r[:, 1].min()) & (P[:, 1] <= r[:, 1].max())
            if bb.any(): k[bb] ^= Path(r).contains_points(P[bb])       # xor: holes
        idx = np.nonzero(k)[0]
        if not len(idx): idx = np.array([int(np.argmin((P[:, 0] - lab[0]) ** 2 + (P[:, 1] - lab[1]) ** 2))])
        out.append((n, idx)); union[idx] = True
    _TIDX[key] = (out, union)
    return _TIDX[key]


def town_of_points(lon, lat):
    """Town name (or None) for each lon/lat point."""
    from matplotlib.path import Path
    P = np.c_[np.asarray(lon, float), np.asarray(lat, float)]; res = [None] * len(P)
    for n, lab, rings in towns():
        k = np.zeros(len(P), bool)
        for r in rings: k ^= Path(r).contains_points(P)
        for i in np.nonzero(k)[0]: res[i] = res[i] or n
    return res


def r1(v, d=1):
    return None if v is None or not np.isfinite(v) else round(float(v), d)


def town_stats(V, lat1d, lon1d, fn=('max',), d=1):
    """{town: [stat...]} and district (max, mean) of grid V (lat1d x lon1d)."""
    T, U = town_index(lat1d, lon1d); f = V.ravel(); res = []
    for n, idx in T:
        x = f[idx]; x = x[np.isfinite(x)]
        res.append([n] + [r1(x.max() if s == 'max' else x.mean(), d) if len(x) else None for s in fn])
    u = f[U]; u = u[np.isfinite(u)]
    return res, (r1(u.max(), d) if len(u) else None, r1(u.mean(), 2) if len(u) else None)


# ------------------------------------------------------------------------------------------------ MRMS on AWS
def s3_list(base, prefix, start_after=None):
    import xml.etree.ElementTree as ET
    out, tok = [], None
    while True:
        p = {'list-type': '2', 'prefix': prefix}
        if tok: p['continuation-token'] = tok
        elif start_after: p['start-after'] = start_after
        X = ET.fromstring(http_get(base + '/', params=p, timeout=60).content); ns = {'s': X.tag.split('}')[0].strip('{')}
        out += [c.find('s:Key', ns).text for c in X.findall('s:Contents', ns)]
        t = X.find('s:NextContinuationToken', ns)
        if t is None: return out
        tok = t.text


MRMS_NCEP = 'https://mrms.ncep.noaa.gov/2D'
MRMS_SRC = {}          # product -> 'aws' | 'ncep' (MRMS_FALLBACK1: which source served each product in this process)


def mrms_recent_aws(product, since, now):
    out = []; d = since.date()
    while d <= now.date():
        pre = f'CONUS/{product}/{d:%Y%m%d}/'
        sa = f'{pre}MRMS_{product}_{since:%Y%m%d-%H%M%S}' if d == since.date() else None
        for k in s3_list(MRMS, pre, sa):
            m = re.search(r'_(\d{8}-\d{6})\.grib2\.gz$', k)
            if m:
                t = dt.datetime.strptime(m.group(1), '%Y%m%d-%H%M%S')
                if since < t <= now: out.append((t, f'{MRMS}/{k}'))
        d += dt.timedelta(days=1)
    return sorted(out)


def mrms_recent_ncep(product, since, now):
    """NCEP's realtime MRMS directory (same GRIB2 files and names, about the last day): 2D/<product without _00.00>/ or 2D/<product>/."""
    out = []
    base = re.sub(r'_00\.\d\d$', '', product); cand = [base, product]
    if base.startswith('FLASH_'): cand = [f'FLASH/{base[6:]}', f'FLASH/{base}', f'FLASH/{product[6:]}'] + cand     # NCEP keeps FLASH under 2D/FLASH/
    for sub in dict.fromkeys(cand):
        try: html = http_get(f'{MRMS_NCEP}/{sub}/', timeout=60, tries=2).text
        except Exception: continue
        for f in sorted(set(re.findall(r'href="(MRMS_[A-Za-z0-9_.]+_(\d{8}-\d{6})\.grib2\.gz)"', html))):
            t = dt.datetime.strptime(f[1], '%Y%m%d-%H%M%S')
            if since < t <= now: out.append((t, f'{MRMS_NCEP}/{sub}/{f[0]}'))
        if out: break
    return sorted(out)


def mrms_recent(product, since, now=None):
    """[(valid time, url)] of `product` files valid after `since` (naive UTC), oldest first.  MRMS_FALLBACK1 (22 Dec 2026): AWS first; if its
    listing fails (21 Dec / 22 Dec 21:47Z: 404 NoSuchBucket) or returns nothing, NCEP's realtime directory, which serves the same files."""
    now = now or utcnow(); err = None
    if not os.environ.get('MRMS_FORCE_FALLBACK'):
        try:
            L = mrms_recent_aws(product, since, now)
            if L: MRMS_SRC[product] = 'aws'; return L
        except Exception as e: err = e; log(f'   MRMS {product}: AWS listing failed ({repr(e)[:120]}); trying NCEP')
    L = mrms_recent_ncep(product, since, now)
    if L: MRMS_SRC[product] = 'ncep'; return L
    if err: raise err
    return []


def mrms_latest(product, max_age_min, now=None):
    now = now or utcnow(); L = mrms_recent(product, now - dt.timedelta(minutes=max_age_min), now)
    if not L: raise RuntimeError(f'no {product} file on AWS or NCEP in the last {max_age_min} min (s3://noaa-mrms-pds/CONUS/{product}/)')
    return L[-1]


def grib_box(raw, lat_rng, lon_rng, gz=True):
    """MRMS grib2(.gz) bytes -> (values north->south, lat1d descending, lon1d ascending) inside the box; negative (no coverage / missing) -> NaN."""
    import pygrib, tempfile
    with tempfile.NamedTemporaryFile(suffix='.grib2', delete=False) as f: f.write(gzip.decompress(raw) if gz else raw); p = f.name
    try:
        g = pygrib.open(p); m = g[1]
        Ni, Nj = int(m['Ni']), int(m['Nj']); la0, lo0 = float(m['latitudeOfFirstGridPointInDegrees']), float(m['longitudeOfFirstGridPointInDegrees'])
        di, dj = float(m['iDirectionIncrementInDegrees']), float(m['jDirectionIncrementInDegrees'])
        lat = la0 + (dj if int(m['jScansPositively']) else -dj) * np.arange(Nj); lon = lo0 + di * np.arange(Ni); lon = np.where(lon > 180, lon - 360, lon)
        v = np.ma.filled(m.values, np.nan).astype(np.float32); g.close()
    finally: os.remove(p)
    if lat[0] < lat[-1]: lat = lat[::-1]; v = v[::-1]
    i = (lat >= lat_rng[0]) & (lat <= lat_rng[1]); j = (lon >= lon_rng[0]) & (lon <= lon_rng[1])
    s = v[np.ix_(i, j)].copy(); s[s < 0] = np.nan
    return s, lat[i], lon[j]


def mrms_box(url, lat_rng=LAT, lon_rng=LON):
    return grib_box(http_get(url, timeout=120).content, lat_rng, lon_rng)


# ------------------------------------------------------------------------------------------------ 1. observed rain
RAMP = [(0.25, (160, 210, 255)), (1, (90, 160, 245)), (2.5, (40, 110, 230)), (5, (40, 180, 90)), (10, (250, 220, 40)), (15, (250, 150, 30)),
        (25, (235, 60, 40)), (35, (190, 20, 60)), (50, (170, 40, 180)), (75, (240, 170, 250))]


def rain_png(V, path):
    from PIL import Image
    a = np.zeros(V.shape + (4,), np.uint8); x = np.nan_to_num(V, nan=0.0)
    for th, c in RAMP:
        k = x >= th; a[k, :3] = c; a[k, 3] = 200
    Image.fromarray(a, 'RGBA').save(path, optimize=True)


def feed_rain(now=None):
    now = now or utcnow(); P = {}; err = {}
    prods = dict(radar_1h=('RadarOnly_QPE_01H_00.00', 30), radar_3h=('RadarOnly_QPE_03H_00.00', 90), ms_1h=('MultiSensor_QPE_01H_Pass1_00.00', 180),
                 ms_3h=('MultiSensor_QPE_03H_Pass1_00.00', 180), rate=('PrecipRate_00.00', 20))
    for k, (prod, age) in prods.items():
        try:
            t, u = mrms_latest(prod, age, now); V, la, lo = mrms_box(u); P[k] = dict(t=t, url=u, V=V, lat=la, lon=lo)
        except Exception as e: err[k] = repr(e)[:240]; log('  rain', k, err[k])
    if 'radar_1h' not in P and 'ms_1h' not in P: raise RuntimeError('no 1 h QPE: ' + json.dumps(err)[:400])
    out = dict(made=iso(now), made_by='proto/live_feeds.py rain', units='mm (rate: mm/h)', products={}, errors=err,
               source='NOAA MRMS on AWS (s3://noaa-mrms-pds/CONUS/), 0.01 deg; radar_* = RadarOnly QPE (2-min updates, no gauge correction), '
                      'ms_* = MultiSensor QPE Pass1 (gauge-corrected, hourly, ~1 h latency)')
    per = {}
    for k, p in P.items():
        T, (mx, mn) = town_stats(p['V'], p['lat'], p['lon'], ('max', 'mean'))
        out['products'][k] = dict(product=prods[k][0], valid=iso(p['t']), district_max=mx, district_mean=mn, url=p['url'])
        per[k] = {t[0]: t[1:] for t in T}
    cols = [('radar_1h', 0), ('radar_1h', 1), ('radar_3h', 0), ('ms_1h', 0), ('ms_3h', 0), ('rate', 0)]
    out['town_fields'] = ['town', 'radar_1h_max', 'radar_1h_mean', 'radar_3h_max', 'ms_1h_max', 'ms_3h_max', 'rate_max']
    out['towns'] = [[n] + [per.get(k, {}).get(n, [None, None])[j] for k, j in cols] for n, _, _ in towns()]
    g = P.get('radar_1h') or P.get('ms_1h'); gk = 'radar_1h' if 'radar_1h' in P else 'ms_1h'
    V = g['V']; dlat = abs(float(g['lat'][1] - g['lat'][0])); dlon = abs(float(g['lon'][1] - g['lon'][0]))
    bounds = [[r1(g['lat'].min() - dlat / 2, 4), r1(g['lon'].min() - dlon / 2, 4)], [r1(g['lat'].max() + dlat / 2, 4), r1(g['lon'].max() + dlon / 2, 4)]]
    rain_png(V, os.path.join(OUT, 'rain_1h.png'))
    q = np.where(np.isfinite(V), np.rint(np.clip(V, 0, 6000) * 10), -1).astype(int)
    json.dump(dict(made=iso(now), product=out['products'][gk]['product'], valid=out['products'][gk]['valid'], bounds_latlon=bounds, rows='north to south',
                   shape=list(V.shape), scale=0.1, missing=-1, units='mm', data=q.tolist()), open(os.path.join(OUT, 'rain_grid.json'), 'w'), separators=(',', ':'))
    out['grid'] = dict(png='rain_1h.png', json='rain_grid.json', product=out['products'][gk]['product'], bounds_latlon=bounds,
                       ramp_mm=[[th, '#%02x%02x%02x' % c] for th, c in RAMP])
    m1 = max([v for v in (out['products'].get('radar_1h', {}).get('district_max'), out['products'].get('ms_1h', {}).get('district_max')) if v is not None] or [0])
    m3 = max([v for v in (out['products'].get('radar_3h', {}).get('district_max'), out['products'].get('ms_3h', {}).get('district_max')) if v is not None] or [0])
    lvl = sum(m1 >= t for t in RAIN_LEVELS); out['level'] = lvl; out['max_1h'] = m1; out['max_3h'] = m3
    material = dict(m1=round(m1), m3=round(m3), wet=sorted(t[0] for t in out['towns'] if (t[1] or 0) >= 2.5 or (t[4] or 0) >= 2.5))
    return out, material, dict(rain_level=lvl)


# ------------------------------------------------------------------------------------------------ 2. nowcast (experimental)
NC_LAT, NC_LON = (LAT[0] - 1.5, LAT[1] + 1.5), (LON[0] - 2.2, LON[1] + 1.2)    # upstream margin: 2 h at ~80 km/h from the W / SW
STEP_MIN, NSTEP = 10, 12


def phase_shift(a, b):
    """(dy, dx, peak): b ~ a shifted by (+dy, +dx) pixels (phase correlation, Hann window, parabolic sub-pixel)."""
    w = np.outer(np.hanning(a.shape[0]), np.hanning(a.shape[1]))
    A = np.fft.fft2(a * w); B = np.fft.fft2(b * w); R = B * np.conj(A); R /= np.abs(R) + 1e-9
    r = np.fft.ifft2(R).real; i, j = np.unravel_index(int(np.argmax(r)), r.shape); ny, nx = r.shape

    def sub(c, m, p):
        d = m - 2 * c + p
        return 0.0 if abs(d) < 1e-12 else 0.5 * (m - p) / d
    dy = i + sub(r[i, j], r[(i - 1) % ny, j], r[(i + 1) % ny, j]); dx = j + sub(r[i, j], r[i, (j - 1) % nx], r[i, (j + 1) % nx])
    if dy > ny / 2: dy -= ny
    if dx > nx / 2: dx -= nx
    return float(dy), float(dx), float(r[i, j])


def advect_phase(frames):
    from scipy import ndimage
    a, b = np.log1p(frames[-2]), np.log1p(frames[-1]); dy, dx, pk = phase_shift(a, b)
    if len(frames) >= 3:
        dy0, dx0, pk0 = phase_shift(np.log1p(frames[-3]), a); dy, dx = (dy + dy0) / 2, (dx + dx0) / 2
    if math.hypot(dy, dx) > 30: dy = dx = 0.0          # > 180 km/h: not a motion, fall back to persistence
    F = np.stack([ndimage.shift(frames[-1], (dy * k, dx * k), order=1, mode='constant', cval=0.0) for k in range(1, NSTEP + 1)])
    return F, (dy, dx), 'phase correlation (one uniform motion vector), linear advection, no growth/decay'


def advect_pysteps(frames):
    from pysteps import motion
    from pysteps.extrapolation import semilagrangian
    from pysteps.utils import transformation
    R = np.stack(frames); Rdb, _ = transformation.dB_transform(R.copy(), threshold=0.1, zerovalue=-15.0)
    V = motion.get_method('LK')(Rdb)
    F = semilagrangian.extrapolate(frames[-1], V, NSTEP); F = np.nan_to_num(np.asarray(F), nan=0.0)
    wet = frames[-1] > 0.5
    v = (float(np.mean(V[1][wet])) if wet.any() else float(np.mean(V[1])), float(np.mean(V[0][wet])) if wet.any() else float(np.mean(V[0])))
    return F, v, 'pysteps Lucas-Kanade motion field + semi-Lagrangian extrapolation (no growth/decay)'


def feed_nowcast(now=None, method=None, archive=True, keep=None):
    now = now or utcnow(); L = mrms_recent('PrecipRate_00.00', now - dt.timedelta(minutes=40), now)
    if not L: raise RuntimeError('no PrecipRate files in the last 40 min')
    t0, u0 = L[-1]; want = [t0 - dt.timedelta(minutes=STEP_MIN * k) for k in (2, 1)]; pick = []
    for w in want:
        c = min(L, key=lambda x: abs((x[0] - w).total_seconds()))
        if abs((c[0] - w).total_seconds()) <= 120: pick.append(c)
    pick.append((t0, u0))
    if len(pick) < 2: raise RuntimeError('fewer than 2 PrecipRate frames 10 min apart')
    frames, lat, lon = [], None, None
    for t, u in pick:
        V, lat, lon = mrms_box(u, NC_LAT, NC_LON); frames.append(np.nan_to_num(V, nan=0.0))
    dlat = abs(lat[1] - lat[0]); dlon = abs(lon[1] - lon[0])
    out = dict(made=iso(now), made_by='proto/live_feeds.py nowcast', experimental=True, issued=iso(t0), frames=[iso(t) for t, _ in pick],
               skill='EXPERIMENTAL, NOT VERIFIED: a 4-case spot check (docs/proto/live/nowcast_check.json) showed some 0-1 h skill over persistence and little beyond 1 h; issued nowcasts are archived for later scoring. Advection only: storms that form, '
                     'grow or decay in the next 2 h are missed. Treat as a guide to where existing rain is heading, not a forecast.',
               source='NOAA MRMS PrecipRate (2-min, AWS s3://noaa-mrms-pds/CONUS/PrecipRate_00.00/), District 3 + upstream margin')
    if max(f.max() for f in frames) < 0.1:
        F = np.zeros((NSTEP,) + frames[-1].shape, np.float32); vec = (0.0, 0.0); how = 'no rain in the domain'
    else:
        how = None
        if method in (None, 'pysteps'):
            try: F, vec, how = advect_pysteps(frames)
            except Exception as e: out['pysteps_error'] = repr(e)[:200]; log('  nowcast pysteps unavailable:', out['pysteps_error'])
        if how is None: F, vec, how = advect_phase(frames)
    out['method'] = how
    km_y, km_x = dlat * 111.2, dlon * 111.2 * math.cos(math.radians(42.35))
    vx, vy = vec[1] * km_x * 60 / STEP_MIN, -vec[0] * km_y * 60 / STEP_MIN            # km/h, east / north
    out['motion'] = dict(speed_kmh=r1(math.hypot(vx, vy)), toward_deg=r1((math.degrees(math.atan2(vx, vy)) + 360) % 360, 0), east_kmh=r1(vx), north_kmh=r1(vy))
    a1 = F[:NSTEP // 2].sum(0) * STEP_MIN / 60.0; a2 = F.sum(0) * STEP_MIN / 60.0
    i = (lat >= LAT[0]) & (lat <= LAT[1]); j = (lon >= LON[0]) & (lon <= LON[1]); la, lo = lat[i], lon[j]
    T1, (m1, mean1) = town_stats(a1[np.ix_(i, j)], la, lo, ('max', 'mean')); T2, (m2, mean2) = town_stats(a2[np.ix_(i, j)], la, lo, ('max', 'mean'))
    out['valid_to'] = [iso(t0 + dt.timedelta(hours=1)), iso(t0 + dt.timedelta(hours=2))]
    out['district'] = dict(max_0_1h=m1, mean_0_1h=mean1, max_0_2h=m2, mean_0_2h=mean2)
    out['town_fields'] = ['town', 'max_0_1h_mm', 'mean_0_1h_mm', 'max_0_2h_mm', 'mean_0_2h_mm']
    out['towns'] = [[a[0], a[1], a[2], b[1], b[2]] for a, b in zip(T1, T2)]
    lvl = sum((m1 or 0) >= t for t in RAIN_LEVELS); out['level'] = lvl
    if keep is not None: keep.update(t0=t0, a1=a1[np.ix_(i, j)], a2=a2[np.ix_(i, j)], rate=frames[-1][np.ix_(i, j)], lat=la, lon=lo)
    if archive and (m2 or 0) >= 1.0: append_archive([dict(id=f'nowcast:{iso(t0)}', src='nowcast', t=iso(t0), method=how, motion=out['motion'], district=out['district'],
                                              towns=[t for t in out['towns'] if (t[3] or 0) >= 1.0])], 'nowcast')
    material = dict(m1=round(m1 or 0), m2=round(m2 or 0), wet=sorted(t[0] for t in out['towns'] if (t[3] or 0) >= 5))
    return out, material, dict(nowcast_level=lvl)


# ------------------------------------------------------------------------------------------------ 3. MRMS FLASH
FLASH = dict(unitq='FLASH_CREST_MAXUNITSTREAMFLOW_00.00', ffg01h='FLASH_QPE_FFG01H_00.00', ffg03h='FLASH_QPE_FFG03H_00.00', ffg06h='FLASH_QPE_FFG06H_00.00')


def feed_flash(now=None):
    now = now or utcnow(); G = {}; err = {}
    for k, prod in FLASH.items():
        try:
            t, u = mrms_latest(prod, 40, now); V, la, lo = mrms_box(u); G[k] = (t, V, la, lo, u)
        except Exception as e: err[k] = repr(e)[:240]; log('  flash', k, err[k])
    if not G: raise RuntimeError('no FLASH product: ' + json.dumps(err)[:400])
    out = dict(made=iso(now), made_by='proto/live_feeds.py flash', errors=err, products={}, thresholds=dict(unitq_m3s_km2=FLASH_UNITQ, qpe_ffg_ratio=FLASH_RATIO),
               source='NOAA MRMS FLASH (CREST hydrologic model; QPE-to-flash-flood-guidance ratios), AWS s3://noaa-mrms-pds/CONUS/FLASH_*')
    per = {}
    for k, (t, V, la, lo, u) in G.items():
        V = np.nan_to_num(V, nan=0.0)
        if k.startswith('ffg'): V = V / 100.0   # MRMS FLASH QPE/FFG ratios are stored in percent (steps of 5, 100 = rain equals guidance)
        T, (mx, mn) = town_stats(V, la, lo, ('max',), d=2)
        out['products'][k] = dict(product=FLASH[k], valid=iso(t), district_max=mx, url=u); per[k] = {x[0]: x[1] for x in T}
    out['town_fields'] = ['town', 'unitq_max', 'ffg01h_ratio_max', 'ffg03h_ratio_max', 'ffg06h_ratio_max']
    out['towns'] = [[n] + [per.get(k, {}).get(n) for k in FLASH] for n, _, _ in towns()]
    out['flagged'] = []
    for t in out['towns']:
        why = []
        if (t[1] or 0) > FLASH_UNITQ: why.append(f'unit streamflow {t[1]} m3/s/km2')
        for k, v in zip(('1h', '3h', '6h'), t[2:]):
            if (v or 0) >= FLASH_RATIO: why.append(f'{k} rain {v * 100:.0f}% of flash-flood guidance')
        if why: out['flagged'].append(dict(town=t[0], why=why))
    flagged = sorted(f['town'] for f in out['flagged'])
    material = dict(flagged=flagged, q=round(out['products'].get('unitq', {}).get('district_max') or 0, 1),
                    r=round(max([out['products'].get(k, {}).get('district_max') or 0 for k in ('ffg01h', 'ffg03h', 'ffg06h')]), 1))
    return out, material, dict(flash_towns=flagged)


# ------------------------------------------------------------------------------------------------ 4. NWM short range at culverts
CULVERT_SHAPES = ('circular', 'elliptical', 'pipe_arch', 'box', 'arch_open', 'arch_closed')     # as proto/prototype.py
BLOCKAGE = {'Poor': 0.25, 'Critical': 0.50}                                                      # as proto/prototype.py
Q_SIGMA_LN = 0.30                                                                                # as proto/prototype.py
SNAP_MAX_M = 100.0


def d3_culverts():
    """District 3 crossings with an HDS-5-computable barrel or StreamStats peaks (docs/network/crossings_all.json)."""
    J = json.load(open(os.path.join(ROOT, 'docs', 'network', 'crossings_all.json'))); C = J['columns']; out = []
    for r in J['rows']:
        r = dict(zip(C, r))
        if r.get('d3') != 1: continue
        cap = r.get('shape') in CULVERT_SHAPES and (r.get('rise_m') or 0) > 0 and (r.get('shape') == 'circular' or r.get('span_m'))
        if cap or r.get('pk10'): out.append(r)
    return out


def q_crest(r):
    """Flow (m3/s) the barrel passes when the headwater reaches the road crest (rise + fill; 0.6 m fill when unknown), FHWA HDS-5 via
    sim/infra/culvert.py, NAACC inlet blockage applied -- the same Q_crest as prototype.culvert_probability."""
    sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra')); import culvert as CV
    shape, rise, span = r.get('shape'), r.get('rise_m'), r.get('span_m')
    if shape not in CULVERT_SHAPES or not rise or rise <= 0 or (shape != 'circular' and not span): return None
    fill = r.get('fill_m'); crest = float(rise) + (float(fill) if fill is not None else 0.6); B = BLOCKAGE.get(r.get('inlet_blockage'), 0.0)
    mat, inl, nb = r.get('material') or 'concrete', r.get('inlet') or 'headwall', int(r.get('n_barrels') or 1)
    S = (r.get('slope_pct') or 1.0) / 100.0; L = r.get('length_m') or max(10.0, 2 * crest + 8.0)
    return CV.q_at_headwater(crest, shape, span or rise, rise, mat, inl, S, L, 0.0, nb) * (1.0 - B)


def hav_m(lon1, lat1, lon2, lat2):
    p1, p2 = math.radians(lat1), math.radians(lat2); dl = math.radians(lon2 - lon1)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(min(1.0, a)))


def nldi_hydrolocation(lon, lat):
    """(comid, snap distance m, how) of the NHDPlus v2 flowline nearest the point (USGS NLDI hydrolocation; fallback: catchment containing it)."""
    last = None
    for base in NLDI:
        try:
            J = http_get(f'{base}/hydrolocation', params={'coords': f'POINT({lon} {lat})'}, timeout=60, tries=2).json()
            for f in J.get('features', []):
                p = f.get('properties') or {}
                if p.get('comid') and (p.get('source') in (None, 'indexed')):
                    x, y = f['geometry']['coordinates'][:2]
                    return int(p['comid']), round(hav_m(lon, lat, x, y), 1), 'nldi hydrolocation'
        except Exception as e: last = e
        try:
            J = http_get(f'{base}/comid/position', params={'coords': f'POINT({lon} {lat})'}, timeout=60, tries=2).json()
            c = J['features'][0]['properties'].get('comid') or J['features'][0]['properties'].get('identifier')
            if c: return int(c), flowline_dist(base, int(c), lon, lat), 'nldi comid/position (catchment) + flowline distance'
        except Exception as e: last = e
    raise RuntimeError(repr(last)[:200])


def flowline_dist(base, comid, lon, lat):
    """Distance (m) from the point to the NHDPlus flowline of `comid` (NLDI comid feature geometry), None if unavailable."""
    try:
        G = http_get(f'{base}/comid/{comid}', timeout=60, tries=2).json()
        g = (G.get('features') or [G])[0]['geometry']; L = g['coordinates'] if g['type'] == 'LineString' else [p for part in g['coordinates'] for p in part]
        P = np.array([p[:2] for p in L], float); kx = 111320 * math.cos(math.radians(lat)); ky = 110540
        x = (P[:, 0] - lon) * kx; y = (P[:, 1] - lat) * ky
        if len(P) == 1: return round(float(math.hypot(x[0], y[0])), 1)
        ax, ay, bx, by = x[:-1], y[:-1], x[1:], y[1:]; dx, dy = bx - ax, by - ay
        t = np.clip(-(ax * dx + ay * dy) / np.maximum(dx * dx + dy * dy, 1e-9), 0, 1)
        return round(float(np.min(np.hypot(ax + t * dx, ay + t * dy))), 1)
    except Exception: return None


def cmd_map_comids(a=None):
    from concurrent.futures import ThreadPoolExecutor
    X = d3_culverts(); old = json.load(open(COMID_MAP)) if os.path.exists(COMID_MAP) else {'map': {}}
    todo = [r for r in X if r['id'] not in old['map'] or old['map'][r['id']].get('snap_m') is None]; log('culverts', len(X), 'to map', len(todo))
    M = dict(old['map']); errs = 0; t_end = time.time() + 60 * float(getattr(a, 'max_minutes', None) or 12)

    def one(r):
        if time.time() > t_end: return r['id'], TimeoutError('time budget')
        try: return r['id'], nldi_hydrolocation(r['lon'], r['lat'])
        except Exception as e: return r['id'], e
    with ThreadPoolExecutor(8) as ex:
        for k, (i, res) in enumerate(ex.map(one, todo)):
            if isinstance(res, TimeoutError): continue
            if isinstance(res, Exception): errs += 1; log('  fail', i, repr(res)[:160]) if errs < 20 else None; continue
            M[i] = dict(comid=res[0], snap_m=res[1], how=res[2])
            if k % 50 == 0: log('  ', k, i, M[i], f'{t_end - time.time():.0f}s left')
    os.makedirs(os.path.dirname(COMID_MAP), exist_ok=True)
    json.dump(dict(made=iso(utcnow()), made_by='proto/live_feeds.py map-comids', n=len(M), of=len(X), failed=errs,
                   note='crossing id (docs/network/crossings_all.json) -> NHDPlus v2 COMID (= NWM feature_id); snap_m = distance to the indexed '
                        f'flowline point; only snap_m <= {SNAP_MAX_M:.0f} m is used. NHDPlus v2 is 1:100k: small culvert streams are often absent and '
                        'snap to a bigger stream, hence the cut-off.', map=M), open(COMID_MAP, 'w'), indent=0)
    log('mapped', len(M), 'failed', errs)


def nwm_cycle(now):
    """Latest short_range cycle whose 18 channel_rt files are all on AWS: (cycle time, [urls f001..f018])."""
    for h in range(1, 8):
        c = (now - dt.timedelta(hours=h)).replace(minute=0, second=0, microsecond=0)
        pre = f'nwm.{c:%Y%m%d}/short_range/nwm.t{c:%H}z.short_range.channel_rt.f'
        K = sorted(k for k in s3_list(NWM_S3, pre) if k.endswith('.conus.nc'))
        if len(K) >= 18: return c, [f'{NWM_S3}/{k}' for k in K[:18]]
        log('  nwm cycle', iso(c), 'has', len(K), 'channel_rt files')
    raise RuntimeError('no complete NWM short_range cycle in the last 7 h on s3://noaa-nwm-pds')


def nwm_read(raw, comids):
    import netCDF4
    with netCDF4.Dataset('mem.nc', memory=raw) as ds:
        fid = np.asarray(ds.variables['feature_id'][:]).astype(np.int64); q = np.ma.filled(ds.variables['streamflow'][:], np.nan).astype(np.float64)
        t = ds.variables['time']; tv = netCDF4.num2date(t[:], t.units)[0]
    o = np.argsort(fid); pos = np.searchsorted(fid[o], comids); pos = np.clip(pos, 0, len(fid) - 1); hit = fid[o][pos] == comids
    v = np.where(hit, q[o][pos], np.nan)
    return dt.datetime(tv.year, tv.month, tv.day, tv.hour, tv.minute), v, len(raw)


def nwps_series(comid):
    """NWPS short_range series for a reach -> (reference time, [(valid time, m3/s)])."""
    J = http_get(NWPS.format(rid=comid), timeout=60, tries=2).json()
    sr = J.get('shortRange') or J.get('short_range') or {}
    s = sr.get('series') if isinstance(sr, dict) else None; s = s or sr
    units = str(s.get('units', '')); f = 0.0283168466 if 'ft' in units.lower() or 'cfs' in units.lower() else 1.0
    pts = [(p.get('validTime'), (p.get('flow') if p.get('flow') is not None else p.get('value')) * f) for p in s.get('data', []) if (p.get('flow') if p.get('flow') is not None else p.get('value')) is not None]
    return s.get('referenceTime'), pts, units, sorted(J)[:8]


BASE_FRAC_MAX = 0.25   # reach dry-weather low flow / crest capacity above this: not the barrel's stream (a barrel is sized for floods)
SIDE_CAP_X = 3.0       # a culvert nearer the same reach's flowline with this many times the capacity ...
SIDE_SNAP_M = 30.0     # ... while this one is at least this far from the flowline (and twice as far as it): this one is on a side stream


def suspect_culverts(cap, mapped):
    """Culverts whose NWM reach is probably not their own stream (the reach flow is the whole reach drainage, so comparing a small
    barrel with it gives false 'may overtop'). Sets x['suspect_why'] on each and returns them.
      low_flow    - the reach's lowest flow seen (dry 31 Oct 2026 onwards) is >= BASE_FRAC_MAX of the crest capacity;
      side_stream - this culvert is >= SIDE_SNAP_M from the reach's flowline, and another culvert on the same reach sits at most half
                    as far with >= SIDE_CAP_X times the capacity (an NHDPlus reach has no confluence inside it, so two crossings truly on
                    it see about the same flow; the far, small one is most likely on a side stream that 1:100k NHDPlus does not map)."""
    by = {}
    for r in mapped:
        if r.get('q_crest'): by.setdefault(r['comid'], []).append(r)
    out = []
    for x in cap:
        why = []
        if x.get('q_base') is not None and x['q_base'] >= BASE_FRAC_MAX * x['q_crest']:
            why.append('low_flow: reach low flow %.2f m3/s is %.0f %% of the crest capacity' % (x['q_base'], 100 * x['q_base'] / max(x['q_crest'], 1e-6)))
        sib = [y for y in by.get(x['comid'], []) if x.get('area_frac') is None and y['id'] != x['id'] and x['snap_m'] >= SIDE_SNAP_M and 2 * y['snap_m'] <= x['snap_m']
               and y['q_crest'] >= SIDE_CAP_X * x['q_crest']] if x.get('snap_m') is not None else []
        if sib:
            y = min(sib, key=lambda y: y['snap_m'])
            why.append('side_stream: %s (%s) is %.0f m from the same reach with %.1fx the capacity; this one is %.0f m away'
                       % (y['id'], y.get('road') or '?', y['snap_m'], y['q_crest'] / max(x['q_crest'], 1e-6), x['snap_m']))
        if why: x['suspect_why'] = '; '.join(why); out.append(x)
    return out


AREA_FILE = os.path.join(ROOT, 'docs', 'proto', 'live', 'culvert_area.json')


def area_fractions():
    """culvert id -> min(1, A / TOT) for culverts whose lidar drainage area class is on_reach or side_stream (proto/culvert_area.py)."""
    if not os.path.exists(AREA_FILE): return {}
    out = {}
    for i, a in (json.load(open(AREA_FILE)).get('rows') or {}).items():
        if a.get('cls') in ('on_reach', 'side_stream') and a.get('A_km2') and a.get('TOT_km2'): out[i] = min(1.0, a['A_km2'] / a['TOT_km2'])
    return out


def area_shadow(cap):
    """What the live lists would be with Q scaled by the culvert's drainage area (report only)."""
    if not os.path.exists(AREA_FILE): return None
    A = json.load(open(AREA_FILE)).get('rows', {}); rows = []
    for x in cap:
        a = A.get(x['id']) or {}; cls = a.get('cls'); f = None
        if cls in ('on_reach', 'side_stream') and a.get('A_km2') and a.get('TOT_km2'): f = min(1.0, a['A_km2'] / a['TOT_km2'])
        if f is None: continue
        qp = x['q_peak'] * f; rows.append(dict(id=x['id'], cls=cls, area_frac=round(f, 4), q_peak=round(qp, 3), ratio=round(qp / max(x['q_crest'], 1e-6), 3)))
    big = sorted(i for i, a in A.items() if a.get('cls') == 'bigger_stream' and any(x['id'] == i for x in cap))
    return dict(n=len(rows), exceed=sorted([r for r in rows if r['ratio'] > 1.0], key=lambda r: -r['ratio']),
                top=sorted(rows, key=lambda r: -r['ratio'])[:15], bigger_stream=big,
                note='Q_reach x min(1, A/TOT); A, TOT from the 20 m lidar flow grid (proto/culvert_area.py). Shadow only.')


def feed_nwm(now=None):
    from concurrent.futures import ThreadPoolExecutor
    now = now or utcnow()
    if not os.path.exists(COMID_MAP): raise RuntimeError('no culvert -> COMID map yet: run `python proto/live_feeds.py map-comids` (workflow input map_comids)')
    M = json.load(open(COMID_MAP))['map']; X = []
    for r in d3_culverts():
        m = M.get(r['id'])
        if not m or (m.get('snap_m') is not None and m['snap_m'] > SNAP_MAX_M) or m.get('snap_m') is None: continue
        r = dict(r, comid=m['comid'], snap_m=m['snap_m'], q_crest=q_crest(r)); X.append(r)
    if not X: raise RuntimeError('no culvert mapped within %.0f m of an NHDPlus flowline' % SNAP_MAX_M)
    comids = np.array(sorted({r['comid'] for r in X}), np.int64); cyc, urls = nwm_cycle(now)
    with ThreadPoolExecutor(6) as ex: RAW = list(ex.map(lambda u: http_get(u, timeout=180).content, urls))   # download in threads,
    R = [nwm_read(raw, comids) for raw in RAW]; del RAW                                                     # parse serially (HDF5 is not thread-safe)
    T = [t for t, _, _ in R]; Q = np.stack([v for _, v, _ in R])                  # (18, n comids)
    ci = {int(c): k for k, c in enumerate(comids)}; rows = []
    for r in X:
        s = Q[:, ci[r['comid']]]
        if not np.isfinite(s).any(): continue
        k = int(np.nanargmax(s)); qp = float(s[k]); qc = r['q_crest']
        rec = dict(id=r['id'], road=r.get('road'), stream=r.get('stream'), lon=r['lon'], lat=r['lat'], comid=r['comid'], snap_m=r['snap_m'],
                   q_now=r1(float(s[0]), 2), q_peak=r1(qp, 2), t_peak=iso(T[k]), q_crest=r1(qc, 2) if qc else None)
        if qc:
            rec['ratio'] = r1(qp / max(qc, 1e-6), 2); rec['p_overtop'] = r1(0.5 * (1 + math.erf(math.log(max(qp, 1e-6) / max(qc, 1e-6)) / Q_SIGMA_LN / math.sqrt(2))), 3)
        if r.get('pk10'): rec['pk10'] = r['pk10']; rec['over_pk10'] = qp > r['pk10']
        rows.append(rec)
    cap = [x for x in rows if x.get('q_crest')]
    # Drainage-area scaling (live from 18 Dec 2026; docs/proto/live/RESULT_CULVERT_AREA.md): the NWM flow is the reach-outlet flow, so for a
    # culvert whose lidar drainage area A is known (class on_reach or side_stream) the flow at the culvert is Q_reach x min(1, A / TOT).
    # q_reach_peak keeps the unscaled value. Culverts on a bigger stream or without an area keep the reach flow (an upper bound).
    AF = area_fractions() if os.environ.get('MFW_CULVERT_AREA', '1') == '1' else {}
    for x in cap:
        f = AF.get(x['id'])
        if f is None: continue
        x['area_frac'] = r1(f, 4); x['q_reach_peak'] = x['q_peak']; x['q_reach_now'] = x['q_now']
        x['q_peak'] = r1(x['q_reach_peak'] * f, 3); x['q_now'] = r1(x['q_reach_now'] * f, 3); qp, qc = x['q_peak'], x['q_crest']
        x['ratio'] = r1(qp / max(qc, 1e-6), 2); x['p_overtop'] = r1(0.5 * (1 + math.erf(math.log(max(qp, 1e-6) / max(qc, 1e-6)) / Q_SIGMA_LN / math.sqrt(2))), 3)
    # Low-flow baseline per reach = the lowest NWM flow seen in any run (docs/proto/live/nwm_baseline.json, first filled on a dry 31 Oct 2026).
    # A culvert whose HDS-5 capacity is at or below that would be overtopped even at low flow: the reach (NHDPlus snap) or the barrel record
    # is wrong for it.  Those go to `suspect`, never to `exceed`.
    bp = os.path.join(ROOT, 'docs', 'proto', 'live', 'nwm_baseline.json'); B = json.load(open(bp)) if os.path.exists(bp) else {}
    for c in comids:
        v = Q[:, ci[int(c)]]
        if np.isfinite(v).any(): B[str(int(c))] = round(min(float(np.nanmin(v)), B.get(str(int(c)), 1e9)), 3)
    json.dump(B, open(bp, 'w'), separators=(',', ':'), sort_keys=True)
    for x in cap:
        x['q_base'] = B.get(str(x['comid']))
        if x['q_base'] is not None and x.get('area_frac') is not None: x['q_base'] = r1(x['q_base'] * x['area_frac'], 3)
    sus = suspect_culverts(cap, X); sid = {x['id'] for x in sus}
    exc = sorted([x for x in cap if x['ratio'] > 1.0 and x['id'] not in sid], key=lambda x: -x['ratio'])
    out = dict(made=iso(now), made_by='proto/live_feeds.py nwm', cycle=iso(cyc), valid=[iso(T[0]), iso(T[-1])], n_culverts=len(rows), n_with_capacity=len(cap),
               n_reaches=int(len(comids)), mb_downloaded=round(sum(b for _, _, b in R) / 1e6, 1), exceed=exc,
               top=sorted([x for x in cap if x['id'] not in sid], key=lambda x: -x['ratio'])[:15], suspect=sorted(sus, key=lambda x: -x['ratio']),
               over_pk10=[x for x in rows if x.get('over_pk10')],
               method=('NWM v3 short_range channel_rt (18 hourly steps) at the NHDPlus v2 reach nearest each culvert (NLDI, <= %.0f m); peak flow vs '
                       'the HDS-5 flow at which headwater reaches the road crest (sim/infra/culvert.py, NAACC barrel + blockage). The NWM flow is '
                       'the reach-outlet flow (whole reach drainage); where the culvert\'s own lidar drainage area is known it is scaled by A / TOT '
                       '(area_scaling), otherwise it stays an upper bound. Not a prediction of overtopping. `suspect` (excluded, reason in suspect_why) = the reach is probably not the culvert\'s own stream: its dry-weather '
                       'low flow is >= %.0f %% of the crest capacity, or it is >= %.0f m from the flowline while a culvert at most half as far on the '
                       'same reach has >= %.0fx the capacity (along one reach the flow barely changes, so the far, small barrel is most likely on a '
                       'side stream NHDPlus does not map).' % (SNAP_MAX_M, 100 * BASE_FRAC_MAX, SIDE_SNAP_M, SIDE_CAP_X)),
               source='NOAA National Water Model on AWS (s3://noaa-nwm-pds/nwm.YYYYMMDD/short_range/)')
    chk = list({x['comid']: x for x in (exc + out['top'])}.values())[:2]; out['nwps_check'] = []
    for x in chk:
        try:
            ref, pts, units, keys = nwps_series(x['comid']); pk = max((p[1] for p in pts), default=None)
            out['nwps_check'].append(dict(comid=x['comid'], reference=ref, n=len(pts), peak_m3s=r1(pk, 2), s3_peak_m3s=x['q_peak'], units=units))
        except Exception as e: out['nwps_check'].append(dict(comid=x['comid'], error=repr(e)[:200]))
    # Drainage-area scaling record (the shadow of 13-18 Dec went live on 18 Dec): how many culverts were scaled, and what the unscaled
    # reach-flow list would have been, so the change stays visible.
    sc = [x for x in cap if x.get('area_frac') is not None]
    out['area_scaling'] = dict(on=bool(AF), n_scaled=len(sc), unscaled_exceed=sorted(x['id'] for x in sc if x['q_reach_peak'] > x['q_crest']),
                               note='Q_culvert = Q_reach x min(1, A / TOT) for culverts with a lidar drainage area (on_reach, side_stream); '
                                    'others keep the reach flow. The low_flow suspect rule uses the scaled low flow (barrel errors); the '
                                    'side_stream rule applies only to culverts without an area. MFW_CULVERT_AREA=0 turns it off.')
    material = dict(exceed=sorted(x['id'] for x in exc), top=round(out['top'][0]['ratio'], 1) if out['top'] else None)
    return out, material, dict(nwm_exceed=sorted(x['id'] for x in exc))


# ------------------------------------------------------------------------------------------------ 5. SNODAS
def snodas_hdr(txt):
    H = {}
    for line in txt.splitlines():
        if ':' in line: k, v = line.split(':', 1); H[k.strip().lower()] = v.strip()
    return H


def snodas_grid(dat, hdr):
    H = snodas_hdr(hdr)
    nc, nr = int(H.get('number of columns', 6935)), int(H.get('number of rows', 3351))
    x0 = float(H.get('minimum x-axis coordinate', H.get('benchmark x-axis coordinate', -124.733749999998366)))
    y1 = float(H.get('maximum y-axis coordinate', 52.874583333332339)); dx = float(H.get('x-axis resolution', 0.00833333333333333))
    dy = float(H.get('y-axis resolution', dx)); nod = float(H.get('no data value', -9999))
    div = 1.0
    m = re.search(r'/\s*([\d.]+)', H.get('data units', ''))
    if m: div = float(m.group(1))                                   # 'Meters / 1000.000000' -> mm
    sc = float(H.get('scale factor', 1) or 1)
    V = np.frombuffer(dat, '>i2').reshape(nr, nc).astype(np.float32); V[V == nod] = np.nan
    V = V / sc * (1000.0 / div)                                     # -> mm
    lat = y1 - dy * (np.arange(nr) + 0.5); lon = x0 + dx * (np.arange(nc) + 0.5)
    i = (lat >= LAT[0]) & (lat <= LAT[1]); j = (lon >= LON[0]) & (lon <= LON[1])
    return V[np.ix_(i, j)], lat[i], lon[j], H.get('data units', '')


def feed_snow(now=None):
    now = now or utcnow(); last = None
    for back in range(0, 5):
        d = (now - dt.timedelta(days=back)).date(); url = SNODAS.format(d=d)
        try: r = http_get(url, timeout=180, tries=2, ok404=True)
        except Exception as e: last = e; continue
        if r is None: last = HTTPErr(f'HTTP 404 for {url}'); continue
        tf = tarfile.open(fileobj=io.BytesIO(r.content)); N = {m.name: m for m in tf.getmembers()}
        res = {}
        for code, k in (('1036', 'depth'), ('1034', 'swe')):
            dn = next((n for n in N if f'ssmv1{code}' in n and n.endswith('.dat.gz')), None)
            hn = next((n for n in N if f'ssmv1{code}' in n and (n.endswith('.txt.gz') or n.endswith('.hdr.gz'))), None)
            if not dn: continue
            dat = gzip.decompress(tf.extractfile(N[dn]).read()); hdr = gzip.decompress(tf.extractfile(N[hn]).read()).decode('latin-1') if hn else ''
            res[k] = snodas_grid(dat, hdr)
        if 'depth' not in res: last = RuntimeError(f'{url}: no snow-depth (1036) grid in tar ({list(N)[:6]})'); continue
        out = dict(made=iso(now), made_by='proto/live_feeds.py snow', date=d.isoformat(), url=url, units='depth cm, SWE mm',
                   source='NOHRSC SNODAS daily (06 UTC), masked CONUS 30 arc-s, via NSIDC G02158 (https://nsidc.org/data/g02158)')
        V, la, lo, units = res['depth']; T, (mx, mn) = town_stats(V / 10.0, la, lo, ('max', 'mean'))
        out['depth_cm'] = dict(district_max=mx, district_mean=mn, units_raw=units)
        if 'swe' in res:
            S, sla, slo, su = res['swe']; TS, (smx, smn) = town_stats(S, sla, slo, ('max', 'mean')); out['swe_mm'] = dict(district_max=smx, district_mean=smn, units_raw=su)
            sw = {t[0]: t[1:] for t in TS}
        else: sw = {}
        out['town_fields'] = ['town', 'depth_cm_max', 'depth_cm_mean', 'swe_mm_mean']
        out['towns'] = [[t[0], t[1], t[2], (sw.get(t[0]) or [None, None])[1]] for t in T]
        material = dict(date=out['date'], d=round(mn or 0), s=round((out.get('swe_mm') or {}).get('district_mean') or 0))
        return out, material, dict(snow=(mn or 0) >= 1.0)
    raise RuntimeError(f'SNODAS: nothing in the last 5 days: {last!r}'[:300])


# ------------------------------------------------------------------------------------------------ 6. validation feeds (archived, not truth)
FLOOD_RE = re.compile(r'flood|high water|standing water|water on|water over|ponding|washout|washed out|wash out|sinkhole|culvert|drain|catch ?basin|'
                      r'storm ?water|stormwater|puddl|manhole|sewer back', re.I)
CLOSE_RE = re.compile(r'all lanes|road (is )?closed|closed in both|both directions closed|full closure|ramp closed|detour|closed\b.*\bclosed|'
                      r'\d+ of \d+ lane\(s\) affected.*all', re.I)


def archive_ids():
    ids = set(); now = utcnow()
    for m in {now.strftime('%Y-%m'), (now.replace(day=1) - dt.timedelta(days=1)).strftime('%Y-%m')}:
        p = os.path.join(ARCH, f'{m}.jsonl')
        if os.path.exists(p):
            for line in open(p):
                try: ids.add(json.loads(line)['id'])
                except Exception: pass
    return ids


def append_archive(recs, label=''):
    if not recs: return 0
    os.makedirs(ARCH, exist_ok=True); seen = archive_ids(); now = utcnow(); n = 0
    with open(os.path.join(ARCH, f'{now:%Y-%m}.jsonl'), 'a') as f:
        for r in recs:
            if r['id'] in seen: continue
            seen.add(r['id']); f.write(json.dumps(dict(r, archived=iso(now)), separators=(',', ':')) + '\n'); n += 1
    log('  archive', label, 'new', n, 'of', len(recs))
    return n


def massdot_events():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from massdot_parse import parse     # EVENTS_FEED1 (25 Dec 2026): one event per EventId element, not one per child of the root
    r = http_get(EVENTS, timeout=60)
    items = parse(r.content)
    rec = []
    pts = [(i, float(d['PrimaryLongitude']), float(d['PrimaryLatitude'])) for i, d in enumerate(items) if d.get('PrimaryLatitude') and d.get('PrimaryLongitude')]
    T = town_of_points([p[1] for p in pts], [p[2] for p in pts]) if pts else []
    for (i, lo, la), town in zip(pts, T):
        d = items[i]; txt = ' '.join(str(d.get(k, '')) for k in ('EventType', 'EventSubType', 'LocationDescription', 'LaneBlockageDescription'))
        kind = 'flood' if FLOOD_RE.search(txt) else ('closure' if CLOSE_RE.search(txt) else None)
        if not town or not kind: continue
        rec.append(dict(id=f"massdot:{d.get('EventId')}", src='massdot', kind=kind, town=town, lat=round(la, 5), lon=round(lo, 5), t=d.get('EventCreatedDate'),
                        updated=d.get('LastUpdate'), status=d.get('EventStatus'), type=d.get('EventType'), subtype=d.get('EventSubType'),
                        road=d.get('RoadwayName'), summary=(f"{d.get('LocationDescription', '')} | {d.get('LaneBlockageDescription', '')}")[:200]))
    return rec, len(items)


def scf_issues(hours=24):
    now = utcnow(); out = []; p = dict(min_lat=LAT[0], min_lng=LON[0], max_lat=LAT[1], max_lng=LON[1], per_page=100, status='open,acknowledged,closed,archived',
                                       after=(now - dt.timedelta(hours=hours)).strftime('%Y-%m-%dT%H:%M:%SZ'))
    total = 0
    for page in range(1, 11):
        J = http_get(SCF, params=dict(p, page=page), timeout=90, headers={'Accept': 'application/json'}).json(); I = J.get('issues') or []; total += len(I)
        for i in I:
            rt = (i.get('request_type') or {}).get('title') or ''
            if FLOOD_RE.search(f"{rt} {i.get('summary') or ''} {i.get('description') or ''}"): out.append(i)
        if not ((J.get('metadata') or {}).get('pagination') or {}).get('next_page') or not I: break
        time.sleep(0.6)
    T = town_of_points([float(i['lng']) for i in out], [float(i['lat']) for i in out]) if out else []
    rec = [dict(id=f"scf:{i['id']}", src='seeclickfix', kind='flood', town=t, lat=round(float(i['lat']), 5), lon=round(float(i['lng']), 5),
                t=i.get('created_at'), status=i.get('status'), category=(i.get('request_type') or {}).get('title'), summary=(i.get('summary') or '')[:120])
           for i, t in zip(out, T) if t]
    return rec, total


def feed_validation(now=None):
    now = now or utcnow(); out = dict(made=iso(now), made_by='proto/live_feeds.py validation', sources={},
                                      note='Reports archived for later hit / false-alarm scoring of the forecast; not ground truth and not verified.',
                                      attribution={'seeclickfix': 'Issue data (c) SeeClickFix, CC BY-NC-SA 4.0 (https://seeclickfix.com); id, time, location, '
                                                                  'category and a short summary only', 'massdot': 'MassDOT Highway Division roadway events feed '
                                                                  '(https://www.mass.gov/info-details/highway-data-for-developers)'})
    recs, ok = [], 0
    from paused import PAUSED
    for name, fn in (('massdot', massdot_events), ('seeclickfix', scf_issues)):
        if name in PAUSED: out['sources'][name] = dict(state='paused', why=PAUSED[name]); continue      # proto/paused.py
        try:
            R, n = fn(); recs += R; ok += 1; out['sources'][name] = dict(state='ok', fetched=n, kept=len(R))
        except Exception as e: out['sources'][name] = dict(state='failed', error=repr(e)[:240]); log('  validation', name, repr(e)[:200])
    if not ok: raise RuntimeError('no validation source answered: ' + json.dumps(out['sources'])[:400])
    out['new_archived'] = append_archive(recs, 'validation'); cut = now - dt.timedelta(hours=48); recent = []
    p = os.path.join(ARCH, f'{now:%Y-%m}.jsonl')
    if os.path.exists(p):
        for line in open(p):
            x = json.loads(line)
            if x.get('src') in ('massdot', 'seeclickfix') and (x.get('archived') or '') >= iso(cut): recent.append(x)
    out['recent_48h'] = recent[-60:]; out['archive'] = 'docs/proto/live/archive/YYYY-MM.jsonl'
    material = dict(ids=sorted(x['id'] for x in recent))
    return out, material, {}


# ------------------------------------------------------------------------------------------------ work zones (context: lanes already reduced)
def _wz_coords(g):
    """GeoJSON geometry -> list of (lon, lat) points (LineString, MultiLineString or Point)."""
    t, c = (g or {}).get('type'), (g or {}).get('coordinates')
    if not c: return []
    if t == 'Point': return [tuple(c[:2])]
    if t == 'LineString': return [tuple(p[:2]) for p in c]
    if t == 'MultiLineString': return [tuple(p[:2]) for l in c for p in l]
    return []


def feed_workzones(now=None):
    now = now or utcnow(); key = (os.environ.get('MASSDOT_WZDX_KEY') or '').strip()
    if not key: raise RuntimeError('MASSDOT_WZDX_KEY not set')
    J = http_get(WZ_URL, timeout=90, headers={'Authorization': f'Bearer {key}', 'Accept': 'application/json'}).json()
    F = J.get('features') or []; zones = []
    for f in F:
        pts = _wz_coords(f.get('geometry'))
        inside = [(lo, la) for lo, la in pts if LON[0] <= lo <= LON[1] and LAT[0] <= la <= LAT[1]]
        if not inside: continue
        P = f.get('properties') or {}; C = P.get('core_details') or {}
        step = max(1, len(pts) // 20)                       # keep the line light: about 20 points
        line = [[round(lo, 5), round(la, 5)] for lo, la in pts[::step]] + ([[round(pts[-1][0], 5), round(pts[-1][1], 5)]] if (len(pts) - 1) % step else [])
        T = town_of_points([inside[0][0]], [inside[0][1]])
        zones.append(dict(id=str(f.get('id') or C.get('name') or len(zones)), road=', '.join(C.get('road_names') or []), direction=C.get('direction'),
                          town=T[0] if T else None, start=P.get('start_date'), end=P.get('end_date'), impact=P.get('vehicle_impact'),
                          description=(C.get('description') or '')[:200], updated=C.get('update_date'), line=line))
    zones.sort(key=lambda z: (z['road'] or '', z['start'] or ''))
    def t(x):
        try: return dt.datetime.fromisoformat(str(x).replace('Z', '+00:00')).astimezone(dt.timezone.utc).replace(tzinfo=None)
        except Exception: return None
    active = [z for z in zones if (t(z['start']) or now) <= now and (t(z['end']) is None or t(z['end']) >= now)]
    info = J.get('feed_info') or {}
    out = dict(made=iso(now), made_by='proto/live_feeds.py workzones', source='MassDOT Work Zones API (CWZ v01.00), staging server',
               publisher=info.get('publisher'), feed_updated=info.get('update_date'), in_feed=len(F), in_district3=len(zones), active_now=len(active),
               note='Context layer: roads whose lanes are already reduced or closed for work. Not part of the flood model.',
               attribution='Work zone data: Massachusetts Department of Transportation', zones=zones)
    log(f'  workzones feed {len(F)}, District 3 {len(zones)}, active now {len(active)}')
    return out, dict(ids=sorted(z['id'] for z in zones)), {}


# ------------------------------------------------------------------------------------------------ nowcast spot check (past rain)
def nowcast_check(times):
    """Nowcast issued at each past time vs the RadarOnly 1 h QPE that followed (0-1 h and 1-2 h), per-town mean rain, for every available
    method plus two baselines (Eulerian persistence of the current rate; zero).  A small descriptive sample, not a verification study: no
    setting of the nowcast is chosen from it.  -> docs/proto/live/nowcast_check.json"""
    p = os.path.join(ROOT, 'docs', 'proto', 'live', 'nowcast_check.json'); R = json.load(open(p)) if os.path.exists(p) else {}

    def obs_1h(t_end):
        L = mrms_recent('RadarOnly_QPE_01H_00.00', t_end - dt.timedelta(minutes=3), t_end + dt.timedelta(minutes=3))
        if not L: raise RuntimeError(f'no RadarOnly_QPE_01H near {iso(t_end)}')
        t, u = min(L, key=lambda x: abs((x[0] - t_end).total_seconds())); return mrms_box(u)[0]

    def towns_mean(V, la, lo): return np.array([x[1] if x[1] is not None else np.nan for x in town_stats(np.nan_to_num(V, nan=0.0), la, lo, ('mean',), d=2)[0]])

    def score(f, o):
        k = np.isfinite(f) & np.isfinite(o); f, o = f[k], o[k]
        wet = o >= 1.0
        return dict(mae=r1(np.mean(np.abs(f - o)), 2), bias=r1(np.mean(f - o), 2), corr=r1(np.corrcoef(f, o)[0, 1], 2) if f.std() > 0 and o.std() > 0 else None,
                    obs_mean=r1(o.mean(), 2), fc_mean=r1(f.mean(), 2), hits_1mm=int((wet & (f >= 1)).sum()), misses_1mm=int((wet & (f < 1)).sum()),
                    false_1mm=int((~wet & (f >= 1)).sum()))
    for at in times:
        t = dt.datetime.strptime(at, '%Y-%m-%dT%H:%MZ'); rec = dict(methods={})
        try:
            for m in ('pysteps', 'phase'):
                K = {}; out, _, _ = feed_nowcast(t, method=m, archive=False, keep=K)
                if m == 'pysteps' and 'pysteps_error' in out: rec['pysteps_error'] = out['pysteps_error']; continue
                rec['issued'] = iso(K['t0']); la, lo = K['lat'], K['lon']
                if 'obs1' not in rec:
                    o1 = obs_1h(K['t0'] + dt.timedelta(hours=1)); o2 = obs_1h(K['t0'] + dt.timedelta(hours=2))
                    rec['obs1'] = towns_mean(o1, la, lo); rec['obs2'] = towns_mean(o2, la, lo)
                    pers = towns_mean(K['rate'], la, lo)
                    rec['baselines'] = dict(persistence_0_1h=score(pers, rec['obs1']), persistence_1_2h=score(pers, rec['obs2']),
                                            zero_0_1h=score(0 * pers, rec['obs1']))
                rec['methods'][out['method'][:40]] = dict(motion=out['motion'], s_0_1h=score(towns_mean(K['a1'], la, lo), rec['obs1']),
                                                          s_1_2h=score(towns_mean(K['a2'] - K['a1'], la, lo), rec['obs2']))
            rec.pop('obs1', None); rec.pop('obs2', None)
        except Exception as e: rec = dict(error=repr(e)[:300])
        R[at] = rec; log(at, json.dumps(rec)[:600])
    json.dump(R, open(p, 'w'), indent=1)


# ------------------------------------------------------------------------------------------------ run + commit decision
FN = dict(rain=feed_rain, nowcast=feed_nowcast, flash=feed_flash, nwm=feed_nwm, snow=feed_snow, validation=feed_validation, workzones=feed_workzones)


def digest(x): return hashlib.sha1(json.dumps(x, sort_keys=True, default=str).encode()).hexdigest()[:12]


def decide(prev, cur, now, force=False):
    """(commit?, reason).  Alert signature change -> now; material change -> once the last commit is >= CADENCE_H old; else a heartbeat."""
    if force: return True, 'forced'
    if not prev or not prev.get('committed'): return True, 'first run'
    last = dt.datetime.strptime(prev['committed']['utc'], '%Y-%m-%dT%H:%MZ'); age = (now - last).total_seconds() / 3600
    if digest(prev.get('alerts')) != digest(cur['alerts']): return True, 'alert change'
    if age >= CADENCE_H and digest(prev.get('material')) != digest(cur['material']): return True, f'material change, last commit {age:.1f} h ago'
    if age >= HEARTBEAT_H: return True, f'heartbeat ({age:.0f} h)'
    return False, f'nothing material (last commit {age:.1f} h ago)'


TIMEOUT_S = dict(nwm=900, validation=400)


def child(name, now):
    """Run one feed in its own Python process (a crash -- even a segfault in a C library -- or a hang fails only that feed).
    The child writes docs/site/data/live/<name>.json itself and returns (material, alerts) through a temp file."""
    import subprocess, tempfile
    res = os.path.join(tempfile.mkdtemp(), 'r.json')
    try:
        p = subprocess.run([sys.executable, '-u', '-X', 'faulthandler', os.path.abspath(__file__), '_child', name, '--now', iso(now), '--result', res],
                           capture_output=True, text=True, timeout=TIMEOUT_S.get(name, 300))
    except subprocess.TimeoutExpired as e:
        sys.stdout.write((e.stdout or b'').decode() if isinstance(e.stdout, bytes) else (e.stdout or '')); raise RuntimeError(f'timeout after {e.timeout} s')
    sys.stdout.write(p.stdout); sys.stdout.write(p.stderr); sys.stdout.flush()
    if p.returncode != 0 or not os.path.exists(res):
        tail = [l for l in (p.stderr or p.stdout).strip().splitlines() if l.strip()][-6:]
        raise RuntimeError(f'exit {p.returncode}' + (' (segfault)' if p.returncode in (-11, 139) else '') + ': ' + ' <- '.join(reversed(tail)))
    R = json.load(open(res)); return R['material'], R['alerts'], R.get('mrms_source')


def run_child(name, now, res):
    out, mat, al = FN[name](now)
    json.dump(out, open(os.path.join(OUT, f'{name}.json'), 'w'), indent=None, separators=(',', ':'))
    json.dump(dict(material=mat, alerts=al, mrms_source=dict(MRMS_SRC) or None), open(res, 'w'), default=str)


def run(feeds, force=False, gh_out=None):
    os.makedirs(OUT, exist_ok=True); sp = os.path.join(OUT, 'status.json')
    prev = json.load(open(sp)) if os.path.exists(sp) else {}
    now = utcnow(); st = dict(made=iso(now), made_by='proto/live_feeds.py run', doc='docs/proto/live/LIVE_FEEDS.md', feeds={}, alerts={}, material={})
    for name in FEEDS:
        P = (prev.get('feeds') or {}).get(name, {})
        if name not in feeds:
            st['feeds'][name] = P; st['material'][name] = (prev.get('material') or {}).get(name); st['alerts'].update({k: v for k, v in (prev.get('alerts') or {}).items() if k.startswith(name)})
            continue
        t0 = time.time(); log(f'== {name}')
        try:
            mat, al, src = child(name, now)
            st['feeds'][name] = dict(state='ok', last_success=iso(now), last_attempt=iso(now), seconds=round(time.time() - t0, 1), error=None, file=f'{name}.json')
            if src: st['feeds'][name]['source'] = src      # MRMS_FALLBACK1: {product: 'aws' | 'ncep'}
            st['material'][name] = mat; st['alerts'].update(al); log(f'   ok {time.time() - t0:.0f}s', json.dumps(mat)[:300], al)
        except Exception as e:
            log(f'   FAILED {name}: {e}'[:600])
            st['feeds'][name] = dict(state='failed', last_success=P.get('last_success'), last_attempt=iso(now), seconds=round(time.time() - t0, 1),
                                     error=f'{e}'[:400], file=f'{name}.json' if P.get('last_success') else None)
            st['material'][name] = 'failed'
    st['material']['_states'] = {k: v.get('state') for k, v in st['feeds'].items()}
    c, why = decide(prev, st, now, force)
    st['committed'] = dict(utc=iso(now), reason=why) if c else prev.get('committed')
    json.dump(st, open(sp, 'w'), indent=1)
    log('commit:', c, '-', why)
    if gh_out:
        with open(gh_out, 'a') as f: f.write(f'commit={"true" if c else "false"}\nreason={why}\n')
    return st


# ------------------------------------------------------------------------------------------------ selftest (offline)
def selftest():
    import tempfile
    rng = np.random.default_rng(1); a = np.zeros((120, 160)); a[40:70, 30:60] = 5 + rng.random((30, 30)); a[80:95, 100:130] = 12
    from scipy import ndimage
    b = ndimage.shift(a, (3.0, 7.0), order=1); dy, dx, _ = phase_shift(np.log1p(a), np.log1p(b)); assert abs(dy - 3) < 0.6 and abs(dx - 7) < 0.6, (dy, dx)
    F, v, how = advect_phase([a, b]); assert F.shape[0] == NSTEP and abs(v[1] - 7) < 0.6
    k = int(np.argmax(F[0].sum(0))); assert k > int(np.argmax(b.sum(0))), 'advection moves rain east'
    print('ok   phase correlation recovers a (3, 7) px shift:', round(dy, 2), round(dx, 2))
    # SNODAS reader on a synthetic grid (header in the NSIDC .txt style)
    nr, nc = 200, 300; V = np.full((nr, nc), -9999, '>i2'); V[80:90, 100:120] = 250
    hdr = ('Number of columns: %d\nNumber of rows: %d\nMinimum x-axis coordinate: -73.0\nMaximum y-axis coordinate: 43.5\n'
           'X-axis resolution: 0.01\nY-axis resolution: 0.01\nNo data value: -9999\nData units: Meters / 1000.000000\n') % (nc, nr)
    S, la, lo, u = snodas_grid(V.tobytes(), hdr); assert np.nanmax(S) == 250 and la.max() <= LAT[1] and lo.min() >= LON[0], (np.nanmax(S), la.max(), lo.min())
    print('ok   SNODAS reader: big-endian int16, header geometry, mm units')
    # town index + stats on a 0.01 deg grid over the box
    la = np.round(np.arange(LAT[1], LAT[0], -0.01), 3); lo = np.round(np.arange(LON[0], LON[1], 0.01), 3); G = np.zeros((la.size, lo.size), np.float32)
    T, U = town_index(la, lo); assert len(T) == 73 and U.sum() > 3000, (len(T), U.sum())
    n0, idx = T[0]; G.ravel()[idx] = 30.0; R, (mx, mn) = town_stats(G, la, lo, ('max', 'mean')); assert R[0][1] == 30.0 and mx == 30.0
    print('ok   73 District 3 towns indexed on the 0.01 deg grid;', n0, len(idx), 'cells')
    # q_crest: a 0.9 m circular culvert with 1 m fill passes a few m3/s at the crest
    q = q_crest(dict(shape='circular', rise_m=0.9, span_m=0.9, fill_m=1.0, material='concrete', inlet='headwall'))
    assert 0.5 < q < 6, q; print('ok   HDS-5 Q_crest, 0.9 m concrete pipe, 1 m fill:', round(q, 2), 'm3/s')
    # culvert reach checks: 12 Dec 2026 false alarms (Allen Rd on a side stream, Rte 122 on the Blackstone) go to suspect, a matched one stays
    big = dict(id='a', road='West St', comid=1, snap_m=5.0, q_crest=85.0, q_base=0.02); small = dict(id='b', road='Allen Rd', comid=1, snap_m=64.0, q_crest=0.32, q_base=0.02)
    near = dict(id='c', road='Collins Rd', comid=1, snap_m=21.0, q_crest=1.5, q_base=0.02); river = dict(id='d', road='Rte 122', comid=2, snap_m=59.0, q_crest=5.8, q_base=2.97)
    S = {x['id']: x.get('suspect_why', '') for x in suspect_culverts([dict(x) for x in (big, small, near, river)], [big, small, near, river])}
    assert set(S) == {'b', 'd'} and S['b'].startswith('side_stream') and S['d'].startswith('low_flow'), S
    print('ok   culvert reach checks: side stream and big-river matches excluded, a nearby matched culvert kept')
    # commit decision
    t = dt.datetime(2026, 10, 31, 12, 0); prev = dict(committed=dict(utc='2026-10-31T11:00Z'), alerts=dict(rain_level=0), material=dict(rain=dict(m1=0)))
    assert decide(prev, dict(alerts=dict(rain_level=0), material=dict(rain=dict(m1=3))), t)[0] is False
    assert decide(prev, dict(alerts=dict(rain_level=1), material=dict(rain=dict(m1=12))), t)[0] is True
    assert decide(prev, dict(alerts=dict(rain_level=0), material=dict(rain=dict(m1=3))), t + dt.timedelta(hours=2))[0] is True
    assert decide(prev, dict(alerts=dict(rain_level=0), material=dict(rain=dict(m1=0))), t + dt.timedelta(hours=2))[0] is False
    assert decide(prev, dict(alerts=dict(rain_level=0), material=dict(rain=dict(m1=0))), t + dt.timedelta(hours=24))[0] is True
    print('ok   commit decision: alert change now, material change after 3 h, 24 h heartbeat')
    assert FLOOD_RE.search('Catch Basin / Storm Drain Issue') and FLOOD_RE.search('Flooding') and not FLOOD_RE.search('Pothole')
    assert CLOSE_RE.search('Road closed') and not CLOSE_RE.search('Right 2 lanes closed')
    print('ok   validation keyword filters')
    tmp = tempfile.mkdtemp(); rain_png(G, os.path.join(tmp, 'x.png')); print('ok   rain PNG', os.path.getsize(os.path.join(tmp, 'x.png')), 'bytes')


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '_child':
        cp = argparse.ArgumentParser(); cp.add_argument('x'); cp.add_argument('name'); cp.add_argument('--now'); cp.add_argument('--result'); c = cp.parse_args()
        os.makedirs(OUT, exist_ok=True); run_child(c.name, dt.datetime.strptime(c.now, '%Y-%m-%dT%H:%MZ'), c.result); sys.exit(0)
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=list(FEEDS) + ['run', 'map-comids', 'nowcast-check', 'selftest']); ap.add_argument('--at', default='', help='nowcast-check: comma list of UTC times YYYY-MM-DDTHH:MMZ')
    ap.add_argument('--feeds', default=','.join(FEEDS)); ap.add_argument('--force', action='store_true'); ap.add_argument('--github-output')
    ap.add_argument('--max-minutes', type=float, default=12, help='map-comids time budget (resumable: already mapped crossings are kept)')
    ap.add_argument('--method',choices=['pysteps', 'phase'], help='nowcast motion method (default: pysteps if importable)')
    a = ap.parse_args()
    if a.cmd == 'selftest': selftest()
    elif a.cmd == 'map-comids': cmd_map_comids(a)
    elif a.cmd == 'nowcast-check': nowcast_check([x.strip() for x in a.at.split(',') if x.strip()])
    elif a.cmd == 'run': run([f.strip() for f in a.feeds.split(',') if f.strip()], a.force, a.github_output)
    else:
        os.makedirs(OUT, exist_ok=True)
        res = feed_nowcast(method=a.method) if a.cmd == 'nowcast' else FN[a.cmd]()
        json.dump(res[0], open(os.path.join(OUT, f'{a.cmd}.json'), 'w'), separators=(',', ':')); print(json.dumps(res[1])[:500], res[2])
