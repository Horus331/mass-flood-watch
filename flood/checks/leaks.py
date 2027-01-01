"""How much of a basin's water leaves it far from its real way out (rules/when.md, 1 January 2027)? The real way out: the lowest ground on the border with the basin below.
python -m flood.checks.leaks take <folder> <storm> <out.npz>      every square of the rim and what leaves there, from the hour files of a run
python -m flood.checks.leaks read <out.npz> [share, .1] [km, 1]"""
import re, sys
from pathlib import Path
import numpy as np


def rim_of(f):
    """One hour file -> [rim square]: x, y, lowest ground, m3 that left there. A square of the rim that lets water out takes in more than it keeps."""
    z = np.load(f); e, n = z['east'].astype(float), z['north'].astype(float); low = z['low']; on = np.isfinite(low); p = np.pad(on, 1); inside = p[:-2, 1:-1] & p[2:, 1:-1] & p[1:-1, :-2] & p[1:-1, 2:]; rim = on & ~inside
    come = -e - n; come[:, :, 1:] += e[:, :, :-1]; come[:, 1:] += n[:, :-1]; r, c = np.nonzero(rim); out = come[:, r, c].sum(0) * 3600 - (z['depth'][-1, r, c].astype(float) - z['depth'][0, r, c]) * 4; x, y = z['box'][:2]; return np.stack([x + c * 20 + 10, y + r * 20 + 10, low[r, c], out], 1)


def take(folder, storm, out):
    Q = {}
    for f in sorted(Path(folder).rglob(f'hours_*_{storm}.npz')): Q[re.search(r'hours_(\d+)_', f.name)[1]] = rim_of(f).astype('f8')
    Path(out).parent.mkdir(parents=True, exist_ok=True); np.savez_compressed(out, **Q); print(len(Q), 'basins')


def read(file, share=.1, km=1.):
    import shapely; from shapely.geometry import shape; from shapely.ops import transform; from pyproj import Transformer; from flood import places
    to = Transformer.from_crs(4326, 26919, always_xy=True).transform; Q = np.load(file); S = {b: transform(to, shape(places.place(b)[0]).buffer(0)) for b in places._down() if b in places.names()}; res = []
    for b in Q.files:
        x, y, low, v = Q[b].T; d = places._down().get(b); by = shapely.distance(S[d], shapely.points(x, y)) < 60 if d in S else np.ones(len(x), bool); by = by if by.any() else np.ones(len(x), bool); i = np.flatnonzero(by)[low[by].argmin()]; out = np.maximum(v, 0); far = np.hypot(x - x[i], y - y[i]) > km * 1000; a = out[far].sum() / max(out.sum(), 1); w = np.argsort(-np.where(far, out, 0))[:400]; w = w[out[w] > 0]; P = shapely.points(x[w], y[w]); near = {n: float(out[w][shapely.distance(S[n], P) < 60].sum()) for n in S if n != b}; n = max(near, key=near.get) if near and max(near.values()) > 0 else None
        res.append((a, b, d, n, out.sum() / 1e6, out[far].sum() / 1e6, x[w[0]] if len(w) else 0, y[w[0]] if len(w) else 0))
    for a, b, d, n, t, f, x, y in sorted(res, reverse=True): print(f'{b} -> {d}: {t:6.2f} million m3 leave, {f:6.2f} ({a:4.0%}) more than {km:g} km from the way out, most of it into {n or "nothing of ours"}, largest at {x:.0f} {y:.0f}', '<<' if a >= share else '')
    print(sum(r[0] >= share for r in res), 'of', len(res), 'basins at', f'{share:.0%} or more'); return res


if __name__ == '__main__': take(*sys.argv[2:5]) if sys.argv[1] == 'take' else read(sys.argv[2], *map(float, sys.argv[3:5]))
