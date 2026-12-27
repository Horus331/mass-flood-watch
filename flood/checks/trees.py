"""Boosted trees or five weights? rules/second.md, "Trees instead of weights?". python -m flood.checks.trees"""
import itertools, numpy as np
from concurrent.futures import ProcessPoolExecutor
from scipy.special import logsumexp
from flood import rank as R, score as F
from flood.checks import facts as X
from flood.checks.road_test import KINDS

GRID = [dict(max_depth=d, learning_rate=l, max_iter=n, min_samples_leaf=m) for d, l, n, m in itertools.product((3, 5), (.05, .1), (100, 300), (20, 100))]


def rows(t, A, storms):
    g = np.random.default_rng(1); Q, y, w = [], [], []
    for s in storms:
        q = t['storms'][s]; hit = np.isin(q['roads'], [r for x in q['sites'] for r in x['roads']]); keep = hit | (g.random(len(hit)) < .02); Q.append(A[s][keep]); y.append(hit[keep]); w.append(np.where(hit[keep], 1., 50.))
    return map(np.concatenate, (Q, y, w))


def tree(t, A, storms, conf):
    from sklearn.ensemble import HistGradientBoostingClassifier as H
    Q, y, w = rows(t, A, storms); return H(random_state=1, **conf).fit(Q, y, sample_weight=w)


def chance(v, q): at = {r: i for i, r in enumerate(q['roads'])}; return [logsumexp(v[[at[r] for r in x['roads'] if r in at]]) - logsumexp(v) for x in q['sites']]


def values(m, a): return np.log(np.maximum(m.predict_proba(a)[:, 1], 1e-9))


def inside(a):      # how good a setting is on storms left out of the fitting set
    t, A, conf = a; S = list(t['storms']); parts = [S[i::min(5, len(S))] for i in range(min(5, len(S)))]; return float(np.sum([v for p in parts for m in [tree(t, A, [s for s in S if s not in p], conf)] for s in p for v in chance(values(m, A[s]), t['storms'][s])]))


def main():
    T, _ = X.sets(); L = X.lots(T) + [[{s: R.column(R.FACTS[n][0](s), q, R.FACTS[n][1]) for s, q in t['storms'].items()} for t, _ in T] for n in ('drains', 'heaviest hour')]; A = [{s: np.stack([f[i][s] for f in L], 1) for s in T[i][0]['storms']} for i in (0, 1)]; g = []
    for i in (0, 1):
        t, o = T[i][0], T[1 - i][0]
        with ProcessPoolExecutor(3) as P: v = list(P.map(inside, [(o, A[1 - i], c) for c in GRID]))
        c = GRID[int(np.argmax(v))]; m = tree(o, A[1 - i], list(o['storms']), c); w = R.fit(o, A[1 - i]); V = {s: values(m, A[i][s]) for s in t['storms']}; g.append(np.concatenate([np.array(chance(V[s], q)) - R.chances(w, A[i][s], q) for s, q in t['storms'].items()])); M = {s: dict(zip(q['roads'], V[s].tolist())) for s, q in t['storms'].items()}
        sc = lambda M: ' / '.join(f'{100 * float(np.divide(*F.total(F.score(M, t, **k)))):.1f}' for k in KINDS.values()); print(('read on the building storms', 'read on the official ones')[i], c, 'trees', sc(M), 'weights', sc(R.ranked(w, A[i], t)), flush=True)
    X.tell(g, T, 'trees minus weights')


if __name__ == '__main__': main()
