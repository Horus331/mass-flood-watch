"""Can a stored fine map, moved by the town run, stand in for a fine run of its own? (rules/everywhere.md, 1 January 2027, 14:28Z)  python -m flood.checks.stored_map <basin> <stored storm> <live storm> [3m] [folder]
Files of everywhere.py small: top and top20 (codes) hold the deepest water of the fine run and of the town run on the same squares, so the town's levels differ by top20 where both are wet."""
import json, sys
import numpy as np
from flood import core
from flood.site import pack

CM = np.asarray(pack.CM, float)


def moved(stored, live20):
    """Fine depth of the stored storm moved by the difference of the two town runs, cm."""
    a, b = CM[stored['top20']], CM[live20]; top = CM[stored['top']]; both = (a > 0) & (b > 0); return np.where(b <= 0, np.where(a > 0, 0, np.where(top < 15, top, 0)), np.where(both, np.maximum(top + b - a, 0), np.maximum(top, b)))


def main(basin, stored, live, res='3m', folder='results/everywhere'):
    A, B = (np.load(core.HERE / folder / f'{basin}_{s}_{res}.npz') for s in (stored, live)); assert str(A['about'])[:1] == '{' and A['top'].shape == B['top'].shape; P = moved(A, B['top20']); ok = ~B['dry']; a = json.loads(str(B['about'])); xy = B['xy']; i, j = ((xy[:, 1] - a['y0']) / a['res']).astype(int), ((xy[:, 0] - a['x0']) / a['res']).astype(int); T = CM[B['top']]; W = CM[B['top20']]; out = {}
    near = lambda M: np.max([M[np.clip(i + y, 0, M.shape[0] - 1), np.clip(j + x, 0, M.shape[1] - 1)] for y in (-1, 0, 1) for x in (-1, 0, 1)], 0)
    for name, f in (('squares', lambda M: M[ok]), ('road points', near)):
        for c in (15, 30):
            t = f(T) >= c
            for w, M in (('stored map moved', P), ('town run', W)): p = f(M) >= c; out[f'{name}, {c} cm, {w}'] = v = dict(found=float((t & p).sum() / max(t.sum(), 1)), false=float((p & ~t).sum() / max(p.sum(), 1))); print(f'{name:11s} {c} cm  {w:17s} found {v["found"]:.2f}  false {v["false"]:.2f}')
        t, w, p = f(T) >= 15, f(W) >= 15, f(P) >= 15; only = t & ~w; out[f'{name}, what the town run misses'] = float((only & p).sum() / max(only.sum(), 1)); print(f'{name:11s} of what the town run misses at 15 cm the stored map finds {out[f"{name}, what the town run misses"]:.2f} ({only.sum()})')
    return out


if __name__ == '__main__': main(*sys.argv[1:])
