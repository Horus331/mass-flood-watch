"""One storm through the whole first version, on Turing. ARG = a list file (flood/experiments/<name>.json: {"storms": [...], "k": 10}); the array index picks the storm.
Ground: every small river basin (HUC12) that touches the storm's roads, 2 m shape inside 20 m squares, culverts opened, street drains as pipes. Water: the storm's runoff file.
-> send/roads.npz: deepest water on every road (m), and send/summary.json"""
import json, time, numpy as np
from pathlib import Path
from flood import score, water
from flood.pieces import terrain as T

ROOT = Path(__file__).resolve().parents[2]


def road_points(ids):
    """2 m-spaced points along each road -> road number, x, y (UTM 19N)"""
    from pyproj import Transformer; from shapely.geometry import LineString
    f = Transformer.from_crs(4326, T.CRS, always_xy=True).transform; G = json.loads((ROOT / 'docs/graph_segments.json').read_text())['geo']; R, P = [], []
    for s in ids:
        for p in (G[s] if isinstance(G[s][0], list) else [G[s]]):
            a = np.array(p); X, Y = f(np.cumsum(a[0::2]) / 1e5, np.cumsum(a[1::2]) / 1e5)
            if len(X) < 2: continue
            l = LineString(np.c_[X, Y]); q = [l.interpolate(t).coords[0] for t in np.arange(0, l.length + 1, 2)]; P += q; R += [s] * len(q)
    return np.array(R), np.array(P)


def basins(P):
    """Outline of all small river basins (HUC12) that hold a road point."""
    from pyproj import Transformer; from shapely import STRtree, points; from shapely.geometry import mapping, shape; from shapely.ops import unary_union
    F = [shape(f['geometry']).buffer(0) for f in json.loads((ROOT / 'docs/network/basins/wbd_hu12_d3.geojson').read_text())['features']]; lo, la = Transformer.from_crs(T.CRS, 4326, always_xy=True).transform(P[::25, 0], P[::25, 1])
    hit = np.unique(STRtree(F).query(points(lo, la), predicate='within')[1]); return mapping(unary_union([F[i] for i in hit])), len(hit)


def runoff(storm, x, y):
    """[hour, square] mm/h left on the ground: paving (its connected part) and soil."""
    from pyproj import Transformer; from scipy.ndimage import uniform_filter
    z = np.load(ROOT / f'flood/data/storms/{storm}.npz'); L = np.load(ROOT / 'flood/data/land20.npz'); lo, la = Transformer.from_crs(T.CRS, 4326, always_xy=True).transform(x, y); i = np.abs(z['lat'][:, None] - la).argmin(0); j = np.abs(z['lon'][:, None] - lo).argmin(0)
    X, Y = Transformer.from_crs(T.CRS, 26986, always_xy=True).transform(x, y); B = L['box']; c = np.clip(((X - B[0]) // 20).astype(int), 0, L['paved'].shape[1] - 1); r = np.clip(((Y - B[1]) // 20).astype(int), 0, L['paved'].shape[0] - 1)
    paved = L['paved'] / 100.; near = uniform_filter(paved.astype('f4'), 25); joined = (paved[r, c] * np.minimum(1, .1 * np.sqrt(np.maximum(near[r, c] * 100, 0)))).astype('f4'); room = L['room'][r, c]; room = np.where(room > 7, 3, room)
    return (z['paved'][:, i, j] * joined + z['soil'][:, room, i, j] * (1 - joined)) / 100., float(z['rain'].sum(0)[i, j].mean() / 100)


def main(arg, index, out, limit=None):
    t = time.time(); J = json.loads((ROOT / 'flood' / arg).read_text()); storm = J['storms'][index]; k = J.get('k', 10); D = 2 * k; sets = [score.truth('open'), score.truth('tuning')]; ids = limit or next(s['storms'][storm]['roads'] for s in sets if storm in s['storms']); say = lambda *a: print(round(time.time() - t), *a, flush=True)
    R, P = road_points(ids); g, n = basins(P); x0, y0, w, h = T.box(g, step=D * 5); nx, ny = w // 2, h // 2; say(storm, len(ids), 'roads', n, 'basins', nx * ny * 4 / 1e6, 'km2 box')
    Z = T.mosaic(x0, y0, nx, ny); land = T.inside(g, x0, y0, nx, ny, 2); say('ground read; no lidar on', round(float(np.isnan(Z[land]).mean()), 3)); Zr = Z.copy(); Z, a = T.openings(Z, x0, y0); road = T.roads(x0, y0, nx, ny); Z, b = T.hidden_culverts(np.where(land, Z, np.nan), road); pipes, _ = T.street_drains(Z, road, k); say('crossings', a, 'hidden culverts', b, 'street drains', len(pipes))
    grid = water.prepare(Z, k=k, rough=.08); M, N = grid['s'].shape[:2]; on = grid['s'][..., 0] < 9000; yy, xx = np.nonzero(on); q, fell = runoff(storm, x0 + (xx + .5) * D, y0 + (yy + .5) * D); H = len(q); rain = np.zeros((H, M, N), 'f4'); rain[:, yy, xx] = q; say('squares', on.sum(), 'rain mm', round(fell, 1), 'left on the ground mm', round(float(q.sum(0).mean()), 1))
    o = water.run(grid, rain, H, pipes=pipes, pipe_m3s=np.full(len(pipes), J.get('drain_m3s', .03))); say('water done', o['steps'], 'steps, balance', o['balance'])
    r, c = ((P[:, 1] - y0) // 2).astype(int), ((P[:, 0] - x0) // 2).astype(int); ok = (r >= 0) & (r < M * k) & (c >= 0) & (c < N * k); d = np.full(len(P), np.nan); d[ok] = np.maximum(o['top'][r[ok] // k, c[ok] // k] - Zr[r[ok], c[ok]], 0); d[ok] = np.where(on[r[ok] // k, c[ok] // k], d[ok], np.nan)
    deep = np.array([np.nanmax(d[R == s]) if np.isfinite(d[R == s]).any() else np.nan for s in ids]); long = np.array([np.nansum(d[R == s] > .15) * 2 for s in ids]); Path(out, 'send').mkdir(parents=True, exist_ok=True)
    np.savez_compressed(Path(out, 'send', 'roads.npz'), road=np.array(ids, 'i4'), deep=deep.astype('f4'), wet_m=long.astype('f4')); np.savez_compressed(Path(out, 'top.npz'), top=o['top'].astype('f4'), x0=x0, y0=y0, D=D)
    Path(out, 'send', 'summary.json').write_text(json.dumps(dict(storm=storm, squares=int(on.sum()), basins=n, rain_mm=fell, ground_mm=float(q.sum(0).mean()), steps=int(o['steps']), balance=float(o['balance']), over_15cm=float(np.nanmean(deep > .15)), unknown=float(np.isnan(deep).mean()), seconds=round(time.time() - t)))); say('roads over 15 cm', round(float(np.nanmean(deep > .15)), 3))
