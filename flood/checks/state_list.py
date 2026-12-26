"""MassDOT's own list of places that flood again and again, each against stand-ins with the same traffic and length. truth/RULE_STATE.md. python -m flood.checks.state_list <results folder> [a number: made-up models instead, to try the test]"""
import csv, json, re, sys, numpy as np
from pathlib import Path
from scipy.spatial import cKDTree
from flood import places, rank as R, score as F
from flood.checks.plans_test import new, old
from flood.truth.plans import P, XY, names, norm, points

ROOT = Path(__file__).parents[2]; NEAR, FALL = 150, 60


def main(folder, made_up=None):
    n = len(P['road']); N = json.loads((ROOT / 'flood/data/street_names.json').read_text()); own = [{norm(P['road'][i]), norm(N['names'][N['of'][i]])} - {''} for i in range(n)]; pts, of = [], []
    for i in range(n):
        a = points(i); d = np.r_[0, np.hypot(*np.diff(a, axis=0).T).cumsum()]; s = np.linspace(0, d[-1], 2 + int(d[-1] // 20)); pts.append(np.stack([np.interp(s, d, a[:, k]) for k in (0, 1)], 1)); of.append(np.full(len(s), i))
    X, of = np.concatenate(pts), np.concatenate(of); tree = cKDTree(X); around = lambda p, d: np.unique(of[tree.query_ball_point(p, d)])
    W = {'new model': new(folder), 'old model': old()}; have = np.array([i in W['new model'] for i in range(n)]); D3 = {f['properties']['name'].title() for f in json.load(open(ROOT / 'docs/data.json'))['towns']['features'] if str(f['properties'].get('district')).split('.')[0] == '3'}; have &= np.array([t in D3 for t in P['town']]); pool = np.nonzero(have)[0]
    if made_up is not None: g = np.random.default_rng(made_up); W = {k: {int(i): float(v) for i, v in zip(range(n), g.random(n))} for k in W}
    share = {}
    for k, v in {**W, 'simple map': F.load_model('simple_map', dict(storms=dict(x=dict(roads=pool.tolist()))))['x']}.items(): a = np.array([v.get(int(i), 0.) for i in pool]); share[k] = np.zeros(n); share[k][pool] = (np.argsort(np.argsort(a, kind='stable')) if made_up is not None else np.searchsorted(np.sort(a), a, 'left') + np.searchsorted(np.sort(a), a, 'right')) / (1 if made_up is not None else 2) / len(a)
    share['both'] = np.maximum(share['new model'], share['old model']); cars, length = (np.zeros(n) for _ in 'ab')
    for w, v in ((cars, F.load_model('traffic', dict(storms=dict(x=dict(roads=pool.tolist()))))['x']), (length, dict(enumerate(P['len'])))): a = np.array([v.get(int(i), 0.) for i in pool]); w[pool] = (np.searchsorted(np.sort(a), a, 'left') + np.searchsorted(np.sort(a), a, 'right')) / 2 / len(a)
    share['cars (check)'], share['length (check)'] = cars, length
    if made_up is not None: del share['simple map']
    S, lost = [], []
    for r in csv.DictReader(open(ROOT / 'proto/data/massdot_repeat_flood_d3.csv')):
        p = np.array(XY(float(r['lon']), float(r['lat']))); want = {w for t in ('route', 'location') for w in names(re.sub(r'\b(EB|WB|NB|SB)\b|(?<=\d)[NSEW]\b|MM [\d.]+', ' ', r[t])) if w}; close = [i for i in around(p, NEAR) if have[i]]; f = [i for i in close if own[i] & want]; how = 'by name'
        if not f:
            c = [i for i in around(p, FALL) if have[i]]
            if not c: lost.append((r['id'], r['town'], r['route'], r['location'])); continue
            q = min(c, key=lambda i: np.hypot(*(pts[i] - p).T).min()); f = [i for i in close if own[i] & own[q]] or [q]; how = 'nearest'
        q = min(f, key=lambda i: np.hypot(*(pts[i] - p).T).min())
        if any(set(f) & s['roads'] for s in S): print('same as another', r['id'], r['town'], r['route']); continue
        S.append(dict(id=r['id'], town=r['town'], name=f"{r['route']} {r['location']}"[:44], roads=set(f), at=q, how=how))
    print(len(S), 'places in', len({s['town'] for s in S}), 'towns; left out:', lost); g = np.random.default_rng(7); T = {k: [] for k in share}; half = {k: {int(i) for X_ in json.loads((ROOT / f'flood/truth/plans_{k}.json').read_text())['storms'].values() for x in X_['sites'] for i in x['roads']} for k in ('open', 'sealed')}
    for s in S:
        far = np.maximum(np.abs(cars[pool] - cars[s['at']]), np.abs(length[pool] - length[s['at']])); many = len(s['roads']); C = []; L = np.array(P['len'], float); full = L[list(s['roads'])].sum()
        for band in (.05, .1, .2, .4):      # wider only where fewer than 100 stand-ins are found
            C = []
            for i in g.permutation(pool[(far <= band) & ~np.isin(pool, list(s['roads']))])[:4000]:
                c = pts[i][g.integers(len(pts[i]))]; near = [j for j in around(c, 1000 if many > 1 else 1) if have[j] and own[j] & own[i]] or [i]
                if len(near) < many: continue
                near = sorted(near, key=lambda j: j != i and np.hypot(*(pts[j] - c).T).min())[:many]
                if 1 / 1.25 <= L[near].sum() / full <= 1.25: C.append(near)
                if len(C) == 400: break
            if len(C) >= 100: break
        for k, w in share.items(): v = w[list(s['roads'])].max(); a = np.array([w[c].max() for c in C]); T[k].append((a < v).mean() + (a == v).mean() / 2)
        print(f"{s['id']:>4} {s['town']:13s} {s['name']:44s} {s['how']:8s} pieces {len(s['roads']):2d} (stand-ins {len(C)}, band {band})  " + '  '.join(f'{k} {T[k][-1]:.2f}' for k in ('both', 'new model', 'old model')) + ''.join(f'  also {k}' for k, h in half.items() if s['roads'] & h))
    towns = sorted({s['town'] for s in S}); at = np.array([towns.index(s['town']) for s in S]); g = np.random.default_rng(11); draw = np.stack([np.bincount(g.integers(0, len(towns), len(towns)), minlength=len(towns)) for _ in range(10000)])[:, at]
    T['cars (check)'], T['length (check)'] = T.pop('cars (check)'), T.pop('length (check)')
    out = {}
    for k, v in T.items(): v = np.array(v); m = (draw * v).sum(1) / draw.sum(1); lo, hi = np.percentile(m, [2.5, 97.5]); print(f'{k:16s} mean {v.mean():.3f} ({lo:.3f} to {hi:.3f}), in the top tenth {np.mean(v > .9):.2f}' + ('   KNOWS SOMETHING' if k == 'both' and lo > .5 else '')); out[k] = [round(100 * float(x), 1) for x in (v.mean(), lo, hi)]
    return dict(places=len(S), towns=len(towns), beats=out)


if __name__ == '__main__': R_ = main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else None)
if __name__ == '__main__' and len(sys.argv) == 2: (ROOT / 'flood/results/state_list.json').write_text(json.dumps(R_))
