"""The map under every storm of the website: python -m flood.site.base <ground folder> <out> [deepest.npz ...]. Needs the lidar tiles (FLOOD_TILES).
-> map/over.bin the whole District (hills, towns, lakes, main roads), map/names.bin what the search finds, map/b_<i>_<j>.bin one square of 9 km:
   hills (WebP, 4 m), low [452, 452] cm, ground8 [2252, 2252] steps of 8 cm above low, 255 where water never comes, pond (bits, same grid), roads, houses. The grids have one extra square on every side.
deepest.npz: for each basin the deepest water of any storm we show, in steps of 5 cm [y, x] (storm.py writes it); without it the ground is kept wherever it lies less than 1.2 m above the lowest point of its square."""
import json, re, sys, functools
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter, maximum_filter
from flood import core, places
from flood.pieces import terrain as T
from flood.site import pack

ROOT = places.ROOT; S = pack.SIDE; N = S // 20; LAND = np.array([233, 235, 226.]); PAPER = np.array([240, 239, 232.]); LOST = ()      # basins that were not run
BLOCKS = [tuple(b) for b in json.loads((core.HERE / 'data/site_blocks.json').read_text())['blocks']]


def utm(x, y):
    from pyproj import Transformer
    global _F
    if '_F' not in globals(): _F = Transformer.from_crs(4326, 6348, always_xy=True).transform
    return _F(x, y)


def not_computed():
    """Pieces of the District that lie in none of our river basins, or in one without a ground: they get no water, and the page says so."""
    import shapely; from shapely.geometry import shape; from shapely.ops import unary_union
    G = outline().difference(unary_union([shapely.transform(shape(places.place(n)[0]), lambda a: np.c_[utm(a[:, 0], a[:, 1])]).buffer(5) for n in places.names() if n not in LOST])); return [np.array(p.exterior.coords) for p in getattr(G, 'geoms', [G]) if p.area > 2e4]


def shade(H, dx, up):
    """Light from the north-west; H [y, x] with row 0 in the south."""
    gy, gx = np.gradient(H * up, dx); return (.7071 + .5 * (gx - gy)) / np.sqrt(gx ** 2 + gy ** 2 + 1)


@functools.lru_cache(1)
def towns():
    """All towns of the state map: name, label point, outlines in metres, and whether MassDOT counts it to District 3."""
    J = json.loads((ROOT / 'docs/major.json').read_text())['origin']; dec = lambda a, s=0: np.c_[utm(J[0] + np.cumsum(np.array(a[s:], float)[0::2]) / J[2], J[1] + np.cumsum(np.array(a[s:], float)[1::2]) / J[2])]
    D3 = {f['properties']['name'].title() for f in json.loads((ROOT / 'docs/data.json').read_text())['towns']['features'] if str(f['properties'].get('district')).split('.')[0] == '3'} | {'Acton', 'Ayer', 'Medfield', 'Millbury'}      # MassDOT counts 77 towns; docs/data.json still has these four in other districts (29 December 2026)
    return [dict(n=t['n'].title(), at=utm(*t['l']), d3=t['n'].title() in D3, p=[[dec(r) for r in p] for p in t['p']]) for t in json.loads((ROOT / 'docs/towns.json').read_text())['towns']], dec


@functools.lru_cache(1)
def outline():
    from shapely.geometry import Polygon; from shapely.ops import unary_union
    u = unary_union([Polygon(r).buffer(40) for t in towns()[0] if t['d3'] for p in t['p'] for r in p[:1]]).buffer(-40); return max(u.geoms, key=lambda q: q.area) if u.geom_type != 'Polygon' else u


@functools.lru_cache(1)
@functools.lru_cache(1)
def paths():
    """rail trails, towpaths and footpaths among the road pieces: no car closes there"""
    return set(json.loads((ROOT / 'flood/data/footpaths.json').read_text())['roads'])


def roads():
    """-> parts [(road, line in metres)], and for each road: town, class (2 highway, 1 numbered, 0 local), cars a day, length, name"""
    g = json.loads((ROOT / 'docs/graph_segments.json').read_text())['props']; own, L = [], []
    for i, s in enumerate(places._roads()):
        for p in s: a = np.array(p); own.append(i); L.append((np.cumsum(a[0::2]) / 1e5, np.cumsum(a[1::2]) / 1e5))
    n = np.cumsum([0] + [len(x) for x, _ in L]); X, Y = utm(np.concatenate([x for x, _ in L]), np.concatenate([y for _, y in L])); return own, [np.c_[X[a:b], Y[a:b]] for a, b in zip(n, n[1:])], dict(town=g['town'], cls=g['cls'], cars=g['aadt'], len=g['len'], name=[str(x or '') for x in places.road_names()])


def thin(p, tol):
    from shapely.geometry import LineString
    return np.array(LineString(p).simplify(tol).coords) if len(p) > 2 else p


def chain(P, x0, y0, q=10):
    """Lines as steps of 1/q m from the corner: first point, then differences. -> points per line, numbers"""
    n = [len(p) for p in P]; A = [np.round((p - [x0, y0]) * q).astype('i4') for p in P]; return np.array(n, 'u2'), np.concatenate([np.concatenate([a[:1], np.diff(a, axis=0)]) for a in A]).astype('i4') if A else np.zeros((0, 2), 'i4')


def over(out):
    import shapely
    TT, dec = towns(); U = outline(); X0, Y0, X1, Y1 = [int(round(v / 1000)) * 1000 for v in (U.bounds[0] - 32000, U.bounds[1] - 18000, U.bounds[2] + 32000, U.bounds[3] + 18000)]; room = U.buffer(1500); shapely.prepare(room); near = lambda a: len(a) > 1 and room.intersects(shapely.LineString(a))
    H = hills40(X0, Y0, X1, Y1); W = json.loads((ROOT / 'docs/water.json').read_text()); L = [dec(r) for r in W.get('lakes', []) + W.get('areas', [])]; L = [thin(a, 6) for a in L if near(a)]; R = [thin(dec(r, 1), 8) for r in W.get('rivers', [])]; R = [a for a in R if near(a)]
    own, P, D = roads(); big = [(i, thin(p, 5)) for i, p in zip(own, P) if D['cls'][i] == 2]; mid = [(i, thin(p, 5)) for i, p in zip(own, P) if D['cls'][i] == 1]; o = {}
    for k, v in dict(lakes=L, rivers=R, big=[p for _, p in big], mid=[p for _, p in mid], out=[np.array(U.exterior.coords)], gap=[thin(p, 5) for p in not_computed()], town=[thin(r, 8) for t in TT if t['d3'] for p in t['p'] for r in p]).items(): o[k + '_n'], o[k] = chain(v, X0, Y0, 1)
    own_t = [k for k, t in enumerate([t for t in TT if t['d3']]) for p in t['p'] for r in p]
    print('over', pack.write(out / 'over.bin', about=dict(x0=X0, y0=Y0, x1=X1, y1=Y1, hill=40, blocks=BLOCKS, side=S, towns=[dict(n=t['n'], x=round(t['at'][0]), y=round(t['at'][1])) for t in TT if t['d3']], town_of=own_t), hills=pack.picture(H, 62), **o))
    N_ = {}; 
    for i, p in zip(own, P):
        if D['name'][i]: a = N_.setdefault((D['name'][i], (D['town'][i] or '').title()), [0, 0, 0, 0]); l = np.hypot(*np.diff(p, axis=0).T).sum() + 1; a[0] += p[:, 0].mean() * l; a[1] += p[:, 1].mean() * l; a[2] += l; a[3] = max(a[3], D['cars'][i])
    D3 = [t['n'] for t in TT if t['d3']]; at = {}
    for i, p in zip(own, P):      # the point of the street nearest to its middle, so that a flight ends on the street
        k = (D['name'][i], (D['town'][i] or '').title())
        if k in N_: a = N_[k]; d = np.hypot(*(p - [a[0] / a[2], a[1] / a[2]]).T); j = d.argmin(); at[k] = min(at.get(k, (9e9,)), (float(d[j]), round(p[j, 0]), round(p[j, 1])))
    print('names', pack.write(out / 'names.bin', names=[[n, D3.index(t), at[n, t][1], at[n, t][2], round(N_[n, t][2])] for n, t in sorted(N_) if t in D3]))


def hills40(X0, Y0, X1, Y1):
    """The hills at 40 m, north up, as a picture; white-ish where nobody measured."""
    I = range(X0 // 1500, X1 // 1500 + 1); J = range(Y0 // 1500, Y1 // 1500 + 1); A = np.full((len(J) * 75, len(I) * 75), np.nan, 'f4')
    with ProcessPoolExecutor(3) as X:
        for (i, j), z in zip([(i, j) for i in I for j in J], X.map(_m20, [(i, j) for i in I for j in J], chunksize=16)):
            if z is not None: A[(j - J[0]) * 75:(j - J[0] + 1) * 75, (i - I[0]) * 75:(i - I[0] + 1) * 75] = z
    A = A[(Y0 - J[0] * 1500) // 20:, (X0 - I[0] * 1500) // 20:][:(Y1 - Y0) // 20, :(X1 - X0) // 20]; ok = np.isfinite(A); H = gaussian_filter(np.where(ok, A, np.nanmedian(A)), 1.6); s = np.where(ok, shade(H, 20, 5), .707); v = np.clip(1 + (s - .707) * .55, .72, 1.06); v = v[:len(v) // 2 * 2, :v.shape[1] // 2 * 2].reshape(len(v) // 2, 2, -1, 2).mean((1, 3)); return np.clip(PAPER * v[::-1, :, None], 0, 255)


def _have(i, j): h, m, _ = T._lists(); t = h.get((i, j)) or m.get((i, j)); w = (T.TILES / f'whole_{i}_{j}.npz').exists(); return (t and (T.TILES / f'{t[0]}.npz').exists()) or w, w


def _m20(a):
    ok, w = _have(*a)
    if not ok: return None
    import warnings; warnings.simplefilter('ignore')
    try: c = T.tile(*a, whole=w)
    except Exception: return None
    if c is None or c.shape != (1500, 1500): return None
    z = np.where(c == -32768, np.nan, c / 50.).astype('f4'); return np.nanmean(z.reshape(75, 20, 75, 20), (1, 3))[::-1]


def hills4(x0, y0):
    """The laser ground of one square at 4 m, light from the north-west, north up."""
    pad = 24; n = S // 4 + 2 * pad // 4; Z = np.full((S // 2 + pad, S // 2 + pad), np.nan, 'f4')
    for i in range((x0 - pad) // 1500, (x0 + S + pad) // 1500 + 1):
        for j in range((y0 - pad) // 1500, (y0 + S + pad) // 1500 + 1):
            ok, w = _have(i, j)
            if not ok: continue
            try: c = T.tile(i, j, whole=w)
            except Exception: continue
            if c is None or c.shape != (1500, 1500): continue
            a = np.where(c == -32768, np.nan, c / 50.).astype('f4').reshape(750, 2, 750, 2).mean((1, 3))[::-1]; r0, c0 = (j * 1500 - y0 + pad) // 2, (i * 1500 - x0 + pad) // 2; r1, r2, c1, c2 = max(r0, 0), min(r0 + 750, len(Z)), max(c0, 0), min(c0 + 750, len(Z))
            if r2 > r1 and c2 > c1: Z[r1:r2, c1:c2] = a[r1 - r0:r2 - r0, c1 - c0:c2 - c0]
    ok = np.isfinite(Z)
    if not ok.any(): return np.full((S // 4, S // 4, 3), 255.) * 0 + LAND
    s = shade(gaussian_filter(np.where(ok, Z, np.nanmedian(Z)), .8), 2, 2.2); s = np.where(ok, s, .707); v = np.clip(1 + (s - .707) * .42, .74, 1.07); p = pad // 2; v = v[p:-p, p:-p]; v = v.reshape(S // 4, 2, S // 4, 2).mean((1, 3)); return np.clip(LAND * v[::-1, :, None], 0, 255)


def pools(f, least=60):
    """[4 m cell] True on small ponds as well: ground level to 1 cm over least cells, the top of the water as the laser saw it."""
    from scipy.ndimage import binary_dilation, label, maximum, minimum, minimum_filter
    f = f.astype(int); flat = (maximum_filter(f, 3) - minimum_filter(f, 3) <= 1) & (f > 0); L, n = label(flat)
    if not n: return flat
    i = np.arange(n + 1); big = np.bincount(L.ravel(), minlength=n + 1) >= least; big[0] = False; big &= maximum(f, L, i) - minimum(f, L, i) <= 3; m = big[L]; return m | (binary_dilation(m, np.ones((3, 3))) & (np.abs(f - maximum_filter(np.where(m, f, -999), 3)) <= 4) & (f > 0))


def block(a):
    b, G, out, deep = a; i, j = b; x0, y0 = i * S, j * S; M = N + 2; low = np.zeros((M, M), 'u2'); gr = np.zeros((M * 5 - 8, M * 5 - 8), 'u2'); pond = np.zeros(gr.shape, bool); most = np.zeros((M, M), 'u2'); G = Path(G); K = N * 5 + 2; D = {}
    for d in deep or []:
        for k, v in np.load(d).items(): D[k] = np.maximum(D[k], v) if k in D else v
    big, bp = np.zeros((M * 5, M * 5), 'u2'), np.zeros((M * 5, M * 5), bool)      # with a whole extra square around; cut to one extra 4 m cell below
    for f in sorted(G.glob('*.npz')):
        z = np.load(f); X, Y, w, h = z['box']; c0, r0 = int(X - x0) // 20 + 1, int(Y - y0) // 20 + 1; lo = z['low']; ny, nx = lo.shape; r1, r2, c1, c2 = max(r0, 0), min(r0 + ny, M), max(c0, 0), min(c0 + nx, M)
        if r2 <= r1 or c2 <= c1: continue
        s = np.s_[r1 - r0:r2 - r0, c1 - c0:c2 - c0]; on = lo[s] > 0
        if not on.any(): continue
        low[r1:r2, c1:c2] = np.where(on, lo[s], low[r1:r2, c1:c2]); g = z['ground']; p = (np.unpackbits(z['pond'])[:g.size].reshape(g.shape) > 0) | pools(g); e = np.s_[(r1 - r0) * 5:(r2 - r0) * 5, (c1 - c0) * 5:(c2 - c0) * 5]; q = np.s_[r1 * 5:r2 * 5, c1 * 5:c2 * 5]; five = np.repeat(np.repeat(on, 5, 0), 5, 1) & (g[e] > 0); big[q] = np.where(five, g[e], big[q]); bp[q] |= p[e]
        if f.stem in D: most[r1:r2, c1:c2] = np.where(on, D[f.stem][s].astype('u2') * 5, most[r1:r2, c1:c2])
    cap = np.where(maximum_filter(most, 3) > 7, np.clip(maximum_filter(np.where(most > 7, low.astype(int) + most, 0), 3) - low + 40, 40, 1000), 0) if deep else np.full((M, M), 120); up = lambda A: np.repeat(np.repeat(A, 5, 0), 5, 1); rel = np.minimum(big.astype(int) - up(low.astype(int)), np.where(bp, np.maximum(up(cap), 1000), up(cap))); rel = np.where((big > 0) & ((up(cap) > 0) | bp), np.clip(np.round(rel / 8), 0, 125), 255).astype('u1')
    rel, bp = rel[4:-4, 4:-4], bp[4:-4, 4:-4]; own, P, R = roads(); keep = [k for k, p in enumerate(P) if p[:, 0].max() > x0 - 30 and p[:, 0].min() < x0 + S + 30 and p[:, 1].max() > y0 - 30 and p[:, 1].min() < y0 + S + 30]; n, xy = chain([thin(P[k], .4) for k in keep], x0, y0); ids = [own[k] for k in keep]; names = sorted({R['name'][k] for k in ids}); at = {s: k for k, s in enumerate(names)}
    H = core.HERE / 'data/buildings/district.npz'; hs = np.load(H) if H.exists() else {}; hn, hx = (hs[f'n_{i}_{j}'], hs[f'xy_{i}_{j}'].reshape(-1, 2)) if f'n_{i}_{j}' in hs else (np.zeros(0, 'u2'), np.zeros((0, 2), 'i4'))
    small = lambda A: A.astype('i2') if len(A) == 0 or np.abs(A).max() < 32767 else A; hx = hx.copy()
    if len(hn): st = np.cumsum(np.r_[0, hn[:-1].astype(int)]); f0 = hx[st].copy(); hx[st[1:]] -= f0[:-1]      # the first point of a ring counts from the first point of the ring before
    size = pack.write(Path(out) / f'b_{i}_{j}.bin', hills=pack.picture(hills4(x0, y0), 58), low=pack.slopes(low), ground8=pack.slopes(rel), pond=np.packbits(bp), road=np.array(ids, 'i4'), cls=np.array([5 if k in paths() else R['cls'][k] for k in ids], 'u1'), cars=np.array([R['cars'][k] for k in ids], 'i4'), name=np.array([at[R['name'][k]] for k in ids], 'u2'), names=names, road_n=n, road_xy=xy, house_n=hn, house_xy=hx.astype('i4'))
    return b, size


if __name__ == '__main__':
    G, out = sys.argv[1], Path(sys.argv[2]) / 'map'; rest = sys.argv[3:]; deep = [a for a in rest if a.endswith('.npz')]; want = [tuple(map(int, a.split(','))) for a in rest if ',' in a] or BLOCKS
    if 'blocks' not in rest: over(out)
    roads()
    with ProcessPoolExecutor(3) as X: tot = 0; [(print(*r, flush=True), tot := tot + r[1]) for r in X.map(block, [(b, G, out, deep) for b in want])]; print(round(tot / 1e6, 1), 'MB')
