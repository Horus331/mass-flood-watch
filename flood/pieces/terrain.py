"""Ground shape. Lidar tiles (half a metre, averaged to 1 m on disk) -> 2 m squares for any outline, with an opening cut at every mapped crossing so that brooks pass under roads."""
import heapq, json, os
from pathlib import Path
import numpy as np, numba as nb

ROOT = Path(__file__).resolve().parents[2]; TILES = Path(os.environ.get('FLOOD_TILES') or Path(os.environ.get('FLOOD_WORK', ROOT / 'work')) / 'tiles'); SIDE, CRS = 1500, 6348


def _lists():
    """Where the ground is known: the 2021 tiles of the district, those our basins need beyond it, and older tiles west of 72 degrees (prep/older_lidar.py)."""
    global _LIST, _MORE, _OLD
    if '_LIST' not in globals():
        d = ROOT / 'flood/data'; L = json.loads((d / 'lidar_tiles.json').read_text()); O = json.loads((d / 'lidar_older.json').read_text()); f = lambda q: {(x, y): (n, L['url'] + e) for x, y, n, e in q}; _LIST, _MORE, _OLD = f(L['tiles']), f(O['more']), [(x, y, s, O['url'] + k) for x, y, s, k in O['tiles']]
    return _LIST, _MORE, _OLD


def _fetch(url, to): import subprocess; subprocess.run(['curl', '-sS', '--fail', '--retry', '5', '--retry-all-errors', '-m', '300', '-o', to, url], check=True)


def _keep(f, A, d): np.savez_compressed(f'{d}/t.npz', cm=np.where(np.isnan(A), -32768, np.round(A * 50)).astype('i2')); os.replace(f'{d}/t.npz', f)


def _survey(n, url):
    """One 1500 m tile of 2021 as 1 m heights in 2 cm steps, row 0 = north. Fetched from MassGIS the first time."""
    f = TILES / f'{n}.npz'
    if not f.exists():
        import tempfile, warnings, zipfile, rasterio
        TILES.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(dir=TILES) as d:
            _fetch(url, f'{d}/z.zip')
            with zipfile.ZipFile(f'{d}/z.zip') as q, rasterio.MemoryFile(q.read(f'be_{n}.tif')) as m, m.open() as r: A = r.read(1).astype('f4'); nd = r.nodata
            A[(A < -100) | (A > 650)] = np.nan
            if nd is not None: A[A == nd] = np.nan
            with warnings.catch_warnings(): warnings.simplefilter('ignore'); h, w = A.shape; A = np.nanmean(A[:h // 2 * 2, :w // 2 * 2].reshape(h // 2, 2, w // 2, 2), axis=(1, 3))
            _keep(f, A, d)
    return np.load(f)['cm']


def _older(i, j, A):
    """Fills the empty metres of a tile from the older surveys, turned from map zone 18 into 19. They sit in 1 m squares of their own, so a height moves by half a metre at most."""
    import bz2, tempfile, rasterio; from pyproj import Transformer; from rasterio.warp import reproject, Resampling; from affine import Affine
    x0, y0 = i * SIDE, j * SIDE; X, Y = Transformer.from_crs(CRS, 26918, always_xy=True).transform([x0, x0, x0 + SIDE, x0 + SIDE], [y0, y0 + SIDE, y0, y0 + SIDE]); TILES.mkdir(parents=True, exist_ok=True)
    for x, y, s, url in _lists()[2]:
        if x + s <= min(X) or x >= max(X) or y + s <= min(Y) or y >= max(Y) or not np.isnan(A).any(): continue
        f = TILES / ('old_' + url.split('/')[-1][:-8] + '.tif')
        if not f.exists():
            with tempfile.TemporaryDirectory(dir=TILES) as d:
                _fetch(url, f'{d}/z')
                with rasterio.MemoryFile(bz2.decompress(Path(f'{d}/z').read_bytes()), ext='.img') as m, m.open() as r: q = r.read(1).astype('f4'); q[(q < -100) | (q > 1100)] = np.nan; prof = dict(driver='GTiff', width=q.shape[1], height=q.shape[0], count=1, dtype='float32', crs='EPSG:26918', transform=r.transform, nodata=np.nan, compress='deflate')
                with rasterio.open(f'{d}/o.tif', 'w', **prof) as w: w.write(q, 1)
                os.replace(f'{d}/o.tif', f)
        with rasterio.open(f) as r: B = np.full_like(A, np.nan); reproject(r.read(1), B, src_transform=r.transform, src_crs='EPSG:26918', src_nodata=np.nan, dst_transform=Affine(1, 0, x0, 0, -1, y0 + SIDE), dst_crs=f'EPSG:{CRS}', dst_nodata=np.nan, resampling=Resampling.bilinear); A = np.where(np.isnan(A), B, A)
    return A


def tile(i, j, whole=False):
    """One 1500 m tile as 1 m heights (2 cm steps), or None where nobody measured. whole: also beyond the district line, and older lidar where the 2021 survey is empty."""
    here, more, old = _lists()
    if not whole: return _survey(*here[i, j]) if (i, j) in here else None
    f = TILES / f'whole_{i}_{j}.npz'; t = here.get((i, j)) or more.get((i, j)); c = _survey(*t) if t else None
    if c is not None and c.shape == (SIDE, SIDE) and (c != -32768).all(): return c
    if not f.exists():
        import tempfile
        A = _older(i, j, np.full((SIDE, SIDE), np.nan, 'f4') if c is None or c.shape != (SIDE, SIDE) else np.where(c == -32768, np.nan, c / 50.).astype('f4'))
        with tempfile.TemporaryDirectory(dir=TILES) as d: _keep(f, A, d)
    c = np.load(f)['cm']; return c if (c != -32768).any() else None


def mosaic(x0, y0, nx, ny, res=2, whole=False):
    """[ny, nx] heights in m, row 0 = south, nan where nobody measured. Corners in UTM 19N."""
    Z = np.full((ny, nx), np.nan, 'f4')
    for i in range(int(x0 // SIDE), int((x0 + nx * res) // SIDE) + 1):
        for j in range(int(y0 // SIDE), int((y0 + ny * res) // SIDE) + 1):
            c = tile(i, j, whole)
            if c is None or c.ndim < 2: continue
            a = np.where(c == -32768, np.nan, c / 50.).astype('f4'); h = a.shape[0] // res; a = a[:h * res, :h * res].reshape(h, res, h, res).mean((1, 3))[::-1]
            c0 = int((i * SIDE - x0) // res); r0 = int((j * SIDE - y0) // res); r1, r2, c1, c2 = max(r0, 0), min(r0 + h, ny), max(c0, 0), min(c0 + h, nx)
            if r2 > r1 and c2 > c1: Z[r1:r2, c1:c2] = a[r1 - r0:r2 - r0, c1 - c0:c2 - c0]
    return Z


def openings(Z, x0, y0, res=2, reach=30):
    """Cut the ground at every mapped crossing, from the lowest spot within `reach` m on one side to the lowest on the opposite side. -> new ground, number cut"""
    from pyproj import Transformer
    xc = np.array([r[:2] for r in json.loads((ROOT / 'docs/network/crossings_all_v2.json').read_text())['rows']], float); x, y = Transformer.from_crs(4326, CRS, always_xy=True).transform(xc[:, 0], xc[:, 1])
    out = Z.copy(); w = int(reach / res); a, b = np.mgrid[-w:w + 1, -w:w + 1]; ring = a * a + b * b <= w * w; ang = np.arctan2(a, b); n = 0
    for cx, cy in zip(((x - x0) / res).astype(int), ((y - y0) / res).astype(int)):
        if not (w < cy < Z.shape[0] - w - 1 and w < cx < Z.shape[1] - w - 1): continue
        W = Z[cy - w:cy + w + 1, cx - w:cx + w + 1]; ok = ring & np.isfinite(W)
        if ok.sum() < 20: continue
        p = np.unravel_index(np.where(ok, W, 9e9).argmin(), W.shape); turn = np.abs(np.angle(np.exp(1j * (ang - ang[p])))); far = ok & (turn > 2 * np.pi / 3) & (a * a + b * b >= 9)
        if not far.any(): continue
        s = np.unravel_index(np.where(far, W, 9e9).argmin(), W.shape); m = 2 * max(abs(p[0] - s[0]), abs(p[1] - s[1])) + 1
        for t in np.linspace(0, 1, m):
            g, h = cy - w + int(round(p[0] + (s[0] - p[0]) * t)), cx - w + int(round(p[1] + (s[1] - p[1]) * t)); out[g:g + 2, h:h + 2] = np.fmin(out[g:g + 2, h:h + 2], W[p] + (W[s] - W[p]) * t)
        n += 1
    return out, n


def inside(outline, x0, y0, nx, ny, res):
    """[ny, nx] True inside a lon/lat outline (GeoJSON geometry)."""
    from pyproj import Transformer; from shapely.geometry import shape; from shapely.ops import transform; from rasterio.features import rasterize; from affine import Affine
    g = transform(Transformer.from_crs(4326, CRS, always_xy=True).transform, shape(outline)); return rasterize([(g, 1)], (ny, nx), transform=Affine(res, 0, x0, 0, res, y0), dtype='uint8') > 0


def box(outline, pad=100, step=100):
    from pyproj import Transformer; from shapely.geometry import shape; from shapely.ops import transform
    b = transform(Transformer.from_crs(4326, CRS, always_xy=True).transform, shape(outline)).bounds; x0, y0 = [int((v - pad) // step * step) for v in b[:2]]; return x0, y0, int((b[2] + pad - x0) // step + 1) * step, int((b[3] + pad - y0) // step + 1) * step


def _dips(Z, tol):
    """Dip number of every square (0 = none), and for each dip its bottom square, depth and volume. Uses the same filling as prep/dips.py."""
    from scipy.ndimage import label
    F = fill(Z); d = np.where(np.isfinite(Z), F - np.where(np.isfinite(Z), Z, 0), 0); lab, n = label(d > .02, np.ones((3, 3))); i = np.nonzero(lab.ravel())[0]; k = lab.ravel()[i]; o = np.lexsort((Z.ravel()[i], k)); first = np.unique(k[o], return_index=True)[1]
    deep = np.zeros(n + 1); np.maximum.at(deep, k, d.ravel()[i]); bottom = np.zeros(n + 1, int); bottom[1:] = i[o][first]; vol = np.bincount(k, d.ravel()[i], n + 1); return lab, bottom, deep, vol


@nb.njit(cache=True)
def _fill(Z):
    ny, nx = Z.shape; L = np.full((ny, nx), np.inf, np.float32); h = [(np.float32(0), 0)]; h.pop()
    for r in range(ny):
        for c in range(nx):
            if np.isnan(Z[r, c]): continue
            e = r == 0 or c == 0 or r == ny - 1 or c == nx - 1
            if not e: e = np.isnan(Z[r - 1, c]) or np.isnan(Z[r + 1, c]) or np.isnan(Z[r, c - 1]) or np.isnan(Z[r, c + 1])
            if e: L[r, c] = Z[r, c]; heapq.heappush(h, (Z[r, c], r * nx + c))
    while len(h):
        l, i = heapq.heappop(h); r, c = i // nx, i % nx
        for a in range(max(r - 1, 0), min(r + 2, ny)):
            for b in range(max(c - 1, 0), min(c + 2, nx)):
                if not np.isnan(Z[a, b]) and L[a, b] == np.inf: L[a, b] = max(l, Z[a, b]); heapq.heappush(h, (L[a, b], a * nx + b))
    return L


def fill(Z):
    """Lowest level at which water can leave each square (priority flood from the edges of the known ground)."""
    return _fill(np.asarray(Z, 'f4'))


@nb.njit(cache=True)
def _cut(Z, rows, cols, far):
    """From each bottom square, a straight cut to the nearest lower ground within far[i] squares. -> number cut"""
    ny, nx = Z.shape; n = 0
    for i in range(len(rows)):
        r, c, w = rows[i], cols[i], far[i]; z0 = Z[r, c]; best = w * w + 1; rt = ct = -1
        for ring in range(1, w + 1):                         # square rings outward; stop when no nearer square can follow
            if ring * ring >= best: break
            for a in range(-ring, ring + 1):
                for b in range(-ring, ring + 1, 1 if abs(a) == ring else 2 * ring):
                    y, x = r + a, c + b; d = a * a + b * b
                    if d < best and 0 <= y < ny and 0 <= x < nx and Z[y, x] < z0 - .02: best = d; rt = y; ct = x
        if rt < 0: continue
        zt = Z[rt, ct]; m = 2 * max(abs(rt - r), abs(ct - c)) + 1
        for j in range(m):
            t = j / max(m - 1, 1); g = int(round(r + (rt - r) * t)); h = int(round(c + (ct - c) * t)); v = z0 + (zt - z0) * t
            for y in range(g, min(g + 2, ny)):
                for x in range(h, min(h + 2, nx)):
                    if Z[y, x] > v: Z[y, x] = v
        n += 1
    return n


def hidden_culverts(Z, road, res=2, reach=150, near=60, big_ha=.5, deep=.3, passes=4):
    """Lidar cannot see small culverts and pipes, so banks turn valleys into ponds. A hollow deeper than `deep` whose bottom is NOT on a road gets a straight cut to the
    nearest lower ground within `near` m, or within `reach` m when it is bigger than `big_ha` (a valley that size has an outlet). A hollow with its bottom on a road is a
    street sag: it is real, and it stays. -> ground, number cut"""
    Z = np.array(Z, 'f4'); total = 0
    for _ in range(passes):
        lab, bottom, dp, vol = _dips(Z, .02); size = np.bincount(lab.ravel(), minlength=len(dp)) * res ** 2 / 1e4; q = np.nonzero((dp > deep) & ~road.ravel()[bottom])[0]; q = q[q > 0]
        r, c = np.divmod(bottom[q], Z.shape[1]); n = _cut(Z, r, c, np.where(size[q] >= big_ha, reach, near) // res); total += n
        if n == 0: break
    return Z, total


@nb.njit(cache=True)
def _lower(Z, lab, r, c, w, h):
    """Nearest square at least 0.3 m lower than h that is not in a hollow."""
    ny, nx = Z.shape; best = w * w + 1; o = (-1, -1)
    for ring in range(1, w + 1):
        if ring * ring >= best: break
        for a in range(-ring, ring + 1):
            for b in range(-ring, ring + 1, 1 if abs(a) == ring else 2 * ring):
                y, x = r + a, c + b; d = a * a + b * b
                if d < best and 0 <= y < ny and 0 <= x < nx and lab[y, x] == 0 and Z[y, x] < h - .3: best = d; o = (y, x)
    return o


def street_drains(Z, road, k, res=2, reach=400, deep=.1, far=0, under=None):
    """Every hollow whose bottom is on a road has a storm drain. It comes out at the nearest lower ground that is not itself a hollow. under: the same ground with the tunnels cut in, which lie below the street: a drain may end in one. -> [from y, from x, to y, to x] in squares of k x k, bottom squares"""
    lab, bottom, dp, vol = _dips(Z, .02); nx = Z.shape[1]; w = int(reach / res); out = []; at = []; U = Z if under is None else under; L = lab if under is None else np.where(under < Z, 0, lab).astype(lab.dtype)
    for q in np.nonzero(dp > deep)[0]:
        r, c = divmod(bottom[q], nx)
        if not road[r, c]: continue
        y, x = _lower(U, L, r, c, w, Z[r, c])
        if y < 0 and far: y, x = _lower(U, L, r, c, int(far / res), Z[r, c])
        if y < 0: continue
        f = (r // k, c // k, y // k, x // k)
        if f[:2] != f[2:]: out.append(f); at.append((r, c))
    return np.array(out, int).reshape(-1, 4), np.array(at, int).reshape(-1, 2)


@nb.njit(cache=True)
def _downhill(Z, area, corners=True):
    """Walk in from the edges in order of level; every square points at the one that let its water out (corners: also over a corner). -> next square, m2 of land above each"""
    ny, nx = Z.shape; to = np.full(ny * nx, -1, np.int64); seen = np.zeros((ny, nx), np.bool_); order = np.empty(ny * nx, np.int64); n = 0; h = [(np.float32(0), 0)]; h.pop()
    for r in range(ny):
        for c in range(nx):
            if np.isnan(Z[r, c]): continue
            e = r == 0 or c == 0 or r == ny - 1 or c == nx - 1
            if not e: e = np.isnan(Z[r - 1, c]) or np.isnan(Z[r + 1, c]) or np.isnan(Z[r, c - 1]) or np.isnan(Z[r, c + 1])
            if e: seen[r, c] = True; heapq.heappush(h, (Z[r, c], r * nx + c))
    while len(h):
        l, i = heapq.heappop(h); order[n] = i; n += 1; r, c = i // nx, i % nx
        for a in range(max(r - 1, 0), min(r + 2, ny)):
            for b in range(max(c - 1, 0), min(c + 2, nx)):
                if (corners or a == r or b == c) and not np.isnan(Z[a, b]) and not seen[a, b]: seen[a, b] = True; to[a * nx + b] = i; heapq.heappush(h, (max(l, Z[a, b]), a * nx + b))
    A = area.copy().ravel()
    for j in range(n - 1, -1, -1):
        i = order[j]
        if to[i] >= 0: A[to[i]] += A[i]
    return to, A, order[:n]


def outfalls(low, on, dx, brook_m2=.25e6):
    """Where the pipes of each square come out: downhill until a brook starts (brook_m2 of land above it). low: lowest ground of each square. -> flat index of the outfall square, -1 off the land"""
    Z = np.where(on, low, np.nan).astype('f4'); to, A, order = _downhill(Z, np.where(on, dx * dx, 0.).astype('f8')); out = np.full(Z.size, -1)
    return _follow(to, A, order, brook_m2, out)


def channel(km2):
    """Width and mean depth in m of a Massachusetts river at the top of its banks, from the land above it. Width: Bent and Waite 2013 (USGS SIR 2013-5155), 15.0418 x DA^0.4038 in feet and square miles, as MassDOT quotes it.
    Depth: the line through the 365 crossings of the Massachusetts Stream Crossings Project held in docs/network/crossings_ma.json (0.03 to 20 km2, all within a third; larger rivers are on the same line, not checked)."""
    return .3048 * 15.0418 * (km2 / 2.58999) ** .4038, .233 * km2 ** .290


@nb.njit(cache=True)
def _bed(Z, low, at, to, A, order, brook, wide, deep, pond):
    """Beds from the top of the land down. A bed lies `deep` below its banks (the middle height of the ground just beside it) if the lidar did not already see it that low, falls evenly on its way down, and is `wide` across."""
    n = 0; ny, nx = Z.shape; Z0 = Z.copy() if deep.max() > 0 else Z; res = 2.
    for i in order:
        if A[i] < brook or deep[i] <= 0: continue
        r, c = at[i] // nx, at[i] % nx; w = wide[i] / 2; m = int((w + 12) / res) + 1; q = []
        for y in range(max(r - m, 0), min(r + m + 1, ny)):
            for x in range(max(c - m, 0), min(c + m + 1, nx)):
                d = np.hypot(y - r, x - c) * res
                if w < d <= w + 12 and Z0[y, x] == Z0[y, x]: q.append(Z0[y, x])
        if len(q) > 8: low[i] = min(low[i], np.median(np.array(q)) - deep[i])
    # a pond stays at its level behind its dam: nothing on the way down to it is dug below that
    if pond.any():
        floor = np.full(len(low), -np.inf, low.dtype)
        for i in order:
            floor[i] = low[i] if pond[i] else (floor[to[i]] if to[i] >= 0 else -np.inf)
            if low[i] < floor[i]: low[i] = floor[i]
    # the profile: never up on the way down, and between two spots where the lidar saw it that low it falls evenly, not in steps
    B = low.copy(); up = np.zeros(len(low), np.int64); down = np.zeros(len(low), np.int64); then = low.copy()
    for i in order[::-1]:
        j = to[i]
        if A[i] >= brook and j >= 0 and B[i] < B[j]: B[j] = B[i]; up[j] = up[i] + 1
    for i in order:
        j = to[i]
        if j < 0: continue
        if up[j] == 0: down[i] = 1; then[i] = B[j]
        elif down[j] > 0: down[i] = down[j] + 1; then[i] = then[j]
    for i in range(len(low)):
        if up[i] > 0 and down[i] > 0: B[i] += (then[i] - B[i]) * up[i] / (up[i] + down[i])
    low[:] = B
    for i in order[::-1]:
        j = to[i]
        if A[i] < brook or j < 0: continue
        r, c = at[i] // nx, at[i] % nx; g, h = at[j] // nx, at[j] % nx; m = max(abs(g - r), abs(h - c)) + 1; cut = False; e = max(wide[i] / 2 / res, 1.); k = int(e)
        for q in range(2 * m - 1):
            t = q / max(2 * m - 2, 1); y0, x0 = r + (g - r) * t, c + (h - c) * t
            for y in range(max(int(y0) - k, 0), min(int(y0) + k + 2, ny)):
                for x in range(max(int(x0) - k, 0), min(int(x0) + k + 2, nx)):
                    if (y - y0) ** 2 + (x - x0) ** 2 <= e * e and Z[y, x] > low[i]: cut |= Z[y, x] > low[i] + .1; Z[y, x] = low[i]
        n += cut
    return n


def open_beds(G, brooks):
    """The passage between two squares is read strip by strip, from the lowest spot of one side to the lowest of the other. Where a strip holds a second low spot, away from the bed, the bank between the two counted as a wall across a bed that is really open: about one step in a hundred, up to several metres high, each a dam that sends the brook into the street. Here the passage of a brook to the next square on its way down is as low as its bed, over the width of the bed."""
    s = G['s'][..., 0]; low = np.where(s < 9000, s, np.nan).astype('f4'); ny, nx = low.shape; to, A, _ = _downhill(low, np.where(np.isfinite(low), float(G['dx'] ** 2), 0.), False); zx, zy = G['zx'].copy(), G['zy'].copy(); n = np.maximum((channel(A / 1e6)[0] / G['res']).astype(int), 1).clip(1, G['k']); shut = 0
    for i in np.flatnonzero(brooks.ravel() & (to >= 0)):
        (r, c), (a, b) = divmod(i, nx), divmod(to[i], nx); e = zx[r, min(b, c)] if a == r else zy[min(a, r), b]; sill = max(low[r, c], low[a, b]); shut += e[0] > sill + .3; e[:n[i]] = np.minimum(e[:n[i]], sill)
    print('walls across brooks opened:', int(shut)); return dict(G, zx=zx, zy=zy)


def ponds(Z, least_ha=1., res=2):
    """[cell] True where the lidar saw a pond or lake: ground flat to 2 cm over least_ha or more. (The lidar sees the top of the water, and the state has made it level.)"""
    from scipy.ndimage import binary_dilation, label, maximum_filter, minimum_filter
    F = np.where(np.isfinite(Z), Z, -999.); flat = (maximum_filter(F, 3) - minimum_filter(F, 3) <= .021) & np.isfinite(Z); L, n = label(flat)
    if not n: return flat
    size = np.bincount(L.ravel()) * res * res >= least_ha * 1e4; size[0] = False; hi = np.full(n + 1, -np.inf); lo = np.full(n + 1, np.inf); np.maximum.at(hi, L.ravel(), F.ravel()); np.minimum.at(lo, L.ravel(), F.ravel()); size &= hi - lo <= .3
    m = size[L]; edge = binary_dilation(m) & ~m & np.isfinite(Z); return m | (edge & (np.abs(F - maximum_filter(np.where(m, F, -999.), 3)) <= .05))


def river_squares(Z, street, brooks, k=10, reach=5, over=.3, share=.5):
    """[square] True where a river fills the square though its path runs through another: at least `share` of it lies no more than `over` m above the bed of the nearest brook square, or is water that the lidar saw (flat to 2 cm over a hectare or more, less than 4 m above that bed); at most `reach` squares away."""
    from scipy.ndimage import distance_transform_edt, label, maximum_filter, minimum_filter
    ny, nx = brooks.shape; cut = lambda A: np.where(np.isfinite(A[:ny * k, :nx * k]), A[:ny * k, :nx * k], 9999.)
    if not brooks.any(): return np.zeros((ny, nx), bool)
    S = cut(street); flat = (maximum_filter(S, 3) - minimum_filter(S, 3) <= .021) & (S < 9000); L, n = label(flat); size = np.bincount(L.ravel(), minlength=n + 1) * 4 >= 1e4; size[0] = False; seen = size[L].reshape(ny, k, nx, k)
    F = cut(Z).reshape(ny, k, nx, k); far, (r, c) = distance_transform_edt(~brooks, return_indices=True); bed = F.min((1, 3))[r, c][:, None, :, None]
    return (far <= reach) & (((F <= bed + over) | (seen & (F < bed + 4))).mean((1, 3)) >= share)


def tunnels(Z, x0, y0, k=10, res=2):
    """Cuts the beds of the mapped tunnels into the ground (prep/tunnels.py), at their own width and depth. -> ground, [square] width of the tunnel in it, 0 where there is none"""
    Z = np.array(Z, 'f4'); f = ROOT / 'flood/data/tunnels.npz'; wide = np.zeros((Z.shape[0] // k, Z.shape[1] // k)); q = np.load(f); P, low, w = q['xy'], q['floor'], q['width']; P = np.asarray(P, float); at = np.r_[0, np.cumsum(q['n'])]
    for a, b in zip(at, at[1:]):
        L = P[a:b]
        if L[:, 0].max() < x0 or L[:, 1].max() < y0 or L[:, 0].min() > x0 + Z.shape[1] * res or L[:, 1].min() > y0 + Z.shape[0] * res: continue
        s = np.arange(b - a); t = np.arange(0, b - a - 1 + 1e-6, .2); x, y, h, v = (np.interp(t, s, u) for u in (L[:, 0], L[:, 1], low[a:b], w[a:b])); was = None
        for x_, y_, h_, v_ in zip((x - x0) / res, (y - y0) / res, h, v):
            r, c = int(y_), int(x_)
            if not (2 <= r < Z.shape[0] - 3 and 2 <= c < Z.shape[1] - 3): was = None; continue
            if was and was[0] != r and was[1] != c: Z[was[0], c] = min(Z[was[0], c], h_)      # a step over a corner would be a wall inside the tunnel
            was = r, c
            m = max(v_ / 2 / res, .5); i, j = np.mgrid[r - 2:r + 3, c - 2:c + 3]; on = np.hypot(i + .5 - y_, j + .5 - x_) <= m; on[2, 2] = True; o = Z[r - 2:r + 3, c - 2:c + 3]; o[on & (o > h_)] = h_
            if r // k < wide.shape[0] and c // k < wide.shape[1]: wide[r // k, c // k] = max(wide[r // k, c // k], v_)
    return Z, wide


def brook_beds(Z, k=10, res=2, brook_m2=.25e6, dig=False, comes_in=(), deeper=1., least=0., pond=None, tunnel=None):
    """A brook never ends in a hole: where brook_m2 of land or more drains through, the bed is cut so that it never rises on its way down. Squares of k x k.
    Beds go from square to square over a side, never over a corner, where a flow would find only a slit. dig: the bed also gets the width and depth of a river of its size (channel). comes_in: [(square row, column, m2 of land above)] of the rivers that enter here. pond: [square] True where a pond or lake stands; it keeps its level. tunnel: [square] width of a tunnel that is cut there already (tunnels); the brook keeps to it. -> ground, places cut, True where a brook runs"""
    Z = np.array(Z, 'f4'); ny, nx = Z.shape[0] // k, Z.shape[1] // k; B = np.where(np.isfinite(Z[:ny * k, :nx * k]), Z[:ny * k, :nx * k], np.inf).reshape(ny, k, nx, k).transpose(0, 2, 1, 3).reshape(ny, nx, k * k)
    a = B.argmin(2); low = np.take_along_axis(B, a[..., None], 2)[..., 0]; r, c = np.indices((ny, nx)); at = (r * k + a // k) * Z.shape[1] + c * k + a % k; low = np.where(np.isfinite(low), low, np.nan); land = np.isfinite(B).sum(2) * float(res * res)
    for y, x, m2 in comes_in: land[y, x] += m2
    to, A, order = _downhill(low.astype('f4'), land, False); w, d = channel(A / 1e6) if dig else (np.zeros(A.size), np.zeros(A.size)); d = np.maximum(d * np.broadcast_to(deeper, (ny, nx)).ravel(), np.broadcast_to(least, (ny, nx)).ravel() * (d > 0)); still = np.zeros(A.size, bool) if pond is None else pond.ravel(); d[still] = 0
    if tunnel is not None: u = tunnel.ravel() > 0; w = np.where(u, tunnel.ravel(), w); d = np.where(u, 1e-3, d)      # no bed of its own inside a tunnel
    n = _bed(Z, low.astype('f4').ravel(), at.ravel(), to, A, order, brook_m2, w, d, still); return Z, n, (A >= brook_m2).reshape(ny, nx) & np.isfinite(low)


def lidded(Z, k, tunnel, brook_m2=.25e6, comes_in=(), res=2, gap=300):
    """Where the water of a covered tunnel goes in and comes out, from the ground with its bed cut in. gap: where its way leaves the mapped tunnel and is back in it within so many metres, it was covered all along: the squares of the way run beside the line of the map. -> [square] True where it is covered, lowest ground of every square, [square] the square where its water comes out (itself outside a tunnel), [(from, to)] the brooks that run into a tunnel and where they come out"""
    ny, nx = tunnel.shape; low = np.where(np.isfinite(Z[:ny * k, :nx * k]), Z[:ny * k, :nx * k], np.inf).reshape(ny, k, nx, k); land = np.isfinite(low).sum((1, 3)) * float(res * res); low = low.min((1, 3)); low = np.where(np.isfinite(low), low, np.nan).astype('f4')
    for y, x, m2 in comes_in: land[y, x] += m2
    to, A, order = _downhill(low, land, False); u = tunnel.ravel() > 0; end = np.arange(u.size)
    for i in np.flatnonzero(u & (to >= 0)):
        way = []; j = to[i]
        while j >= 0 and not u[j] and len(way) * k * res < gap: way.append(j); j = to[j]
        if way and j >= 0 and u[j]: u[way] = True
    for i in order[u[order]]:
        if to[i] >= 0: end[i] = end[to[i]]      # order runs from the way out upwards
    return u.reshape(ny, nx), low, end, [(i, end[i_]) for i in np.flatnonzero(~u & (to >= 0) & (A >= brook_m2)) for i_ in [to[i]] if u[i_] and end[i_] != i]


@nb.njit(cache=True)
def _follow(to, A, order, brook, out):
    for i in order: out[i] = i if A[i] >= brook or to[i] < 0 else out[to[i]]
    return out


def roads(x0, y0, nx, ny, res=2, half=4):
    """[ny, nx] True within `half` m of a road line."""
    from pyproj import Transformer; from shapely.geometry import LineString, box as B; from rasterio.features import rasterize; from affine import Affine
    f = Transformer.from_crs(4326, CRS, always_xy=True).transform; out = []; w = B(x0, y0, x0 + nx * res, y0 + ny * res)
    for s in json.loads((ROOT / 'docs/graph_segments.json').read_text())['geo']:
        for p in (s if isinstance(s[0], list) else [s]):
            a = np.array(p); X, Y = f(np.cumsum(a[0::2]) / 1e5, np.cumsum(a[1::2]) / 1e5)
            if len(X) > 1 and X.max() > x0 and X.min() < x0 + nx * res and Y.max() > y0 and Y.min() < y0 + ny * res: out.append(LineString(np.c_[X, Y]).buffer(half))
    return rasterize([(g, 1) for g in out], (ny, nx), transform=Affine(res, 0, x0, 0, res, y0), dtype='uint8') > 0 if out else np.zeros((ny, nx), bool)


def deck(e, step=2., steep=.12):
    """Heights along one road, every `step` m, with bridge gaps closed: the lidar ground has bridges taken out. A gap is bridged when it is deeper than `steep` times half its width. Dips and underpasses are gentler and stay."""
    from scipy.ndimage import grey_closing
    e = np.asarray(e, float); out = e.copy()
    for w in (5, 7, 11, 15, 21, 31):
        if len(e) >= 3: c = grey_closing(e, w, mode='nearest'); out = np.where(c - e > steep * (w - 1) * step / 2, np.maximum(out, c), out)
    return out
