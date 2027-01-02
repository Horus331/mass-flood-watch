"""The District in rectangles for the fine water (rules/everywhere.md, how pieces meet).
python -m flood.site.rects <list of the hours run, such as site_c_dec28> [side of a core, m] [overlap beyond a core, m]  -> how many rectangles, their land and what they cost
python -m flood.site.rects join <folder of small files of everywhere.py> <out folder> <the same list> [some: a trial, pieces may be missing]  -> one file for 9 x 9 km of the page: fine_<west>_<south>.bin with top (pack.code), since and until (hours with 15 cm, 255 never), south row first; and have: where a rectangle was computed"""
import json, sys
from pathlib import Path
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


def together(list_file):
    """The basins that a run computes as one piece (its "join" in experiments/<list>.json) are cut as one here too; cut apart, a river on their border would leave the land there."""
    J = json.loads((Path(__file__).resolve().parents[1] / f'experiments/{list_file}.json').read_text()).get('join', []); places.join(J); return {b for g in J for b in g[:-1]}


def all_of(list_file, side=6000, over=180): gone = together(list_file); land = base.outline(); return {b: r for b in places.names() if b not in gone and (r := cut(b, land, side, over))}


def missing(folder, list_file):
    """Rectangles of the list that have no file in the folder: a hole in the map that nobody would see."""
    there = {tuple(f.stem.split('_')[i] for i in (0, -2, -1)) for f in Path(folder).glob('*.npz')}; return [(b, r[0], r[1]) for b, R in all_of(list_file).items() for r in R if (b, str(r[0]), str(r[1])) not in there]


def off_grid(list_file, res=3):
    """Rectangles whose fine squares would not stand on the grid of the map: the joining can't take them."""
    from flood.site.everywhere import D, first
    bad = []
    for b, R in all_of(list_file).items():
        bx, by = T.box(places.place(b)[0])[:2]
        for r in R: a, c = first(r[0], r[1], bx, by); bad += [(b, r[0], r[1])] if (bx + c * D) % res or (by + a * D) % res else []
    return bad


def join(folder, out, list_file, side=9000, res=3, over=180):
    """Each core from its own rectangle; where two basins share a town square on their line, the deeper water."""
    from flood.site import pack
    together(list_file); roads = []; n = side // res; B = {}; land = base.outline(); known = {}; new = lambda: dict(top=np.zeros((n, n), 'u1'), since=np.full((n, n), 255, 'u1'), until=np.full((n, n), 255, 'u1'), have=np.zeros((n, n), 'u1'))
    for f in sorted(Path(folder).glob('*.npz')):
        z = np.load(f); a = json.loads(str(z['about'])); assert a['res'] == res and a['x0'] % res == a['y0'] % res == 0; cores = known.setdefault(a['basin'], cut(a['basin'], land, over=over)); h, w = z['top'].shape
        inside = lambda c: max(min(c[2], a['x0'] + w * res) - max(c[0], a['x0']), 0) * max(min(c[3], a['y0'] + h * res) - max(c[1], a['y0']), 0); core = max((c[5] for c in cores), key=inside); i0, j0, i1, j1 = (int(round(v)) for v in ((max(core[1], a['y0']) - a['y0']) / res, (max(core[0], a['x0']) - a['x0']) / res, min((core[3] - a['y0']) / res, h), min((core[2] - a['x0']) / res, w)))
        if 'road' in z.files:      # a road point counts from the rectangle whose core holds it, as the squares do: the rim is where flow is forced in
            xy = z['xy']; m = (xy[:, 0] >= core[0]) & (xy[:, 0] < core[2]) & (xy[:, 1] >= core[1]) & (xy[:, 1] < core[3]); roads.append([z[k][m] for k in ('road', 'xy', 'cm', 'cm20')])
        y, x = int(a['y0']) // res + i0, int(a['x0']) // res + j0; P = {k: z[k][i0:i1, j0:j1] for k in ('top', 'since', 'until')}; ok = ~z['outside'][i0:i1, j0:j1]; H, W = ok.shape
        for v in range(y // n, (y + H - 1) // n + 1):
            for u in range(x // n, (x + W - 1) // n + 1):
                r0, r1, q0, q1 = max(y, v * n), min(y + H, v * n + n), max(x, u * n), min(x + W, u * n + n); S, D = np.s_[r0 - y:r1 - y, q0 - x:q1 - x], np.s_[r0 - v * n:r1 - v * n, q0 - u * n:q1 - u * n]; b = B.setdefault((u, v), new()); take = ok[S] & ((b['have'][D] == 0) | (P['top'][S] > b['top'][D]))
                for k in P: b[k][D] = np.where(take, P[k][S], b[k][D])
                b['have'][D] |= ok[S]
    if roads:      # where two basins share a point on their line, the deeper water
        road, xy, cm, cm20 = (np.concatenate(v) for v in zip(*roads)); k = np.c_[road, np.round(xy * 10)].astype('i8'); _, one, at = np.unique(k, axis=0, return_index=True, return_inverse=True); at = at.ravel(); deep = [np.zeros(len(one), 'i4') for _ in range(2)]; [np.maximum.at(d, at, v) for d, v in zip(deep, (cm, cm20))]; Path(out).mkdir(parents=True, exist_ok=True); np.savez_compressed(Path(out) / 'roads.npz', road=road[one], xy=xy[one], cm=deep[0], cm20=deep[1]); print(len(one), 'road points,', len(road) - len(one), 'of them on a line between basins;', len(set(road[one][deep[0] >= 30].tolist())), 'roads with 30 cm')
    size = sum(pack.write(Path(out) / f'fine_{u * side}_{v * side}.bin', **b) for (u, v), b in B.items()); print(len(B), 'blocks,', round(size / 1e6, 2), 'MB'); return B


if __name__ == '__main__' and sys.argv[1:2] == ['join']:
    gone = missing(sys.argv[2], sys.argv[4]); print(len(gone), 'rectangles missing', gone[:5])
    if gone and sys.argv[5:] != ['some']: raise SystemExit('the map would have holes')
    join(*sys.argv[2:5])
elif __name__ == '__main__':
    side, over = [int(v) for v in sys.argv[2:]] + [6000, 180][len(sys.argv) - 2:]; A = all_of(sys.argv[1], side, over); R = [r for v in A.values() for r in v]; own, run = sum(r[4] for r in R), np.array([r[6] for r in R])
    print(len(A), 'basins,', len(R), 'rectangles,', round(own), 'km2 of the District,', round(run.sum()), 'km2 computed; the largest', round(run.max(), 1), 'km2, the middle one', round(float(np.median(run)), 1))
