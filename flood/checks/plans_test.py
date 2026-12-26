"""The towns' own lists of roads that flood, against both models on the same 10-year storm. truth/RULE_PLANS.md. python -m flood.checks.plans_test <results folder> [sealed "<reason>"]"""
import csv, glob, sys, numpy as np
from flood import rank as R, score as F

KINDS = {'all': {}, 'traffic': dict(groups=F.traffic_groups()), 'length': dict(length=F.lengths())}
sc = lambda M, t: {k: F.score(M, t, **o) for k, o in KINDS.items()}
show = lambda H: ' / '.join(f'{100 * float(np.divide(*F.total(h))):.1f}' for h in H.values())


def new(folder):
    """a road on the edge of two basins takes the larger value"""
    v = {}
    for f in sorted(glob.glob(f'{folder}/0*.npz')):
        z = np.load(f); a, b = (next(z[k] for k in z.files if k.endswith(e)) for e in ('_road', '_value'))
        for r, x in zip(a.tolist(), b.tolist()): v[r] = max(v.get(r, -1.), x)
    return v


def old(path='docs/proto/design/roads_10yr.csv'): return {int(r['segment']): round(float(r['p_close']), 3) * 1e4 + min(float(r['peak_depth_m']), 9.99) / 10 for r in csv.DictReader(open(path))}


def ready(name, N, why=None):
    """Roads the new model did not compute (outside the lidar) leave the list for every model."""
    t = F.truth(name, why); gone = 0
    for s, X in list(t['storms'].items()):
        X['roads'] = [r for r in X['roads'] if r in N]; on = set(X['roads']); n = len(X['sites']); X['sites'] = [dict(x, roads=q) for x in X['sites'] if (q := [r for r in x['roads'] if r in on])]; gone += n - len(X['sites'])
        if not X['sites']: del t['storms'][s]
    print(name, len(t['storms']), 'towns', sum(len(X['sites']) for X in t['storms'].values()), 'spots;', gone, 'outside the new model'); return t


def fitted(t, A, fit_on=None):
    """ranking and chances: weights from the other towns, or from another list"""
    M, G = {}, {}
    if fit_on: c = R.fit(*fit_on)
    for s, X in t['storms'].items():
        if not fit_on: rest = {k: v for k, v in t['storms'].items() if k != s}; c = R.fit(dict(t, storms=rest), {k: A[k] for k in rest})
        M[s] = dict(zip(X['roads'], (A[s] @ c).tolist())); G[s] = R.chances(c, A[s], X)
    return M, G


def lists(t, N, O):
    all_ = lambda v: {s: {r: v.get(r, 0.) for r in X['roads']} for s, X in t['storms'].items()}; n, o, m = all_(N), all_(O), F.load_model('simple_map', t); return {'FACTS': [], 'FACTS + NEW': [n], 'FACTS + OLD': [o], 'FACTS + BOTH': [n, o], 'FACTS + MAP': [m]}, n, o


def main(folder, sealed=False, why=None):
    N, O = new(folder), old(); t = ready('plans_open', N); W, n, o = lists(t, N, O); A = {k: R.features(t, w) for k, w in W.items()}; base = (t, A)
    if sealed: t = ready('plans_sealed', N, why); W, n, o = lists(t, N, O); A = {k: R.features(t, w) for k, w in W.items()}
    print('looks at this list so far:', F.look('first version, 10-year storm', t)); both = {s: dict(zip(X['roads'], np.max([R.place(n[s], X), R.place(o[s], X)], 0).tolist())) for s, X in t['storms'].items()}
    print('all roads / similar traffic / by length'); chance = np.mean([1 - .97 ** len(x['roads']) for X in t['storms'].values() for x in X['sites']]); print(f'{"chance":16s} {100 * chance:.1f}')
    for k, M in {'new model': n, 'old model': o, 'both': both, **{b: F.load_model(b, t) for b in ('length', 'traffic', 'length_traffic', 'simple_map')}}.items():
        print(f'{k:16s} {show(sc(M, t)):22s} at a crossing street {show({a: F.score(M, t, who="crossing", **q) for a, q in KINDS.items()})}')
    H, G = {}, {}
    for k in A: M, G[k] = fitted(t, A[k], (base[0], base[1][k]) if sealed else None); H[k] = sc(M, t); print(f'{k:16s} {show(H[k]):22s} weights {np.round(R.fit(base[0], base[1][k]), 2)}')
    for k in list(A)[1:]:
        d = {s: G[k][s] - G['FACTS'][s] for s in t['storms']}; lo, hi = F.interval(d); V = {q: F.verdict(H[k][q], H['FACTS'][q]) for q in KINDS}; fair = [V['traffic'], V['length']]
        ok = lo > 0 and any(v[2] > 0 for v in fair) and all(v[1] >= 0 for v in fair)
        print(f'{k:13s} against FACTS: gain per spot {np.concatenate(list(d.values())).mean():+.3f} ({lo / 100:+.3f} to {hi / 100:+.3f}); ' + '; '.join(f'{q} {v[1]:+.1f} ({v[2]:+.1f} to {v[3]:+.1f})' for q, v in V.items()) + ('  ADDS SOMETHING' if ok else '  not shown'))
        big = max(d, key=lambda s: len(d[s])); e = {s: x for s, x in d.items() if s != big}; lo, hi = F.interval(e); print(f'{"":13s} without {big} ({len(d[big])} spots): gain per spot {np.concatenate(list(e.values())).mean():+.3f} ({lo / 100:+.3f} to {hi / 100:+.3f})')


if __name__ == '__main__': main(sys.argv[1], len(sys.argv) > 2 and sys.argv[2] == 'sealed', sys.argv[3] if len(sys.argv) > 3 else None)
