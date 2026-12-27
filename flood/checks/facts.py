"""Which road facts belong beside length, cars and water? rules/second.md. python -m flood.checks.facts"""
import json, re, numpy as np
from pyproj import Transformer
from scipy.spatial import cKDTree
from flood import rank as R, score as F
from flood.checks import second_look as S
from flood.checks.more_look import N, ROOT, network
from flood.checks.plans_test import old
from flood.truth.plans import P


def sets():
    """[(key, water of the storm)] : building storms, official points and short streets"""
    B = S.water(S.BASE); b = F.truth('tuning'); return [(b, {s: B[s] for s in b['storms']}), S.official()], B['design10']


def facts(T, D):
    """{name: per set {storm: number per road}}: those that went in live in rank.py, the others that were tried stand here"""
    _, _, tree, of = network(); full = lambda d: np.array([d.get(i, 0.) for i in range(N)], float)
    J = json.loads((ROOT / 'docs/network/crossings_d1.json').read_text()); c = np.array([r[:2] for r in J['rows']], float); hit = np.zeros(N, bool); hit[of[np.concatenate(tree.query_ball_point(np.stack(Transformer.from_crs(4326, 26986, always_xy=True).transform(*c.T), 1), 30)).astype(int)]] = True
    dip = np.zeros(N); dip[np.load(ROOT / 'flood/data/dips.npz')['road']] = 1; tried = {'water, 10-year storm': (full(D), 1), 'old model, 10-year storm': (full(old()), 1), 'simple map': (full(F.load_model('simple_map', dict(storms={}), whole=True)), 1), 'has a dip': (dip, 0), 'crosses a brook': (hit * 1., 0), 'numbered road': (np.array([bool(re.search(r'route|interstate|\bI-|\bUS\b|\bSR\b|highway', x, re.I)) for x in P['road']]) * 1., 0)}
    return {n: [{s: R.column(f(s), X, k) for s, X in t['storms'].items()} for t, _ in T] for n, (f, k) in {**R.FACTS, **{n: (lambda s, v=v: v, k) for n, (v, k) in tried.items()}}.items()}


def gains(T, base, more):
    """log chance of every report with the facts in `more` minus with `base`, weights always from the other set. [set][spot]"""
    r = []
    for i in (0, 1):
        (t, _), (o, _) = T[i], T[1 - i]; g = []
        for K in (more, base): A, O = ({s: np.stack([f[j][s] for f in K], 1) for s in q['storms']} for j, q in ((i, t), (1 - i, o))); w = R.fit(o, O); g.append(np.concatenate([R.chances(w, A[s], X) for s, X in t['storms'].items()]))
        r.append(g[0] - g[1])
    return r


def tell(g, T, name, quiet=False, n=4000):
    k = np.random.default_rng(2); st = np.concatenate([[i] * len(X['sites']) for i, X in enumerate(T[1][0]['storms'].values())]); by = [g[1][st == i] for i in np.unique(st)]; d = []
    for _ in range(n): pick = k.integers(len(by), size=len(by)); d.append(np.concatenate([g[0][k.integers(len(g[0]), size=len(g[0]))], *[by[i] for i in pick]]).mean())
    a, b, lo, hi = g[0].mean(), g[1].mean(), *np.percentile(d, [2.5, 97.5]); ok = a > 0 and b > 0 and lo > 0
    if not quiet: print(f'{name:28s} on the building storms {a:+.3f}, on the official ones {b:+.3f}, together {np.concatenate(g).mean():+.3f} ({lo:+.3f} to {hi:+.3f}) {"GOES IN" if ok else ""}', flush=True)
    return ok


def lots(T):
    A = [R.features(t, [W]) for t, W in T]; return [[{s: a[s][:, j] for s in a} for a in A] for j in range(3)]


def by_chance(i):
    T, _ = sets(); base = lots(T); v = np.random.default_rng(100 + i).random(N); return tell(gains(T, base, base + [[{s: R.column(v, X, 1) for s, X in t['storms'].items()} for t, _ in T]]), T, '', True, 500)


def main():
    T, D = sets(); base = lots(T); print([sum(len(X['sites']) for X in t['storms'].values()) for t, _ in T], 'spots'); C = facts(T, D); tell(gains(T, base[:2], base), T, 'water, beside length and cars'); up = [k for k, f in C.items() if tell(gains(T, base, base + [f]), T, k)]; print('in:', up)
    if len(up) > 1:
        for k in up: tell(gains(T, base + [C[q] for q in up if q != k], base + [C[q] for q in up]), T, 'last: ' + k)
    if up: tell(gains(T, base, base + [C[q] for q in up]), T, 'all of them')
    if up:      # the weights of the second version's ranking: both sets together
        t = dict(T[0][0], storms={**T[0][0]['storms'], **T[1][0]['storms']}); K = base + [C[q] for q in up]; w = R.fit(t, {s: np.stack([{**f[0], **f[1]}[s] for f in K], 1) for s in t['storms']}); out = dict(zip(['log length', 'log cars', 'place by water', *up], np.round(w, 3).tolist())); print(out); (ROOT / 'flood/data/rank_weights.json').write_text(json.dumps(out, indent=0))
        K = base[:2] + [C[q] for q in up]; w = R.fit(t, {s: np.stack([{**f[0], **f[1]}[s] for f in K], 1) for s in t['storms']}); (ROOT / 'flood/data/rank_weights_dry.json').write_text(json.dumps(dict(zip(['log length', 'log cars', *up], np.round(w, 3).tolist())), indent=0))      # the same ranking without water
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as X: print('random facts that pass:', sum(X.map(by_chance, range(60))), 'of 60')


if __name__ == '__main__': main()
