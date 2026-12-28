"""Street water on 1 m squares, only in tiles that chosen roads pass through (rules/finest.md). Rain, soil and drains come from the same pieces as the big run; brooks from above do not: this is the water of the street itself."""
import os
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from scipy.ndimage import maximum_filter
from .. import water
from ..core import piece
from . import terrain as T
from .steps import _squares


@piece('fine.streets', needs=['street_m', 'ground_m', 'box', 'road_points', 'grid', 'sags', 'paved_mm', 'soil_mm', 'joined_share', 'pipe_mmh'], gives=['point_fine_m'])
def streets(tray, roads=(), part=(0, 1), res=1, side=300, room=60, hours=3, fast=3., rough=.04, rough_soft=.1, sag_drain_m3s=.03):
    """The `hours` wettest hours of the storm in every tile of `side` m that one of `roads` passes through, with `room` metres of land around it. Ground: the laser map at `res` m, with the culverts and beds of the big run cut into it.
    Roughness by the paved share of the square. A sag drain takes water at the lowest point of its square. part (i, n): only every n-th tile, from the i-th. -> water over every road point in those tiles, the deepest within 2 m; nan elsewhere."""
    R, P = tray['road_points']; out = np.full(len(R), np.nan); x0, y0 = tray['box'][:2]; g = tray['grid']; D = int(g['dx']); low, on, flat, sx, sy = _squares(g); p, a = tray['paved_mm'], tray['joined_share']; ny, nx = on.shape; j = D // res; m = 2 // res; k = side // D; e = room // D
    stay = np.zeros((len(p), on.size), 'f4'); stay[:, flat] = np.where(p > 0, p * np.exp(-tray['pipe_mmh'] / np.maximum(p, 1e-6)), 0) * a + tray['soil_mm'] * (1 - a); stay = stay.reshape(len(p), ny, nx); n_ = np.full(on.size, rough_soft, 'f4'); n_[flat] = rough_soft + (rough - rough_soft) * np.clip(a * 2, 0, 1); n_ = n_.reshape(ny, nx)
    G = tray['ground_m'][:ny * D // 2, :nx * D // 2]; dug = np.minimum(np.nan_to_num(G - tray['street_m'][:G.shape[0], :G.shape[1]]), 0); drain = np.zeros((ny, nx), bool); drain[tray['sags'][:, 0], tray['sags'][:, 1]] = True; big = lambda v, n=j: np.repeat(np.repeat(v, n, 0), n, 1)
    r, c = ((P[:, 1] - y0) // side).astype(int), ((P[:, 0] - x0) // side).astype(int); ok = (r >= 0) & (c >= 0) & (P[:, 1] < y0 + ny * D) & (P[:, 0] < x0 + nx * D); tile = np.where(ok, r * 10000 + c, -1); todo = np.unique(tile[ok & np.isin(R, np.asarray(roads, int))])[part[0]::part[1]]
    def one(t):
        r0, c0 = max(t // 10000 * k - e, 0), max(t % 10000 * k - e, 0); r1, c1 = min((t // 10000 + 1) * k + e, ny), min((t % 10000 + 1) * k + e, nx); box = slice(r0, r1), slice(c0, c1); raw = T.mosaic(x0 + c0 * D, y0 + r0 * D, (c1 - c0) * j, (r1 - r0) * j, res=res, whole=True); ground = raw + big(dug[r0 * D // 2:r1 * D // 2, c0 * D // 2:c1 * D // 2], m)
        if not np.isfinite(ground).any(): return
        rain = stay[(slice(None), *box)]; h = min(hours, len(rain)); s = int(np.argmax(np.convolve(rain.mean((1, 2)), np.ones(h), 'valid'))); sink = np.zeros(raw.shape, 'f4')
        for y, x in np.argwhere(drain[box]): z = ground[y * j:y * j + j, x * j:x * j + j]; i = np.unravel_index(np.where(np.isfinite(z), z, np.inf).argmin(), z.shape); sink[y * j + i[0], x * j + i[1]] = sag_drain_m3s * 3.6e6 / res ** 2
        o = water.run_fine(ground, res, np.stack([big(v) for v in rain[s:s + h]]), h, rough=big(n_[box]), sink=sink, fast=fast); q = np.nonzero(tile == t)[0]; y, x = ((P[q, 1] - y0 - r0 * D) // res).astype(int), ((P[q, 0] - x0 - c0 * D) // res).astype(int); v = raw[y, x].astype(float)
        up = v.copy()
        for n in np.unique(R[q]): i = R[q] == n; up[i] = T.deck(np.nan_to_num(v[i], nan=9999.))      # a bridge is put back over the brook
        wet = np.where(o['top'] > -9000, np.nan_to_num(o['top'] - raw), 0); out[q] = np.where(up > v + .3, np.maximum(o['top'][y, x] - up, 0), np.maximum(maximum_filter(wet, 2 * m + 1)[y, x], 0))
    with ThreadPoolExecutor(os.cpu_count()) as X: list(X.map(one, todo.tolist()))
    return dict(point_fine_m=(R, out))
