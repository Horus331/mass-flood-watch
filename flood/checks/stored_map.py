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


def rain3(basin, storm):
    """Most rain in three hours on end over the basin, mm."""
    import shapely; from shapely.geometry import shape; from flood import places
    z = np.load(core.HERE / f'data/storms/{storm}.npz'); g = shape(places.place(basin)[0]); la, lo = z['lat'], z['lon']; X, Y = np.meshgrid(lo, la) if lo.ndim == 1 else (lo, la); m = shapely.contains_xy(g, X, Y); q = z['rain'][:, m].mean(1) / 100; return float(np.convolve(q, np.ones(3), 'valid').max())


def ladder(maps, rains, now, live20):
    """Two or three stored maps, read between them by the rain of the storm; beyond the last one the last one is used as it is. Where the town run is wet live and in both maps, its level still moves the water."""
    k = np.argsort(rains); maps, rains = [maps[i] for i in k], [rains[i] for i in k]; j = int(np.clip(np.searchsorted(rains, now), 1, len(maps) - 1)); w = float(np.clip((now - rains[j - 1]) / (rains[j] - rains[j - 1]), 0, 1)); mix = lambda n: CM[maps[j - 1][n]] * (1 - w) + CM[maps[j][n]] * w; top, t20, b = mix('top'), mix('top20'), CM[live20]; wet = (b > 0) & (CM[maps[j - 1]['top20']] > 0) & (CM[maps[j]['top20']] > 0); return np.where(wet, np.maximum(top + b - t20, 0), np.maximum(top, np.where(b > 0, b, 0))), w


def main(basin, stored, live, res='3m', folder='results/everywhere'):
    """stored: one storm, or several with commas (then the ladder is tried beside the one map, the last named)"""
    names = stored.split(','); stored = names[-1]
    A, B = (np.load(core.HERE / folder / f'{basin}_{s}_{res}.npz') for s in (stored, live)); assert str(A['about'])[:1] == '{' and A['top'].shape == B['top'].shape; P = moved(A, B['top20']); ways = [('stored map moved', P)]
    if len(names) > 1: Q, w = ladder([np.load(core.HERE / folder / f'{basin}_{s}_{res}.npz') for s in names], [rain3(basin, s) for s in names], rain3(basin, live), B['top20']); ways.append(('ladder by rain', Q)); print('worst 3 hours, mm:', {s: round(rain3(basin, s), 1) for s in (*names, live)}, 'weight of the upper map', round(w, 2))
    ways.append(('town run', CM[B['top20']])); ok = ~B['dry']; a = json.loads(str(B['about'])); xy = B['xy']; i, j = ((xy[:, 1] - a['y0']) / a['res']).astype(int), ((xy[:, 0] - a['x0']) / a['res']).astype(int); T = CM[B['top']]; W = CM[B['top20']]; out = {}
    near = lambda M: np.max([M[np.clip(i + y, 0, M.shape[0] - 1), np.clip(j + x, 0, M.shape[1] - 1)] for y in (-1, 0, 1) for x in (-1, 0, 1)], 0)
    for name, f in (('squares', lambda M: M[ok]), ('road points', near)):
        for c in (15, 30):
            t = f(T) >= c
            for w, M in ways: p = f(M) >= c; out[f'{name}, {c} cm, {w}'] = v = dict(found=float((t & p).sum() / max(t.sum(), 1)), false=float((p & ~t).sum() / max(p.sum(), 1))); print(f'{name:11s} {c} cm  {w:17s} found {v["found"]:.2f}  false {v["false"]:.2f}')
        t = f(T) >= 15; only = t & ~(f(W) >= 15)
        for w, M in ways[:-1]: out[f'{name}, missed by the town run, {w}'] = v = float((only & (f(M) >= 15)).sum() / max(only.sum(), 1)); print(f'{name:11s} of the {only.sum()} that the town run misses at 15 cm, {w} finds {v:.2f}')
    r = B['road']; shut = lambda M: {k for k, n in zip(*np.unique(r[near(M) >= 30], return_counts=True)) if n >= 3}; true = shut(T)
    for w, M in ways: q = shut(M); out[f'closed, {w}'] = dict(closed=len(q), right=len(q & true), false=len(q - true)); print(f'closed roads, {w}: {len(q)}, right {len(q & true)} of {len(true)}, false {len(q - true)}')
    return out


if __name__ == '__main__': main(*sys.argv[1:])
