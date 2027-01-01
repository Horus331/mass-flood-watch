"""The District in rectangles for the fine water (rules/everywhere.md, how pieces meet).
python -m flood.site.rects [side of a core, m] [overlap beyond a core, m]  -> how many rectangles, their land and what they cost"""
import sys
import numpy as np
import shapely
from pyproj import Transformer
from shapely.geometry import box, shape
from flood import places
from flood.pieces import terrain as T
from flood.site import base

GRID = 60      # squares of 20, 2 and 3 m all fit


def cut(basin, land, side=6000, over=180):
    """One basin -> [(west, south, width, height of the rectangle to compute, km2 of the District in its core, (west, south, east, north) of the core)]. Cores touch and don't overlap; the rectangle reaches `over` beyond its core where the basin goes on."""
    to = Transformer.from_crs(4326, T.CRS, always_xy=True).transform; g = shapely.transform(shape(places.place(basin)[0]), to, interleaved=False).buffer(0); own = g.intersection(land); rects = []
    if own.area < 1e4: return rects
    a, b, c, d = own.bounds; a, b = (np.floor(v / GRID) * GRID for v in (a, b)); c, d = (np.ceil(v / GRID) * GRID for v in (c, d)); nx, ny = (max(1, int(np.ceil((v - u) / side))) for u, v in ((a, c), (b, d))); X, Y = (np.round(np.linspace(u, v, n + 1) / GRID) * GRID for u, v, n in ((a, c, nx), (b, d, ny))); o = int(np.ceil(over / GRID) * GRID)
    for x, x1 in zip(X, X[1:]):
        for y, y1 in zip(Y, Y[1:]):
            core = own.intersection(box(x, y, x1, y1))
            if core.area < 1e4: continue
            p, q, r, s = core.bounds; x_, y_ = (np.floor(v / GRID) * GRID - o for v in (p, q)); rects.append((int(x_), int(y_), int(np.ceil(r / GRID) * GRID + o - x_), int(np.ceil(s / GRID) * GRID + o - y_), core.area / 1e6, (x, y, x1, y1), g.intersection(box(x_, y_, np.ceil(r / GRID) * GRID + o, np.ceil(s / GRID) * GRID + o)).area / 1e6))
    return rects


def all_of(side=6000, over=180): land = base.outline(); return {b: r for b in places.names() if (r := cut(b, land, side, over))}


if __name__ == '__main__':
    side, over = [int(v) for v in sys.argv[1:]] + [6000, 180][len(sys.argv) - 1:]; A = all_of(side, over); R = [r for v in A.values() for r in v]; own, run = sum(r[4] for r in R), np.array([r[6] for r in R])
    print(len(A), 'basins,', len(R), 'rectangles,', round(own), 'km2 of the District,', round(run.sum()), 'km2 computed; the largest', round(run.max(), 1), 'km2, the middle one', round(float(np.median(run)), 1))
