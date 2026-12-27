"""Do 1 m squares around the first roads add to the list? rules/finest.md, "The trial on the building storms". python -m flood.checks.fine_test <folder with fine_*.npz>   |   ... rehearse   (random fine water)"""
import json, sys, numpy as np
from scipy.stats import rankdata
from flood import core, rank as R, score as F
from flood.checks.facts import gains
from flood.checks.road_test import KINDS
from flood.checks.second_look import BASE, water


def metres(folder, over=.15):
    """{storm: {road: metres under water on fine squares}}. A road point read in two basins counts in both, each has its own part of the road."""
    J = json.loads((core.HERE / 'experiments/fine_streets.json').read_text())['jobs']; out = {}
    for i, (b, s, roads, _) in enumerate(J):
        z = np.load(f'{folder}/{b}_{s}_{i}.npz'); r, d = z['road'], z['mm'] / 1000.; M = out.setdefault(s, {}); n = np.bincount(r, minlength=1) * 0; k = np.bincount(r[d > over], minlength=len(n)); want = set(roads)
        for q in np.unique(r): M.setdefault(int(q), [0., False]); M[int(q)][0] += 2. * k[q]; M[int(q)][1] |= int(q) in want
    return {s: {q: v for q, (v, chosen) in M.items() if chosen} for s, M in out.items()}


def main(folder, seed=4, quiet=False):
    W = water(BASE); t = F.truth('tuning'); g = np.random.default_rng(seed); S = list(t['storms']); one = [dict(t, storms={s: t['storms'][s]}) for s in S]; T = [(x, None) for x in one]
    fine = {s: {r: float(g.random()) for r in sorted(t['storms'][s]['roads'], key=lambda r: -W[s].get(r, -1))[:round(.1 * len(t['storms'][s]['roads']))]} for s in S} if folder == 'rehearse' else metres(folder); list_ = {}
    for s in S:      # among the roads with fine water: its place there, minus the middle one's, so that being chosen counts nothing; 0 for all others
        X = t['storms'][s]; K = [r for r in X['roads'] if r in fine[s]]; q = -np.log(rankdata([-fine[s][r] for r in K]) / len(K)); list_[s] = dict(zip(K, q - q.mean())); print(s, len(K), 'roads with fine water,', sum(any(r in fine[s] for r in x['roads']) for x in X['sites']), 'of', len(X['sites']), 'spots among them')
    base = [[{s: np.array([v for v in R.second(s, W[s], x['storms'][s]['roads']).values()]) for s in x['storms']} for x in one]]; new = [{s: np.array([list_[s].get(r, 0.) for r in x['storms'][s]['roads']]) for s in x['storms']} for x in one]
    d = gains(T, base, base + [new]); k = np.random.default_rng(2); b = [np.concatenate([v[k.integers(len(v), size=len(v))] for v in d]).mean() for _ in range(5000)]; lo, hi = np.percentile(b, [2.5, 97.5]); ok = d[0].mean() > 0 and d[1].mean() > 0 and lo > 0
    if quiet: return ok
    print(f'gain per report: {S[0]} {d[0].mean():+.3f}, {S[1]} {d[1].mean():+.3f}, together {np.concatenate(d).mean():+.3f} ({lo:+.3f} to {hi:+.3f})', 'GOES IN' if ok else 'stays out')
    show = lambda M, x: ' / '.join(f'{100 * float(np.divide(*F.total(F.score(M, x, **o)))):.1f}' for o in KINDS.values())
    for i in (0, 1):
        for n, K in (('without', base), ('with', base + [new])): P, O = ({s: np.stack([f[j][s] for f in K], 1) for s in one[j]['storms']} for j in (i, 1 - i)); w = R.fit(one[1 - i], O); print(f'{S[i]} {n:8s} {show(R.ranked(w, P, one[i]), one[i])}  weights {np.round(w, 2)}')
        print(f'{S[i]} big run alone {show(W, one[i])}')


if __name__ == '__main__':
    main(sys.argv[1])
    if sys.argv[1] == 'rehearse':
        import contextlib, io
        with contextlib.redirect_stdout(io.StringIO()): n = sum(main('rehearse', i, True) for i in range(100, 130))
        print(n, 'of 30 random waters go in')
