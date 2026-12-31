"""Offline build of the District 3 flood-event database (docs/proto/events/README.md) from the raw files of proto/events_db.py fetch,
the earlier label rounds (round2 crashes, round3 SeeClickFix, curated proto/data/labels_*.csv) and hand-researched rows
(docs/proto/events/research/*.csv: news, town reports, each with a URL and a verbatim quote).

    python proto/events_db.py build

Writes docs/proto/events/:
  reports.csv       every report kept (one row per report): source, time, place, text, kind, coordinates and their quality, storm id
  sites.csv         road-level sites: one row per (storm, road, town), placed on the MassGIS road network (docs/graph_segments.json)
  rain_events.csv   every District 3 rain event 1990-today from daily station rain (ACIS: COOP, CoCoRaHS, ASOS), >= 1.0 in somewhere
  storms.json/.csv  flood storms: reports grouped in time, rain totals, counts by source, best 20 x 20 km box, tier, radar era, role
  FROZEN_FINAL.json frozen final-test subset (see README; nobody tunes on it)

Rules (written before any model run on these storms):
  - area: a report counts when it lies in a District 3 town or within 10 km of one (town-centroid reports: the town must be District 3)
  - locked storms (PROTOCOL.md section 2): every report from t0 - 24 h to t0 + hours + 24 h of a locked storm is dropped before anything is
    written or counted
  - storm: flood-signal reports sorted in time; a new storm starts after a gap of more than 18 h (as CATALOG.md)
  - a storm needs rain: max station total over its days (ACIS) >= 0.75 in, or an NWS / news flood report (those stand on their own)
  - tiers: A  = >= 3 distinct road sites from NWS / news / town records / curated labels, placed on the road network (exact / approx),
                inside one 20 x 20 km box;
           B+ = >= 3 placed sites in the box only when 311 issues and water-surface crashes are counted;
           B  = 1-2 placed sites, or >= 3 road reports placed only at a town, or >= 3 water-surface crashes;
           C  = only indirect or zone-level signals
"""
import os, sys, re, csv, gzip, json, glob, hashlib, datetime as dt
from collections import defaultdict, Counter
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
RAW = os.path.join(ROOT, 'docs', 'proto', 'obs', 'events', 'raw')
OBS = os.path.join(ROOT, 'docs', 'proto', 'obs')
OUT = os.path.join(ROOT, 'docs', 'proto', 'events')
LOCKED = ('aug2015', 'aug2018', 'aug2020', 'jul2018', 'oct2016')
GAP_H = 18
MRMS_AWS = dt.datetime(2020, 10, 14); MRMS_IEM = dt.datetime(2014, 1, 1); STAGE4 = dt.datetime(2002, 1, 1)
ROADLIKE = re.compile(r'\b(road|rd|street|st|route|rte|rt|highway|hwy|ave|avenue|lane|ln|drive|dr|blvd|turnpike|pike|i-\d+|interstate|'
                      r'closed|closure|impassable|underpass|bridge|culvert|washed|washout|ramp|intersection|parkway|pkwy)\b', re.I)
CLOSED = re.compile(r'closed|closure|impassable|shut down|barricad', re.I)
WASH = re.compile(r'wash ?out|washed (out|away)|collapse|sinkhole|undermined|erod', re.I)


def opn(p): return gzip.open(p, 'rt', encoding='utf-8', errors='replace') if p.endswith('.gz') else open(p, encoding='utf-8', errors='replace')


def rd(p):
    if not os.path.exists(p): print('missing', os.path.relpath(p, ROOT)); return []
    with opn(p) as f: return list(csv.DictReader(f))


# ------------------------------------------------------------------------------------------------------------------- geography
class Geo:
    def __init__(self):
        import forecast as FC
        from shapely.geometry import Polygon, Point
        from shapely.ops import unary_union
        from pyproj import Transformer
        self.T = Transformer.from_crs(4326, 26986, always_xy=True); self.TI = Transformer.from_crs(26986, 4326, always_xy=True)
        self.Point = Point; polys = {}
        for n, lab, rings in FC.d3_towns():
            P = [Polygon(np.column_stack(self.T.transform(r[:, 0], r[:, 1]))) for r in rings]
            polys[n] = unary_union([p.buffer(0) for p in P])
        self.towns = polys; self.union = unary_union(list(polys.values())); self.near = self.union.buffer(10000)
        self.names = set(polys)
        G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); self.G = G
        self.by_road = defaultdict(list)
        for i, (r, t) in enumerate(zip(G['props']['road'], G['props']['town'])):
            if r: self.by_road[norm(r)].append(i)

    def xy(self, lon, lat): return self.T.transform(lon, lat)

    def inside(self, x, y): return self.near.contains(self.Point(x, y))

    def town_of(self, x, y):
        p = self.Point(x, y)
        for n, g in self.towns.items():
            if g.contains(p): return n
        return ''

    def seg_pts(self, road, town=None, near=None, rad=6000.0):
        import labels_expand as LE
        idx = self.by_road.get(norm(road), [])
        if town: idx2 = [i for i in idx if (self.G['props']['town'][i] or '').upper() == town.upper()]; idx = idx2 or ([] if not near else idx)
        P = [p for i in idx for part in LE._decode(self.G['geo'][i]) for p in part]
        if not P: return None
        x, y = self.T.transform([p[0] for p in P], [p[1] for p in P]); A = np.column_stack([x, y])
        if near is not None: A = A[np.hypot(A[:, 0] - near[0], A[:, 1] - near[1]) < rad]
        return A if len(A) else None


def norm(s): return re.sub(r'[^a-z0-9]', '', (s or '').lower())


def place_roads(geo, roads, town, near):
    """roads named in one report -> [(road, x, y, quality, how)]; nothing is invented: unplaced roads come back with x = None."""
    from scipy.spatial import cKDTree
    out = []; pts = {r: geo.seg_pts(r, town, near) for r in roads}
    for r in roads:
        A = pts[r]
        if A is None: out.append((r, None, None, 'town', 'road not found on the network')); continue
        best = None
        for o in roads:
            if o == r or pts[o] is None: continue
            d, j = cKDTree(pts[o]).query(A); k = d.argmin()
            if d[k] <= 80 and (best is None or d[k] < best[0]): best = (d[k], (A[k] + pts[o][j[k]]) / 2, o)
        if best: out.append((r, best[1][0], best[1][1], 'exact', f'meets {best[2]} ({best[0]:.0f} m)')); continue
        if near is not None:
            d = np.hypot(A[:, 0] - near[0], A[:, 1] - near[1]); k = d.argmin()
            out.append((r, A[k, 0], A[k, 1], 'approx', f'road vertex {d[k]:.0f} m from the report point'))
        else:
            c = A.mean(0); k = np.hypot(*(A - c).T).argmin(); out.append((r, A[k, 0], A[k, 1], 'approx', 'road centre vertex'))
    return out


# ------------------------------------------------------------------------------------------------------------------- loaders
def utc(s, fmts):
    for f in fmts:
        try: return dt.datetime.strptime(s.strip(), f)
        except Exception: pass
    return None


def local_to_utc(t, tz='EST-5'):
    """Local clock time in Massachusetts -> UTC (EDT second Sunday of March .. first Sunday of November, from 2007; older rules before)."""
    y = t.year
    if y >= 2007:
        a = dt.datetime(y, 3, 8) + dt.timedelta(days=(6 - dt.datetime(y, 3, 8).weekday()) % 7)
        b = dt.datetime(y, 11, 1) + dt.timedelta(days=(6 - dt.datetime(y, 11, 1).weekday()) % 7)
    else:
        a = dt.datetime(y, 4, 1) + dt.timedelta(days=(6 - dt.datetime(y, 4, 1).weekday()) % 7)
        b = dt.datetime(y, 10, 31) - dt.timedelta(days=(dt.datetime(y, 10, 31).weekday() + 1) % 7)
    return t + dt.timedelta(hours=4 if a.replace(hour=2) <= t < b.replace(hour=2) else 5)


def load_lsr():
    R = []
    for p in [os.path.join(RAW, 'lsr_ma_2004_now.csv.gz')]:
        for x in rd(p):
            t = utc(x['VALID'], ('%Y%m%d%H%M',))
            if not t: continue
            kind = (x.get('TYPETEXT') or '').upper(); txt = x.get('REMARK') or ''
            flood = 'FLOOD' in kind or ('RAIN' not in kind)
            if os.environ.get('EVENTS_NWS_FLOOD_ONLY', '0') == '1':      # opt-in (LABEL_AUDIT1, 31 Dec 2026): only FLOOD / FLASH FLOOD types are flood
                flood = bool(re.match(r'\s*(FLASH FLOOD|FLOOD)\b', kind))      # reports; rain reports stay rain totals; wind, snow and other types are left out
                if not flood and 'RAIN' not in kind: continue
            R.append(dict(src='NWS LSR', t=t, date_only=False, lon=float(x['LON']), lat=float(x['LAT']), town=(x.get('CITY') or '').upper(),
                          text=f"{kind}: {txt}".strip(), kind='rain_total' if not flood else 'nws_flood', loc='town',
                          url=f"https://mesonet.agron.iastate.edu/lsr/#BOX/{x['VALID']}/{x['VALID']}", ref=x['VALID'], mag=x.get('MAG')))
    return R


def load_se():
    global D3NAMES
    import forecast as FC
    D3NAMES = [n for n, _, _ in FC.d3_towns()]
    R = []
    for x in rd(os.path.join(RAW, 'stormevents_ma_1993_now.csv.gz')):
        t = utc(x['BEGIN_DATE_TIME'], ('%d-%b-%y %H:%M:%S',))
        if not t: continue
        tz = x.get('CZ_TIMEZONE') or 'EST-5'
        m = re.search(r'-(\d+)', tz); t = t + dt.timedelta(hours=int(m.group(1)) if m else 5)
        try: lon, lat = float(x['BEGIN_LON']), float(x['BEGIN_LAT'])
        except ValueError: lon = lat = None
        typ = x['EVENT_TYPE']; txt = x.get('EVENT_NARRATIVE') or ''
        if t.year > 2030: t = t.replace(year=t.year - 100)
        if lon is None:                                  # zone-based rows (most of 1996-2006): one record per District 3 town named in the text
            full = (txt or x.get('EPISODE_NARRATIVE') or '').upper()
            named = [n for n in D3NAMES if re.search(r'\b' + re.escape(n) + r'\b', full)]
            zone_d3 = re.search(r'WORCESTER|WESTERN MIDDLESEX|NORTHWEST MIDDLESEX|WESTERN NORFOLK', x.get('CZ_NAME', '').upper())
            for n in named or (['(ZONE)'] if zone_d3 else []):
                R.append(dict(src='NOAA Storm Events', t=t, date_only=False, lon=None, lat=None, town=n, county=x.get('CZ_NAME', ''), cz_type='Z',
                              text=f"{typ}: {txt}"[:900], kind='rain_total' if typ == 'Heavy Rain' and not ROADLIKE.search(txt) else 'nws_flood',
                              loc='town' if named else 'zone', url=f"https://www.ncdc.noaa.gov/stormevents/eventdetails.jsp?id={x['EVENT_ID']}", ref=x['EVENT_ID']))
            continue
        R.append(dict(src='NOAA Storm Events', t=t, date_only=False, lon=lon, lat=lat, town=(x.get('BEGIN_LOCATION') or '').upper(),
                      county=x.get('CZ_NAME', ''), cz_type=x.get('CZ_TYPE', ''), text=f"{typ}: {txt}"[:900],
                      episode=(x.get('EPISODE_NARRATIVE') or '')[:600], kind='rain_total' if typ == 'Heavy Rain' and not ROADLIKE.search(txt) else 'nws_flood',
                      loc='point' if lon is not None else 'zone', url=f"https://www.ncdc.noaa.gov/stormevents/eventdetails.jsp?id={x['EVENT_ID']}", ref=x['EVENT_ID']))
    return R


def load_crash():
    R = []
    for p in (os.path.join(OBS, 'round2', 'crash_water_d3.csv'), os.path.join(OBS, 'round2', 'crash_water_d3_2018_2020.csv'),
              os.path.join(RAW, 'crash_water_d3_2002_2017.csv')):
        for x in rd(p):
            d = utc(re.sub(r'[/-]', ' ', x.get('CRASH_DATE_TEXT') or '')[:10], ('%m %d %Y',))
            if not d: continue
            tm = utc(x.get('CRASH_TIME_2') or '', ('%I:%M %p', '%H:%M', '%I:%M:%S %p', '%H:%M:%S'))
            t = d.replace(hour=tm.hour, minute=tm.minute) if tm else d.replace(hour=12)
            try: X, Y = float(x['X']), float(x['Y'])
            except (TypeError, ValueError): continue
            road = (x.get('RDWY') or '').strip().title()
            R.append(dict(src='MassDOT crash (water on road)', t=local_to_utc(t), date_only=not tm, X=X, Y=Y, town=(x.get('CITY_TOWN_NAME') or '').upper(),
                          text=f"{road} at {(x.get('NEAR_INT_RDWY') or '').strip().title()}; {x.get('WEATH_COND_DESCR')}; {x.get('CRASH_SEVERITY_DESCR')}",
                          kind='water_crash', loc='exact', road=road, url='https://apps.impact.dot.state.ma.us/cdp/', ref=x.get('CRASH_NUMB')))
    return R


def load_scf():
    R = []
    for p in (os.path.join(OBS, 'round3', 'scf_flood_d3.csv'), os.path.join(RAW, 'scf_flood_d3_2008_2017.csv')):
        for x in rd(p):
            try: t = dt.datetime.fromisoformat(x['created_at']); t = (t - t.utcoffset()).replace(tzinfo=None)
            except Exception: continue
            if re.search(r'catch ?basin', x.get('request_type', ''), re.I) and not re.search(r'flood', x.get('summary', '') + x.get('description', ''), re.I): continue
            R.append(dict(src='SeeClickFix 311', t=t, date_only=False, lon=float(x['lng']), lat=float(x['lat']), town='',
                          text=f"{x.get('request_type')} | {x.get('summary')} | {x.get('address')}"[:300], kind='311_flood', loc='exact',
                          url=f"https://seeclickfix.com/issues/{x['id']}", ref=x['id']))
    return R


def load_nfip():
    R = []
    for x in rd(os.path.join(RAW, 'nfip_claims_d3counties.csv.gz')):
        d = utc(x.get('dateOfLoss') or '', ('%Y-%m-%d',))
        try: lon, lat = float(x['longitude']), float(x['latitude'])
        except (TypeError, ValueError): continue
        if not d: continue
        R.append(dict(src='FEMA NFIP claim', t=local_to_utc(d.replace(hour=12)), date_only=True, lon=lon, lat=lat, town='', text=f"claim, tract {x.get('censusTract')}, event '{x.get('floodEvent') or ''}'",
                      kind='nfip_claim', loc='tract', url='https://www.fema.gov/openfema-data-page/fima-nfip-redacted-claims-v2', ref=x.get('censusTract')))
    return R


def load_research():
    """Hand-researched rows (news, town reports): date, time_local (optional), town, road, cross, kind, url, quote, coord fields optional."""
    R = []
    for p in sorted(glob.glob(os.path.join(OUT, 'research', '*.csv'))):
        for x in rd(p):
            d = utc((x.get('date') or '')[:10], ('%Y-%m-%d',))
            if not d or not (x.get('url') or '').startswith('http'): continue
            tm = utc(x.get('time_local') or '', ('%H:%M',)); t = d.replace(hour=tm.hour, minute=tm.minute) if tm else d.replace(hour=12)
            R.append(dict(src='news / town record', t=local_to_utc(t), date_only=not tm, lon=None, lat=None, town=(x.get('town') or '').upper(),
                          text=f"{x.get('road')} {('at ' + x['cross']) if x.get('cross') else ''}: {x.get('quote', '')}"[:500],
                          kind='news_flood', loc='town', road=x.get('road', ''), cross=x.get('cross', ''), url=x['url'], ref=os.path.basename(p),
                          rkind=x.get('kind', '')))
    return R


def load_curated():
    """The project's curated label files (proto/data/labels_*.csv): road-level rows already placed and checked by earlier rounds."""
    R = []
    for p in sorted(glob.glob(os.path.join(ROOT, 'proto', 'data', 'labels_*.csv'))):
        sid = re.sub(r'^labels_|\.csv$', '', os.path.basename(p)).split('_')[0]
        if sid.startswith('tiered') or any(sid.startswith(l) and not sid[len(l):len(l) + 1].isalpha() for l in LOCKED) or sid in LOCKED: continue
        for x in rd(p):
            try: lon, lat = float(x['lon']), float(x['lat'])
            except (TypeError, ValueError, KeyError): continue
            t = None
            for f in ('%Y-%m-%dT%H:%M', '%Y-%m-%d %H:%M', '%Y-%m-%dT%H:%M:%S', '%Y-%m-%d'):
                try: t = dt.datetime.strptime((x.get('time_local') or '')[:len(dt.datetime(2000, 1, 1).strftime(f))], f); break
                except Exception: pass
            R.append(dict(src='curated label (' + (x.get('source') or 'project') + ')', t=local_to_utc(t) if t else None, date_only=t is None, lon=lon, lat=lat,
                          town=(x.get('town') or '').upper(), text=f"{x.get('road')}: {x.get('quote', '')}"[:400], kind='curated_site',
                          loc=x.get('coord_quality') or 'approx', road=x.get('road', ''), url=x.get('source_url', ''), ref=x.get('id', ''), storm_hint=sid))
    return R


# ------------------------------------------------------------------------------------------------------------------- rain
def rain(geo):
    S = {s['uid']: s for s in rd(os.path.join(RAW, 'acis_stations.csv'))}
    keep = set()
    for u, s in S.items():
        try:
            x, y = geo.xy(float(s['lon']), float(s['lat']))
            if geo.inside(x, y): keep.add(u)
        except (TypeError, ValueError): pass
    day = defaultdict(dict)
    for v in rd(os.path.join(RAW, 'acis_daily_pcpn_ge010.csv.gz')):
        if v['uid'] in keep: day[v['date']][v['uid']] = float(v['pcpn_in'])
    days = sorted(day); ev, cur = [], None
    for d in days:
        if len(day[d]) < 3: continue
        dd = dt.date.fromisoformat(d)
        if cur and (dd - cur['end']).days <= 1: cur['days'].append(d); cur['end'] = dd
        else:
            if cur: ev.append(cur)
            cur = dict(start=dd, end=dd, days=[d])
    if cur: ev.append(cur)
    out = {}
    for e in ev:
        tot = defaultdict(float)
        for d in e['days']:
            for u, p in day[d].items(): tot[u] += p
        mx = max(tot.items(), key=lambda kv: kv[1]); vals = np.array(sorted(tot.values()))
        m1 = max(max(day[d].values()) for d in e['days'])
        if mx[1] < 1.0: continue
        rid = f"r{e['start']:%Y%m%d}"
        out[rid] = dict(id=rid, start=str(e['start']), end=str(e['end']), days=len(e['days']), n_stations=len(tot), max_total_in=round(mx[1], 2),
                        max_station=S[mx[0]]['name'], p50_total_in=round(float(np.median(vals)), 2), p90_total_in=round(float(np.percentile(vals, 90)), 2),
                        max_1day_in=round(m1, 2), season='cold' if e['start'].month in (10, 11, 12, 1, 2, 3, 4) else 'warm')
    return out, day, keep, S


# ------------------------------------------------------------------------------------------------------------------- build
def locked_windows():
    C = json.load(open(os.path.join(OBS, 'catalog.json')))['events']
    W = []
    for e in C:
        if e['id'] in LOCKED:
            t0 = dt.datetime.strptime(e['t0'], '%Y-%m-%dT%H:%MZ'); W.append((e['id'], t0 - dt.timedelta(hours=24), t0 + dt.timedelta(hours=int(e['hours']) + 24)))
    return W


def catalogue_windows():
    W = []
    for f, tag in (('catalog.json', 'summer'), ('catalog_cold.json', 'cold'), ('catalog_d456.json', 'd456')):
        try: C = json.load(open(os.path.join(OBS, f)))['events']
        except Exception: continue
        for e in C:
            if e['id'] in LOCKED or e.get('locked'): continue
            try: t0 = dt.datetime.strptime(e['t0'], '%Y-%m-%dT%H:%MZ')
            except Exception: continue
            W.append((e['id'], tag, t0 - dt.timedelta(hours=12), t0 + dt.timedelta(hours=int(e['hours']) + 12), e.get('selected', True), e.get('role', '')))
    return W


def main():
    os.makedirs(OUT, exist_ok=True); geo = Geo(); import labels_round2 as L2
    LW = locked_windows(); CW = catalogue_windows()
    loaders = dict(lsr=load_lsr, se=load_se, crash=load_crash, scf=load_scf, nfip=load_nfip, research=load_research, curated=load_curated)
    R, n_src = [], {}
    for k, f in loaders.items():
        rows = f(); n_src[k] = len(rows); R += rows
    print('loaded', n_src)
    # place and filter
    keep, dropped = [], Counter()
    for r in R:
        if r.get('X') is not None: x, y = r['X'], r['Y']
        elif r.get('lon') is not None and r.get('lat') is not None and abs(r['lon']) > 1: x, y = geo.xy(r['lon'], r['lat'])
        elif r['town'] in geo.names: c = geo.towns[r['town']].representative_point(); x, y = c.x, c.y; r['loc'] = 'town'
        elif r['town'] == '(ZONE)': c = geo.union.representative_point(); x, y = c.x, c.y; r['town'] = ''
        else: dropped['no place'] += 1; continue
        if r['loc'] == 'town' and r['town'] and r['town'] not in geo.names and not geo.union.contains(geo.Point(x, y)):
            dropped['town outside D3'] += 1; continue
        if not geo.inside(x, y): dropped['outside D3 + 10 km'] += 1; continue
        if r['t'] is None and r.get('storm_hint'): r['t'] = None
        if r['t'] is not None and any(a <= r['t'] <= b for _, a, b in LW): dropped['locked storm window'] += 1; continue
        if r.get('storm_hint') and any(r['storm_hint'].startswith(l) for l in LOCKED): dropped['locked storm window'] += 1; continue
        r['x'], r['y'] = x, y; r['d3town'] = geo.town_of(x, y); keep.append(r)
    print('kept', len(keep), dict(dropped))
    rain_ev, day, st_keep, ST = rain(geo); print('rain events >= 1.0 in:', len(rain_ev))
    rain_by_day = {}
    for rid, e in rain_ev.items():
        d = dt.date.fromisoformat(e['start'])
        while d <= dt.date.fromisoformat(e['end']): rain_by_day[str(d)] = rid; d += dt.timedelta(days=1)

    def day_max(d0, d1):
        best = 0.0; d = d0
        while d <= d1:
            best = max(best, max(day.get(str(d), {}).values(), default=0.0)); d += dt.timedelta(days=1)
        return best

    # curated rows without a time: attach to their catalogue storm's window
    cat_t = {c[0]: c[2] + dt.timedelta(hours=12) for c in CW}
    for r in keep:
        if r['t'] is None: r['t'] = cat_t.get(r.get('storm_hint')) or None
    keep = [r for r in keep if r['t'] is not None]
    # storms: flood-signal reports (not rain totals) grouped by time
    sig = sorted([r for r in keep if r['kind'] != 'rain_total'], key=lambda r: r['t'])
    storms, cur = [], None
    for r in sig:
        if cur and (r['t'] - cur['t1']).total_seconds() <= GAP_H * 3600: cur['R'].append(r); cur['t1'] = max(cur['t1'], r['t'])
        else:
            if cur: storms.append(cur)
            cur = dict(t0=r['t'], t1=r['t'], R=[r])
    if cur: storms.append(cur)
    for r in [r for r in keep if r['kind'] == 'rain_total']:          # rain-total reports join the storm they fall in
        for s in storms:
            if s['t0'] - dt.timedelta(hours=12) <= r['t'] <= s['t1'] + dt.timedelta(hours=6): s['R'].append(r); break
    # sites and storm records
    site_rows, rep_rows, S_out = [], [], []
    for s in storms:
        d0 = (s['t0'] - dt.timedelta(hours=5)).date(); d1 = (s['t1'] - dt.timedelta(hours=5)).date()
        sid = f"ev{d0:%Y%m%d}"
        while any(x['id'] == sid for x in S_out): sid += 'b'
        kinds = Counter(r['kind'] for r in s['R']); srcs = Counter(r['src'].split(' (')[0] for r in s['R'])
        mx = day_max(d0 - dt.timedelta(days=1), d1)
        strong = kinds['nws_flood'] + kinds['news_flood'] + kinds['curated_site']
        if mx < 0.75 and not strong: continue
        if strong == 0 and kinds['water_crash'] + kinds['311_flood'] + kinds['nfip_claim'] < 3: continue
        sites = {}
        for r in s['R']:
            if r['kind'] in ('water_crash', 'curated_site', '311_flood') and r['loc'] in ('exact', 'approx'):
                if r['kind'] == '311_flood' and not ROADLIKE.search(r['text']): continue
                key = (norm(r.get('road') or r['text'][:40]), r['d3town'] or r['town'])
                sites.setdefault(key, dict(storm=sid, road=r.get('road') or r['text'].split('|')[-1].strip()[:60], town=r['d3town'] or r['town'], x=r['x'], y=r['y'],
                                           coord_quality=r['loc'], how=r['src'], kind=r['kind'], sources=set(), urls=set(), quote=r['text'][:200], t_utc=r['t']))
                sites[key]['sources'].add(r['src'].split(' (')[0]); sites[key]['urls'].add(r['url'])
            elif r['kind'] in ('nws_flood', 'news_flood') and ROADLIKE.search(r['text']):
                roads = L2.roads(r['text'].split(':', 1)[-1]) or ([r['road']] if r.get('road') else [])
                if r.get('cross'): roads = list(dict.fromkeys(roads + [r['cross']]))
                near = (r['x'], r['y']) if r['loc'] in ('point', 'exact') else None
                twn = r['d3town'] or (r['town'] if r['town'] in geo.names else '')
                placed = place_roads(geo, roads, twn or None, near) if roads else []
                if r['src'] == 'NOAA Storm Events' and r['loc'] in ('town', 'zone'):     # county narratives name roads in many towns: keep only roads found in the named town
                    placed = [p for p in placed if p[1] is not None]
                    if not placed: continue
                placed = [(rd_, x_, y_, ('town' if q_ == 'approx' and near is not None and 'from the report point' in how_ and float(how_.split()[2]) > 3000 else q_), how_)
                          for rd_, x_, y_, q_, how_ in placed]
                if not placed:
                    key = ('town:' + norm(r['text'][:60]), twn); sites.setdefault(key, dict(storm=sid, road='(unnamed road)', town=twn, x=r['x'], y=r['y'], coord_quality='town',
                                                                                         how=r['src'], kind=r['kind'], sources=set(), urls=set(), quote=r['text'][:200], t_utc=r['t']))
                    sites[key]['sources'].add(r['src']); sites[key]['urls'].add(r['url']); continue
                for road, x, y, q, how in placed:
                    if x is None: x, y = r['x'], r['y']
                    key = (norm(road), twn)
                    if key not in sites or (sites[key]['coord_quality'] == 'town' and q != 'town'):
                        old = sites.get(key, {})
                        sites[key] = dict(storm=sid, road=road, town=twn, x=x, y=y, coord_quality=q, how=f"{r['src']}: {how}", kind=r['kind'],
                                          sources=old.get('sources', set()), urls=old.get('urls', set()), quote=r['text'][:200], t_utc=r['t'])
                    sites[key]['sources'].add(r['src']); sites[key]['urls'].add(r['url'])
        S = list(sites.values())
        placed = [z for z in S if z['coord_quality'] in ('exact', 'approx') and z['kind'] != 'water_crash']
        official = [z for z in placed if z['kind'] in ('nws_flood', 'news_flood', 'curated_site')]
        crash_sites = [z for z in S if z['kind'] == 'water_crash']
        # best 20 x 20 km box (1 km grid) by placed road sites (crashes count half)
        box, nbox = None, 0
        P = [(z['x'], z['y'], 1.0) for z in placed] + [(z['x'], z['y'], 0.5) for z in crash_sites]
        if P:
            A = np.array(P)
            for cx in range(int(A[:, 0].min() // 1000) - 19, int(A[:, 0].max() // 1000) + 1):
                for cy in range(int(A[:, 1].min() // 1000) - 19, int(A[:, 1].max() // 1000) + 1):
                    m = (A[:, 0] >= cx * 1000) & (A[:, 0] < cx * 1000 + 20000) & (A[:, 1] >= cy * 1000) & (A[:, 1] < cy * 1000 + 20000)
                    v = A[m, 2].sum()
                    if v > nbox: nbox, box = v, [cx * 1000, cy * 1000, cx * 1000 + 20000, cy * 1000 + 20000]
        inb = lambda z: bool(box and box[0] <= z['x'] < box[2] and box[1] <= z['y'] < box[3])
        in_box = [z for z in placed if inb(z)]; off_box = [z for z in official if inb(z)]
        town_only = [z for z in S if z['coord_quality'] == 'town']
        if len(off_box) >= 3: tier = 'A'                     # >= 3 NWS / news / curated road sites in one box
        elif len(in_box) + sum(1 for z in crash_sites if inb(z)) >= 3: tier = 'B+'   # with 311 issues and water-surface crashes
        elif placed or len(town_only) >= 3 or len(crash_sites) >= 3: tier = 'B'
        else: tier = 'C'
        cat = [c for c in CW if c[2] <= s['t1'] and s['t0'] <= c[3]]
        rid = next((rain_by_day[str(d0 + dt.timedelta(days=k))] for k in (-1, 0, 1) if str(d0 + dt.timedelta(days=k)) in rain_by_day), '')
        era = 'MRMS (AWS)' if s['t0'] >= MRMS_AWS else 'MRMS (IEM archive)' if s['t0'] >= MRMS_IEM else 'Stage IV radar (4 km)' if s['t0'] >= STAGE4 else 'gauges only (NLDAS 12 km)'
        rec = dict(id=sid, start_utc=s['t0'].strftime('%Y-%m-%dT%H:%MZ'), end_utc=s['t1'].strftime('%Y-%m-%dT%H:%MZ'), date_local=str(d0),
                   season='cold' if d0.month in (10, 11, 12, 1, 2, 3, 4) else 'warm', year=d0.year, tier=tier,
                   road_sites_placed=len(placed), road_sites_in_best_box=len(in_box), official_sites_in_best_box=len(off_box), site_311=sum(1 for z in placed if z['kind'] == '311_flood'), road_reports_town_only=len(town_only), water_crash_sites=len(crash_sites),
                   reports=len(s['R']), by_kind=dict(kinds), by_source=dict(srcs), max_station_rain_in=round(mx, 2), rain_event=rid,
                   rain_total_max_in=rain_ev.get(rid, {}).get('max_total_in'), rain_total_p50_in=rain_ev.get(rid, {}).get('p50_total_in'),
                   box_26986=box, towns=sorted({z['town'] for z in S if z['town']})[:20], rain_grid=era,
                   in_catalogue=[c[0] for c in cat], role='existing test pool' if cat else 'new')
        S_out.append(rec)
        for z in S:
            lo, la = geo.TI.transform(z['x'], z['y'])
            site_rows.append(dict(storm=sid, road=z['road'], town=z['town'], kind=z['kind'], coord_quality=z['coord_quality'], lon=round(lo, 6), lat=round(la, 6),
                                  t_utc=z['t_utc'].strftime('%Y-%m-%dT%H:%MZ'), sources='; '.join(sorted(z['sources'])), how=z['how'][:120],
                                  in_best_box=int(bool(box and box[0] <= z['x'] < box[2] and box[1] <= z['y'] < box[3])), url=sorted(z['urls'])[0] if z['urls'] else '',
                                  quote=re.sub(r'\s+', ' ', z['quote'])))
        for r in s['R']:
            lo, la = geo.TI.transform(r['x'], r['y'])
            rep_rows.append(dict(storm=sid, source=r['src'], kind=r['kind'], t_utc=r['t'].strftime('%Y-%m-%dT%H:%MZ'), date_only=int(r['date_only']), town=r['d3town'] or r['town'],
                                 lon=round(lo, 5), lat=round(la, 5), coord_quality=r['loc'], text=re.sub(r'\s+', ' ', r['text'])[:300], url=r['url']))
    # rain events: link storms
    for e in rain_ev.values(): e['flood_storms'] = ' '.join(s['id'] for s in S_out if s['rain_event'] == e['id'])
    # frozen final test set: new tier-A and B+ storms, deterministic hash pick (salt fixed 13 Dec 2026), about 1 in 3, both seasons
    salt = 'mfw-events-final-2026-12-13'
    newA = [s for s in S_out if s['tier'] in ('A', 'B+') and s['role'] == 'new']
    for s in S_out: s['final_test'] = False
    for s in newA:
        h = int(hashlib.sha256((salt + s['id']).encode()).hexdigest()[:8], 16)
        s['final_test'] = h % 3 == 0
        if s['final_test']: s['role'] = 'new, FROZEN final test (never tune on it)'
        else: s['role'] = 'new, available for testing / calibration'
    write(S_out, site_rows, rep_rows, rain_ev, n_src, dropped, salt)


def write(S_out, site_rows, rep_rows, rain_ev, n_src, dropped, salt):
    def w(name, rows, cols):
        with open(os.path.join(OUT, name), 'w', newline='', encoding='utf-8') as f:
            W = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore'); W.writeheader(); W.writerows(rows)
        print('wrote', name, len(rows))
    cols = ['id', 'date_local', 'season', 'year', 'tier', 'road_sites_placed', 'road_sites_in_best_box', 'official_sites_in_best_box', 'site_311', 'road_reports_town_only', 'water_crash_sites', 'reports',
            'max_station_rain_in', 'rain_total_max_in', 'rain_total_p50_in', 'rain_grid', 'role', 'final_test', 'in_catalogue', 'towns', 'start_utc', 'end_utc', 'box_26986', 'rain_event']
    flat = [dict(s, in_catalogue=' '.join(s['in_catalogue']), towns=' '.join(s['towns']), box_26986=' '.join(map(str, s['box_26986'] or []))) for s in S_out]
    w('storms.csv', flat, cols)
    json.dump(dict(made_by='proto/events_db.py build', built_utc=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), loaded=n_src, dropped=dict(dropped),
                   storms=S_out), open(os.path.join(OUT, 'storms.json'), 'w'), indent=0, default=str)
    w('sites.csv', site_rows, ['storm', 'road', 'town', 'kind', 'coord_quality', 'lon', 'lat', 't_utc', 'sources', 'in_best_box', 'how', 'url', 'quote'])
    with gzip.open(os.path.join(OUT, 'reports.csv.gz'), 'wt', newline='', encoding='utf-8') as f:
        W = csv.DictWriter(f, fieldnames=['storm', 'source', 'kind', 't_utc', 'date_only', 'town', 'lon', 'lat', 'coord_quality', 'text', 'url']); W.writeheader(); W.writerows(rep_rows)
    print('wrote reports.csv.gz', len(rep_rows))
    w('rain_events.csv', sorted(rain_ev.values(), key=lambda e: e['start']), ['id', 'start', 'end', 'days', 'season', 'n_stations', 'max_total_in', 'max_station',
                                                                              'p50_total_in', 'p90_total_in', 'max_1day_in', 'flood_storms'])
    F = sorted(s['id'] for s in S_out if s['final_test'])
    json.dump(dict(rule=f"new tier-A and tier-B+ storms (not in an existing catalogue, not locked) with int(sha256('{salt}' + id)[:8], 16) % 3 == 0",
                   frozen_utc='2026-12-13 (before any model run on these storms)', storms=F,
                   sha256_of_list=hashlib.sha256(' '.join(F).encode()).hexdigest()), open(os.path.join(OUT, 'FROZEN_FINAL.json'), 'w'), indent=1)
    print('frozen final', len(F))


if __name__ == '__main__':
    main()
