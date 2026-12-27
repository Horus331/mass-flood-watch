"""Score the moving water once, by flood/rules/flow.md. python -m flood.checks.flow_score flood/results/flow"""
import glob, sys, numpy as np
from flood import score as F


def by_road(folder):
    """{storm: {road: number}} from the files of every basin in one folder, or in several with commas. A road in two basins gets the sum of its parts; the same basin run twice (as the land above two jobs) counts once."""
    B = {}
    for f in sorted(q for d in folder.split(',') for q in glob.glob(d + '/0*.npz')):
        z = np.load(f); basin = f.split('/')[-1][:12]
        for k in z.files:
            if not k.endswith('_road'): continue
            s = k[:-5]; at = B.setdefault(s, {})
            for r, d in zip(z[k].tolist(), z[s + '_value'].tolist()):
                if np.isfinite(d): q = at.setdefault(r, {}); q[basin] = max(q.get(basin, 0.), d)
    return {s: {r: sum(q.values()) for r, q in at.items()} for s, at in B.items()}


def load(folder, t):
    B = by_road(folder); M = {s: {r: B.get(s, {}).get(r, -1.) for r in X['roads']} for s, X in t['storms'].items()}; n = sum(v >= 0 for m in M.values() for v in m.values())
    w = sum(len(X['roads']) for X in t['storms'].values()); print(f'{n} of {w} road-storms have a depth'); return M


if __name__ == '__main__':
    t = F.truth('open'); M = load(sys.argv[1], t); old = F.load_model('old_model', t); print(F.report('A1 moving water', t, M, old)); a = np.array([d for m in M.values() for d in m.values()]); print('roads over 15 cm', round(100 * float((a > .15).mean()), 1), '%, over 30 cm', round(100 * float((a > .3).mean()), 1), '%')
    rk = lambda v: dict(zip(v, np.argsort(np.argsort(list(v.values()))) / len(v))); mix = {s: {r: (a[r] + c[r]) / 2 for r in a} for s in M for a, c in [(rk(M[s]), rk({r: old[s][r] for r in M[s]}))]}; print(F.report('average of A1 and old', t, mix, old))
