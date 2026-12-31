#!/usr/bin/env python3
"""Storm-drain lines inside a public hydrography map of the Nashua basin (NV5 Geospatial, map dated 9 July 2026): lines that Sterling, Westminster, Lunenburg, Gardner,
Fitchburg and Leominster gave to that project, joined into connected networks. The service is open to anyone and states no licence, so the lines are NOT copied into this
repository: this script reads them live and writes only results (which model roads have a line within 30 m, and how well the lines agree with maps we hold).
Writes docs/proto/drains/PIPE_NASHUA.json. No pipe sizes in the source."""
import collections, glob, json, os, sys, time, urllib.parse, urllib.request
import numpy as np
from pyproj import Transformer
from scipy.spatial import cKDTree
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = Transformer.from_crs(4326, 26986, always_xy=True)
U = 'https://services2.arcgis.com/AcNHAIhTDPOJkhQF/arcgis/rest/services/MA_Nashua_EDH_Map_20260709_B_WFL1/FeatureServer/5'
def get(**q):
    for i in range(4):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(U + '/query?' + urllib.parse.urlencode(q), headers={'User-Agent': 'research-download'}), timeout=120))
        except Exception as e: err = e; time.sleep(3 * (i + 1))
    raise err
def dens(a, s=8):
    o = [a[-1:]]
    for u, v in zip(a, a[1:]): n = max(1, int(np.hypot(*(v - u)) // s)); o.append(u + (v - u) * np.arange(n)[:, None] / n)
    return np.vstack(o)
def xy(g):
    c = [g['coordinates']] if g['type'] == 'LineString' else g['coordinates'] if g['type'] == 'MultiLineString' else []
    return [np.c_[T.transform(*np.array([p[:2] for p in l]).T)] for l in c if len(l) > 1]
F, off = [], 0
while True:
    d = get(where='1=1', outFields='DataSource,EDH', outSR=4326, f='geojson', resultOffset=off, resultRecordCount=1000, orderByFields='OBJECTID')['features']; F += d; off += len(d)
    if not d: break
L = collections.defaultdict(list)
for x in F:
    if x['geometry']: L[{'Lunenberg': 'Lunenburg'}.get(x['properties']['DataSource'], x['properties']['DataSource'])] += xy(x['geometry'])
print({k: len(v) for k, v in L.items()}, flush=True)
G = json.load(open(R + '/docs/graph_segments.json')); roads = collections.defaultdict(list)
for i, parts in enumerate(G['geo']): roads[G['props']['town'][i]].append((i, float(G['props']['len'][i] or 0), np.vstack([dens(np.c_[T.transform(*(np.cumsum(np.array(q, float).reshape(-1, 2), 0) / 1e5).T)]) for q in parts])))
out = {'source': U, 'publisher': 'NV5 Geospatial, public map', 'licence': 'none stated', 'towns': {}, 'near_segments': {}}
allk = cKDTree(np.vstack([dens(a) for v in L.values() for a in v]))
for t, v in L.items():
    if t == 'EDH': continue
    k = cKDTree(np.vstack([dens(a) for a in v])); rs = roads.get(t, []); near = [(i, l, p) for i, l, p in rs if k.query(p)[0].min() <= 30]
    r = {'lines': len(v), 'km': round(sum(np.hypot(*np.diff(a, axis=0).T).sum() for a in v) / 1000, 1), 'road_km': round(sum(l for _, l, _ in rs) / 1000), 'roads_near': round(sum(l for _, l, _ in near) / max(1, sum(l for _, l, _ in rs)), 3)}
    rp = cKDTree(np.vstack([p for _, _, p in rs])); r['line_to_road_m_median'] = round(float(np.median(rp.query(np.vstack([dens(a) for a in v]))[0])), 1)
    held = [a for f in glob.glob(f'{R}/data/drainage/{t.lower()}/*.geojson') for x in json.load(open(f))['features'] if x.get('geometry') and 'Line' in x['geometry']['type'] for a in xy(x['geometry'])] + ([a for x in json.load(open(R + '/data/drainage/wachusett_dcr/1_stormwater_infrastructure.geojson'))['features'] if x.get('geometry') for a in xy(x['geometry'])] if t == 'Sterling' else [])
    if held:
        h = cKDTree(np.vstack([dens(a) for a in held])); q = h.query(np.vstack([dens(a) for a in v]))[0]; r['to_our_pipes'] = {'within_5m': round(float((q <= 5).mean()), 3), 'within_30m': round(float((q <= 30).mean()), 3), 'median_m_of_those': round(float(np.median(q[q <= 30])), 2) if (q <= 30).any() else None}
    out['towns'][t] = r; print(t, r, flush=True)
for t in roads:
    s = [i for i, l, p in roads[t] if allk.query(p)[0].min() <= 30]
    if s: out['near_segments'][t] = s
json.dump(out, open(R + '/docs/proto/drains/PIPE_NASHUA.json', 'w'))
