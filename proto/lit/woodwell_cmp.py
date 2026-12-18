"""Woodwell Leominster side-by-side (docs/proto/lit/WOODWELL.md): which of Woodwell's named flood places MFW puts in its top 3 %.
    python proto/lit/woodwell_cmp.py      -> docs/proto/lit/WOODWELL_CMP.json and appends nothing; prints a table (part a: sep2023 deployed).
Part (b), the 100-year design storm, is added when design_v1 is collected."""
import json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'proto'))
import score_v2 as S
from pyproj import Transformer
TR = Transformer.from_crs(4326, 26986, always_xy=True)
CAT = os.path.join(ROOT, 'docs/proto/parity/catalog/sep2023_leominster_20m'); SEGPD = os.path.join(ROOT, 'docs/proto/lit/segpd/inf1_sep2023_leominster_20m_base/segpd.json')
NEAR = 150.0


def main():
    R = S.load_run(CAT, 'sep2023'); n = len(R['seg']); J = json.load(open(SEGPD)); m = dict(zip(J['segment'], zip(J['p'], J['depth'])))
    p = np.array([m.get(int(x), (0, 0))[0] for x in R['seg']]); d = np.array([m.get(int(x), (0, 0))[1] for x in R['seg']])
    key = S.rank_key(p, d); k3 = int(round(0.03 * n)); order = np.lexsort((np.random.default_rng(0).random(n), -key)); rank = np.empty(n, int); rank[order] = np.arange(1, n + 1)
    import csv
    F = {r['segment']: r for r in csv.DictReader(open(os.path.join(CAT, 'features_sep2023.csv')))}
    name = np.array([F.get(str(int(x)), {}).get('road', '') for x in R['seg']]); town = np.array([F.get(str(int(x)), {}).get('town', '') for x in R['seg']])
    px, py, pidx = R['px'], R['py'], R['pidx']
    def segs_near(pts):
        pts = np.atleast_2d(pts); out = set()
        for x, y in pts: out |= set(pidx[np.hypot(px - x, py - y) <= NEAR].tolist())
        return sorted(out)
    def pts_of(mask_seg): return np.column_stack([px[mask_seg[pidx]], py[mask_seg[pidx]]])
    X = json.load(open(os.path.join(ROOT, 'docs/network/crossings_all_v2.json'))); C = X['columns']
    rp = TR.transform(-71.7682881, 42.5272051)
    mono = [dict(zip(C, r)) for r in X['rows']]
    mono = [r for r in mono if isinstance(r['stream'], str) and 'Monoosnoc Brook' in r['stream'] and 'Tributary' not in r['stream'] and r['lon'] > -71.7682881 and 42.50 < r['lat'] < 42.56]
    places = {}
    places['1 Monoosnoc Brook below Rockwell Pond'] = segs_near(np.array([TR.transform(r['lon'], r['lat']) for r in mono]))
    places['2-3 Commercial Road / Whitney Field Mall'] = segs_near(pts_of(name == 'Commercial Road'))
    r12 = pts_of(name == 'Route 12'); mech = pts_of(name == 'Mechanic Street'); conn = pts_of(name == 'Leominster Connector')
    def nearest(a, b):
        D = np.hypot(a[:, None, 0] - b[None, :, 0], a[:, None, 1] - b[None, :, 1]); i, j = np.unravel_index(D.argmin(), D.shape); return b[j]
    A, B = nearest(mech, r12), nearest(conn, r12)
    lo, hi = np.minimum(A, B) - NEAR, np.maximum(A, B) + NEAR
    sel = (name == 'Route 12')
    box = np.zeros(n, bool)
    for i in np.nonzero(sel)[0]:
        q = pts_of(np.arange(n) == i)
        if ((q >= lo) & (q <= hi)).all(axis=1).any(): box[i] = True
    places['4 Central St (Rt 12), Mechanic St to Connector'] = segs_near(pts_of(box))
    ramps = np.array(['Rt 12' in s and 'Rt 2' in s for s in name])
    places['5 Route 2 x Route 12'] = segs_near(pts_of(ramps).mean(axis=0)) if ramps.any() else []
    ap = np.array(TR.transform(-71.75889, 42.55417)); r2 = pts_of(name == 'Route 2'); r2 = r2[np.hypot(r2[:, 0] - ap[0], r2[:, 1] - ap[1]) <= 1500]
    places['6 Route 2 south of the airport'] = segs_near(r2) if len(r2) else []
    rows = []
    for k, segs in places.items():
        if not segs: rows.append(dict(place=k, segments=0)); continue
        segs = np.array(segs); best = segs[np.argmin(rank[segs])]
        rows.append(dict(place=k, segments=int(len(segs)), in_top3=int((rank[segs] <= k3).sum()), best_rank=int(rank[best]), best_road=str(name[best]),
                         best_depth_m=round(float(d[best]), 2), max_depth_m=round(float(d[segs].max()), 2), at_red_line=int((p[segs] >= 0.5).sum())))
    allp = set(s for v in places.values() for s in v)
    leo = [i for i in order if town[i] == 'Leominster'][:10]
    top10 = [dict(rank=int(rank[i]), road=str(name[i]), depth_m=round(float(d[i]), 2), p_close=round(float(p[i]), 2), near_woodwell=bool(i in allp)) for i in leo]
    out = dict(storm='sep2023 (deployed inflow_v1 base)', k3=k3, n_segments=n, places=rows, leominster_top10=top10, made_by='proto/lit/woodwell_cmp.py')
    json.dump(out, open(os.path.join(ROOT, 'docs/proto/lit/WOODWELL_CMP.json'), 'w'), indent=1); print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
