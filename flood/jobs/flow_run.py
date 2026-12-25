"""Rain to water on every road, for one small river basin and all its storms. ARG = a list file (flood/experiments/<name>.json: {"storms": [...], "k": 10}); the index picks the basin.
What runs and in what order: flood/rules/flow.md. -> send/<basin>.npz: for each storm, the deepest water (m) on every road there."""
import json, time, numpy as np
from scipy.ndimage import binary_dilation
from pathlib import Path
from flood import score, water
from flood.pieces import terrain as T

ROOT = Path(__file__).resolve().parents[2]; GEO = None


def road_points(ids):
    """2 m-spaced points along each road -> road number, x, y (UTM 19N)"""
    global GEO
    from pyproj import Transformer; from shapely.geometry import LineString
    f = Transformer.from_crs(4326, T.CRS, always_xy=True).transform; GEO = GEO or json.loads((ROOT / 'docs/graph_segments.json').read_text())['geo']; R, P = [], []
    for s in ids:
        for p in (GEO[s] if isinstance(GEO[s][0], list) else [GEO[s]]):
            a = np.array(p); X, Y = f(np.cumsum(a[0::2]) / 1e5, np.cumsum(a[1::2]) / 1e5)
            if len(X) < 2: continue
            l = LineString(np.c_[X, Y]); q = [l.interpolate(t).coords[0] for t in np.arange(0, l.length + 1, 2)]; P += q; R += [s] * len(q)
    return np.array(R, int), np.array(P).reshape(-1, 2)


def basins(ids):
    """{basin: (outline, roads)} for the small river basins that hold the middle of these roads."""
    from shapely import STRtree, points; from shapely.geometry import shape
    global GEO; GEO = GEO or json.loads((ROOT / 'docs/graph_segments.json').read_text())['geo']; F = json.loads((ROOT / 'docs/network/basins/wbd_hu12_d3.geojson').read_text())['features']; m = []
    for s in ids: a = np.array(GEO[s][0] if isinstance(GEO[s][0], list) else GEO[s]); X, Y = np.cumsum(a[0::2]) / 1e5, np.cumsum(a[1::2]) / 1e5; m.append((X[len(X) // 2], Y[len(Y) // 2]))
    i, b = STRtree([shape(f['geometry']).buffer(0) for f in F]).query(points(np.array(m)), predicate='within'); return {F[n]['properties']['huc']: (F[n]['geometry'], np.array(ids)[i[b == n]]) for n in np.unique(b)}


def land(x, y):
    """Connected paved share, soil group and paved per cent around, at points (UTM)."""
    from pyproj import Transformer; from scipy.ndimage import uniform_filter
    L = np.load(ROOT / 'flood/data/land20.npz'); X, Y = Transformer.from_crs(T.CRS, 26986, always_xy=True).transform(x, y); B = L['box']; c = np.clip(((X - B[0]) // 20).astype(int), 0, L['paved'].shape[1] - 1); r = np.clip(((Y - B[1]) // 20).astype(int), 0, L['paved'].shape[0] - 1)
    p = L['paved'].astype('f4') / 100; near = np.maximum(uniform_filter(p, 25)[r, c], 0) * 100; return p[r, c] * np.minimum(1, .1 * np.sqrt(near)), L['group'][r, c], near


def pipe_rate(near, R, P, cell, n):
    """mm/h the pipes under each square can take: the tightest street in it, else the middle of streets with as much paving around; inlets let in 100 at most."""
    d = {}
    for l in (ROOT / 'flood/data/road_drains.csv').read_text().split('\n')[1:]:
        if l: a = l.split(','); d[int(a[0])] = float(a[1])
    C = np.where(near < 10, 220, np.where(near <= 30, 148, 88)).astype(float); own = np.full(n, np.inf); np.minimum.at(own, cell, np.array([d.get(s, np.inf) for s in R])); return np.minimum(np.where(np.isfinite(own), own, C), 100.)


def left(storm, x, y, joined, group, rate):
    """[hour, square] mm: water that stays where it fell, and water the pipes take away."""
    from pyproj import Transformer
    z = np.load(ROOT / f'flood/data/storms/{storm}.npz'); lo, la = Transformer.from_crs(T.CRS, 4326, always_xy=True).transform(x, y); i = np.abs(z['lat'][:, None] - la).argmin(0); j = np.abs(z['lon'][:, None] - lo).argmin(0)
    p = z['paved'][:, i, j] / 100.; over = np.where(p > 0, p * np.exp(-rate / np.maximum(p, 1e-6)), 0); s = z['soil'][:, group, i, j] / 100.; return over * joined + s * (1 - joined), (p - over) * joined, float(z['rain'].sum(0)[i, j].mean() / 100)


def main(arg, index, out, only=None):
    t = time.time(); J = json.loads((ROOT / 'flood' / arg).read_text()); k = J.get('k', 10); D = 2 * k; S = {}; [S.update({n: v['roads'] for n, v in score.truth(w)['storms'].items()}) for w in ('open', 'tuning')]; say = lambda *a: print(round(time.time() - t), *a, flush=True)
    allr = sorted({r for s in J['storms'] for r in S[s]}); B = basins(allr); name = sorted(B)[index]; g, ids = B[name]; R, P = road_points(ids); x0, y0, w, h = T.box(g, step=D * 5); nx, ny = w // 2, h // 2; say(name, len(ids), 'roads', nx * ny * 4 / 1e6, 'km2 box, basin', index, 'of', len(B))
    Zr = T.mosaic(x0, y0, nx, ny); inn = T.inside(g, x0, y0, nx, ny, 2); road = T.roads(x0, y0, nx, ny); say('ground read; no lidar on', round(float(np.isnan(Zr[inn]).mean()), 3)); Z, a = T.openings(Zr.copy(), x0, y0); Z, b = T.hidden_culverts(np.where(inn, Z, np.nan), road); Z, c = T.brook_beds(Z, k); sags, _ = T.street_drains(Z, road, k); say('crossings', a, 'hidden culverts', b, 'brook beds', c, 'street sags', len(sags))
    grid = water.prepare(Z, k=k, rough=.08); M, N = grid['s'].shape[:2]; low = grid['s'][..., 0]; on = low < 9000; yy, xx = np.nonzero(on); x, y = x0 + (xx + .5) * D, y0 + (yy + .5) * D; flat = yy * N + xx; fall = T.outfalls(low, on, D)[flat]; sink = np.where(on & binary_dilation(~np.pad(on, 1))[1:-1, 1:-1], 1e7, 0).astype('f4')      # water that reaches the rim of the basin leaves it
    r, c = ((P[:, 1] - y0) // 2).astype(int), ((P[:, 0] - x0) // 2).astype(int); ok = (r >= 0) & (r < M * k) & (c >= 0) & (c < N * k); ok[ok] = np.isfinite(Z[r[ok], c[ok]]); r, c = r[ok], c[ok]; Rk = R[ok]; cell = r // k * N + c // k; zr = Zr[r, c]; dry = low.ravel()[cell]; joined, group, near = land(x, y); rate = np.full(M * N, 100.); full = np.full(M * N, 0.); full[flat] = near; rate = pipe_rate(full, Rk, P, cell, M * N)[flat]; res = {}; info = {}
    for s in only or J['storms']:
        want = np.intersect1d(ids, S[s])
        if not len(want): continue
        q, piped, fell = left(s, x, y, joined, group, rate); H = len(q); rain = np.zeros((H, M * N)); rain[:, flat] = q
        for m in range(H): np.add.at(rain[m], fall, piped[m])
        o = water.run(grid, rain.reshape(H, M, N).astype('f4'), H, sink=sink, pipes=sags, pipe_m3s=np.full(len(sags), J.get('drain_m3s', .03)), fast=J.get('fast', 99.)); d = np.maximum(o['top'].ravel()[cell] - np.maximum(zr, dry), 0); deep = np.full(Rk.max() + 1, np.nan); np.fmax.at(deep, Rk, d); res[s + '_road'] = want.astype('i4'); res[s + '_deep'] = deep[want].astype('f4')
        info[s] = dict(rain_mm=fell, ground_mm=float(q.sum(0).mean()), piped_mm=float(piped.sum(0).mean()), steps=int(o['steps']), balance=float(o['balance']), over_15cm=float(np.nanmean(deep[want] > .15)), unknown=float(np.isnan(deep[want]).mean())); say(s, info[s])
        Path(out, 'send').mkdir(parents=True, exist_ok=True); np.savez_compressed(Path(out, 'send', name + '.npz'), **res)
    Path(out, 'send', name + '.json').write_text(json.dumps(dict(basin=name, squares=int(on.sum()), seconds=round(time.time() - t), storms=info)))
