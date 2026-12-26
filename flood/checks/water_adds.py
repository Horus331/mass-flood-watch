"""Does the water add anything to length and cars? rules/second.md. python -m flood.checks.water_adds <folder with aug2021> [<folder with sep2023>]"""
import sys, numpy as np
from flood import rank as R, score as F
from flood.checks.flow_score import load
from flood.checks.road_test import whole

KINDS = {'all': {}, 'traffic': dict(groups=F.traffic_groups()), 'length': dict(length=F.lengths())}
show = lambda M, t: ' / '.join(f'{100 * float(np.divide(*F.total(F.score(M, t, **k)))):.1f}' for k in KINDS.values())


def lists(folders, t):
    L = [load(f, t) for f in folders]; N = {s: max((M[s] for M in L), key=lambda m: sum(v >= 0 for v in m.values())) for s in t['storms']}; O = F.load_model('old_model', t); return {'FACTS': [], 'FACTS + NEW': [N], 'FACTS + BOTH': [N, O]}


def main(folders):
    t = F.truth('tuning'); W = lists(folders, t); one = lambda s: dict(t, storms={s: t['storms'][s]}); G = {}
    for a, b in (('aug2021', 'sep2023'), ('sep2023', 'aug2021')):
        for n, w in W.items(): A = R.features(t, w); c = R.fit(one(a), {a: A[a]}); G[n, b] = R.chances(c, A[b], t['storms'][b]); print(f'fitted {a}, read {b}: {n:13s} {show(R.ranked(c, A, one(b)), one(b)):20s} weights {np.round(c, 2)} gain per report {np.mean(G[n, b] - G["FACTS", b]):+.3f}')
    for n in ('traffic', 'length', 'length_traffic', 'old_model'): print(f'{n:15s}', {s: show({s: F.load_model(n, t)[s]}, one(s)) for s in t['storms']})
    for n, w in W.items(): A = R.features(t, w); print('fitted on both', n, np.round(R.fit(t, A), 3))


def open_look(folders, folder, way='FACTS + BOTH'):
    """The one look at the open spots: fitted on both building storms, read here."""
    b, t = F.truth('tuning'), F.truth('open'); whole(folder); print('looks at these spots so far:', F.look('second version: ' + way + ' against FACTS', t)); B, L = lists(folders, b), {'FACTS': [], 'FACTS + BOTH': [load(folder, t), F.load_model('old_model', t)], 'FACTS + NEW': [load(folder, t)]}; H, G = {}, {}
    for n in ('FACTS', way):
        c = R.fit(b, R.features(b, B[n])); A = R.features(t, L[n]); G[n] = {s: R.chances(c, A[s], X) for s, X in t['storms'].items()}; M = R.ranked(c, A, t); H[n] = {k: F.score(M, t, **o) for k, o in KINDS.items()}; print(f'{n:15s} {show(M, t)}')
    for n in ('traffic', 'length', 'length_traffic', 'old_model'): print(f'{n:15s} {show(F.load_model(n, t), t)}')
    print('new model alone', show(L['FACTS + NEW'][0], t)); print({k: tuple(v if isinstance(v, str) else round(float(v), 1) for v in F.verdict(H[way][k], H['FACTS'][k])) for k in KINDS})
    d = {s: G[way][s] - G['FACTS'][s] for s in t['storms']}; lo, hi = F.interval(d); print(f'gain in log chance per report {np.concatenate(list(d.values())).mean():+.3f} ({lo / 100:+.3f} to {hi / 100:+.3f})')


if __name__ == '__main__': open_look(sys.argv[2].split(','), sys.argv[3]) if sys.argv[1] == 'open' else main(sys.argv[1:])
