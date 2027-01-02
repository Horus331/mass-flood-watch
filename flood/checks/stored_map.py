"""Can a stored fine map, moved by the town run, stand in for a fine run of its own? (rules/everywhere.md, 1 January 2027, 14:28Z)  python -m flood.checks.stored_map <basin> <stored storm> <live storm> [3m] [folder]
Files of everywhere.py small: top and top20 (codes) hold the deepest water of the fine run and of the town run on the same squares, so the town's levels differ by top20 where both are wet."""
import json, sys
import numpy as np
from flood import core
from flood.site import pack

CM = np.asarray(pack.CM, float); REF = 'design10'      # the one stored map that every ladder is measured against


def moved(stored, live20):
    """Fine depth of the stored storm moved by the difference of the two town runs, cm."""
    a, b = CM[stored['top20']], CM[live20]; top = CM[stored['top']]; both = (a > 0) & (b > 0); return np.where(b <= 0, np.where(a > 0, 0, np.where(top < 15, top, 0)), np.where(both, np.maximum(top + b - a, 0), np.maximum(top, b)))


def most_rain(storm, x, y, hours=3):
    """Most rain in so many hours on end (the whole storm where it is shorter) at these places (UTM 19N), mm, read between the middles of the rain cells."""
    from pyproj import Transformer; from scipy.interpolate import RegularGridInterpolator
    z = np.load(core.HERE / f'data/storms/{storm}.npz'); q = z['rain'] / 100.; c = np.cumsum(np.r_[q[:1] * 0, q], 0); n = min(hours, len(q)); top = (c[n:] - c[:-n]).max(0); lon, lat = Transformer.from_crs(26919, 4326, always_xy=True).transform(x, y)
    return RegularGridInterpolator((z['lat'], z['lon']), top, bounds_error=False, fill_value=None)(np.stack([lat, lon], -1)).astype('f4')


def ladder(maps, rains, now, live20):
    """Stored maps read between them by rain. maps: [(fine depth, town run), ...] in cm, from little to much rain; rains: the rain of each at every square; now: the rain of today there. Under the first map lies dry ground at no rain at all; over the last one the last is used as it is. Where the town run is wet live and in both maps, its level still moves the water."""
    dry = np.zeros_like(maps[0][0]); maps, rains = [(dry, dry), *maps], [np.zeros_like(now), *rains]; top, t20, wet = dry.copy(), dry.copy(), live20 > 0
    for k in range(1, len(maps)):
        here = (now > rains[k - 1]) | (k == 1); w = np.clip((now - rains[k - 1]) / np.maximum(rains[k] - rains[k - 1], 1e-6), 0, 1); mix = lambda n: maps[k - 1][n] * (1 - w) + maps[k][n] * w; top, t20 = np.where(here, mix(0), top), np.where(here, mix(1), t20); wet = np.where(here, (live20 > 0) & (maps[k][1] > 0) & ((maps[k - 1][1] > 0) | (k == 1)), wet)
    return np.where(wet, np.maximum(top + live20 - t20, 0), np.maximum(top, live20))


def stage(maps, live20, other, wide=101):
    """The measure of STAGE (rules/everywhere.md, 17:56Z) as a "rain" for ladder(): each map stands at 0, 1, 2, ..., and today where the live town run's mean depth over 300 m lies between theirs. `other`: the same number from the rain of 24 hours, for where two maps differ by less than 0.5 cm."""
    from scipy.ndimage import uniform_filter
    f = lambda A: uniform_filter(A.astype('f4'), wide, mode='nearest'); M = [0 * live20, *[m[1] for m in maps]]; M = [f(A) for A in M]; L = f(live20); now = np.zeros(L.shape, 'f4')
    for k in range(1, len(M)): d = M[k] - M[k - 1]; now += np.where(d >= .5, np.clip((L - M[k - 1]) / np.maximum(d, .5), 0, 1), np.clip(other - (k - 1), 0, 1))
    return now


def flat(maps, live20, wide=101):
    """Share of the squares where a step of stage() goes by rain: between the two maps that today lies between, under 0.5 cm of difference. Over wet ground only (live town run 1 cm or more over 300 m), since elsewhere it changes nothing."""
    from scipy.ndimage import uniform_filter
    f = lambda A: uniform_filter(A.astype('f4'), wide, mode='nearest'); M = [f(0 * live20), *[f(m[1]) for m in maps]]; L = f(live20); use = np.zeros(L.shape, bool)
    for k in range(1, len(M)): use |= (M[k] - M[k - 1] < .5) & (L >= M[k - 1]) & ((L < M[k]) | (k == len(M) - 1))
    return round(float(use[L >= 1].mean()), 4) if (L >= 1).any() else 0.


def rank(rains, now):
    """Today's rain as a number on the ladder: 0 at no rain, 1 at the rain of the first map, 2 at the second, and so on."""
    R = [0 * now, *rains]; return sum(np.clip((now - R[k - 1]) / np.maximum(R[k] - R[k - 1], 1e-6), 0, 1) for k in range(1, len(R)))


def on_road(M, R, a, run=None):
    """Water on the road points from a map of depths (cm), by the rule of the page (everywhere.on_roads): beside the point, never deeper than the water there nor than its level stands above the road."""
    i, j = (((R['xy'][:, n] - a[o]) / a['res']).astype(int) for n, o in ((1, 'y0'), (0, 'x0'))); C = np.zeros(len(i)); k = 0
    for y in (-1, 0, 1):
        for x in (-1, 0, 1): t = M[i + y, j + x]; r = R['rise'][:, k].astype(float); k += 1; C = np.where((r < 32767) & (t > 1.5), np.maximum(C, np.minimum(t, t + r)), C)
    return C if run is None else np.maximum(C, run)


def main(basin, stored, live, res='3m', folder='results/everywhere'):
    """stored: one storm, or several with commas from little to much rain: then the ladders are tried beside the one map. That one is always REF, whatever the ladder holds, so that the mark on false closings doesn't move with it."""
    names = stored.split(','); Z = {s: np.load(core.HERE / folder / f'{basin}_{s}_{res}.npz') for s in (*names, live)}; ref = REF if REF in names else names[-1]; A, B = Z[ref], Z[live]; a = json.loads(str(B['about'])); assert all(json.loads(str(z['about']))[k] == a[k] for z in Z.values() for k in ('x0', 'y0', 'res')); T, W = CM[B['top']], CM[B['top20']]; ways = [('stored map moved', moved(A, B['top20']))]; out = {}; print('the one stored map:', ref)
    if names[-1] != ref: ways.append((names[-1] + ' moved', moved(Z[names[-1]], B['top20'])))
    if len(names) > 1:
        h, w = T.shape; n = 33; X, Y = a['x0'] + (np.arange(0, w + n, n)) * a['res'], a['y0'] + (np.arange(0, h + n, n)) * a['res']; M = [(CM[Z[s]['top']], CM[Z[s]['top20']]) for s in names]      # rain every 99 m
        full = lambda s, hours: np.repeat(np.repeat(most_rain(s, *np.meshgrid(X[:-1] + n * a['res'] / 2, Y[:-1] + n * a['res'] / 2), hours), n, 0), n, 1)[:h, :w]
        for hours in (3, 24): F = {s: full(s, hours) for s in Z}; print(f'most rain in {hours} hours in the rectangle, mm (least, middle, most):', {s: [round(float(v), 1) for v in np.percentile(q, (0, 50, 100))] for s, q in F.items()}); ways.append((f'ladder, {hours} h rain', ladder(M, [F[s] for s in names], F[live], W)))
        up = [np.full(W.shape, k + 1.) for k in range(len(names))]; ways.append(('ladder, town run', ladder(M, up, stage(M, W, rank([F[s] for s in names], F[live])), W))); out['by rain'] = flat(M, W); print('steps of the ladder read by rain, the maps being alike there:', out['by rain'])
    ways += [(f'{s} as is', CM[Z[s]['top']]) for s in names]      # no reading at all: how much of a good number is a map's own. A storm that one of them meets alone judges nothing
    mean = {s: float(CM[z['top20']][~z['dry']].mean()) for s, z in Z.items()}; print('the town run over the fine ground, mean cm:', {s: round(v, 2) for s, v in mean.items()}); out['mean'] = mean
    ways.append(('town run', W)); ok = ~B['dry']; cut = 'ways' in folder; R = np.load(core.HERE / f"results/everywhere_roads{'_ways' if cut else ''}/{basin}_{res}.npz"); made = lambda z, other: bool(json.loads(str(z['about'])).get('ways', other)); assert made(R, False) == cut and all(made(z, cut) == cut for z in Z.values()), 'the maps and the ground beside the roads were not made the same way'; k = {tuple(v): n for n, v in enumerate(np.round(B['xy'] * 10).astype(int).tolist())}; at = np.array([k[tuple(v)] for v in np.round(R['xy'] * 10).astype(int).tolist()]); cm, cm20 = B['cm'][at].astype(float), B['cm20'][at].astype(float)
    live_cm = B['top_cm'].astype(float) if 'top_cm' in B else T; exact = 'top_cm' in B      # older files hold depths in steps of 3 cm only, and a road with 29 cm then reads 30
    over = np.where(cm20 > on_road(W, R, a) + 4, cm20, 0)      # water of culverts that run over, known from the live town run
    own = on_road(np.floor(live_cm), R, a, over);  wet = np.maximum(own, cm) >= 15; same = float((np.abs(own - cm)[wet] <= 4).mean()) if wet.any() else 1.; n = [len(set(R['road'][v >= 30].tolist())) for v in (own, cm)]; out['rule'] = dict(same=same, closed=n); print('the road rule on the fine run itself: within 4 cm at', round(same, 4), 'of the', int(wet.sum()), 'wet points; closed roads', n[0], 'by the rule,', n[1], 'in the run')
    assert same >= .995 and (not exact or abs(n[0] - n[1]) <= max(5, .05 * n[1])), 'the rule does not give back the run'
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
