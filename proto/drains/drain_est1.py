#!/usr/bin/env python3
"""DRAIN_EST1 (rules: docs/proto/drains/DRAIN_EST1_PREREG.md, committed before this fit). One drainage-strength estimate per
District 3 road segment, learned from the 13 towns with a whole-town public drain network, tested leave-one-town-out."""
import csv, gzip, json, math, os, collections
import numpy as np
from pyproj import Transformer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import roc_auc_score
MODE = os.environ.get('DRAIN_TARGET', 'any')  # 'any' = DRAIN_EST1, 'half' = DRAIN_EST2
TAG = 'DRAIN_EST1' if MODE == 'any' else 'DRAIN_EST2'
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(R, 'docs/proto/drains')
T = Transformer.from_crs(4326, 26986, always_xy=True)
TRAIN = ['Ashland', 'Fitchburg', 'Framingham', 'Gardner', 'Leominster', 'Marlborough', 'Mendon', 'Northborough', 'Pepperell',
         'Sturbridge', 'Webster', 'Westborough', 'Westford']
CELL = 30.0
SKIP = ('culvert', 'crossing', 'open_drain', 'open_drainage', 'outfall', 'basin_', 'detention', 'vulnerab', 'naacc', 'headwall')

def load(fn):
    op = gzip.open if fn.endswith('.gz') else open
    with op(fn, 'rt') as f: return json.load(f)

class Grid:
    def __init__(self, cell=CELL): self.cell = cell; self.c = collections.defaultdict(list)
    def add(self, x, y): self.c[(int(x // self.cell), int(y // self.cell))].append((x, y))
    def near(self, x, y, r=CELL):
        i, j = int(x // self.cell), int(y // self.cell)
        for a in (i - 1, i, i + 1):
            for b in (j - 1, j, j + 1):
                for px, py in self.c.get((a, b), ()):
                    if (px - x) ** 2 + (py - y) ** 2 <= r * r: return True
        return False

def densify(xy, step=10.0):
    out = []
    for (x0, y0), (x1, y1) in zip(xy, xy[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) // step))
        out += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
    return out + xy[-1:]

def layers():
    pipes, cbs = Grid(), Grid()
    for town in sorted(os.listdir(os.path.join(R, 'data/drainage'))):
        d = os.path.join(R, 'data/drainage', town)
        if not os.path.isdir(d): continue
        for fn in sorted(os.listdir(d)):
            if not (fn.endswith('.geojson') or fn.endswith('.geojson.gz')): continue
            low = fn.lower(); fc = load(os.path.join(d, fn))
            for f in fc.get('features', []):
                g = f.get('geometry') or {}; t = g.get('type')
                ls = [g['coordinates']] if t == 'LineString' else g['coordinates'] if t == 'MultiLineString' else []
                if ls and not any(s in low for s in SKIP):
                    for l in ls:
                        xy = [T.transform(c[0], c[1]) for c in l if len(c) >= 2]
                        if len(xy) >= 2:
                            for x, y in densify(xy): pipes.add(x, y)
                pts = [g['coordinates'][:2]] if t == 'Point' else [c[:2] for c in g['coordinates']] if t == 'MultiPoint' else []
                if pts and ('catch' in low or 'cb_inlet' in low or low.split('_', 1)[-1].startswith('cb')):
                    for lon, lat in pts: cbs.add(*T.transform(lon, lat))
    return pipes, cbs

def main():
    F = {int(r['segment']): r for r in csv.DictReader(open(os.path.join(R, 'docs/proto/turing/d3_sep2023_t2/features_sep2023.csv')))}
    G = json.load(open(os.path.join(R, 'docs/graph_segments.json'))); P = G['props']
    imp = np.load(os.path.join(R, 'data/imp/ccap2016_d3_20m.npz')); IM = imp['imp'].astype(float); x0, y0, x1, y1 = imp['box']
    def ij(x, y): return int((y1 - y) // 20), int((x - x0) // 20)
    cs = np.pad(IM, ((1, 0), (1, 0))).cumsum(0).cumsum(1)
    def boxmean(x, y, r):
        i, j = ij(x, y); k = int(r // 20)
        a, b = max(0, i - k), min(IM.shape[0], i + k + 1); c, d = max(0, j - k), min(IM.shape[1], j + k + 1)
        if a >= b or c >= d: return np.nan
        return (cs[b, d] - cs[a, d] - cs[b, c] + cs[a, c]) / ((b - a) * (d - c))
    pipes, cbs = layers()
    segs = sorted(F); geo = {}; mids = []
    for s in segs:
        xy = []
        for p in G['geo'][s]:
            x, y = p[0], p[1]; pts = [(x, y)]
            for k in range(2, len(p) - 1, 2): x += p[k]; y += p[k + 1]; pts.append((x, y))
            xy.append([T.transform(a / 1e5, b / 1e5) for a, b in pts])
        dense = [q for l in xy for q in densify(l)]; geo[s] = dense; mids.append(dense[len(dense) // 2])
    road = Grid(250.0)
    for s in segs:
        for q in geo[s][::5]: road.add(*q)
    hit = (lambda v: int(any(v))) if MODE == 'any' else (lambda v: int(sum(v) >= 0.5 * len(v)))
    rows = []
    for s, (mx, my) in zip(segs, mids):
        r = F[s]; dense = geo[s]
        def inb(x, y): i, j = ij(x, y); return 0 <= i < IM.shape[0] and 0 <= j < IM.shape[1]
        v = [IM[ij(*q)] for q in dense if inb(*q)]
        near_imp = boxmean(mx, my, 30) if not v else float(np.mean([boxmean(qx, qy, 30) for qx, qy in dense[::3]]))
        i, j = int(mx // 250), int(my // 250); rd = sum(len(road.c.get((a, b), ())) for a in range(i - 2, i + 3) for b in range(j - 2, j + 3)) * 0.05
        cls = {'local / collector': 0, 'arterial': 1, 'highway': 2}.get(r['road_class'], 0)
        X = [near_imp, boxmean(mx, my, 250), boxmean(mx, my, 1000), float(r['slope_pct']), float(r['hand_m']), math.log1p(float(r['stream_dist_m'])),
             float(cls == 1), float(cls == 2), math.log1p(float(r['aadt'] or 0)), math.log1p(float(r['length_m'])), rd]
        rows.append(dict(seg=s, town=r['town'], L=float(r['length_m']), X=X, pipe=hit([pipes.near(*q) for q in dense]),
                         cb=hit([cbs.near(*q) for q in dense])))
    names = ['imp_30m', 'imp_250m', 'imp_1km', 'slope_pct', 'hand_m', 'log_stream_dist', 'arterial', 'highway', 'log_aadt', 'log_len', 'road_km_500m']
    X = np.nan_to_num(np.array([r['X'] for r in rows]), nan=0.0); y = np.array([r['pipe'] for r in rows]); town = np.array([r['town'] for r in rows])
    L = np.array([r['L'] for r in rows]); tr = np.isin(town, TRAIN)
    mk = dict(logistic=lambda: make_pipeline(StandardScaler(), LogisticRegression(max_iter=2000)),
              gbm=lambda: HistGradientBoostingClassifier(max_depth=3, max_iter=200, learning_rate=0.05, random_state=0))
    res = {}
    for name, f in mk.items():
        per = {}
        for t in TRAIN:
            fit = tr & (town != t); te = town == t
            m = f().fit(X[fit], y[fit]); p = m.predict_proba(X[te])[:, 1]
            per[t] = dict(auc=round(float(roc_auc_score(y[te], p)), 3), mapped_share=round(float((y[te] * L[te]).sum() / L[te].sum()), 3),
                          predicted_share=round(float((p * L[te]).sum() / L[te].sum()), 3), segments=int(te.sum()))
        res[name] = dict(towns=per, mean_auc=round(float(np.mean([v['auc'] for v in per.values()])), 3),
                         min_auc=min(v['auc'] for v in per.values()),
                         share_within_15=sum(abs(v['predicted_share'] - v['mapped_share']) <= 0.15 for v in per.values()))
    best = max(res, key=lambda k: res[k]['mean_auc']); m = mk[best]().fit(X[tr], y[tr]); p_all = m.predict_proba(X)[:, 1]
    b = res[best]; passed = b['mean_auc'] >= 0.75 and b['min_auc'] >= 0.65 and b['share_within_15'] >= 10
    wo = town == 'Worcester'; cb_auc = round(float(roc_auc_score(np.array([r['cb'] for r in rows])[wo], p_all[wo])), 3)
    have = np.isin(town, TRAIN + ['Worcester', 'Dunstable'])
    out = dict(rules=TAG + '_PREREG.md', target=MODE, inputs=names, models=res, chosen=best, passed=bool(passed),
               worcester_catchbasin_auc=cb_auc, segments=len(rows), train_segments=int(tr.sum()),
               district_predicted_share=round(float((p_all * L).sum() / L.sum()), 3),
               predicted_share_towns_with_data=round(float((p_all[have] * L[have]).sum() / L[have].sum()), 3),
               predicted_share_towns_without=round(float((p_all[~have] * L[~have]).sum() / L[~have].sum()), 3))
    json.dump(out, open(os.path.join(OUT, TAG + '.json'), 'w'), indent=1)
    with open(os.path.join(OUT, ('drain_est_d3.csv' if MODE == 'any' else 'drain_est2_d3.csv')), 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['segment', 'town', 'drain_est', 'mapped_piped', 'train_town'])
        for r, p in zip(rows, p_all): w.writerow([r['seg'], r['town'], round(float(p), 3), r['pipe'] if r['town'] in TRAIN else '', int(r['town'] in TRAIN)])
    np.save('/tmp/drain_'+MODE+'_mids.npy', np.array(mids)); np.save('/tmp/drain_'+MODE+'_p.npy', p_all); np.save('/tmp/drain_'+MODE+'_tr.npy', tr); np.save('/tmp/drain_'+MODE+'_y.npy', y)
    print(json.dumps({k: v for k, v in out.items() if k != 'models'}, indent=1))
    for k, v in res.items(): print(k, v['mean_auc'], v['min_auc'], v['share_within_15'])
    for t, v in res[best]['towns'].items(): print(t, v)

if __name__ == '__main__': main()
