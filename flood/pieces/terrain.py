"""Ground shape. Lidar tiles (half a metre, averaged to 1 m on disk) -> 2 m squares for any outline, with an opening cut at every mapped crossing so that brooks pass under roads."""
import json, os
from pathlib import Path
import numpy as np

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
