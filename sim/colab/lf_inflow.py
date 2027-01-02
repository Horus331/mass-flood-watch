"""Upstream inflow at the box edge for w9_lisflood.py (opt-in: LF_INFLOW=usgs; nothing here runs otherwise).

Why: w9 runs a 20 x 20 km box with FREE edges and no inflow, so a gauge whose watershed reaches outside the box only sees the rain
that falls inside it.  This module
  1. delineates each scored gauge's watershed (USGS NLDI basin, NHDPlus V2) and reports the share inside the box (diagnosis),
  2. finds where the upstream NHDPlus flowlines enter the box (outside -> inside), keeps the outermost entries (an entry whose point lies
     in another entry's upstream basin is nested in it and dropped), and the upstream basin area of each (NLDI comid basin),
  3. gives each entry a discharge hydrograph by drainage-area ratio from a donor USGS gauge (OGC API 'continuous' 00060, 15 min):
     the gauge upstream of the entry with the largest drainage area, else the first gauge downstream of it on the main stem
     (flagged donor_scored when that gauge is one the run is scored on: then the run is a sensitivity bound, not a validation),
  4. returns LISFLOOD-FP point sources 'P x y QVAR name' (bci) and the .bdy time series.  LISFLOOD-FP point-source QVAR values are flow
     per unit width (m2/s): UpdateH adds value * dx * dt / dA (iterateq.cpp), so the file holds Q / RES.  Sources sit 3 cells inside the
     edge on the lowest (channel) cell near the entry so the FREE edge does not take the water straight back out.

env: LF_INFLOW=usgs, LF_INFLOW_MIN_KM2 (default 2: smaller entries ignored), LF_INFLOW_DONOR any|external (external: never use a gauge
     the run is scored on; default any), LF_INFLOW_SCALE (multiplier on every inflow, default 1).
    python lf_inflow.py --selftest      (offline geometry / file-format checks)
"""
import os, json, math, time
import numpy as np

NLDI = ['https://api.water.usgs.gov/nldi/linked-data', 'https://labs.waterdata.usgs.gov/api/nldi/linked-data']
OGC = 'https://api.waterdata.usgs.gov/ogcapi/v0/collections'
HDR = {'User-Agent': 'mass-flood-watch research (github.com/Horus331/mass-flood-watch)'}
CFS = 0.0283168


# ---------------------------------------------------------------- geometry (no shapely on the runners)
def ring_area(xy):
    x, y = np.asarray(xy, float).T
    return 0.5 * abs(float(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1))))


def clip_ring(xy, box):
    """Sutherland-Hodgman clip of a polygon ring to the rectangle box (x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    def clip(P, inside, cut):
        out = []
        for i in range(len(P)):
            a, b = P[i - 1], P[i]
            if inside(b):
                if not inside(a): out.append(cut(a, b))
                out.append(b)
            elif inside(a): out.append(cut(a, b))
        return out
    def cx(v):
        return lambda a, b: (v, a[1] + (b[1] - a[1]) * (v - a[0]) / (b[0] - a[0]))
    def cy(v):
        return lambda a, b: (a[0] + (b[0] - a[0]) * (v - a[1]) / (b[1] - a[1]), v)
    P = [tuple(p) for p in xy]
    if len(P) > 1 and P[0] == P[-1]: P = P[:-1]
    for inside, cut in ((lambda p: p[0] >= x0, cx(x0)), (lambda p: p[0] <= x1, cx(x1)), (lambda p: p[1] >= y0, cy(y0)), (lambda p: p[1] <= y1, cy(y1))):
        if not P: break
        P = clip(P, inside, cut)
    return P


def poly_rings(geom):
    """[(outer, [holes])] from a GeoJSON Polygon / MultiPolygon (lon/lat)."""
    if geom['type'] == 'Polygon': return [(geom['coordinates'][0], geom['coordinates'][1:])]
    if geom['type'] == 'MultiPolygon': return [(p[0], p[1:]) for p in geom['coordinates']]
    return []


def poly_area_in_box(rings_xy, box):
    """(total km2, inside-box km2) of projected [(outer, holes)]."""
    tot = ins = 0.0
    for outer, holes in rings_xy:
        tot += ring_area(outer) - sum(ring_area(h) for h in holes)
        co = clip_ring(outer, box); ins += ring_area(co) if len(co) >= 3 else 0.0
        for h in holes:
            ch = clip_ring(h, box); ins -= ring_area(ch) if len(ch) >= 3 else 0.0
    return tot / 1e6, ins / 1e6


def point_in_ring(x, y, ring):
    r = np.asarray(ring, float); xs, ys = r[:, 0], r[:, 1]; xj, yj = np.roll(xs, 1), np.roll(ys, 1)
    m = ((ys > y) != (yj > y)) & (x < (xj - xs) * (y - ys) / np.where(yj - ys == 0, 1e-12, yj - ys) + xs)
    return bool(m.sum() % 2)


def in_poly(x, y, rings_xy):
    return any(point_in_ring(x, y, o) and not any(point_in_ring(x, y, h) for h in hs) for o, hs in rings_xy)


def entries(lines_xy, box):
    """Points where a polyline goes from outside the box to inside: [(line index, x, y, edge)].  Direction-free: a segment crossing the
    edge counts once whichever way it was digitised (the caller checks which side the upstream basin lies on)."""
    x0, y0, x1, y1 = box; out = []
    ins = lambda p: x0 < p[0] < x1 and y0 < p[1] < y1
    for k, L in enumerate(lines_xy):
        for a, b in zip(L[:-1], L[1:]):
            ia, ib = ins(a), ins(b)
            if ia == ib: continue
            o, i = (a, b) if ib else (b, a)
            best = None
            for edge, v, ax in (('W', x0, 0), ('E', x1, 0), ('S', y0, 1), ('N', y1, 1)):
                if (o[ax] - v) * (i[ax] - v) > 0 or o[ax] == i[ax]: continue
                t = (v - o[ax]) / (i[ax] - o[ax]); p = (o[0] + t * (i[0] - o[0]), o[1] + t * (i[1] - o[1]))
                if x0 - 1 <= p[0] <= x1 + 1 and y0 - 1 <= p[1] <= y1 + 1 and (best is None or t > best[0]): best = (t, p, edge)
            if best: out.append((k, best[1][0], best[1][1], best[2]))
    return out


def source_cell(x, y, edge, Z, chan, box, res, inset=3, search=4):
    """Cell (row, col) for a point source near the edge crossing (x, y): `inset` cells inside the edge, then the lowest cell (channel cells
    first) within `search` cells, never on the outer ring."""
    x0, y0, x1, y1 = box; ny, nx = Z.shape
    r = int((y1 - y) // res); c = int((x - x0) // res)
    if edge == 'W': c = inset
    elif edge == 'E': c = nx - 1 - inset
    elif edge == 'N': r = inset
    else: r = ny - 1 - inset
    r = min(max(r, 1), ny - 2); c = min(max(c, 1), nx - 2)
    ra, rb, ca, cb = max(1, r - search), min(ny - 1, r + search + 1), max(1, c - search), min(nx - 1, c + search + 1)
    if edge in 'WE': ca, cb = (c, c + 2) if edge == 'W' else (c - 1, c + 1)
    else: ra, rb = (r, r + 2) if edge == 'N' else (r - 1, r + 1)
    w = Z[ra:rb, ca:cb].astype(float) - 100.0 * (chan[ra:rb, ca:cb] if chan is not None else 0)
    i = np.unravel_index(int(np.argmin(w)), w.shape)
    return ra + i[0], ca + i[1]


def bdy_text(series, title='w9 LF_INFLOW point-source inflows (m2/s = Q / RES)'):
    """LISFLOOD-FP .bdy: header line, then per boundary: name, '<n> seconds', '<value> <time>' rows."""
    L = [f'# {title}']
    for name, t_s, v in series:
        L += [name, f'{len(t_s)} seconds'] + [f'{float(a):.5f} {float(b):.0f}' for b, a in zip(t_s, v)]
    return '\n'.join(L) + '\n'


# ---------------------------------------------------------------- web (Actions only)
def _get(url, params=None, tries=4, timeout=180):
    import requests
    for k in range(tries):
        try:
            r = requests.get(url, params=params, headers=HDR, timeout=timeout)
            if r.status_code == 404: return None
            if r.status_code in (429, 500, 502, 503, 504): raise RuntimeError(f'HTTP {r.status_code}')
            r.raise_for_status(); return r.json()
        except Exception as e:
            if k == tries - 1: raise
            time.sleep(5 * (k + 1))


def nldi(path, params=None):
    err = None
    for base in NLDI:
        try:
            j = _get(f'{base}/{path}', params)
            if j is not None: return j
        except Exception as e: err = e
    if err: raise err
    return None


def gauge_q(site, t0, t1):
    """15-min discharge (UTC pandas Series, m3/s) and drainage area (km2) from the OGC API; (None, area) if no data.
    Through proto/usgs_api.py when the repo's proto/ is next to sim/ (legacy WaterServices fallback until 22 Feb 2027, env USGS_SOURCE);
    the inline OGC query below otherwise."""
    import pandas as pd, sys
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'proto')); import usgs_api as U
    except ImportError: U = None
    if U is not None:
        G, used = U.iv(sites=[site], start=t0, end=t1, params=('00060',))
        g = G.get(site) or {}; area = g['drain_mi2'] * 2.58999 if g.get('drain_mi2') is not None else None
        q = U.to_pandas(G, site, '00060')
        return (None, area) if q is None else (q * CFS, area)
    area = None
    try:
        m = _get(f'{OGC}/monitoring-locations/items', dict(id=f'USGS-{site}', f='json'))
        p = (m or {}).get('features', [{}])[0].get('properties', {}) if (m or {}).get('features') else {}
        area = float(p['drainage_area']) * 2.58999 if p.get('drainage_area') is not None else None
    except Exception: pass
    j = _get(f'{OGC}/continuous/items', dict(monitoring_location_id=f'USGS-{site}', parameter_code='00060', f='json', limit=10000,
                                             time=f"{t0.strftime('%Y-%m-%dT%H:%M:%SZ')}/{t1.strftime('%Y-%m-%dT%H:%M:%SZ')}"))
    rows = {}
    for f in (j or {}).get('features', []):
        q = f['properties']
        try: v = float(q['value'])
        except (TypeError, ValueError): continue
        if v > -999: rows.setdefault(q.get('time_series_id') or '', []).append((q['time'], v))
    if not rows: return None, area
    t, v = zip(*sorted(max(rows.values(), key=len)))
    return pd.Series(np.array(v) * CFS, index=pd.to_datetime(list(t), utc=True)).sort_index(), area


def site_areas(pts, log=print, pad=0.02):
    """{site: drainage km2} for the gauges in pts {site: (lon, lat)} from one bbox query of the OGC API 'monitoring-locations'
    (paged, few requests).  None if it failed (the caller then falls back to one metadata request per gauge)."""
    if not pts: return {}
    import sys
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'proto')); import usgs_api as U
    except ImportError: return None
    import datetime as _dt
    out = legacy_areas(list(pts), log) if _dt.date.today() < U.LEGACY_OFF else None   # USGS_SWEEP1 (2 Jan 2027): the old site service only until it is switched off; then straight to OGC
    # legacy_areas: one request per 100 gauges (13 Dec 2026: the OGC bbox query pages through thousands
    if out is not None: return out                # of locations and used up the shared hourly key quota)
    lo = [p[0] for p in pts.values()]; la = [p[1] for p in pts.values()]
    try: M = U.ogc_sites_meta(bbox=(min(lo) - pad, min(la) - pad, max(lo) + pad, max(la) + pad))
    except Exception as ex: log(f'  OGC monitoring-locations bbox: {repr(ex)[:100]}'); return None
    if not M: log('  OGC monitoring-locations bbox: nothing; one request per gauge instead'); return None
    out = {s: M[s]['drain_mi2'] * 2.58999 for s in pts if s in M and M[s].get('drain_mi2')}
    log(f'inflow: drainage areas for {len(out)} of {len(pts)} candidate gauges from one bbox query ({len(M)} locations)')
    return out


def legacy_areas(sites, log=print, chunk=100):
    """{site: drainage km2} from the WaterServices site service (rdb, siteOutput=expanded), many sites per request.  None if it failed."""
    import requests
    out = {}
    for i in range(0, len(sites), chunk):
        ids = sites[i:i + chunk]; txt = None
        for k in range(4):
            try:
                r = requests.get('https://waterservices.usgs.gov/nwis/site/', params=dict(format='rdb', sites=','.join(ids), siteOutput='expanded',
                                 siteStatus='all'), timeout=120)
                if r.status_code == 200: txt = r.text; break
                if r.status_code == 404: txt = ''; break         # none of these sites known
                log(f'  site service HTTP {r.status_code}, retry')
            except Exception as ex: log(f'  site service: {type(ex).__name__}, retry')
            time.sleep(10 * (k + 1))
        if txt is None: return None
        L = [l for l in txt.splitlines() if l and not l.startswith('#')]
        if len(L) < 2: continue
        H = L[0].split('\t')
        for row in L[2:]:
            d = dict(zip(H, row.split('\t')))
            try:
                if d.get('drain_area_va'): out[d['site_no']] = float(d['drain_area_va']) * 2.58999
            except ValueError: pass
    log(f'inflow: drainage areas for {len(out)} of {len(sites)} candidate gauges from the site service')
    return out


def prefetch(sites, qcache, areas, t0, t1, log=print):
    """Discharge for many candidate gauges at once (OGC 'continuous', 10 gauges per request; those with nothing there from one
    WaterServices request), into qcache as gauge_series would one at a time.  Gauges it can't settle are left for gauge_series."""
    if not sites: return
    import sys, pandas as pd
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'proto')); import usgs_api as U
    def ser(rows): t, v = zip(*rows); return pd.Series(np.array(v) * CFS, index=pd.to_datetime(list(t), utc=True)).sort_index()
    try: S = U.ogc_series(sites, ('00060',), t0, t1)
    except Exception as ex: log(f'  OGC batch: {repr(ex)[:100]}'); S = None
    if S is None: return
    rest = []
    for s in sites:
        if S.get((s, '00060')): qcache[s] = (ser(S[(s, '00060')]), areas.get(s))
        else: rest.append(s)
    if rest and os.environ.get('USGS_SOURCE', 'auto').lower() != 'ogc':
        for j in range(0, len(rest), 50):
            part = rest[j:j + 50]
            try: G, used = U.iv(sites=part, start=t0, end=t1, params=('00060',), source='legacy', meta=False)
            except Exception as ex: log(f'  legacy batch: {repr(ex)[:100]}'); continue
            if used == 'none': continue                 # the service failed: leave these to one-at-a-time
            for s in part:
                rows = ((G.get(s) or {}).get('series') or {}).get('00060')
                qcache[s] = (ser(rows) if rows else None, areas.get(s))
    log(f'  discharge for {len(sites)} candidate gauges in batches: {sum(1 for s in sites if s in qcache and qcache[s][0] is not None)} with data')


class FetchFailed(RuntimeError):
    """The gauge service did not answer (as opposed to answering 'no data'): a donor ranked behind this gauge would be a different choice."""


def gauge_series(site, t0, t1):
    """15-min discharge (UTC pandas Series, m3/s) from the OGC API 'continuous' (one request), legacy fallback through usgs_api.iv."""
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'proto')); import usgs_api as U
    S = U.ogc_series([site], ('00060',), t0, t1)
    if S and S.get((site, '00060')):
        import pandas as pd
        t, v = zip(*S[(site, '00060')])
        return pd.Series(np.array(v) * CFS, index=pd.to_datetime(list(t), utc=True)).sort_index()
    if os.environ.get('USGS_SOURCE', 'auto').lower() == 'ogc': return None
    G, used = U.iv(sites=[site], start=t0, end=t1, params=('00060',), source='legacy', meta=False)   # same fallback as usgs_api.iv's auto
    if used == 'none': raise FetchFailed(f'WaterServices gave no answer for {site}')   # a service failure is not 'no data'
    q = U.to_pandas(G, site, '00060')
    return None if q is None else q * CFS


def project(tf, coords):
    a = np.asarray(coords, float)[:, :2]; x, y = tf.transform(a[:, 0], a[:, 1]); return list(zip(x, y))


def grid_entries(area, chan, gbox, gres, box, min_km2=10.0, band=10):
    """LF_INFLOW_SCOPE=edge: every river that ENTERS the box, from the state-wide channel grid (channels30: chan, area = NHDPlus HR
    upstream km2), not only the rivers above a scored gauge.  Pure numpy/scipy, no web.
    The channel cells within `band` grid cells of the box edge (both sides) are grouped (8-connected); a group that has cells outside and
    inside the box is a crossing.  Upstream area grows downstream, so the crossing is an ENTRY when the largest area inside the box is at
    least the largest area outside (a_in >= a_out); a river leaving the box has a_out > a_in.  Entries with a_out < min_km2 are dropped, and
    a second crossing of the same river (a_out within 10 % and within 1.5 km) is dropped.  Returns [dict(x, y, edge, up_km2_grid, cand)]
    with x, y on the edge line and cand = up to 3 (x, y) points just outside the edge on the river (for the NHDPlus V2 comid lookup)."""
    from scipy import ndimage
    sx0, sy0, sx1, sy1 = gbox; x0, y0, x1, y1 = box; H, W = area.shape
    c0 = max(int((x0 - sx0) // gres) - band - 1, 0); c1 = min(int(np.ceil((x1 - sx0) / gres)) + band + 1, W)
    r0 = max(int((sy1 - y1) // gres) - band - 1, 0); r1 = min(int(np.ceil((sy1 - y0) / gres)) + band + 1, H)
    A = np.asarray(area[r0:r1, c0:c1], np.float32); C = np.asarray(chan[r0:r1, c0:c1]).astype(bool) & (A > 0)
    xc = sx0 + (np.arange(c0, c1) + 0.5) * gres; yc = sy1 - (np.arange(r0, r1) + 0.5) * gres
    X, Y = np.meshgrid(xc, yc)
    inside = (X > x0) & (X < x1) & (Y > y0) & (Y < y1)
    dist = np.where(inside, np.minimum.reduce([X - x0, x1 - X, Y - y0, y1 - Y]),          # distance to the box edge (m), both sides
                    np.maximum.reduce([x0 - X, X - x1, y0 - Y, Y - y1]))
    near = C & (np.abs(dist) <= band * gres)
    lab, n = ndimage.label(near, structure=np.ones((3, 3), bool))
    out = []
    for k in range(1, n + 1):
        m = lab == k; mi, mo = m & inside, m & ~inside
        if not mi.any() or not mo.any(): continue
        a_in, a_out = float(A[mi].max()), float(A[mo].max())
        if a_out < min_km2 or a_in < a_out: continue
        ro, co = np.nonzero(mo); j = np.argsort(np.abs(dist[ro, co]))
        xo, yo = X[ro[j[0]], co[j[0]]], Y[ro[j[0]], co[j[0]]]
        d = {'W': x0 - xo, 'E': xo - x1, 'S': y0 - yo, 'N': yo - y1}; edge = max(d, key=d.get)
        xe, ye = (x0 if edge == 'W' else x1 if edge == 'E' else min(max(xo, x0), x1), y0 if edge == 'S' else y1 if edge == 'N' else min(max(yo, y0), y1))
        big = np.argsort(-A[ro, co])[:3]       # the river itself (largest area) just outside the edge, not a side ditch
        cand = [(float(X[ro[i], co[i]]), float(Y[ro[i], co[i]])) for i in big]
        # EDGE1 (22 Dec 2026): NHDPlus upstream area is flat along a reach, so a river that LEAVES the box with no tributary in the band
        # ties (a_in == a_out) and used to pass as an entry. dir_grid says what the grid alone shows; ties are settled downstream of the
        # river's comid (flows_into_box, NLDI) by build_inflows and proto/edge_inflow.py.
        dir_grid = 'entry' if a_in > 1.01 * a_out else 'tie'
        out.append(dict(x=int(round(float(xe))), y=int(round(float(ye))), edge=edge, up_km2_grid=round(a_out, 2), a_in_km2_grid=round(a_in, 2), cand=cand, dir_grid=dir_grid))
    out.sort(key=lambda e: -e['up_km2_grid']); keep = []
    for e in out:
        if any(abs(e['up_km2_grid'] - k['up_km2_grid']) <= 0.1 * k['up_km2_grid'] and math.hypot(e['x'] - k['x'], e['y'] - k['y']) <= 1500 for k in keep): continue
        keep.append(e)
    return keep


def flows_into_box(comid, box, tf, km=10, log=print):
    """EDGE1: where the river goes downstream of this NHDPlus comid (the river just outside the box edge), from the NLDI DM flowlines
    (km): 'entry' if a downstream flowline other than the starting one lies inside the box and the path ends inside; 'through' if it
    goes inside and leaves again within km (a corner crossing, e.g. the Merrimack at the District's north-east corner); 'exit' if it
    never goes inside; None if NLDI does not answer.  The starting flowline is left out of the inside test because it can itself
    cross the edge (v1, 22 Dec 2026, read the Blackstone and Quinebaug exits as entries that way); when it is the only line, its
    downstream end decides (NHDPlus lines are digitised downstream)."""
    try: D = nldi(f'comid/{comid}/navigation/DM/flowlines', dict(distance=str(km)))
    except Exception as ex: log(f'  NLDI DM {comid}: {repr(ex)[:100]}'); return None
    x0, y0, x1, y1 = box; ins = lambda p_: x0 < p_[0] < x1 and y0 < p_[1] < y1
    lines = []
    for f in (D or {}).get('features', []):
        gm = f.get('geometry') or {}; parts = gm.get('coordinates') or []
        parts = parts if gm.get('type') == 'MultiLineString' else [parts]
        xy = [pt for p in parts for pt in project(tf, p)]
        if len(xy) >= 2: lines.append((str((f.get('properties') or {}).get('nhdplus_comid')), xy))
    if not lines: return None
    starts = [l[0] for _, l in lines]
    ends = [l[-1] for _, l in lines if not any(math.hypot(l[-1][0] - s_[0], l[-1][1] - s_[1]) < 5 for s_ in starts)]
    end = ends[0] if ends else lines[-1][1][-1]
    rest = [xy for c, xy in lines if c != str(comid)]
    went_in = any(ins(p_) for xy in rest for p_ in xy) if rest else ins(end)
    if not went_in: return 'exit'
    return 'entry' if ins(end) else 'through'


def comid_at(x, y, log=print):
    """NHDPlus V2 comid at a point (EPSG:26986), by NLDI position."""
    from pyproj import Transformer
    lon, lat = Transformer.from_crs(26986, 4326, always_xy=True).transform(x, y)
    try:
        P = nldi('comid/position', dict(coords=f'POINT({lon:.6f} {lat:.6f})'))
        return str(P['features'][0]['properties'].get('comid') or P['features'][0]['properties'].get('identifier'))
    except Exception as ex: log(f'  NLDI position ({x:.0f}, {y:.0f}): {repr(ex)[:100]}'); return None


def build_inflows(BOX, RES, Z, chan, t0, hours, gauges, log=print, env=os.environ, extra=None):
    """gauges: [{site, name, lon, lat, drain_mi2}] in the box (the scored ones).  Returns dict(report, bci_lines, bdy, n)."""
    import pandas as pd
    from pyproj import Transformer
    tf = Transformer.from_crs(4326, 26986, always_xy=True)
    min_km2 = float(env.get('LF_INFLOW_MIN_KM2', '2')); donor_mode = env.get('LF_INFLOW_DONOR', 'any'); scale = float(env.get('LF_INFLOW_SCALE', '1'))
    t0 = pd.Timestamp(t0); t0 = t0.tz_localize('UTC') if t0.tzinfo is None else t0.tz_convert('UTC'); t1 = t0 + pd.Timedelta(hours=hours)
    scored = {g['site'] for g in gauges}
    rep = dict(gauges=[], entries=[], note='NLDI (NHDPlus V2) basins; areas km2; share_in_box = basin area inside the model box / basin area')
    # 1. gauge basins
    lines, comids = [], []
    for g in gauges:
        s = g['site']; row = dict(site=s, name=g.get('name'), drain_km2_usgs=round((g.get('drain_mi2') or 0) * 2.58999, 1))
        try:
            B = None
            for split in ('true', 'false'):
                try: B = nldi(f'nwissite/USGS-{s}/basin', dict(splitCatchment=split, simplified='false'));
                except Exception as e: log(f'  NLDI basin {s} split={split}: {repr(e)[:100]}')
                if B and B.get('features'): break
            R = [(project(tf, o), [project(tf, h) for h in hs]) for f in B['features'] for o, hs in poly_rings(f['geometry'])]
            tot, ins = poly_area_in_box(R, BOX)
            allxy = np.concatenate([np.asarray(o) for o, _ in R])
            row.update(basin_km2=round(tot, 1), in_box_km2=round(ins, 1), share_in_box=round(ins / tot, 3) if tot else None,
                       basin_bbox=[round(float(v)) for v in (*allxy.min(0), *allxy.max(0))])
            F = nldi(f'nwissite/USGS-{s}/navigation/UT/flowlines', dict(distance='300'))
            n0 = len(lines)
            for f in (F or {}).get('features', []):
                c = f['properties'].get('nhdplus_comid'); gm = f['geometry']
                parts = gm['coordinates'] if gm['type'] == 'MultiLineString' else [gm['coordinates']]
                for p in parts:
                    lines.append(project(tf, p)); comids.append(str(c))
            row['upstream_flowlines'] = len(lines) - n0
        except Exception as e:
            row['error'] = repr(e)[:200]
        rep['gauges'].append(row)
        log(f"inflow: basin {s} {(row.get('name') or '')[:40]}: NLDI {row.get('basin_km2')} km2 (USGS {row['drain_km2_usgs']}), "
            f"{row.get('in_box_km2')} km2 in the box = {100 * (row.get('share_in_box') or 0):.0f}%, basin bbox {row.get('basin_bbox')}" + (f" ERROR {row['error']}" if 'error' in row else ''))
    # 2. entries, deduplicated by comid, with each one's upstream basin
    E, seen = [], set()
    for k, x, y, edge in entries(lines, BOX):
        c = comids[k]
        if c in seen: continue
        seen.add(c); E.append(dict(comid=c, x=int(round(float(x))), y=int(round(float(y))), edge=edge))
    log(f'inflow: {len(E)} flowline crossings of the box edge')
    for g in (extra or []):      # LF_INFLOW_SCOPE=edge: rivers entering the box from the channel grid (grid_entries), comid by NLDI position
        best = None
        for (x, y) in g['cand']:
            try:
                lon, lat = Transformer.from_crs(26986, 4326, always_xy=True).transform(x, y)
                P = nldi('comid/position', dict(coords=f'POINT({lon:.6f} {lat:.6f})'))
                c = str(P['features'][0]['properties'].get('comid') or P['features'][0]['properties'].get('identifier'))
            except Exception as ex: log(f"  NLDI position ({x:.0f}, {y:.0f}): {repr(ex)[:100]}"); continue
            if c in seen: best = None; break
            # the 30 m channel cell can sit in a side catchment next to the NHDPlus line (13 Dec 2026: the 286 km2 east river of
            # sep2023 was skipped this way), so when its basin is far too small also try the next few comids downstream
            todo, tried = [c], set()
            while todo:
                cc = todo.pop(0)
                if cc in tried or cc in seen: continue
                tried.add(cc)
                try:
                    B = nldi(f'comid/{cc}/basin', dict(simplified='false'))
                    R = [(project(tf, o), [project(tf, h) for h in hs]) for f in B['features'] for o, hs in poly_rings(f['geometry'])]
                    tot, ins = poly_area_in_box(R, BOX)
                except Exception as ex: log(f'  NLDI basin comid {cc}: {repr(ex)[:100]}'); continue
                err = abs(math.log(max(tot, 1e-3) / g['up_km2_grid']))
                if best is None or err < best[0]: best = (err, cc, tot, ins, R)
                if cc == c and tot < 0.5 * g['up_km2_grid']:
                    try:
                        D = nldi(f'comid/{c}/navigation/DM/flowlines', dict(distance='3'))
                        todo += [str(f['properties'].get('nhdplus_comid')) for f in (D or {}).get('features', [])][:5]
                    except Exception as ex: log(f'  NLDI downstream of comid {c}: {repr(ex)[:100]}')
            if best is not None and best[0] <= math.log(1.25): break
        if best is None or best[0] > math.log(2.0):
            log(f"inflow: grid entry {g['edge']} ({g['x']}, {g['y']}) {g['up_km2_grid']} km2: no matching NHDPlus V2 catchment, skipped"); continue
        _, c, tot, ins, R = best
        fin = flows_into_box(c, BOX, tf, log=log)      # EDGE1: an exit (downstream never inside) gets no inflow
        if fin == 'exit':
            log(f"inflow: grid crossing {g['edge']} ({g['x']}, {g['y']}) {g['up_km2_grid']} km2 is an EXIT (downstream of comid {c} stays outside), skipped")
            rep.setdefault('exits_skipped', []).append(dict(comid=c, x=g['x'], y=g['y'], edge=g['edge'], up_km2_grid=g['up_km2_grid'])); continue
        seen.add(c)
        E.append(dict(comid=c, x=g['x'], y=g['y'], edge=g['edge'], src='grid', direction=(fin if fin else 'unknown (NLDI no answer)'), dir_grid=g.get('dir_grid'), up_km2_grid=g['up_km2_grid'], up_km2=round(tot, 2), up_in_box_km2=round(ins, 2), _R=R))
    log(f'inflow: {len(E)} entries after the grid scan (LF_INFLOW_SCOPE={env.get("LF_INFLOW_SCOPE", "gauges")})')
    for e in E:
        if '_R' in e: continue           # grid entry: basin already fetched
        try:
            B = nldi(f"comid/{e['comid']}/basin", dict(simplified='false'))
            R = [(project(tf, o), [project(tf, h) for h in hs]) for f in B['features'] for o, hs in poly_rings(f['geometry'])]
            tot, ins = poly_area_in_box(R, BOX); e.update(up_km2=round(tot, 2), up_in_box_km2=round(ins, 2), _R=R)
        except Exception as ex: e.update(up_km2=None, error=repr(ex)[:120])
    E = [e for e in E if e.get('up_km2') and e['up_km2'] - e['up_in_box_km2'] >= min_km2 and e['up_in_box_km2'] < 0.5 * e['up_km2']]
    E.sort(key=lambda e: -e['up_km2'])
    keep = []
    for e in E:      # nested: this entry's point lies inside a bigger kept entry's basin (river leaves and re-enters the box)
        if any(in_poly(e['x'] + 0.0, e['y'] + 0.0, k['_R']) for k in keep): e['nested'] = True; continue
        keep.append(e)
    # 3. donors.  Candidate gauges for every entry first (NLDI), then their drainage areas in one bbox query of the OGC API, then
    #    discharge only for the gauges that can be chosen, in choice order (largest upstream area first / nearest downstream first),
    #    stopping at the first with data.  Same choice as fetching every candidate, with far fewer USGS requests (13 Dec 2026: one
    #    request per candidate ran into HTTP 429 for hours on Turing).
    T0, T1 = t0 - pd.Timedelta(hours=6), t1 + pd.Timedelta(hours=6)
    cands, pts = {}, {}
    for e in keep:
        cand = []
        for nav, dist in (('UT', '300'), ('DM', '80')):
            try:
                S = nldi(f"comid/{e['comid']}/navigation/{nav}/nwissite", dict(distance=dist))
                for f in (S or {}).get('features', []):
                    sid = f['properties']['identifier'].replace('USGS-', '')
                    if len(sid) > 10: continue
                    cand.append((nav, sid))
                    c = (f.get('geometry') or {}).get('coordinates')
                    if c and len(c) >= 2: pts[sid] = (float(c[0]), float(c[1]))
            except Exception as ex: log(f"  NLDI sites {e['comid']} {nav}: {repr(ex)[:100]}")
        cands[e['comid']] = cand
    areas = site_areas(pts, log)
    qcache, failed = {}, set()
    pause = float(os.environ.get('LF_INFLOW_RETRY_S', '90'))
    def q_of(site):
        if site not in qcache:
            for k in range(3):                          # a failed answer is retried after a pause; only a real 'no data' moves on
                try:
                    if areas is not None and site in areas: qcache[site] = (gauge_series(site, T0, T1), areas[site])
                    else: qcache[site] = gauge_q(site, T0, T1)
                    failed.discard(site); break
                except Exception as ex:
                    log(f'  gauge {site} try {k + 1}: {repr(ex)[:100]}'); qcache[site] = (None, None); failed.add(site)
                    if k < 2: time.sleep(pause * (k + 1))
        return qcache[site]
    if areas is not None:       # every candidate of every entry in one batch (one slow WaterServices round instead of one per entry)
        allc = list(dict.fromkeys(sid for e in keep for _, sid in cands[e['comid']]
                                  if areas.get(sid) and not (donor_mode == 'external' and sid in scored)))
        prefetch(allc, qcache, areas, T0, T1, log)
    series, bci, raw = [], [], {}
    for i, e in enumerate(keep):
        cand = cands[e['comid']]
        donor, ahead = None, []
        for nav in ('UT', 'DM'):
            best = None
            L = [sid for nv, sid in cand if nv == nav and not (donor_mode == 'external' and sid in scored)]
            if nav == 'UT' and areas is not None:      # largest known area first; gauges with no area can never be chosen
                L = sorted((s for s in dict.fromkeys(L) if areas.get(s)), key=lambda s: -areas[s])
            if nav == 'DM' and areas is not None:      # nearest first, as NLDI lists them; a gauge with no area can't be chosen either
                L = [s for s in dict.fromkeys(L) if areas.get(s)]   # (13 Dec: asking OGC for its area paged the whole state into HTTP 429)
            if areas is not None: prefetch([x for x in L if x not in qcache and areas.get(x)][:40], qcache, areas, T0, T1, log)   # batched, same values
            for sid in L:
                q, a = q_of(sid)
                if sid in failed: ahead.append(sid); continue          # unknown, not 'no data': recorded, the storm is redone
                if q is None or not a or len(q) < 8: continue
                if nav == 'UT' and (best is None or a > best[2]): best = (sid, q, a)
                if nav == 'DM' and best is None: best = (sid, q, a)       # NLDI lists downstream sites nearest first
                if areas is not None or nav == 'DM': break               # sorted (UT) or nearest-first (DM): the first with data wins
            if best: donor = (nav,) + best; break
        e['failed_ahead'] = ahead
        if donor is None: e.update(donor=None); log(f"inflow: entry {e['comid']} {e['edge']} ({e['up_km2']} km2): no donor gauge with discharge, skipped"); continue
        nav, sid, q, a = donor; ratio = e['up_km2'] / a
        tt = pd.date_range(t0, t1, freq='15min'); qq = np.interp(tt.asi8, q.index.asi8, q.values) * ratio * scale
        r, c = source_cell(e['x'], e['y'], e['edge'], Z, chan, BOX, RES)
        xc, yc = BOX[0] + (c + 0.5) * RES, BOX[3] - (r + 0.5) * RES; name = f'IN{i:02d}'
        series.append((name, (tt - t0).total_seconds().values, qq / RES)); bci.append(f'P {xc:.1f} {yc:.1f} QVAR {name}'); e['src_name'] = name
        raw[name] = [[float(v) for v in (tt - t0).total_seconds().values], [round(float(v), 4) for v in qq]]
        e.update(donor=sid, donor_dir='upstream' if nav == 'UT' else 'downstream', donor_km2=round(a, 1), ratio=round(ratio, 3),
                 donor_scored=sid in scored, cell=[int(r), int(c)], q_peak_m3s=round(float(qq.max()), 2), q_t0_m3s=round(float(qq[0]), 2),
                 q_peak_utc=tt[int(np.argmax(qq))].strftime('%Y-%m-%dT%H:%MZ'), volume_m3=round(float(qq.sum()) * 900.0))
        log(f"inflow: {name} {e['edge']} edge at ({e['x']}, {e['y']}) comid {e['comid']}: {e['up_km2']} km2 upstream; donor {sid} ({e['donor_dir']}, "
            f"{a:.1f} km2{', SCORED gauge' if sid in scored else ''}) x {ratio:.3f}: Q {e['q_t0_m3s']} -> peak {e['q_peak_m3s']} m3/s at {e['q_peak_utc']}")
    for e in E: e.pop('_R', None)
    rep['fetch_failed'] = sorted(failed); rep['incomplete'] = any(e.get('failed_ahead') for e in E)
    rep['entries'] = E; rep['n_sources'] = len(series); rep['scale'] = scale; rep['donor_mode'] = donor_mode
    return dict(report=rep, bci_lines=bci, bdy=bdy_text(series) if series else None, n=len(series), raw=raw)


def from_prep(P, BOX, RES, Z, chan, log=print):
    """LF_INFLOW_PREP: the same inflows from a file made beforehand by `lf_inflow.py --prep` (web calls done on GitHub Actions), so the run
    itself needs no USGS / NLDI access.  Source cells are placed on this run's grid exactly as build_inflows does."""
    if [round(float(v)) for v in P['box']] != [round(float(v)) for v in BOX]: raise RuntimeError(f"prep box {P['box']} is not the run box {BOX}")
    series, bci = [], []
    for e in P['report']['entries']:
        n = e.get('src_name')
        if not n or n not in P['raw']: continue
        t_s, q = P['raw'][n]; r, c = source_cell(e['x'], e['y'], e['edge'], Z, chan, BOX, RES)
        xc, yc = BOX[0] + (c + 0.5) * RES, BOX[3] - (r + 0.5) * RES; e['cell'] = [int(r), int(c)]
        series.append((n, np.asarray(t_s, float), np.asarray(q, float) / RES)); bci.append(f'P {xc:.1f} {yc:.1f} QVAR {n}')
        log(f"inflow (prep): {n} {e['edge']} edge {e.get('up_km2')} km2, donor {e.get('donor')} x {e.get('ratio')}, peak {max(q):.2f} m3/s")
    rep = dict(P['report'], prep=True)
    return dict(report=rep, bci_lines=bci, bdy=bdy_text(series) if series else None, n=len(series))


def prep(plan, outdir, log=print, only=None):
    """--prep: for every inflow task of a run plan, the web part of build_inflows (entries, comids, donors, hydrographs) -> <outdir>/<storm>.json."""
    import sys
    root = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import w9_lisflood as W
    from huggingface_hub import hf_hub_download
    from pyproj import Transformer
    P = json.load(open(plan)); tok = os.environ.get('HF_TOKEN')
    D = np.load(hf_hub_download(W.REPO, 'data/channels30/channels30.npz', repo_type='dataset', token=tok))
    M = json.load(open(hf_hub_download(W.REPO, 'data/channels30/channels30_meta.json', repo_type='dataset', token=tok)))
    area, chan30 = D['area'], D['chan']; tg = Transformer.from_crs(4326, 26986, always_xy=True); os.makedirs(outdir, exist_ok=True)
    for t in P['tasks']:
        E = dict(P.get('common', {}), **t['env'])
        if E.get('LF_INFLOW') != 'usgs': continue
        storm = E['STORM']; BOX = tuple(float(v) for v in E['BOX'].split(',')); S = W.storm_cfg(storm); hours = int(E.get('HOURS') or S['hours'])
        if only and storm not in only: continue
        key = t['name'] if P.get('prep_key') == 'task' else storm    # 21 Dec 2026: plans with several tiles per storm keep one file per task
        if os.path.exists(os.path.join(outdir, f'{key}.json')): log(f'== {key}: already prepared, kept'); continue   # resume after a stop
        gp = os.path.join(root, 'docs', 'proto', 'obs', f'gauges_{storm}.json')
        gl = [g for g in (json.load(open(gp))['gauges'] if os.path.exists(gp) else [])
              if BOX[0] <= tg.transform(g['lon'], g['lat'])[0] < BOX[2] and BOX[1] <= tg.transform(g['lon'], g['lat'])[1] < BOX[3]]
        ge = grid_entries(area, chan30, M['box'], M['res_m'], BOX, float(E.get('LF_INFLOW_MIN_KM2', '10'))) if E.get('LF_INFLOW_SCOPE') == 'edge' else None
        log(f"== {storm} box {BOX} t0 {S['t0']} {hours} h: {len(gl)} gauges in the box, {len(ge or [])} grid entries")
        ny, nx = int((BOX[3] - BOX[1]) // 20), int((BOX[2] - BOX[0]) // 20)
        R = build_inflows(BOX, 20.0, np.zeros((ny, nx), np.float32), np.zeros((ny, nx), bool), S['t0'], hours, gl, log=log, env=E, extra=ge)
        bad = R['report'].get('incomplete')     # a gauge ranked ahead of a chosen donor never answered: kept aside, the next dispatch redoes it
        fn = f'{key}.incomplete.json' if bad else f'{key}.json'
        json.dump(dict(storm=storm, box=list(BOX), t0=S['t0'], hours=hours, env={k: v for k, v in E.items() if k.startswith('LF_INFLOW')},
                       report=R['report'], raw=R['raw']), open(os.path.join(outdir, fn), 'w'), indent=0)
        log(f"   {storm}: {R['n']} sources written" + (f" as {fn}: no answer for {R['report']['fetch_failed']}, to be redone" if bad else ''))


def selftest():
    box = (0.0, 0.0, 1000.0, 1000.0)
    sq = [(-500, -500), (500, -500), (500, 500), (-500, 500), (-500, -500)]
    tot, ins = poly_area_in_box([(sq, [])], box); assert abs(tot - 1.0) < 1e-9 and abs(ins - 0.25) < 1e-9, (tot, ins)
    hole = [(100, 100), (200, 100), (200, 200), (100, 200)]
    tot, ins = poly_area_in_box([(sq, [hole])], box); assert abs(ins - 0.24) < 1e-9
    assert in_poly(0, 0, [(sq, [])]) and in_poly(300, 300, [(sq, [hole])]) and not in_poly(150, 150, [(sq, [hole])]) and not in_poly(900, 900, [(sq, [])])
    E = entries([[(-100, 500), (100, 500), (300, 500)], [(500, 1200), (500, 900)], [(500, 500), (500, -10)]], box)
    assert [(k, round(x), round(y), ed) for k, x, y, ed in E] == [(0, 0, 500, 'W'), (1, 500, 1000, 'N'), (2, 500, 0, 'S')], E
    Z = np.full((50, 50), 10.0); Z[:, 20] = 5.0; ch = np.zeros(Z.shape, bool); ch[:, 22] = True
    r, c = source_cell(435.0, 1000.0, 'N', Z, ch, box, 20.0); assert (r, c) == (3, 22), (r, c)
    t = bdy_text([('IN00', np.array([0, 900.0]), np.array([0.5, 1.25]))]).split('\n')
    assert t[1] == 'IN00' and t[2] == '2 seconds' and t[3] == '0.50000 0' and t[4] == '1.25000 900'
    # grid_entries: a river entering from the west (area 50 -> 60 km2 eastward), a river leaving to the east (80 -> 90), a small entering
    # stream (5 km2, below min) and a river running in and out along the north edge twice (one entry kept)
    gb = (0.0, 0.0, 3000.0, 3000.0); A = np.zeros((100, 100), np.float32); Ch = np.zeros(A.shape, bool)
    A[50, :] = np.linspace(50, 60, 100); Ch[50, :] = True                      # W -> E through the box (box = cols/rows 30..69 at 30 m)
    A[20, 25:100] = 5.0; Ch[20, 25:100] = True                                 # small, enters from the W edge... rows 20 is outside (north of box)
    A[60, 60:100] = np.linspace(80, 90, 40); Ch[60, 60:100] = True             # leaves through the E edge
    A[40, 20:45] = np.linspace(12, 13, 25); Ch[40, 20:45] = True               # enters from the W edge (rows 30..69 are inside)
    A[75, 20:45] = np.linspace(12, 13, 25); Ch[75, 20:45] = True               # row 75 is south of the box: never crosses an edge
    G = grid_entries(A, Ch, gb, 30.0, (900.0, 900.0, 2100.0, 2100.0), min_km2=10.0, band=5)
    assert [(g['edge'], round(g['up_km2_grid'])) for g in G] == [('W', 53), ('W', 12)], G
    assert G[0]['x'] == 900 and G[0]['y'] == 1485 and len(G[0]['cand']) == 3 and all(c[0] < 900 for c in G[0]['cand']), G
    print('lf_inflow selftest OK: clip area, holes, point-in-polygon, edge entries, source cell, .bdy format, grid entries')


if __name__ == '__main__':
    import sys
    if '--selftest' in sys.argv: selftest()
    elif '--prep' in sys.argv:      # --prep PLAN OUTDIR [--storm s1,s2]  (one storm per Actions job: inflow_prep.yml runs them side by side)
        i = sys.argv.index('--prep'); st_ = sys.argv[sys.argv.index('--storm') + 1].split(',') if '--storm' in sys.argv else None
        prep(sys.argv[i + 1], sys.argv[i + 2], only=st_)
