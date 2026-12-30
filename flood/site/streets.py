"""Street views: the water once more on 2 m squares with the buildings as walls, in windows around the roads most likely to close.
python -m flood.site.streets <storm.bin> <hours folder> <out> [part of parts, e.g. 0/4] [most windows] -> s_<storm>/p_<k>.bin and, with part 0, spots.json
The town run gives the ground, the rain that stays on top, and exactly the water that crosses the edge of a window in every hour (hours_*.npz: east, north). 100 m of room lie around what is shown.
p_<k>.bin: x0, y0, side, minute of every frame; depth [y, x, frame] pack.code bytes, ground [y, x] cm, and the closed pieces of every frame as in storm.py."""
import json, os, sys, time
from pathlib import Path
import numpy as np
from scipy.ndimage import binary_dilation, distance_transform_edt
from flood import core, places, water
from flood.pieces import terrain as T
from flood.pieces.steps import _kept
from flood.site import base, heights, pack, storm as st

SHOW, ROOM, STEP = 800, 100, 10      # metres shown, metres around, minutes


def windows(B, most=60, top=150):
    """Windows of 800 m that together hold as many of the top roads' closed metres as possible, the best first."""
    a = B['about']; n = B['span_n']; at = np.cumsum(np.r_[0, n[:-1].astype(int)]); xy = B['span_xy'].astype(float).copy(); P = B['piece']; rank = B['rank'][B['span_road']]; pts, w, sp = [], [], []
    for k in range(len(n)):
        if not 0 < rank[k] <= top: continue
        q = P[(P[:, 0] == k) & (P[:, 4] == 2)]
        if not len(q): continue
        p = np.cumsum(xy[at[k]:at[k] + n[k]], 0) / 10 + a['corner']; on = np.zeros(len(p), bool)
        for _, _, u, v, _, _ in q: on[u:v + 1] = True
        pts.append(p[on]); w.append(np.full(on.sum(), 1 + 2 * (rank[k] <= 50))); sp.append(np.full(on.sum(), B['span_road'][k]))
    pts, w, sp = np.concatenate(pts), np.concatenate(w).astype(float), np.concatenate(sp); out = []; left = w.copy(); half = SHOW / 2 - 40
    while len(out) < most and left.sum() > 0:
        c = pts[left > 0]; c = c[np.random.default_rng(1).permutation(len(c))[:900]]; near = np.abs(pts[None] - c[:, None]).max(2) <= half; best = (near * left).sum(1).argmax(); m = near[best]; mid = (pts[m & (left > 0)].min(0) + pts[m & (left > 0)].max(0)) / 2; mid = np.round(mid / 20) * 20; m = np.abs(pts - mid).max(1) <= half + 40; out.append((mid - SHOW / 2).astype(int).tolist()); left[m] = 0
    return out


def basin_at(x, y):
    from shapely.geometry import Point, shape; from pyproj import Transformer
    q = Point(*Transformer.from_crs(6348, 4326, always_xy=True).transform(x, y)); return next((n for n in places.names() if shape(places.place(n)[0]).contains(q)), None)


def before_water(name, storm, sent):
    """Everything the model knows of a basin before the water moves."""
    core.load_pieces(); conf = core.settings(core.HERE / 'experiments/free_rivers.yaml')['pieces']; tray = dict(storm=storm, place=name)
    for slot in ('shape', 'openings', 'grid', 'surface', 'drains', 'runoff', 'pipes'):
        s = conf[slot]; n, o = (s, {}) if isinstance(s, str) else (s['use'], {k: v for k, v in s.items() if k != 'use'}); p = core.PIECES[f'{slot}.{n}']; tray.update(p['f']({k: tray[k] for k in p['needs']}, **o))
    return tray


def houses(x0, y0, w, h, res):
    """Share of every square under a roof, from the state's outlines."""
    from rasterio.features import rasterize; from affine import Affine; from shapely.geometry import Polygon
    H = np.load(core.HERE / 'data/buildings/district.npz'); G = []
    for i in range(int(x0 // 9000), int((x0 + w) // 9000) + 1):
        for j in range(int(y0 // 9000), int((y0 + h) // 9000) + 1):
            if f'n_{i}_{j}' not in H: continue
            n, xy = H[f'n_{i}_{j}'].astype(int), H[f'xy_{i}_{j}'].reshape(-1, 2); at = np.cumsum(np.r_[0, n[:-1]])
            first = xy[at] / 10 + [i * 9000, j * 9000]; near = np.flatnonzero((first[:, 0] > x0 - 150) & (first[:, 0] < x0 + w + 150) & (first[:, 1] > y0 - 150) & (first[:, 1] < y0 + h + 150) & (n > 3)); G += [np.cumsum(xy[at[k]:at[k] + n[k]], 0) / 10 + [i * 9000, j * 9000] for k in near]
    if not G: return np.zeros((h // res, w // res), 'f4')
    A = np.zeros((h * 2 // res, w * 2 // res), bool); tr = Affine(res / 2, 0, x0, 0, res / 2, y0)
    for g in G: c0, r0 = ((g.min(0) - [x0, y0]) * 2 / res).astype(int) - 1; c1, r1 = ((g.max(0) - [x0, y0]) * 2 / res).astype(int) + 2; r0, c0, r1, c1 = max(r0, 0), max(c0, 0), min(r1, A.shape[0]), min(c1, A.shape[1]); A[r0:r1, c0:c1] ^= rasterize([Polygon(g)], (r1 - r0, c1 - c0), transform=tr * Affine.translation(c0, r0), dtype='u1') > 0 if r1 > r0 and c1 > c0 else False
    return A.reshape(h // res, 2, w // res, 2).mean((1, 3))


def one(tray, z, x0, y0, say=print, page=(0, 999)):
    """x0, y0: south-west corner of what is shown. z: the hours file of the basin. page: first and last hour of the storm that the page shows."""
    t0 = time.time(); g = tray['grid']; D = 20; bx, by = tray['box'][:2]; ny, nx = g['s'].shape[:2]; r0, c0 = int(y0 - ROOM - by) // D, int(x0 - ROOM - bx) // D; M = (SHOW + 2 * ROOM) // D; a, b, c, d = max(r0, 0), min(r0 + M, ny), max(c0, 0), min(c0 + M, nx); S = np.s_[a:b, c:d]; F = np.s_[a * 10:b * 10, c * 10:d * 10]
    G, street = tray['ground_m'][F].astype('f4'), tray['street_m'][F]; h_, w_ = G.shape; X0, Y0 = bx + c * D, by + a * D; roof = houses(X0, Y0, w_ * 2, h_ * 2, 2) > .5; bed = binary_dilation(np.nan_to_num(street - G) > .4, iterations=1); wall = roof & ~bed & np.isfinite(G); land = np.isfinite(G)
    up = lambda A, n=10: np.repeat(np.repeat(A, n, -2), n, -1); low = z['low'][S]; dep = z['depth'][:, a:b, c:d].astype(float) / 100; E, N = z['east'].astype('f4'), z['north'].astype('f4'); H = len(dep)
    # what crosses the rim, m3/s into the window [hour, square]: west, east, south, north side
    zero = np.zeros((H, b - a, d - c), 'f4'); come = zero.copy()
    if c > 0: come[:, :, 0] += E[:, a:b, c - 1]
    if d < nx: come[:, :, -1] -= E[:, a:b, d - 1]
    if a > 0: come[:, 0] += N[:, a - 1, c:d]
    if b < ny: come[:, -1] -= N[:, b - 1, c:d]
    inn = come.sum(0) > 0; rim = np.zeros((b - a, d - c), bool); rim[[0, -1]] = rim[:, [0, -1]] = True; inn &= rim & np.isfinite(low)
    Zf = np.where(wall | ~land, np.nan, G); edge = np.zeros(G.shape, bool); edge[[0, -1]] = edge[:, [0, -1]] = True; Zf[edge & up(inn)] = np.nan      # nothing leaves where water comes in
    ok = np.isfinite(Zf); far = np.where(ok, Zf, 9e9).reshape(b - a, 10, d - c, 10).transpose(0, 2, 1, 3).reshape(b - a, d - c, 100); deep = np.sort(far, 2)[..., 14:15]; lowest = ((far <= deep) & (far < 9e8)); cnt = lowest.sum(2); put = lowest / np.maximum(cnt, 1)[..., None]; put = put.reshape(b - a, d - c, 10, 10).transpose(0, 2, 1, 3).reshape(h_, w_).astype('f4')      # river water enters in the 15 lowest squares of 2 m
    w = tray['water_in_mm'][:, a:b, c:d]; _, (iy, ix) = distance_transform_edt(~ok, return_indices=True); sink = np.zeros(G.shape, 'f4'); P, cap = tray['street_pipes']; sags = tray['sags']
    def drain(r, q, m3s):
        if a <= r < b and c <= q < d and m3s > 0: s = np.s_[(r - a) * 10:(r - a) * 10 + 10, (q - c) * 10:(q - c) * 10 + 10]; v = np.where(ok[s], Zf[s], 9e9); i = np.argsort(v.ravel())[:4]; k = np.zeros(100); k[i] = m3s * 3.6e6 / 16; sink[s] += k.reshape(10, 10).astype('f4')
    for q in sags: drain(int(q[0]), int(q[1]), .03)
    if len(P):
        big = np.asarray(cap); big = big.max(0) if big.ndim > 1 else big
        for q, m in zip(np.asarray(P), big): drain(int(q[0]), int(q[1]), float(m))
    rough = up(g['rough'][S]).astype('f4'); inside = np.s_[(y0 - Y0) // 2:(y0 - Y0) // 2 + SHOW // 2, (x0 - X0) // 2:(x0 - X0) // 2 + SHOW // 2] if x0 >= X0 and y0 >= Y0 else np.s_[:, :]
    inside = np.s_[int(max(y0 - Y0, 0)) // 2:int(y0 - Y0 + SHOW) // 2, int(max(x0 - X0, 0)) // 2:int(x0 - X0 + SHOW) // 2]; hx, hy = X0 + inside[1].start * 2, Y0 + inside[0].start * 2
    R, Pt = (v[_kept(tray)] for v in tray['road_points']); m = (Pt[:, 0] > hx + 6) & (Pt[:, 0] < X0 + min(inside[1].stop, w_) * 2 - 6) & (Pt[:, 1] > hy + 6) & (Pt[:, 1] < Y0 + min(inside[0].stop, h_) * 2 - 6); keep = np.isin(R, np.unique(R[m])); R, Pt = R[keep], Pt[keep]; at = {k: n for n, k in enumerate(st.near(*(v[heights.of(tray['place'])] for v in heights.load()[:2])))}; e = heights.load()[3][heights.of(tray['place'])][[at[k] for k in st.near(R, Pt)]]      # the road as it runs, bridges in place
    m = (Pt[:, 0] > X0) & (Pt[:, 0] < X0 + w_ * 2 - 2) & (Pt[:, 1] > Y0) & (Pt[:, 1] < Y0 + h_ * 2 - 2) & (e < 9000); m &= (Pt[:, 0] > hx) & (Pt[:, 1] > hy) & (Pt[:, 0] < hx + SHOW) & (Pt[:, 1] < hy + SHOW); R, Pt, e = R[m], Pt[m], e[m]; py, px = ((Pt[:, 1] - Y0) // 2).astype(int), ((Pt[:, 0] - X0) // 2).astype(int)
    # the hours worth showing: from two hours before a road here gets 15 cm to two hours after the last; of a longer flood the 16 with the most closed road
    wet = np.array([(up(dep[h] + np.nan_to_num(low))[py, px] - e).max(initial=0) for h in range(H)]); on = np.flatnonzero(wet >= .15); on = on if len(on) else np.array([wet.argmax()]); on = on[(on > page[0]) & (on <= page[1] + 1)] if ((on > page[0]) & (on <= page[1] + 1)).any() else on; h0, h1 = max(on[0] - 2, 1, min(page[0] + 1, H - 1)), min(on[-1] + 2, H - 1, page[1] + 1); shut = np.array([((up(dep[h] + np.nan_to_num(low))[py, px] - e) >= .3).sum() for h in range(H)]); h0 = h0 if h1 - h0 < 16 else max(range(h0, h1 - 14), key=lambda u: (shut[u:u + 16].sum(), -abs(u + 3 - (np.flatnonzero(shut[h0:] > 0)[:1].sum() + h0)))); h1 = min(h1, h0 + 15); calm = 6 if h0 > 1 else 0; h0 -= calm > 0      # one hour more at the start, not shown: the town's 20 m water settles on the 2 m ground
    lv = up(np.where(dep[h0 - 1] > .02, dep[h0 - 1] + low, -999)); V = np.where(ok & (lv - np.nan_to_num(G, nan=9e9) > .03), lv - G, 0).astype('f4'); fr, tm, frc, steps = [V.copy()], [(h0 - 1) * 60], [], 0; mm = 3.6e6 / 4
    q = np.maximum(come, 0) * inn
    outside = lambda h: np.where(ok & (up(dep[h]) > .02), np.maximum(up(dep[h] + np.nan_to_num(low)) - np.nan_to_num(G, nan=9e9), 0), 0).astype('f4')      # a river leaves the window at the level it has in the town run, not over a fall
    for h in range(h0, h1 + 1):      # hours file: 0 is the quiet hour, h is hour h - 1 of the storm
        rain = up(w[h - 1]); fall = np.where(ok, rain, 0).astype('f4'); lost = ~ok & land; np.add.at(fall, (iy[lost], ix[lost]), np.where(rain[lost] > 0, rain[lost], 0))
        for k in range(60 // STEP):
            f = (k + .5) * STEP / 60 - .5; o_ = min(max(h + (1 if f > 0 else -1), 0), H - 1); Q = q[h] * (1 - abs(f)) + q[o_] * abs(f); o = water.run_fine(Zf, 2, [fall + up(Q) * put * mm], STEP / 60, rough=rough, sink=sink, start=V, fast=3., cfl=.5, hold=outside(h if f > 0 else h - 1)); V = o['left'].astype('f4'); steps += o['steps']; fr.append(V.copy()); tm.append((h - 1) * 60 + (k + 1) * STEP)
    fr, tm = fr[calm:], tm[calm:]; A = np.stack(fr); L = np.where(A > .015, A + np.nan_to_num(G), -999); C = np.zeros((len(A), len(R)))
    for dy in (-1, 0, 1):      # water on the road: at the point or beside it, never deeper than the water there nor than its level stands above the road, so that a brook under a bridge does not count
        for dx in (-1, 0, 1): j, i = np.clip(py + dy, 0, h_ - 1), np.clip(px + dx, 0, w_ - 1); C = np.maximum(C, np.minimum(np.where(A[:, j, i] > .015, A[:, j, i], 0), L[:, j, i] - e))
    C = np.round(C * 100).astype(int)
    SP = st.spans(R, Pt, C); PC = st.pieces(SP); D_ = pack.code(A[(slice(None), *inside)] * 100, 3); gr = np.where(np.isfinite(G), G, 655); say('window', hx, hy, 'hours', h0 - 1, h1 - 1, 'in', round(float(q[h0:h1 + 1].sum((1, 2)).max()), 1), 'm3/s', steps, 'steps', round(time.time() - t0), 's, closed', [int(sum(2 * (p[3] - p[2] + 1) for p in PC if p[1] == k and p[4] == 2)) for k in range(0, len(A), 6)], flush=True)
    return dict(x0=int(hx), y0=int(hy), depth=D_, ground=np.round(gr[inside] * 100).astype('u2'), minute=np.array(tm, 'i4'), spans=SP, pieces=PC, deep=C, road=R, xy=Pt, pond=(T.ponds(street, .08) & land)[inside])


def save(o, path, corner):
    _, _, R = base.roads(); S = o['spans']; who = {str(r): [R['name'][r], (R['town'][r] or '').title(), int(R['cars'][r]), int(R['cls'][r])] for r in {s[0] for s in S}}; n, xy = base.chain([s[1] for s in S], *corner); ids = np.array([s[0] for s in S], 'i4')
    return pack.write(path, about=dict(x0=o['x0'], y0=o['y0'], res=2, net=o['ground'].shape, frames=len(o['minute']), roads=who), minute=o['minute'], depth=pack.steps(pack.calm(np.moveaxis(o['depth'], 0, 2)), 2), slopes=pack.slopes(o['ground']), pond=np.packbits(o['pond']), span_road=ids, span_n=n, span_xy=xy, piece=o['pieces'].astype('i2'), span_cm=pack.steps(np.array([s[2].max(1) for s in S], 'u2').reshape(len(S), -1), 1) if S else np.zeros((0, 0), 'u2'))


def by_hour(o):
    """The same road points hour by hour, for storm.py: the deepest of the frames in each hour the window covers. The number of an hour is that of the hours file (0 is the quiet hour)."""
    h = (o['minute'] - 1) // 60 + 1; H = np.unique(h[1:]); return dict(road=o['road'], xy=o['xy'], hour=H, cm=np.stack([o['deep'][h == k].max(0) for k in H]).astype('u2'))


def share(by, n, ground=5, view=2.2, most=8):
    """The windows of every basin over n machines, so that all end at about the same time: a basin costs `ground` minutes to make ready and `view` minutes a window, and at most `most` windows of it go to one machine."""
    L = [(b, K[j:j + most]) for b, K in sorted((b, K) for b, K in by.items() if b) for j in range(0, len(K), most)]; out = [[] for _ in range(n)]; load = [0.] * n
    for b, K in sorted(L, key=lambda t: -len(t[1])): m = min(range(n), key=lambda q: load[q]); out[m].append((b, K)); load[m] += ground + view * len(K)
    return out


def main(storm_bin, hours, out, part='0/1', most='60'):
    B = pack.read(storm_bin); s = B['about']['id']; W = windows(B, int(most)); i, n = map(int, part.split('/')); out = Path(out) / f's_{s}'; out.mkdir(parents=True, exist_ok=True); by = {}
    for k, (x, y) in enumerate(W): by.setdefault(basin_at(x + SHOW / 2, y + SHOW / 2), []).append(k)
    if i == 0: (out / 'spots.json').write_text(json.dumps(W))
    for name, K in share(by, n)[i]:
        f = Path(hours) / f'hours_{name}_{s}.npz'
        if not f.exists(): print('no hours for', name); continue
        t = time.time(); tray = before_water(name, s, None); z = {k: v for k, v in np.load(f).items()}; print(name, len(K), 'windows, ground ready after', round(time.time() - t), 's', flush=True)
        for k in K:
            try: o = one(tray, z, *W[k], page=(B['about']['first'], B['about']['last'])); np.savez_compressed(out / f'q_{name}_{k}.npz', **by_hour(o)); print('p', k, save(o, out / f'p_{k}.bin', B['about']['corner']), flush=True)
            except Exception as e: import traceback; traceback.print_exc(); print('LOST window', k, repr(e)[:200], flush=True)


if __name__ == '__main__': main(*sys.argv[1:])
