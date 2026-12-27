"""LABEL_PLACE1 reader tool (LABELS_OPEN_AUDIT Amendment 2): find a point on the District road network from what a report's TEXT names.
Reads only the road network (docs/graph_segments.json) and town outlines; never model output or scores.

    python proto/rank/place_tool.py roads  TOWN PATTERN              # road names in a town containing PATTERN (case-insensitive)
    python proto/rank/place_tool.py cross  TOWN "ROAD A" "ROAD B"    # where two named roads come closest in that town (limit 150 m)
    python proto/rank/place_tool.py near   TOWN "ROAD" LON LAT       # the vertex of ROAD nearest a point (e.g. a geocoded address)
A road name may be given as several aliases joined by '|', e.g. "Route 9|Worcester Road|Boston Post Road".  Output: lon, lat (EPSG:4326),
the gap between the roads in metres, and the network names used.
"""
import json, os, re, sys
import numpy as np
from pyproj import Transformer
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, 'proto'))
import labels_expand as LE  # noqa: E402

T = Transformer.from_crs(4326, 26986, always_xy=True); TI = Transformer.from_crs(26986, 4326, always_xy=True)
LIMIT = 150.0


def norm(s):
    s = (s or '').lower().replace('&', ' and ')
    s = re.sub(r'\b(rte|rt|route|sr|state route|us)\.?\s*', 'route ', s)
    for a, b in (('street', 'st'), ('road', 'rd'), ('avenue', 'ave'), ('drive', 'dr'), ('highway', 'hwy'), ('boulevard', 'blvd'), ('lane', 'ln'), ('place', 'pl')):
        s = re.sub(rf'\b{a}\b', b, s)
    return re.sub(r'[^a-z0-9]', '', s)


_G = None


def graph():
    global _G
    if _G is None: _G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json')))
    return _G


def town_idx(town):
    P = graph()['props']; t = town.upper()
    return [i for i, x in enumerate(P['town']) if (x or '').upper() == t]


def pts(town, names):
    G = graph(); want = {norm(n) for n in names.split('|')}; used = set(); A = []
    for i in town_idx(town):
        r = G['props']['road'][i]
        if r and norm(r) in want:
            used.add(r)
            for part in LE._decode(G['geo'][i]): A.extend(part)
    if not A: return None, used
    x, y = T.transform([p[0] for p in A], [p[1] for p in A]); return np.column_stack([x, y]), used


def cmd_roads(town, pat):
    P = graph()['props']; names = sorted({P['road'][i] for i in town_idx(town) if P['road'][i] and pat.lower() in P['road'][i].lower()})
    print('\n'.join(names) or 'none')


def cmd_cross(town, a, b):
    A, ua = pts(town, a); B, ub = pts(town, b)
    if A is None or B is None: print(json.dumps(dict(found=False, a_found=A is not None, b_found=B is not None, used_a=sorted(ua), used_b=sorted(ub)))); return
    d, j = cKDTree(B).query(A); k = int(d.argmin()); m = (A[k] + B[j[k]]) / 2; lon, lat = TI.transform(m[0], m[1])
    print(json.dumps(dict(found=bool(d[k] <= LIMIT), gap_m=round(float(d[k]), 1), lon=round(lon, 6), lat=round(lat, 6), used_a=sorted(ua), used_b=sorted(ub))))


def cmd_near(town, a, lon, lat):
    A, ua = pts(town, a)
    if A is None: print(json.dumps(dict(found=False, used=sorted(ua)))); return
    x, y = T.transform(float(lon), float(lat)); d = np.hypot(A[:, 0] - x, A[:, 1] - y); k = int(d.argmin()); lo, la = TI.transform(A[k, 0], A[k, 1])
    print(json.dumps(dict(found=True, dist_m=round(float(d[k]), 1), lon=round(lo, 6), lat=round(la, 6), used=sorted(ua))))


if __name__ == '__main__':
    c, *a = sys.argv[1:]
    {'roads': cmd_roads, 'cross': cmd_cross, 'near': cmd_near}[c](*a)
