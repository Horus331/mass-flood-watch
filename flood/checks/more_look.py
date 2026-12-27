"""The look on the key of more official reports, by rules/second.md ("The new key of official reports"). python -m flood.checks.more_look tries the test on random numbers;
python -m flood.checks.more_look <folder a,folder b> <folder with the design storm and the building storms> is the look, and is counted."""
import json, sys, zlib, numpy as np
from pathlib import Path
from scipy.spatial import cKDTree
from flood import places, rank as R, score as F
from flood.checks.flow_score import by_road
from flood.truth.plans import P, norm, points

ROOT = Path(__file__).parents[2]; KEY = ROOT / 'flood/truth/more.json'; N = len(P['road']); LEN = np.array(P['len'], float); MANY, FEW = 400, 15
share = lambda a: (np.searchsorted(np.sort(a), a, 'left') + np.searchsorted(np.sort(a), a, 'right')) / 2 / len(a)


def network():
    """Points every 20 m of every road, their road, and the names a road goes by"""
    J = json.loads((ROOT / 'flood/data/street_names.json').read_text()); own = [{norm(P['road'][i]), norm(J['names'][J['of'][i]])} - {''} for i in range(N)]; pts = []
    for i in range(N): a = points(i); d = np.r_[0, np.hypot(*np.diff(a, axis=0).T).cumsum()]; s = np.linspace(0, d[-1], 2 + int(d[-1] // 20)); pts.append(np.stack([np.interp(s, d, a[:, k]) for k in (0, 1)], 1))
    return own, pts, cKDTree(np.concatenate(pts)), np.repeat(np.arange(N), [len(p) for p in pts])


NET = []


def stand_ins(storms):
    from concurrent.futures import ProcessPoolExecutor
    NET[:] = network(); K = sorted(storms, key=lambda s: -len(storms[s]['sites']))
    with ProcessPoolExecutor(4) as X: B = dict(zip(K, X.map(of_storm, K, [storms[s] for s in K])))
    return [x for s in storms for x in B[s]]


def of_storm(s, X):
    """For every place up to 400 sets of roads (100 with a tight match if there are, else a looser one) of the same storm with as many pieces, like traffic (of the busiest piece) and like length in all. A crossing gets other crossings, a road gets stretches of other roads. -> [(storm, site, sets, band)]"""
    own, pts, tree, of = NET; g = np.random.default_rng(int(s[2:]) if s[2:].isdigit() else zlib.crc32(s.encode())); out = []; cars_ = F.load_model('traffic', dict(storms={}), whole=True); C = np.array([cars_.get(i, 0.) for i in range(N)])
    pool = np.array(X['roads']); have = np.zeros(N, bool); have[pool] = True; cars = np.zeros(N); cars[pool] = share(C[pool]); by = {}
    for i in pool:
        for w in own[i]: by.setdefault(w, []).append(int(i))
    mid = np.array([p[len(p) // 2] for p in pts])
    for x in X['sites']:
        r = [i for i in x['roads'] if have[i]]
        if not r: out.append((s, x, [], None)); continue
        top, full, n, cross = max(cars[r]), LEN[r].sum(), len(r), x['kind'] == 'point'; sets = []
        for band, wide, give in ((.05, 1.25, 0), (.1, 1.25, 0), (.2, 1.25, 0), (.4, 1.25, 0), (.4, 1.6, n // 5)):
            seen = set()
            for i in g.permutation(pool[np.abs(cars[pool] - top) <= band])[:4000]:
                if i in r: continue
                m = n + g.integers(-give, give + 1)
                if cross: c = pts[i][g.choice((0, -1))]; near = [j for j in np.unique(of[tree.query_ball_point(c, 30)]) if have[j]]
                else: c = pts[i][g.integers(len(pts[i]))]; near = np.array(sorted({j for w in own[i] for j in by[w]} | {int(i)})); far = np.hypot(*(mid[near] - c).T); far[near == i] = -1; near = near[np.argsort(far, kind='stable')[:m]].tolist() if (far <= max(1000., full)).sum() >= m else []
                k = tuple(sorted(near))
                if not n - give <= len(near) <= n + give or k in seen or set(near) & set(r) or max(cars[near]) > top + band or not 1 / wide <= LEN[near].sum() / full <= wide: continue
                seen.add(k)
                if len(seen) == MANY: break
            sets = [list(k) for k in seen]
            if len(sets) >= 100 or wide > 1.25 and len(sets) >= FEW: break
        out.append((s, x, sets, band))
    return out


def beats(S, M):
    """Share of its stand-ins that each place beats; M {storm: values of all roads}"""
    r = []
    for s, x, sets, _ in S: v = M[s][x['roads']].max(); a = np.array([M[s][k].max() for k in sets]); r.append((a < v).mean() + (a == v).mean() / 2)
    return np.array(r)


def spots(S):
    """Places that share a road in several storms are one spot"""
    at = {}; of = []
    for s, x, *_ in S:
        k = {at[i] for i in x['roads'] if i in at}; m = min(k) if k else len(of); of.append(m)
        for i in x['roads']: at[i] = m
        if len(k) > 1: at = {i: m if v in k else v for i, v in at.items()}; of = [m if v in k else v for v in of]
    return np.array(of)


def interval(v, group, seed=11, n=10000):
    u, at = np.unique(group, return_inverse=True); g = np.random.default_rng(seed); w = np.stack([np.bincount(g.integers(0, len(u), len(u)), minlength=len(u)) for _ in range(n)])[:, at]; m = (w * v).sum(1) / w.sum(1); return tuple(np.percentile(m, [2.5, 97.5]).round(3))


def tell(name, v, S, zero=.5):
    a, b = interval(v, SPOT[0]), interval(v, np.array([s for s, *_ in S])); yes = min(a[0], b[0]) > zero; print(f'{name:34s} {v.mean():.3f}  by spot {a[0]:.3f} to {a[1]:.3f}  by storm {b[0]:.3f} to {b[1]:.3f}  {"YES" if yes else ""}'); return dict(mean=round(float(v.mean()), 3), spot=[float(q) for q in a], storm=[float(q) for q in b], yes=bool(yes))


SPOT = []


def ready(storms):
    S = [x for x in stand_ins(storms) if len(x[2]) >= FEW]; SPOT[:] = [spots(S)]; n = sum(len(x['sites']) for x in storms.values()); b = np.array([x[3] for x in S]); print(f'{len(S)} of {n} places have {FEW} stand-ins or more ({np.median([len(x[2]) for x in S]):.0f} in the middle); band ' + ', '.join(f'{k}: {int((b == k).sum())}' for k in (.05, .1, .2, .4)) + f'; {len(set(SPOT[0]))} spots'); return S


def trial(storms, sets=12):
    S = ready(storms); out = []
    for k in range(sets): g = np.random.default_rng(100 + k); out.append(tell(f'random numbers {k}', beats(S, {s: g.random(N) for s in storms}), S))
    M = {s: LEN for s in storms}; tell('check: length', beats(S, M), S); c = F.load_model('traffic', dict(storms={}), whole=True); c = np.array([c.get(i, 0.) for i in range(N)]); tell('check: cars', beats(S, {s: c for s in storms}), S)
    m = np.mean([o['mean'] for o in out]); y = sum(o['yes'] for o in out); print(f'mean {m:.3f}, {y} of {sets} say YES ->', 'the test may be used' if .47 <= m <= .53 and y <= 1 else 'the test is NOT fair')


KINDS = {'all': {}, 'similar traffic': dict(groups=F.traffic_groups()), 'by length': dict(length=F.lengths())}


def look(key, runs, base, name=None):
    """runs, base: {storm: {road: number}}. base holds design10 and the two building storms. name None: a rehearsal, not counted."""
    storms = key['storms']; full = lambda m: np.array([m.get(i, 0.) for i in range(N)]); M = {s: full(runs[s]) for s in storms}; D = full(base['design10']); S = ready(storms); out = {}
    if name: print('look number', F.look(name, key), 'at this key')
    v = beats(S, M); d = beats(S, {s: D for s in storms}); mp = full(F.load_model('simple_map', dict(storms={}), whole=True)); c = full(F.load_model('traffic', dict(storms={}), whole=True))
    print('\n1. Against roads with the same traffic and length (0.50 = chance)'); out['water'] = tell('new model, this storm', v, S); print('   in the top tenth', round(float((v > .9).mean()), 2))
    for k in ('point', 'street', 'road'): q = np.array([x['kind'] == k for _, x, *_ in S]); print(f'     {k:8s} {v[q].mean():.3f} ({q.sum()})')
    for k, w in (('new model, 10-year storm', d), ('simple map', beats(S, {s: mp for s in storms})), ('check: length', beats(S, {s: LEN for s in storms})), ('check: cars', beats(S, {s: c for s in storms}))): out[k] = tell(k, w, S)
    print('\n2. What the storm itself adds'); out['storm adds'] = tell('this storm minus 10-year storm', v - d, S, zero=0.)
    t = dict(key, storms={s: dict(X, sites=[x for x in X['sites'] if x['kind'] != 'road']) for s, X in storms.items()}); t['storms'] = {s: X for s, X in t['storms'].items() if X['sites']}; b = F.truth('tuning'); L = lambda R_, T: {s: {r: R_[s].get(r, -1.) for r in X['roads']} for s, X in T['storms'].items()}
    print('\n3. As a list,', sum(len(X['sites']) for X in t['storms'].values()), 'points and short streets in', len(t['storms']), 'storms, share found in the top 3 %:', ' / '.join(KINDS)); G = {}; H = {}
    for n, (tb, tt) in {'FACTS': ([], []), 'FACTS + NEW': ([L(base, b)], [L(runs, t)])}.items(): w = R.fit(b, R.features(b, tb)); A = R.features(t, tt); G[n] = {s: R.chances(w, A[s], X) for s, X in t['storms'].items()}; H[n] = R.ranked(w, A, t); print('   weights', n, np.round(w, 2))
    g_ = np.random.default_rng(1); H.update({'new model alone': L(runs, t), 'busiest roads': F.load_model('traffic', t), 'length x cars': F.load_model('length_traffic', t), 'longest roads': F.load_model('length', t), 'simple map': F.load_model('simple_map', t), 'random': {s: {r: float(g_.random()) for r in X['roads']} for s, X in t['storms'].items()}})
    for n, m in H.items(): q = [100 * float(np.divide(*F.total(F.score(m, t, **o)))) for o in KINDS.values()]; out['list: ' + n] = [round(x, 1) for x in q]; print(f'   {n:18s}' + ' / '.join(f'{x:5.1f}' for x in q))
    e = {s: G['FACTS + NEW'][s] - G['FACTS'][s] for s in t['storms']}; lo, hi = F.interval(e); m = np.concatenate(list(e.values())).mean(); out['gain'] = [round(float(x), 3) for x in (m, lo / 100, hi / 100)]; print(f'   gain in log chance per report {m:+.3f} ({lo / 100:+.3f} to {hi / 100:+.3f})', 'YES' if lo > 0 else ''); return out


def main(a, b):
    from flood.checks.road_test import whole
    key = json.loads(KEY.read_text())
    def both(folders):
        o = {}
        for f in folders.split(','):
            whole(f)
            for s, m in by_road(f).items(): o.setdefault(s, {}).update({r: o.get(s, {}).get(r, 0.) + v for r, v in m.items()})      # a road in two basins gets the sum of its parts
        return o
    runs, base = both(a), both(b); gone = [s for s in key['storms'] if s not in runs]; assert not gone, f'storms without a run: {gone}'
    json.dump(look(key, runs, base, 'new key: ' + a), open(ROOT / 'flood/results/more_look.json', 'w'), indent=0)


if __name__ == '__main__':
    if len(sys.argv) > 2: main(*sys.argv[1:3])
    elif sys.argv[1:] == ['rehearse']: K = json.loads(KEY.read_text()); g = np.random.default_rng(5); z = lambda: dict(zip(range(N), (g.random(N) * (g.random(N) < .3)).tolist())); look(K, {s: z() for s in K['storms']}, {s: z() for s in ('design10', 'aug2021', 'sep2023')})
    else: trial(json.loads(KEY.read_text())['storms'])
