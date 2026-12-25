"""Score the moving water once, by flood/rules/flow.md. python -m flood.checks.flow_score flood/results/flow"""
import glob, sys, numpy as np
from flood import score as F


def load(folder, t):
    M = {s: {r: -1. for r in X['roads']} for s, X in t['storms'].items()}; n = 0
    for f in glob.glob(folder + '/0*.npz'):
        z = np.load(f)
        for s in M:
            if s + '_road' in z:
                for r, d in zip(z[s + '_road'].tolist(), z[s + '_value'].tolist()):
                    if np.isfinite(d) and r in M[s]: M[s][r] = max(M[s][r], d); n += 1
    w = sum(len(X['roads']) for X in t['storms'].values()); print(f'{n} of {w} road-storms have a depth'); return M


if __name__ == '__main__':
    t = F.truth('open'); M = load(sys.argv[1], t); old = F.load_model('old_model', t); print(F.report('A1 moving water', t, M, old)); a = np.array([d for m in M.values() for d in m.values()]); print('roads over 15 cm', round(100 * float((a > .15).mean()), 1), '%, over 30 cm', round(100 * float((a > .3).mean()), 1), '%')
    rk = lambda v: dict(zip(v, np.argsort(np.argsort(list(v.values()))) / len(v))); mix = {s: {r: (a[r] + c[r]) / 2 for r in a} for s in M for a, c in [(rk(M[s]), rk({r: old[s][r] for r in M[s]}))]}; print(F.report('average of A1 and old', t, mix, old))
