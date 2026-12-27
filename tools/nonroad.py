"""NONROAD1 (27 Dec 2026): road-network segments that are bicycle / pedestrian paths, not roads, from MassDOT's Road Inventory
(Route_System 'B' = 'Bicycle/ Pedestrian' in the Road Inventory Data Dictionary; docs/proto/curbs/road_inventory_d3.json.gz).

    python tools/nonroad.py            -> docs/proto/curbs/nonroad.json: [{id, kind, basis, share_b, share_other, name, town}]
    python tools/nonroad.py selftest

Rule, fixed before running: a segment is a path when at least 80 % of its length lies within 12 m of a 'B' line and under 50 % within 12 m of
any other inventory line.  Named trails that MassDOT files as unaccepted local roads (e.g. 'Midstate Trail') are NOT caught by this rule; they
need a hand-checked name list (kind 'trail_by_name', added only from that list).  This file only lists; no depth, list or score changes here.
"""
import gzip, json, os, sys
import numpy as np
from scipy.spatial import cKDTree
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(ROOT, 'proto'))
NEAR_M, B_SHARE, OTHER_SHARE, STEP = 12.0, 0.8, 0.5, 5.0
HAND = os.path.join(ROOT, 'docs', 'proto', 'curbs', 'nonroad_names.json')     # hand-checked trail names: {"<segment id>": "reason"}


def densify(P, step=STEP):
    P = np.asarray(P, float); out = [P[:1]]
    for a, b in zip(P[:-1], P[1:]):
        n = max(int(np.hypot(*(b - a)) // step), 1); t = np.linspace(0, 1, n + 1)[1:, None]; out.append(a + (b - a) * t)
    return np.vstack(out)


def inventory_trees():
    d = json.load(gzip.open(os.path.join(ROOT, 'docs', 'proto', 'curbs', 'road_inventory_d3.json.gz')))
    B, O = [], []
    for f in d['features']:
        parts = json.loads(f['p']) if isinstance(f['p'], str) else f['p']
        if parts and isinstance(parts[0][0], (int, float)): parts = [parts]
        pts = [densify(p) for p in parts if len(p) >= 2]
        if not pts: continue
        (B if f['a'].get('Route_System') == 'B' else O).append(np.vstack(pts))
    return cKDTree(np.vstack(B)), cKDTree(np.vstack(O))


def classify(segs, tb, to):
    """segs: {id: Nx2 array (EPSG:26986)} -> {id: (share_b, share_other)}"""
    out = {}
    for i, P in segs.items():
        D = densify(P); db, _ = tb.query(D, distance_upper_bound=NEAR_M + 1); do, _ = to.query(D, distance_upper_bound=NEAR_M + 1)
        out[i] = (float(np.mean(db <= NEAR_M)), float(np.mean(do <= NEAR_M)))
    return out


def main():
    import labels_expand as LE
    from pyproj import Transformer
    T = Transformer.from_crs(4326, 26986, always_xy=True)
    G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); tb, to = inventory_trees(); segs = {}
    for i, g in enumerate(G['geo']):
        parts = [p for p in LE._decode(g) if len(p) >= 2]
        if not parts: continue
        P = np.vstack([np.column_stack(T.transform([q[0] for q in p], [q[1] for q in p])) for p in parts]); segs[i] = P
    S = classify(segs, tb, to)
    rows = [dict(id=i, kind='path', basis='MassDOT Road Inventory Route_System B within 12 m', share_b=round(b, 2), share_other=round(o, 2),
                 name=G['props']['road'][i] or '', town=G['props']['town'][i] or '') for i, (b, o) in S.items() if b >= B_SHARE and o < OTHER_SHARE]
    hand = json.load(open(HAND)) if os.path.exists(HAND) else {}
    for k, why in hand.items():
        i = int(k)
        if not any(r['id'] == i for r in rows):
            rows.append(dict(id=i, kind='trail_by_name', basis='hand-checked name list: ' + why, share_b=None, share_other=None,
                             name=G['props']['road'][i] or '', town=G['props']['town'][i] or ''))
    rows.sort(key=lambda r: r['id'])
    km = sum(G['props']['len'][r['id']] or 0 for r in rows) / 1000 if 'len' in G['props'] else None
    J = dict(rule=__doc__.split('Rule, fixed before running: ')[1].split('\n\n')[0].replace('\n', ' '), n=len(rows), km=round(km, 1) if km else None, rows=rows)
    json.dump(J, open(os.path.join(ROOT, 'docs', 'proto', 'curbs', 'nonroad.json'), 'w'), separators=(',', ':'))
    print(len(rows), 'path segments,', J['km'], 'km;', sum(r['kind'] == 'trail_by_name' for r in rows), 'from the hand list')


def selftest():
    tb = cKDTree(densify([[0, 0], [1000, 0]])); to = cKDTree(densify([[0, 500], [1000, 500]]))
    S = classify({1: np.array([[100, 5], [600, 5]]), 2: np.array([[100, 495], [600, 495]]), 3: np.array([[100, 200], [600, 200]])}, tb, to)
    assert S[1][0] == 1 and S[1][1] == 0 and S[2][0] == 0 and S[3] == (0.0, 0.0), S
    print('nonroad selftest ok')


if __name__ == '__main__':
    selftest() if sys.argv[1:] == ['selftest'] else main()
