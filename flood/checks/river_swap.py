"""How much of the frozen ranking hangs on river levels, rules/sealed.md "Look now or wait". Two runs of the same open storms, one with the braked rivers and one with the repaired ones; same weights, same other facts.
python -m flood.checks.river_swap <old run> <new run>            the lists only, no report is read
python -m flood.checks.river_swap <old run> <new run> scores     also the open spots, one look for each run"""
import sys, numpy as np
from flood import core, rank as R, score as F
from flood.checks.road_test import KINDS, whole
from flood.checks.sealed_look import PATHS, answers, diff, lists, table, without
from flood.checks.second_look import BASE, water


def top(v, roads, groups=None, length=None):
    """the roads in the top 3 %, cut the same way as score.hits"""
    a = np.array([v[r] for r in roads]); G = np.array([groups.get(r, 0) for r in roads]) if groups else np.zeros(len(roads), int); out = set(); o = np.lexsort((np.arange(len(a)), -a))
    for g in np.unique(G):
        q = o[G[o] == g]; far = np.cumsum([length[roads[i]] for i in q]) if length else None; out |= {roads[i] for i in q[:max(1, int((far <= F.SHARE * far[-1]).sum()) if length else round(F.SHARE * len(q)))]}
    return out


def kept(t, A, B):
    """per storm, the share of the first run's list that is on the second run's list too"""
    return {k: np.array([len((p := top(A[s], X['roads'], **o)) & top(B[s], X['roads'], **o)) / len(p) for s, X in t['storms'].items()]) for k, o in KINDS.items()}


def main(old, new, scores=None):
    [whole(f) for f in (old, new)]; t = without(F.truth('open'), PATHS); W = [water([f]) for f in (old, new)]; D = water(BASE)['design10']; L = [lists(t, w, D) for w in W]; ok = []
    for n in ('A ranking with water', 'a the same, new model only', 'C water alone'):
        for k, v in kept(t, L[0][n], L[1][n]).items(): print(f'{n:30s}{k:18s} kept {100 * v.mean():5.1f} % of the list, worst storm {100 * v.min():5.1f} %'); ok += [v.mean()] if n[0] == 'A' else []
    print('MARK: 90 % or more of list A kept on all three scores:', 'MET' if min(ok) >= .9 else 'NOT MET')
    if not scores: return
    g = []
    for f, w in zip((old, new), W): print('\nlooks at these spots so far:', F.look(f'river swap: {f}', t)); A, H, _ = table(t, w, D, f); answers(t, A, H); answers(t, A, H, 'a the same, new model only'); g.append(({s: R.chances(np.ones(1), np.array([[A['A ranking with water'][s][r]] for r in X['roads']]), X) for s, X in t['storms'].items()}, H))
    d = [round(x / 100, 3) for x in diff(g[1][0], g[0][0])]; print('\nrepaired minus braked, log chance per report', d); [print(f'repaired minus braked, {n[0]}, {k}', diff(g[1][1][n][k], g[0][1][n][k])) for n in ('A ranking with water', 'a the same, new model only', 'C water alone') for k in KINDS]


if __name__ == '__main__': main(*sys.argv[1:])
