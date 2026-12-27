"""How fine must the water be? rules/finest.md. python -m flood.checks.finest <folder of the laser zips> <leominster|worcester> <squares in m: 20, 2, 1 or 0.5>  runs one; with only the folder it reads all runs."""
import sys, zipfile, time, numpy as np
from pathlib import Path
from pyproj import Transformer
from flood import water
from flood.truth.plans import P, points

AT = {'leominster': (272954, 4710813), 'worcester': (268880, 4681589)}; HALF, RIM, RAIN = 400, 30, 40.


def ground(folder, name):
    """800 x 800 m of the laser map at half a metre, row 0 = north, holes filled from the nearest height"""
    import rasterio; from rasterio.windows import from_bounds; from scipy.ndimage import distance_transform_edt
    x, y = AT[name]; Z = np.full((HALF * 4, HALF * 4), np.nan, 'f4')
    for f in Path(folder).glob('be_*.zip'):
        with zipfile.ZipFile(f) as q, rasterio.MemoryFile(q.read(f.stem + '.tif')) as m, m.open() as r:
            b = r.bounds; w = max(b.left, x - HALF), max(b.bottom, y - HALF), min(b.right, x + HALF), min(b.top, y + HALF)
            if w[0] >= w[2] or w[1] >= w[3]: continue
            A = r.read(1, window=from_bounds(*w, r.transform)).astype('f4'); A[(A < -100) | (A > 650)] = np.nan; i, j = round((y + HALF - w[3]) * 2), round((w[0] - x + HALF) * 2); Z[i:i + A.shape[0], j:j + A.shape[1]] = np.where(np.isnan(A), Z[i:i + A.shape[0], j:j + A.shape[1]], A)
    gone = np.isnan(Z); print('no height', gone.mean().round(4)); i = distance_transform_edt(gone, return_distances=False, return_indices=True); return Z[tuple(i)]


def shrink(Z, k): n = len(Z) // k; return Z.reshape(n, k, n, k).mean((1, 3))


def one(folder, name, dx):
    t = time.time(); Z = ground(folder, name); k, res = (10, 2.) if dx == 20 else (1, dx); z = shrink(Z, round(res * 2)); g = water.prepare(z, k=k, res=res, rough=.06); n = g['s'].shape[0]; r = np.zeros((2, n, n), 'f4'); r[0] = RAIN; o = water.run(g, r, 2); d = np.maximum(np.kron(o['top'], np.ones((k, k))) - z, 0)
    np.save(Path(folder) / f'{name}_{dx}.npy', d.astype('f4')); print(name, dx, 'squares', n, 'steps', o.get('steps'), f'{time.time() - t:.0f} s; share over 15 cm {(d > .15).mean():.4f}')


def wet(folder, name, dx, up=.15):
    """per road: the points (every 5 m) under more than 15 cm, deepest water within 4 m"""
    from scipy.ndimage import maximum_filter
    d = np.load(Path(folder) / f'{name}_{dx}.npy'); s = 2 * HALF / len(d); w = int(round(4 / s)); d = maximum_filter(d, 2 * w + 1); x, y = AT[name]; T = Transformer.from_crs(26986, 6348, always_xy=True); out = {}
    for i in range(len(P['road'])):
        a = points(i)
        if np.hypot(*(a[0] - ORIGIN[name])) > 5000: continue
        L = np.r_[0, np.hypot(*np.diff(a, axis=0).T).cumsum()]; q = np.arange(0, L[-1], 5.); u, v = T.transform(np.interp(q, L, a[:, 0]), np.interp(q, L, a[:, 1])); r, c = y + HALF - v, u - x + HALF; m = (r > RIM) & (c > RIM) & (r < 2 * HALF - RIM) & (c < 2 * HALF - RIM)
        if m.sum() >= 10: out[i] = d[(r[m] / s).astype(int), (c[m] / s).astype(int)] > up
    return out


ORIGIN = {k: Transformer.from_crs(6348, 26986, always_xy=True).transform(*v) for k, v in AT.items()}


def read(folder):
    from scipy.stats import spearmanr
    for name in AT:
        W = {dx: wet(folder, name, dx) for dx in (20, 2, 1, .5) if (Path(folder) / f'{name}_{dx}.npy').exists()}; b = W[.5]; full = np.concatenate(list(b.values())); print(name, len(b), 'roads,', len(full), 'points, wet at half a metre', full.mean().round(3))
        for dx in W:
            a = np.concatenate([W[dx][i] for i in b]); m = [W[dx][i].sum() for i in b]; print(f'  {dx:>4} m: order {spearmanr(m, [v.sum() for v in b.values()])[0]:.2f}, found {(a & full).sum() / max(full.sum(), 1):.2f}, false {(a & ~full).sum() / max(a.sum(), 1):.2f}')


if __name__ == '__main__': read(sys.argv[1]) if len(sys.argv) == 2 else one(sys.argv[1], sys.argv[2], float(sys.argv[3]) if '.' in sys.argv[3] else int(sys.argv[3]))
