"""How high the roads run, for the website: python -m flood.site.heights -> flood/data/road_heights.npz (needs the lidar tiles).
The model reads a road from the laser ground, which has no bridges, and closes the gaps with terrain.deck. On 29 December 2026 two faults of that reading came out: a long bridge stays at river level (a highway closes because of the river under it), and the low end of a street steeper than 12 % is lifted (a street that floods stays open).
Here both are put right, and `again` reads the water of a finished run once more with the right heights. The scored runs keep their own reading (rules/sealed.md).
road_heights.npz: ground [point] cm, steps from the point before, for every road point of places.road_points in its order; lift [point] cm that the road runs above it, on bridges and over culverts; bridges: first and last point of the long ones."""
import functools, json
import numpy as np
from flood import core, places
from flood.pieces import terrain as T

FILE = core.HERE / 'data/road_heights.npz'


def small_gaps(e, step=2., steep=.12):
    """terrain.deck without its lifted ends: a gap is closed only where the road stands higher on both sides."""
    from scipy.ndimage import grey_closing
    e = np.asarray(e, float); out = e.copy(); n = len(e)
    for w in (5, 7, 11, 15, 21, 31):
        if n >= 3: c = grey_closing(np.pad(e, w, constant_values=-1e6), w)[w:-w]; out = np.where(c - e > steep * (w - 1) * step / 2, np.maximum(out, c), out)
    return out


def long_gaps(e, under, step=2., drop=1.8, over=5, longest=400., grade=.2):
    """-> [(first, last)] rims of long bridges: the ground falls by `drop` m or more within `over` points, as no road does, climbs the same way again within `longest` m to a height the road could reach, stays below the line between the rims, and `under` says that a river or another road passes there."""
    n = len(e); got = []
    if n <= over + 1: return got
    d = e[over:] - e[:-over]; fine = np.abs(d) < 40; down, up = np.flatnonzero((d <= -drop) & fine), np.flatnonzero((d >= drop) & fine); k = 0
    while k < len(down):
        a = down[k]; u = up[(up > a) & (up <= a + longest / step)]; best = None
        while a > 0 and .15 < e[a - 1] - e[a] < 5: a -= 1      # up to the rim
        for steep in (lambda m: .06 * m + 1, lambda m: grade * m):      # the nearest rim at the height of a normal road, else one that the road could just reach
            for b in u:
                b = b + over
                while b < n - 1 and .15 < e[b + 1] - e[b] < 5: b += 1
                if abs(e[b] - e[a]) > steep((b - a) * step) or not under[a:b + 1].any(): continue
                line = e[a] + (e[b] - e[a]) * np.arange(b - a + 1) / (b - a)
                if (e[a:b + 1] <= line + .8).all(): best = b; break
            if best: break
        if best: got.append((a, best)); k = np.searchsorted(down, best)
        else: k += 1
    return got


def crossed(R, P):
    """[point] True where a river of the state map lies within 25 m, or another road within 6 m that is not the same street."""
    from scipy.spatial import cKDTree; from shapely.geometry import LineString; from flood.site import base
    _, dec = base.towns(); W = json.loads((places.ROOT / 'docs/water.json').read_text()); L = [dec(r, 1) for r in W['rivers']]; L = [a for a in L if len(a) > 1]; Q = np.concatenate([np.array([LineString(a).interpolate(t).coords[0] for t in np.arange(0, LineString(a).length, 8)]) for a in L]); on = cKDTree(Q).query(P, distance_upper_bound=25)[0] < 25
    names = np.array(places.road_names(), object); t = cKDTree(P); D, I = t.query(P, k=12, distance_upper_bound=6); other = np.zeros(len(P), bool)
    for q in range(1, 12): ok = np.isfinite(D[:, q]); i = np.where(ok, I[:, q], 0); other |= ok & (R[i] != R) & (np.array([names[a] != names[b] or not names[a] for a, b in zip(R.tolist(), R[i].tolist())]))
    return on, other


def goes_on(P, C, most=200):
    """For every piece the points that carry its street on before its start and after its end, up to `most`: of the pieces that begin or end within 5 m the one that keeps the direction best. -> [(points before, in road order; points after)]"""
    from scipy.spatial import cKDTree
    A, B = C[:-1], C[1:] - 1; n = len(A); E = np.r_[A, B]; t = cKDTree(P[E]); out = []
    way = lambda i, j: (P[j] - P[i]) / max(np.hypot(*(P[j] - P[i])), 1e-6)
    def on(k, end):
        a, b = A[k], B[k]
        if b - a < 1: return np.zeros(0, int)
        here = b if end else a; d = way(max(a, b - 8), b) if end else way(min(b, a + 8), a); best = (.6, None)
        for q in t.query_ball_point(P[here], 5):
            m = q % n
            if m == k or B[m] - A[m] < 2: continue
            I = np.arange(A[m], B[m] + 1)[:most] if q < n else np.arange(B[m], A[m] - 1, -1)[:most]; best = max(best, (float(way(I[0], I[min(8, len(I) - 1)]) @ d), m, tuple(I)), key=lambda v: v[0])
        return np.array(best[2], int) if best[1] is not None else np.zeros(0, int)
    return [(on(k, False)[::-1], on(k, True)) for k in range(n)]


def feet(f, h, wide=8, times=3):
    """Along one street: the few points at the foot of a bridge's abutment, beside points that were lifted, still at the bottom of the wall (1.5 m under the road on both sides). f: ground, h: height so far -> height."""
    h = np.asarray(h, float).copy()
    for _ in range(times):
        up = h - f > .2; y = small_gaps(h); more = (y - h > .2) & ~up; e = np.flatnonzero(np.diff(np.r_[False, more, False])); done = True
        for a, b in zip(e[::2], e[1::2]):
            if b - a <= wide and (up[max(a - 1, 0)] or up[min(b, len(h) - 1)]): h[a:b] = y[a:b]; done = False
        if done: break
    return h


def all_feet(P, C, f, h):
    """feet() for every piece, with the street before and after it. -> new heights"""
    out = h.copy(); up = h - f > .2; has = np.add.reduceat(up, C[:-1]) > 0
    for k, (u, v) in enumerate(goes_on(P, C)):
        if not (has[k] or up[u[-9:]].any() or up[v[:9]].any()): continue
        N = np.r_[u, np.arange(C[k], C[k + 1]), v]; out[C[k]:C[k + 1]] = feet(f[N], h[N])[len(u):len(u) + C[k + 1] - C[k]]
    return out


def make():
    from collections import defaultdict
    R, P = places.road_points(range(len(places._roads()))); tiles = defaultdict(list); e = np.full(len(R), np.nan); I, J = (P[:, 0] // T.SIDE).astype(int), (P[:, 1] // T.SIDE).astype(int); o = np.lexsort((J, I)); cut = np.flatnonzero(np.r_[True, (np.diff(I[o]) != 0) | (np.diff(J[o]) != 0), True]); here, more, _ = T._lists()
    for a, b in zip(cut, cut[1:]):
        k = o[a:b]; i, j = I[k[0]], J[k[0]]
        try: c = T.tile(i, j, whole=True) if (T.TILES / f'whole_{i}_{j}.npz').exists() or any((t := q.get((i, j))) and (T.TILES / f'{t[0]}.npz').exists() for q in (here, more)) else None
        except Exception: c = None
        if c is None or c.shape != (T.SIDE, T.SIDE): continue
        z = np.where(c == -32768, np.nan, c / 50.).reshape(T.SIDE // 2, 2, -1, 2); z = np.nanmean(z, (1, 3))[::-1]; e[k] = z[((P[k, 1] - j * T.SIDE) // 2).astype(int), ((P[k, 0] - i * T.SIDE) // 2).astype(int)]
    chain = np.flatnonzero(np.r_[True, (np.diff(R) != 0) | (np.hypot(*np.diff(P, axis=0).T) > 5)]); f = np.where(np.isfinite(e), e, 9999.); river, road = crossed(R, P); G = []
    C = np.r_[chain, len(R)]; h = f.copy(); from flood.site import base; _, _, D = base.roads(); same = lambda a, b: D['name'][a] == D['name'][b]; far = [400. if c or n.startswith('Ramp') else 120. if n else 250. for c, n in zip(D['cls'], D['name'])]
    for (a, b), (u, v) in zip(zip(C, C[1:]), goes_on(P, C)):
        N = np.r_[u, np.arange(a, b), v]; k = len(u); m = k + b - a; h[a:b] = small_gaps(f[N])[k:m]
        for p, q in long_gaps(f[N], river[N] | road[N], longest=far[R[a]]):
            line = np.linspace(f[N[p]], f[N[q]], q - p + 1); p0, q0 = max(p, k), min(q, m - 1)
            if q0 > p0: h[N[p0:q0 + 1]] = np.maximum(h[N[p0:q0 + 1]], line[p0 - p:q0 - p + 1]); G.append((N[p0], N[q0]))
    from scipy.spatial import cKDTree      # a ramp that leaves a bridge: its first points hang between the bridge and its own first rim, up which it climbs as steeply as no road does (a street that passes under the bridge does not)
    up = np.flatnonzero(h - f > 1.5); t = cKDTree(P[up])
    for a, b in zip(C, C[1:]):
        for N in (np.arange(a, b), np.arange(b - 1, a - 1, -1)):
            d, i = t.query(P[N[0]], distance_upper_bound=5)
            if len(N) < 6 or not np.isfinite(d) or R[up[i]] == R[a] or h[up[i]] - h[N[0]] < 1.5: continue
            z = h[up[i]]; m = np.arange(len(N[:150])) * 2.; k = np.flatnonzero(f[N[:150]] >= z - .06 * m - 1)
            if len(k) and k[0] >= 5 and (f[N[5:k[0] + 1]] - f[N[:k[0] - 4]]).max() >= 1.8: h[N[:k[0] + 1]] = np.maximum(h[N[:k[0] + 1]], np.linspace(z, f[N[k[0]]], k[0] + 1)); G.append((min(N[0], N[k[0]]), max(N[0], N[k[0]])))
    up = np.flatnonzero(h - f > 1.5); t = cKDTree(P[up])      # short pieces that lie on a bridge from end to end
    for a, b in zip(C, C[1:]):
        if b - a > 40 or (h[a:b] - f[a:b]).max() > 1.5: continue
        (d, i), (d2, j) = t.query(P[a], distance_upper_bound=5), t.query(P[b - 1], distance_upper_bound=5)
        if np.isfinite(d) and np.isfinite(d2) and min(h[up[i]] - f[a], h[up[j]] - f[b - 1]) > 1.5 and same(R[up[i]], R[a]) and same(R[up[j]], R[a]): h[a:b] = np.maximum(h[a:b], np.linspace(h[up[i]], h[up[j]], b - a)); G.append((a, b - 1))
    h = all_feet(P, C, f, h)
    lift = np.where(np.isfinite(e), np.round((h - f) * 100), 0).astype('i4')
    cm = np.where(np.isfinite(e), np.round(e * 100), 0).astype('i4'); np.savez_compressed(FILE, ground=np.diff(cm, prepend=0), lift=lift.clip(0, 65535).astype('u2'), bridges=np.array(G, 'i4').reshape(-1, 2)); print(len(R), 'points, on small gaps', int((lift > 19).sum()), 'points, without a height', int(np.isnan(e).sum()), len(chain), 'pieces', len(G), 'long bridges')


@functools.lru_cache(1)
def load():
    """-> R, P of all road points, ground, height as the road really runs (m, 9999 where nobody measured), first point of every road"""
    z = np.load(FILE); R, P = places.road_points(range(len(places._roads()))); g = np.cumsum(z['ground']) / 100.; g = np.where(g > 0, g, 9999.); h = g + z['lift'] / 100.
    return R, P, g, h, np.r_[np.flatnonzero(np.r_[True, np.diff(R) != 0]), len(R)]


def of(name):
    """The points of the roads that touch a basin, in the order of places.road_points -> numbers into load()"""
    R, _, _, _, s = load(); at = dict(zip(R[s[:-1]].tolist(), range(len(s) - 1))); K = [at[r] for r in places.touching(name).tolist() if r in at]; return np.concatenate([np.arange(s[k], s[k + 1]) for k in K]) if K else np.zeros(0, int)


def at_bridge(p, near=100.):
    """True within 100 m of a mapped bridge. There a second, unmeasured record of the same crossing can pass for a small culvert under a big river (Boulder Drive over the North Nashua: 178 cm on a dry bridge), so its water is not taken."""
    global _BRIDGES
    if '_BRIDGES' not in globals():
        from pyproj import Transformer; from scipy.spatial import cKDTree
        J = json.loads((places.ROOT / 'docs/network/crossings_d1.json').read_text()); c = J['columns']; B = [r for r in J['rows'] if r[c.index('nbi_id')] or r[c.index('shape')] == 'bridge']; _BRIDGES = cKDTree(np.c_[Transformer.from_crs(4326, 6348, always_xy=True).transform([r[c.index('lon')] for r in B], [r[c.index('lat')] for r in B])])
    return _BRIDGES.query(p)[0] < near if len(p) else np.zeros(0, bool)


def again(z, name):
    """The hours file of a basin read once more: -> road, xy, cm [hour, point] with the right heights. Water that a culvert sends over the road is kept as the run had it."""
    from flood.site.storm import near
    R, P, g, h, _ = load(); N = of(name); X, Y = z['box'][:2]; low = z['low']; r, c = ((P[N, 1] - Y) // 20).astype(int), ((P[N, 0] - X) // 20).astype(int); ok = (r >= 0) & (c >= 0) & (r < low.shape[0]) & (c < low.shape[1]); ok[ok] = np.isfinite(low[r[ok], c[ok]]); N, r, c = N[ok], r[ok], c[ok]
    old = np.zeros(len(N)); cut = np.flatnonzero(np.r_[True, np.diff(R[N]) != 0, True])
    for a, b in zip(cut, cut[1:]): old[a:b] = T.deck(g[N[a:b]])
    depth = z['depth'][:, r, c].astype(float); level = np.where(depth > 0, low[r, c] * 100 + depth, -1e6); read = lambda e: np.maximum(level - np.maximum(e, low[r, c]) * 100, 0); was, new = read(old), read(h[N]); at = {k: i for i, k in enumerate(near(z['road'], z['xy']))}; J = np.array([at.get(k, -1) for k in near(R[N], P[N])], int); lost = len(at) - int((J >= 0).sum())
    if lost > .002 * len(at): raise SystemExit(f'{name}: {lost} of {len(at)} wet road points of the run are not among the points of this basin; was it computed joined with others? (places.join, FLOOD_JOIN)')
    run = np.pad(z['cm'], ((0, 0), (0, 1)))[:, J].astype(float); over = run > was + 4; bridge = at_bridge(P[N]); false = over & bridge; over &= ~bridge      # a culvert that runs over
    cm = np.round(np.where(over, np.maximum(new, run), new)).astype(int); keep = cm.max(0) >= 5; same = np.abs(run - was)[:, J >= 0]; return R[N][keep], P[N][keep], cm[:, keep], dict(points=len(N), same=float((same <= 2).mean()) if same.size else 1., over=int(over.any(0).sum()), culvert=np.where(over, np.round(run), 0).astype(int)[:, keep], false=dict(zip(near(R[N][false.any(0)], P[N][false.any(0)]), np.round(new[:, false.any(0)]).astype(int).T)))


def beside(road, a, b, height):
    """A piece of a street that the street map draws in the river beside it: its points between a and b stand at `height`, as the lidar shows the road 4 m away. Rare: of 57 closed roads near a mapped river in two storms, one was clearly so (checked 31 Dec 2026). Also for a slanted bridge that long_gaps misses."""
    z = dict(np.load(FILE)); R, P, g, h, _ = load(); a, b = np.array(a, float), np.array(b, float); t = b - a; n = np.hypot(*t); u = (P - a) @ t / n; I = np.flatnonzero((R == road) & (u >= -1) & (u <= n + 1) & (np.abs((P - a) @ np.array([-t[1], t[0]]) / n) < 12))
    z['lift'][I] = np.maximum(z['lift'][I], np.round((height - g[I]) * 100).clip(0, 65535)); np.savez_compressed(FILE, **z); load.cache_clear(); return len(I)


def _on_lake(a):
    (i, j), k, p = a
    try: Z = T.mosaic(i * 800 - 200, j * 800 - 200, 600, 600, whole=True)
    except Exception: return []
    return k[T.ponds(Z)[((p[:, 1] - j * 800 + 200) // 2).astype(int), ((p[:, 0] - i * 800 + 200) // 2).astype(int)]].tolist()


def lake_points(most=3):
    """Road points where the lidar saw the water of a pond or lake: a bridge or causeway whose height is not in the ground, or a road that the map draws a few metres into the water."""
    from multiprocessing import Pool; import shapely; from flood.site import base
    R, P, *_ = load(); _, dec = base.towns(); W = json.loads((places.ROOT / 'docs/water.json').read_text()); L = np.array([g if g.is_valid else g.buffer(0) for r in W['lakes'] + W['areas'] if len(q := dec(r, 0)) > 3 for g in [shapely.Polygon(q)]])
    near = np.unique(shapely.STRtree(shapely.buffer(L[shapely.area(L) > 5000], 15)).query(shapely.points(P), predicate='within')[0]); tile, own = np.unique((P[near] // 800).astype(int), axis=0, return_inverse=True); own = own.ravel(); o = np.argsort(own, kind='stable')
    with Pool(most) as p: return np.array(sorted(v for r in p.imap_unordered(_on_lake, [(tuple(tile[own[c[0]]].tolist()), near[c], P[near[c]]) for c in np.split(o, np.flatnonzero(np.diff(own[o])) + 1)], chunksize=8) for v in r), int)


def over_lakes(I, clear=2., gap=6):
    """A road was above the water on the day of the survey, so at these points it stands at least `clear` m over it; the exact height is not known. Short pieces of shore between two of them (up to `gap` points) and the feet of the bridge go with it. Found 31 Dec 2026: Route 30 in Southborough, 12 in West Boylston and 225 in Groton closed on their bridges."""
    from scipy.ndimage import binary_closing
    R, P, g, h, _ = load(); on = np.zeros(len(R), bool); on[I] = True; h = h.copy(); C = chains(R, P)
    for a, b in zip(C, C[1:]):
        if not on[a:b].any(): continue
        m = binary_closing(np.pad(on[a:b], gap), np.ones(gap + 1))[gap:-gap]; w = np.interp(np.arange(b - a), np.flatnonzero(on[a:b]), g[a:b][on[a:b]]); h[a:b] = np.where(m, np.maximum(h[a:b], w + clear), h[a:b])
    return _raise(all_feet(P, C, g, h))


def _on_river(a, least=600.):
    from scipy.ndimage import label, maximum_filter, minimum_filter
    (i, j), k, p = a
    try: Z = np.nan_to_num(T.mosaic(i * 800 - 200, j * 800 - 200, 600, 600, whole=True), nan=-999.)
    except Exception: return []
    L, n = label(maximum_filter(Z, 3) - minimum_filter(Z, 3) <= .021); big = np.bincount(L.ravel()) * 4 >= least; big[0] = False
    return k[maximum_filter(big[L], 3)[((p[:, 1] - j * 800 + 200) // 2).astype(int), ((p[:, 0] - i * 800 + 200) // 2).astype(int)]].tolist()


def river_points(most=3, near=35.):
    """Road points where the lidar saw the water of a river: flat to 2 cm over 600 m2 or more, which no street is, by a river of the state map. A bridge that is missing from the ground, or a road that the map draws into the river beside it."""
    from multiprocessing import Pool; from scipy.spatial import cKDTree; from shapely.geometry import LineString; from flood.site import base
    R, P, *_ = load(); _, dec = base.towns(); L = [q for r in json.loads((places.ROOT / 'docs/water.json').read_text())['rivers'] if len(q := dec(r, 1)) > 1]; D = cKDTree(np.concatenate([np.array([LineString(q).interpolate(t).coords[0] for t in np.arange(0, LineString(q).length, 5)]) for q in L]))
    k = np.flatnonzero(D.query(P, distance_upper_bound=near)[0] < near); tile, own = np.unique((P[k] // 800).astype(int), axis=0, return_inverse=True); own = own.ravel(); o = np.argsort(own, kind='stable')
    with Pool(most) as p: return np.array(sorted(v for r in p.imap_unordered(_on_river, [(tuple(tile[own[c[0]]].tolist()), k[c], P[k[c]]) for c in np.split(o, np.flatnonzero(np.diff(own[o])) + 1)], chunksize=8) for v in r), int)


def chains(R, P): return np.r_[np.flatnonzero(np.r_[True, (np.diff(R) != 0) | (np.hypot(*np.diff(P, axis=0).T) > 5)]), len(R)]


def _raise(h):
    """h: the road's new height at every point; the file keeps the higher of old and new. -> points raised"""
    z = dict(np.load(FILE)); g = load()[2]; lift = np.round((h - g) * 100).clip(0, 65535).astype('u2'); n = int((lift > z['lift'].astype(int) + 4).sum()); z['lift'] = np.maximum(z['lift'], lift); np.savez_compressed(FILE, **z); load.cache_clear(); return n


def over_rivers(I, reach=20, gap=6, least=.5):
    """At these points the road runs from bank to bank: on the line between the highest road point within 40 m on either side, at least half a metre above the river of the survey day. Found 31 Dec 2026: a road along the Sudbury River in Framingham, fourth in a forecast."""
    from scipy.ndimage import binary_closing
    R, P, g, h, _ = load(); on = np.zeros(len(R), bool); on[I] = True; on &= h - g < 1; h = h.astype(float); C = chains(R, P)
    for a, b in zip(C, C[1:]):
        if not on[a:b].any(): continue
        m = binary_closing(np.pad(on[a:b], gap), np.ones(gap + 1))[gap:-gap]; e = np.flatnonzero(np.diff(np.r_[False, m, False].astype(int)))
        for u, v in zip(a + e[::2], a + e[1::2]):
            w = g[u:v].max() + least; lo, hi = h[max(a, u - reach):u], h[v:min(b, v + reach)]; lo = lo.max() if len(lo) else w; hi = hi.max() if len(hi) else w; h[u:v] = np.maximum(h[u:v], np.maximum(np.linspace(lo, hi, v - u), w))
    return _raise(all_feet(P, C, g, h))


def cuts(e, over=3, drop=1.2, wide=30, deep=1.5):
    """-> [(first, last)] rims of short cuts: the road falls 1.2 m or more within 6 m and climbs as steeply again within 60 m. No street does that: a brook or a path passes there and the bridge is missing from the ground."""
    n = len(e); d = e[over:] - e[:-over]; down, up = np.flatnonzero((d <= -drop) & (d > -40)), np.flatnonzero((d >= drop) & (d < 40)); got = []; end = -1
    for a in down:
        if a <= end: continue
        while a > 0 and .1 < e[a - 1] - e[a] < 5: a -= 1
        for b in up[(up > a) & (up + over <= a + wide + 2 * over)] + over:
            while b < n - 1 and .1 < e[b + 1] - e[b] < 5: b += 1
            line = np.linspace(e[a], e[b], b - a + 1)
            if (e[a:b + 1] <= line + .5).all() and (line - e[a:b + 1]).max() >= deep and abs(e[b] - e[a]) <= .12 * 2 * (b - a) + .5: got.append((a, b)); end = b; break
    return got


def over_cuts():
    R, P, g, h, _ = load(); h = h.astype(float); C = chains(R, P)
    for a, b in zip(C, C[1:]):
        for u, v in cuts(h[a:b]) if b - a > 8 else []: h[a + u:a + v + 1] = np.maximum(h[a + u:a + v + 1], np.linspace(h[a + u], h[a + v], v - u + 1))
    return _raise(h)


BESIDE = [(456, (269715, 4718480), (269815, 4718404), 138.),      # Boulder Drive in Fitchburg, along the North Nashua
          (49078, (269957, 4678843), (269895, 4678874), 129.1)]      # Blackstone River Road in Worcester: a slanted bridge, its two banks 40 m apart and uneven


if __name__ == '__main__': make(); print([beside(*q) for q in BESIDE], over_lakes(lake_points()), over_rivers(river_points()), over_cuts())
