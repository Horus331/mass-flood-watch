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


def rain3(storm, x, y):
    """Most rain in three hours on end at these places (UTM 19N), mm, read between the middles of the rain cells."""
    from pyproj import Transformer; from scipy.interpolate import RegularGridInterpolator
    z = np.load(core.HERE / f'data/storms/{storm}.npz'); q = z['rain'] / 100.; top = np.max([q[k] + q[k + 1] + q[k + 2] for k in range(len(q) - 2)], 0); lon, lat = Transformer.from_crs(26919, 4326, always_xy=True).transform(x, y)
    return RegularGridInterpolator((z['lat'], z['lon']), top, bounds_error=False, fill_value=None)(np.stack([lat, lon], -1)).astype('f4')


def ladder(maps, rains, now, live20):
    """Stored maps read between them by rain. maps: [(fine depth, town run), ...] in cm, from little to much rain; rains: the rain of each at every square; now: the rain of today there. Under the first map lies dry ground at no rain at all; over the last one the last is used as it is. Where the town run is wet live and in both maps, its level still moves the water."""
    dry = np.zeros_like(maps[0][0]); maps, rains = [(dry, dry), *maps], [np.zeros_like(now), *rains]; top, t20, wet = dry.copy(), dry.copy(), live20 > 0
    for k in range(1, len(maps)):
        here = (now > rains[k - 1]) | (k == 1); w = np.clip((now - rains[k - 1]) / np.maximum(rains[k] - rains[k - 1], 1e-6), 0, 1); mix = lambda n: maps[k - 1][n] * (1 - w) + maps[k][n] * w; top, t20 = np.where(here, mix(0), top), np.where(here, mix(1), t20); wet = np.where(here, (live20 > 0) & (maps[k][1] > 0) & ((maps[k - 1][1] > 0) | (k == 1)), wet)
    return np.where(wet, np.maximum(top + live20 - t20, 0), np.maximum(top, live20))


def on_road(M, R, a, run=None):
    """Water on the road points from a map of depths (cm), by the rule of the page (everywhere.on_roads): beside the point, never deeper than the water there nor than its level stands above the road."""
    i, j = (((R['xy'][:, n] - a[o]) / a['res']).astype(int) for n, o in ((1, 'y0'), (0, 'x0'))); C = np.zeros(len(i)); k = 0
    for y in (-1, 0, 1):
        for x in (-1, 0, 1): t = M[i + y, j + x]; r = R['rise'][:, k].astype(float); k += 1; C = np.where((r < 32767) & (t > 1.5), np.maximum(C, np.minimum(t, t + r)), C)
    return C if run is None else np.maximum(C, run)


def main(basin, stored, live, res='3m', folder='results/everywhere'):
    """stored: one storm, or several with commas from little to much rain (then the ladder is tried beside the one map, the last named)"""
    names = stored.split(','); Z = {s: np.load(core.HERE / folder / f'{basin}_{s}_{res}.npz') for s in (*names, live)}; A, B = Z[names[-1]], Z[live]; a = json.loads(str(B['about'])); assert all(json.loads(str(z['about']))[k] == a[k] for z in Z.values() for k in ('x0', 'y0', 'res')); T, W = CM[B['top']], CM[B['top20']]; ways = [('stored map moved', moved(A, B['top20']))]; out = {}
    if len(names) > 1:
        h, w = T.shape; n = 33; X, Y = a['x0'] + (np.arange(0, w + n, n)) * a['res'], a['y0'] + (np.arange(0, h + n, n)) * a['res']; full = lambda s: np.repeat(np.repeat(rain3(s, *np.meshgrid(X[:-1] + n * a['res'] / 2, Y[:-1] + n * a['res'] / 2)), n, 0), n, 1)[:h, :w]      # every 99 m
        F = {s: full(s) for s in Z}; print('worst 3 hours in the rectangle, mm (least, middle, most):', {s: [round(float(v), 1) for v in np.percentile(q, (0, 50, 100))] for s, q in F.items()}); ways.append(('ladder by rain', ladder([(CM[Z[s]['top']], CM[Z[s]['top20']]) for s in names], [F[s] for s in names], F[live], W)))
    ways.append(('town run', W)); ok = ~B['dry']; R = np.load(core.HERE / f'results/everywhere_roads/{basin}_{res}.npz'); k = {tuple(v): n for n, v in enumerate(np.round(B['xy'] * 10).astype(int).tolist())}; at = np.array([k[tuple(v)] for v in np.round(R['xy'] * 10).astype(int).tolist()]); cm, cm20 = B['cm'][at].astype(float), B['cm20'][at].astype(float)
    over = np.where(cm20 > on_road(W, R, a) + 4, cm20, 0)      # water of culverts that run over, known from the live town run
    print('the road rule on the fine run itself: within 4 cm at', round(float((np.abs(on_road(T, R, a, over) - cm) <= 4).mean()), 4), 'of the points')
    i, j = (((R['xy'][:, n] - a[o]) / a['res']).astype(int) for n, o in ((1, 'y0'), (0, 'x0'))); near = lambda M: np.max([M[i + y, j + x] for y in (-1, 0, 1) for x in (-1, 0, 1)], 0)
    road = {w: cm20 if w == 'town run' else on_road(M, R, a, over) for w, M in ways}; looks = [('road points', cm, road, cm20)]; looks += [('squares', T[ok], {w: M[ok] for w, M in ways}, W[ok]), ('beside roads', near(T), {w: near(M) for w, M in ways}, near(W))]      # the marks go by the first; the others stand beside it
    for name, true, got, base in looks:
        for c in (15, 30):
            t = true >= c
            for w, p in got.items(): p = p >= c; out[f'{name}, {c} cm, {w}'] = v = dict(found=float((t & p).sum() / max(t.sum(), 1)), false=float((p & ~t).sum() / max(p.sum(), 1)), points=int(t.sum())); print(f'{name:12s} {c} cm  {w:17s} found {v["found"]:.2f}  false {v["false"]:.2f}  ({t.sum()})')
        only = (true >= 15) & ~(base >= 15)
        for w in [w for w in got if w != 'town run']: out[f'{name}, missed by the town run, {w}'] = v = float((only & (got[w] >= 15)).sum() / max(only.sum(), 1)); print(f'{name:12s} of the {only.sum()} that the town run misses at 15 cm, {w} finds {v:.2f}')
    r = R['road']; shut = lambda v: set(np.unique(r[v >= 30]).tolist()); true = shut(cm)
    for w, v in road.items(): q = shut(v); out[f'closed, {w}'] = dict(closed=len(q), right=len(q & true), false=len(q - true)); print(f'closed roads, {w}: {len(q)}, right {len(q & true)} of {len(true)}, false {len(q - true)}')
    return out


if __name__ == '__main__': main(*sys.argv[1:])
