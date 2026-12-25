"""Ground shape. Lidar tiles (half a metre, averaged to 1 m on disk) -> 2 m squares for any outline, with an opening cut at every mapped crossing so that brooks pass under roads."""
import heapq, json, os
from pathlib import Path
import numpy as np, numba as nb

ROOT = Path(__file__).resolve().parents[2]; TILES = Path(os.environ.get('FLOOD_TILES', ROOT / 'work/dips/t1')); SIDE, CRS = 1500, 6348


def mosaic(x0, y0, nx, ny, res=2, crs=CRS):
    """[ny, nx] heights in m, row 0 = south, nan where the 2021 lidar has none. Corners in UTM 19N."""
    Z = np.full((ny, nx), np.nan, 'f4'); idx = {tuple(k): f for k, f in json.loads((TILES.parent / 'idx.json').read_text())}
    for i in range(int(x0 // SIDE), int((x0 + nx * res) // SIDE) + 1):
        for j in range(int(y0 // SIDE), int((y0 + ny * res) // SIDE) + 1):
            f = idx.get((crs, i, j))
            if not f: continue
            c = np.load(TILES / Path(f).name)['cm']
            if c.ndim < 2: continue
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


def hidden_culverts(Z, road, res=2, reach=150, near=60, big_ha=.5, deep=.3, passes=4):
    """Lidar cannot see small culverts and pipes, so banks turn valleys into ponds. A hollow deeper than `deep` whose bottom is NOT on a road gets a straight cut to the
    nearest lower ground within `near` m, or within `reach` m when it is bigger than `big_ha` (a valley that size has an outlet). A hollow with its bottom on a road is a street sag: it is real, and it stays. -> ground, number cut"""
    Z = Z.copy(); w = int(reach / res); a, b = np.mgrid[-w:w + 1, -w:w + 1]; dist = np.hypot(a, b); dist[dist > w] = np.inf; total = 0; ny, nx = Z.shape
    for _ in range(passes):
        lab, bottom, dp, vol = _dips(Z, .02); n = 0; size = np.bincount(lab.ravel(), minlength=len(dp)) * res ** 2 / 1e4
        for q in np.nonzero(dp > deep)[0]:
            r, c = divmod(bottom[q], nx)
            if road[r, c]: continue
            r0, r1, c0, c1 = max(r - w, 0), min(r + w + 1, ny), max(c - w, 0), min(c + w + 1, nx); W = Z[r0:r1, c0:c1]; D = np.where(W < Z[r, c] - .02, dist[r0 - r + w:r1 - r + w, c0 - c + w:c1 - c + w], np.inf); p = np.unravel_index(D.argmin(), D.shape)
            if not np.isfinite(D[p]) or (D[p] > near / res and size[q] < big_ha): continue
            zt = W[p]; rt, ct = r0 + p[0], c0 + p[1]; m = 2 * max(abs(rt - r), abs(ct - c)) + 1; z0 = Z[r, c]
            for t in np.linspace(0, 1, m):
                g, h = int(round(r + (rt - r) * t)), int(round(c + (ct - c) * t)); Z[g:g + 2, h:h + 2] = np.fmin(Z[g:g + 2, h:h + 2], z0 + (zt - z0) * t)
            n += 1
        total += n
        if n == 0: break
    return Z, total


def street_drains(Z, road, k, res=2, reach=400, deep=.1):
    """Every hollow whose bottom is on a road has a storm drain. It comes out at the nearest lower ground that is not itself a hollow. -> [from y, from x, to y, to x] in squares of k x k, bottom squares"""
    lab, bottom, dp, vol = _dips(Z, .02); nx = Z.shape[1]; w = int(reach / res); out = []; at = []
    for q in np.nonzero(dp > deep)[0]:
        r, c = divmod(bottom[q], nx)
        if not road[r, c]: continue
        r0, c0 = max(r - w, 0), max(c - w, 0); W = np.where(lab[r0:r + w + 1, c0:c + w + 1] == 0, Z[r0:r + w + 1, c0:c + w + 1], np.nan); y, x = np.nonzero(W < Z[r, c] - .3)
        if not len(y): continue
        i = np.argmin((y + r0 - r) ** 2 + (x + c0 - c) ** 2); f = (r // k, c // k, (y[i] + r0) // k, (x[i] + c0) // k)
        if f[:2] != f[2:]: out.append(f); at.append((r, c))
    return np.array(out, int).reshape(-1, 4), np.array(at, int).reshape(-1, 2)


def roads(x0, y0, nx, ny, res=2, half=4):
    """[ny, nx] True within `half` m of a road line."""
    from pyproj import Transformer; from shapely.geometry import LineString, box as B; from rasterio.features import rasterize; from affine import Affine
    f = Transformer.from_crs(4326, CRS, always_xy=True).transform; out = []; w = B(x0, y0, x0 + nx * res, y0 + ny * res)
    for s in json.loads((ROOT / 'docs/graph_segments.json').read_text())['geo']:
        for p in (s if isinstance(s[0], list) else [s]):
            a = np.array(p); X, Y = f(np.cumsum(a[0::2]) / 1e5, np.cumsum(a[1::2]) / 1e5)
            if len(X) > 1 and X.max() > x0 and X.min() < x0 + nx * res and Y.max() > y0 and Y.min() < y0 + ny * res: out.append(LineString(np.c_[X, Y]).buffer(half))
    return rasterize([(g, 1) for g in out], (ny, nx), transform=Affine(res, 0, x0, 0, res, y0), dtype='uint8') > 0 if out else np.zeros((ny, nx), bool)
