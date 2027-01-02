"""The water once more on fine squares with the buildings as walls, over a whole rectangle and not only where the town run closes a street (rules/everywhere.md).
python -m flood.site.everywhere <basin> <storm> <folder of hours files> <out.npz> <squares, m: 2 or 3> <west south width height, m> [first and last hour of the hours file] [the experiment that made the hours files, stored] [nothing travels faster, m/s, 3]
The town run gives the rain that stays on top and the water that crosses the edge of the rectangle in every hour; inside nothing of it is used but the level at the start.
python -m flood.site.everywhere beside <basin> <squares> <west south width height> <out.npz> [experiment, stored] [0: as before the narrow ways out were kept open]      the ground beside the road points, once for an area
-> out.npz: top [y, x] deepest water of every square, cm; last, hourly frames (cm) every hour; top20 the same from the town run; ground, cm; road, xy, cm (deepest at every road point), cm20 (the town run at the same points and hours); about"""
import json, sys, time
from pathlib import Path
import numpy as np
from scipy.ndimage import binary_dilation, distance_transform_edt
from flood import water
from flood.pieces import steps as P_
from flood.pieces.steps import _kept
from flood.site import heights, storm as st
from flood.site.streets import before_water, culverts, houses

D, STEP = 20, 10      # the town run's squares, m; minutes between two frames of the edge


def squares(A, res):
    """Heights on squares of 2 m -> the mean height on squares of `res` metres (2 or 3); no ground where half of it has none."""
    if res == 2: return A
    n = A.shape[0] * 2 // res * res, A.shape[1] * 2 // res * res; B = np.repeat(np.repeat(A, 2, 0), 2, 1)[:n[0], :n[1]].reshape(n[0] // res, res, n[1] // res, res); k = np.isfinite(B).sum((1, 3)); return np.where(k * 2 > res * res, np.nansum(B, (1, 3)) / np.maximum(k, 1), np.nan).astype('f4')


def lowest(Z, cell, want, area, res):
    """The lowest squares of each town square `want` (numbers), `area` m2 of them -> index of the squares, number of the town square of each, how many it got."""
    i = np.flatnonzero(np.isin(cell, want) & np.isfinite(Z.ravel())); i = i[np.lexsort((Z.ravel()[i], cell[i]))]; c = cell[i]; first = np.searchsorted(c, c); k = np.arange(len(c)) - first < max(1, round(area / res ** 2)); i, c = i[k], c[k]; return i, c, np.bincount(c, minlength=int(cell.max()) + 1)


def ground(tray, F, X0, Y0, res, ways=True, say=print):
    """The ground that the fine water runs on, and where a roof stands in its way: for the run and for whoever reads its water against the roads. F: the rectangle on the tray's squares of 2 m, its south-west corner at X0, Y0. ways: ways out that are narrower than a square stay open (passages.py)."""
    g2, s2 = tray['ground_m'][F].astype('f4'), tray['street_m'][F].astype('f4'); roofs = lambda G, street, size: (houses(X0, Y0, G.shape[1] * size, G.shape[0] * size, size) > .5) & ~binary_dilation(np.nan_to_num(street - G) > .4); G = squares(g2, res); land = np.isfinite(G); wall = roofs(G, squares(s2, res), res) & land
    if ways and res > 2:
        from flood.site import passages
        K, cut = passages.keep(np.where(roofs(g2, s2, 2), np.nan, g2), np.where(wall | ~land, np.nan, G), res); cut &= land; G = np.where(cut, K, G).astype('f4'); wall &= ~cut; say('ways out kept open:', int(cut.sum()), 'squares', flush=True)
    return G, wall


def first(x0, y0, bx, by):
    """First row and column of the town run's box (south-west corner at bx, by) that a rectangle from x0, y0 computes. Where the rectangle begins outside the box it starts at the next square that lies a multiple of 60 m from its own corner, so that the fine squares of all rectangles stand on one grid."""
    a, c = int(y0 - by) // D, int(x0 - bx) // D; return (a if a >= 0 else a % 3), (c if c >= 0 else c % 3)


def run(tray, z, res, x0, y0, wide, high, hours=None, over=None, say=print, fast=3., on=None, ways=True):
    """on(depth an hour ago, depth now): True while it has to go on beyond the last of `hours`. ways: ways out that are narrower than a square stay open (passages.py)"""
    t0 = time.time(); g = tray['grid']; bx, by = tray['box'][:2]; ny, nx = g['s'].shape[:2]; a, c = first(x0, y0, bx, by); b, d = min(int(y0 - by) // D + high // D, ny), min(int(x0 - bx) // D + wide // D, nx); S = np.s_[a:b, c:d]; F = np.s_[a * 10:b * 10, c * 10:d * 10]; X0, Y0 = bx + c * D, by + a * D
    G, wall = ground(tray, F, X0, Y0, res, ways, say); land = np.isfinite(G); h_, w_ = G.shape; r = ((np.arange(h_) + .5) * res // D).astype(int); q = ((np.arange(w_) + .5) * res // D).astype(int); up = lambda A: A[..., r[:, None], q[None]]; cell = (r[:, None] * (d - c) + q[None]).ravel()
    low = z['low'][S]; dep = z['depth'][:, a:b, c:d].astype('f4') / 100; E, N = z['east'].astype('f4'), z['north'].astype('f4'); H = len(dep)
    come = np.zeros((H, b - a, d - c), 'f4')      # what crosses the rim, m3/s into the rectangle
    if c > 0: come[:, :, 0] += E[:, a:b, c - 1]
    if d < nx: come[:, :, -1] -= E[:, a:b, d - 1]
    if a > 0: come[:, 0] += N[:, a - 1, c:d]
    if b < ny: come[:, -1] -= N[:, b - 1, c:d]
    rim = np.zeros(low.shape, bool); rim[[0, -1]] = rim[:, [0, -1]] = True; inn = (come.sum(0) > 0) & rim & np.isfinite(low)
    Z = np.where(wall | ~land, np.nan, G); edge = np.zeros(G.shape, bool); edge[[0, -1]] = edge[:, [0, -1]] = True; Z[edge & up(inn)] = np.nan; ok = np.isfinite(Z)      # nothing leaves where water comes in
    # drains and pipes: [row, column from, row, column to] and the most each takes, m3/s. What they take here comes out at their end ten minutes later, as in the town run, if that end lies in the rectangle
    P, cap = tray['street_pipes']; cap = np.asarray(cap, float); cap = cap.max(0) if cap.ndim > 1 and len(cap) else cap.ravel()[:len(P)]; dam = np.array(tray['flood_dams'], float).reshape(-1, 5); dam[np.isnan(dam[:, 4]), 4] = P_.release(tray['storm']) if np.isnan(dam[:, 4]).any() else 0
    ways = np.r_[np.c_[tray['sags'].reshape(-1, 4), np.full(len(tray['sags']), .03)], np.c_[np.asarray(P, float).reshape(-1, 4), cap], dam]; here = lambda y, x: (y >= a) & (y < b) & (x >= c) & (x < d); ways = ways[here(ways[:, 0], ways[:, 1]) & (ways[:, 4] > 0)]; into = here(ways[:, 2], ways[:, 3]); num = lambda y, x: ((y - a) * (d - c) + x - c).astype(int); src, dst = num(ways[:, 0], ways[:, 1]), np.where(into, num(ways[:, 2], ways[:, 3]), 0); M = (b - a) * (d - c); most = np.bincount(src, ways[:, 4], M)
    i, cc, n = lowest(Z, cell, np.flatnonzero(most), 16, res); inlet = i, cc, 3.6e6 / res ** 2 / n[cc]; foot = np.full(M, -1); f_, fc, _ = lowest(Z, cell, np.unique(np.r_[src, dst[into]]), 1, res); foot[fc] = f_
    def drains(V):
        """What every drain may take now, mm/h: nothing while the water at its end stands higher."""
        L = np.where(ok, np.nan_to_num(G) + V, 0).ravel(); shut = into & (foot[src] >= 0) & (foot[dst] >= 0) & (L[foot[dst]] > L[foot[src]]); t = np.bincount(src, ways[:, 4] * ~shut, M); k = np.zeros(G.size, 'f4'); k[inlet[0]] = t[inlet[1]] * inlet[2]; k[leave.ravel()] = 1e7; return k.reshape(G.shape), ways[:, 4] * ~shut / np.maximum(t[src], 1e-9)
    # water that comes from elsewhere, m3/s in every town square and hour: over the rim, from the basins above, the quiet flow of the brooks, and the town's pipes, which the town run rains on the square where a brook starts
    more = np.maximum(come, 0) * inn; E_, N_ = (np.pad(v, ((0, 0), (1, 0), (1, 0))) for v in (E, N))
    at, shut_ = P_.border(tray, 300); on_ = np.isfinite(z['low']); leave = up((on_ & binary_dilation(~np.pad(on_, 1))[1:-1, 1:-1] & ~shut_)[S]) & ok      # as in the town run, water that reaches the line of the basin leaves it, except towards a basin above
    for _, u, v in at:
        if here(u, v): more[:, u - a, v - c] += np.maximum(E_[:, u + 1, v + 1] - E_[:, u + 1, v] + N_[:, u + 1, v + 1] - N_[:, u, v + 1], 0); say('a river comes in at', bx + v * D, by + u * D, round(float(more[:, u - a, v - c].max()), 1), 'm3/s', flush=True)
    quiet = P_.flowing(tray)['river_start'][0][S]; more += np.nan_to_num(quiet)[None].astype('f4'); _, _, flat, _, _ = P_._squares(g); own = np.zeros((len(tray['paved_mm']), g['s'].shape[0] * g['s'].shape[1]), 'f4'); own[:, flat] = tray['paved_mm'] + tray['soil_mm']; own = own.reshape(-1, *g['s'].shape[:2])[:, a:b, c:d]; W_ = tray['water_in_mm'][:, a:b, c:d]; w = np.minimum(W_, own); piped = W_ - w; n_ = min(H - 1, len(piped)); more[1:n_ + 1] += piped[:n_] * D * D / 3.6e6
    gets = (more.max(0) > 0).ravel(); gets[dst[into]] = True; i, cc, n = lowest(Z, cell, np.flatnonzero(gets), 60, res); put = np.zeros(G.size, 'f4'); put[i] = 3.6e6 / res ** 2 / n[cc]; put = put.reshape(G.shape); none = np.ones(M, bool); none[np.unique(cc)] = False      # it enters in the lowest 60 m2 of a town square
    say('into squares all under roofs, lost:', round(float((more.reshape(H, -1)[:, none]).sum() / max(more.sum(), 1e-9)), 4), flush=True); back = np.zeros((b - a, d - c), 'f4')
    _, (iy, ix) = distance_transform_edt(~ok, return_indices=True); lost = ~ok & land; rough = up(g['rough'][S]).astype('f4'); deep = lambda h: np.where(ok & (up(dep[h]) > .02), np.maximum(up(dep[h] + np.nan_to_num(low)) - np.nan_to_num(G, nan=9e9), 0), 0).astype('f4'); h0, h1 = hours or (1, H - 1); V = deep(h0 - 1); top = V.copy(); last = []; steps = 0; q_ = more; say('ready after', round(time.time() - t0), 's;', round(ok.sum() / 1e6, 1), 'million squares of', res, 'm,', len(ways), 'drains, hours', h0, 'to', h1, flush=True); t1 = time.time()
    h = h0 - 1
    while h < h1 or (on is not None and h < H - 1 and on(before, V)):
        h += 1; before = V
        rain = up(w[h - 1]); fall = np.where(ok, rain, 0).astype('f4'); np.add.at(fall, (iy[lost], ix[lost]), np.maximum(rain[lost], 0))
        for k in range(60 // STEP):
            f = (k + .5) * STEP / 60 - .5; o = min(max(h + (1 if f > 0 else -1), 0), H - 1); Q = q_[h] * (1 - abs(f)) + q_[o] * abs(f); sink, part = drains(V); O = water.run_fine(Z, res, [fall + up(Q + back) * put], STEP / 60, rough=rough, sink=sink, start=V, fast=fast, cfl=.7, own=True, hold=deep(h if f > 0 else h - 1)); V = O['left'].astype('f4'); top = np.maximum(top, O['depth']); steps += O['steps']; got = np.bincount(cell, (O['taken'] * ~leave).ravel().astype(float), M) * res ** 2 / (STEP * 60); back = (np.bincount(dst[into], (got[src] * part)[into], M)).reshape(b - a, d - c).astype('f4')
        last.append(np.clip(np.round(V * 100), 0, 65535).astype('u2')); say('hour', h, round(float(w[h - 1].mean()), 1), 'mm,', steps, 'steps', round(time.time() - t1), 's', flush=True)
    return dict(G=G, ok=ok, top=top, last=np.stack(last), X0=X0, Y0=Y0, S=S, hours=(h0, h), seconds=time.time() - t1, steps=steps, dep=dep, low=low, up=up)


def reader(o, tray, res):
    """The road points of the rectangle and how water on its squares (m) is read there: beside the point (squares with their middle within 4.5 m), never deeper than the water there nor than its level stands above the road."""
    K = _kept(tray); R, P = (v[K] for v in tray['road_points']); at = {k: n for n, k in enumerate(st.near(*(v[heights.of(tray['place'])] for v in heights.load()[:2])))}; e = heights.load()[3][heights.of(tray['place'])][[at[k] for k in st.near(R, P)]]; h_, w_ = o['G'].shape; fx, fy = (P[:, 0] - o['X0']) / res, (P[:, 1] - o['Y0']) / res; m = (fx > 3) & (fy > 3) & (fx < w_ - 3) & (fy < h_ - 3) & (e < 9000); R, P, e, fx, fy = (v[m] for v in (R, P, e, fx, fy)); iy, ix = fy.astype(int), fx.astype(int); G = np.nan_to_num(o['G']); beside = []
    for dy in range(-3, 4):
        for dx in range(-3, 4):
            j, i = np.clip(iy + dy, 0, h_ - 1), np.clip(ix + dx, 0, w_ - 1); k = np.flatnonzero(np.hypot(j + .5 - fy, i + .5 - fx) * res <= 4.5)
            if len(k): beside.append((k, j[k], i[k], G[j[k], i[k]], e[k]))

    def read(D):
        C = np.zeros(len(R))
        for k, j, i, g, road in beside: t = D[j, i]; C[k] = np.where(t > .015, np.maximum(C[k], np.minimum(t, t + g - road)), C[k])
        return C
    return dict(R=R, P=P, e=e, fx=fx, fy=fy, read=read)


def on_roads(o, tray, res, over, by=None):
    """Water on the road points of the rectangle (reader). The town run at the same points: its level above the road. Culverts that run over count in both."""
    by = by or reader(o, tray, res); R, P, e, fx, fy = (by[k] for k in ('R', 'P', 'e', 'fx', 'fy')); h0, h1 = o['hours']; run = np.array([int(over[k][h0:h1 + 1].max()) if k in over else 0 for k in st.near(R, P)], int); C = by['read'](o['top'])
    T = (o['dep'][h0:h1 + 1] + np.nan_to_num(o['low'])).max(0); wet = o['dep'][h0:h1 + 1].max(0) > .015; r, q = (fy * res // D).astype(int), (fx * res // D).astype(int); return R, P, np.maximum(np.round(C * 100), run).astype('i4'), np.maximum(np.where(wet[r, q], np.round((T[r, q] - np.maximum(e, np.nan_to_num(o['low'])[r, q])) * 100), 0), run).astype('i4')


def road_hours(by, frames, cm, over, least=8):
    """Water on the road points at the end of every hour of the storm. frames: hour -> depth on the squares, m, or None where nothing was run. cm: their deepest water, which no hour may pass. -> which points ever reach `least` cm, [those, hour] bytes of pack.code; 15 and 30 cm are never reached by rounding."""
    from flood.site import pack
    R, P = by['R'], by['P']; H = len(frames); C = np.zeros((H, len(R)), 'i2'); rows = [(n, over[k]) for n, k in enumerate(st.near(R, P)) if k in over]
    for h, f in enumerate(frames):
        d = f() if f else None
        if d is not None: C[h] = np.round(by['read'](d) * 100)
        for n, v in rows: C[h, n] = max(C[h, n], int(v[h]))
    C[0] = 0; C = np.minimum(C, cm[None]); k = np.flatnonzero(C.max(0) >= least); C = C[:, k].T.astype(float)
    for line in (15, 30): C = np.where((C < line) & (C >= line - 1.5), line - 1.6, C)
    return k.astype('i4'), pack.code(C, least)


def main(name, s, hours, out, res, x0, y0, wide, high, first=0, last=0, conf='stored', fast=3.):
    res = int(res); t = time.time(); z = dict(np.load(f'{hours}/hours_{name}_{s}.npz').items()); tray = before_water(name, s, conf); over = culverts(z, name); print('ground ready after', round(time.time() - t), 's', flush=True); o = run(tray, z, res, *(int(v) for v in (x0, y0, wide, high)), (int(first), int(last)) if int(last) else None, over, fast=float(fast))
    R, P, cm, cm20 = on_roads(o, tray, res, over); h0, h1 = o['hours']; lev = np.where(o['dep'][h0:h1 + 1].max(0) > .02, (o['dep'][h0:h1 + 1] + np.nan_to_num(o['low'])).max(0), -999.); top20 = np.where(np.isfinite(o['G']), np.maximum(o['up'](lev) - np.nan_to_num(o['G'], nan=9e9), 0), 0); u2 = lambda A: np.clip(np.round(A * 100), 0, 65535).astype('u2')
    np.savez_compressed(out, top=u2(o['top']), last=o['last'], top20=u2(top20), ground=np.where(np.isfinite(o['G']), np.round(np.nan_to_num(o['G']) * 100), -1).astype('i4'), dry=~o['ok'], road=R.astype('i4'), xy=P, cm=cm, cm20=cm20, about=json.dumps(dict(basin=name, storm=s, res=res, x0=float(o['X0']), y0=float(o['Y0']), hours=[h0, h1], seconds=round(o['seconds']), steps=o['steps'], squares=int(o['ok'].sum()), experiment=conf, fast=float(fast), ways=True))); print('roads with 30 cm:', len(set(R[cm >= 30].tolist())), 'fine,', len(set(R[cm20 >= 30].tolist())), 'town run')


def beside(name, res, x0, y0, wide, high, out, conf='stored', ways=True):
    """The ground beside every road point of a rectangle, for reading any map of water by the rule of on_roads: rise [point, 9 squares around it] = ground less road, cm; 32767 where the square counts for nothing (its middle over 4.5 m away, no ground, a roof)."""
    res, x0, y0, wide, high = (int(v) for v in (res, x0, y0, wide, high)); tray = before_water(name, 'ordinary25', conf); g = tray['grid']; bx, by = tray['box'][:2]; r, c = int(y0 - by) // 2, int(x0 - bx) // 2; assert r >= 0 <= c; F = np.s_[r:r + high // 2, c:c + wide // 2]; ways = str(ways) != '0'; G, _ = ground(tray, F, x0, y0, res, ways); h, w = G.shape
    K = _kept(tray); R, P = (v[K] for v in tray['road_points']); at = {k: n for n, k in enumerate(st.near(*(v[heights.of(name)] for v in heights.load()[:2])))}; e = heights.load()[3][heights.of(name)][[at[k] for k in st.near(R, P)]]; fx, fy = (P[:, 0] - x0) / res, (P[:, 1] - y0) / res; m = (fx > 3) & (fy > 3) & (fx < w - 3) & (fy < h - 3) & (e < 9000); R, P, e, fx, fy = (v[m] for v in (R, P, e, fx, fy)); iy, ix = fy.astype(int), fx.astype(int); rise = []
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1): v = G[iy + dy, ix + dx] - e; rise.append(np.where((np.hypot(iy + dy + .5 - fy, ix + dx + .5 - fx) * res <= 4.5) & np.isfinite(v), np.clip(np.round(np.nan_to_num(v) * 100), -32000, 32000), 32767).astype('i2'))
    np.savez_compressed(out, road=R.astype('i4'), xy=P, rise=np.stack(rise, 1), about=json.dumps(dict(basin=name, res=res, x0=x0, y0=y0, ways=ways))); print(len(R), 'road points')


def small(path, out):
    """What the score and the pictures need, without the hours: depths in steps of pack.code."""
    from flood.site import pack
    z = np.load(path); wet = z['last'] >= 15; n = len(wet); h0 = json.loads(str(z['about']))['hours'][0]; some = wet.any(0); since, until = (np.where(some, v + h0, 255).astype('u1') for v in (wet.argmax(0), n - 1 - wet[::-1].argmax(0)))      # the first and the last hour that ends with 15 cm
    np.savez_compressed(out, since=since, until=until, **{k: z[k] for k in ('road', 'xy', 'cm', 'cm20', 'about', 'dry')}, outside=z['ground'] < 0, top_cm=z['top'], top=pack.code(z['top'].astype(float), 3), top20=pack.code(z['top20'].astype(float), 3))


def town(path, x0, y0, wide, high, out, conf='stored', res=3):
    """How deep the town run alone stands in a rectangle, cm on average: over the lowest ground of its 20 m squares (mean_cm), and over the fine ground (fine_cm, as in top20 of the fine runs: what a ladder's steps go by). For choosing a middle storm (rules/everywhere.md)."""
    z = np.load(path); name = Path(path).stem.split('_')[1]; x0, y0, wide, high = (int(v) for v in (x0, y0, wide, high)); a, c = int(y0 - z['box'][1]) // D, int(x0 - z['box'][0]) // D; assert a >= 0 <= c; S = np.s_[a:a + high // D, c:c + wide // D]; low = z['low'][S]; dep = z['depth'][(slice(None), *S)].astype('f4') / 100; on = np.isfinite(low); d = dep.max(0)[on] * 100
    G, _ = ground(before_water(name, 'ordinary25', conf), np.s_[a * 10:(a + high // D) * 10, c * 10:(c + wide // D) * 10], x0, y0, res); r, q = (((np.arange(n) + .5) * res // D).astype(int) for n in G.shape); lev = np.where(dep.max(0) > .02, (dep + np.nan_to_num(low)).max(0), -999.); land = np.isfinite(G); t = np.maximum(lev[r[:, None], q[None]] - np.nan_to_num(G, nan=9e9), 0)[land] * 100
    J = dict(file=Path(path).stem, mean_cm=round(float(d.mean()), 3), over_15_cm=round(float((d >= 15).mean()), 4), fine_cm=round(float(t.mean()), 3), fine_over_15_cm=round(float((t >= 15).mean()), 4), squares=int(on.sum())); Path(out).write_text(json.dumps(J)); print(J)


if __name__ == '__main__': town(*sys.argv[2:]) if sys.argv[1] == 'town' else small(*sys.argv[2:]) if sys.argv[1] == 'small' else beside(*sys.argv[2:]) if sys.argv[1] == 'beside' else main(*sys.argv[1:])
