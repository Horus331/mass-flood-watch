"""One storm for the website: python -m flood.site.storm <hours folder> <storm> <out> <rank.json> [reports.json] -> s_<storm>/storm.bin and s_<storm>/w_<i>_<j>.bin
storm.bin: about, rain [hour, y, x] tenths of mm on 1 km, one line per road that gets 15 cm of water or more, and every closed (2) or risky (1) piece of it in every hour.
w_*.bin: depth [452, 452, hour], pack.code bytes above the lowest ground of each 20 m square; the first is the quiet hour before the storm, the next is hour `from`.
python -m flood.site.storm deepest <out.npz> <hours folder> ... : the deepest water of all these storms in steps of 5 cm, for base.py"""
import json, sys
from pathlib import Path
import numpy as np
from flood import core, places
from flood.site import base, heights, pack

N = pack.SIDE // 20; M = N + 2; STEP = 2.6


def runs(on):
    e = np.flatnonzero(np.diff(np.r_[False, on, False].astype(int))); return zip(e[::2], e[1::2])


def spans(road, xy, cm, least=15, unsure=None):
    """Stretches of road that ever get `least` cm: [(road, points, cm [hour, point], [point] True where the water can't be believed)]; points lie 2 m apart, a jump starts a new stretch."""
    out = []; cut = np.flatnonzero(np.r_[True, np.diff(road) != 0, True]); unsure = np.zeros(len(road), bool) if unsure is None else unsure
    for a, b in zip(cut, cut[1:]):
        p, d = xy[a:b], cm[:, a:b]; jump = np.r_[True, np.hypot(*np.diff(p, axis=0).T) > STEP]; hot = d.max(0) >= least
        for u, v in runs(hot):
            c = [u] + [t for t in range(u + 1, v) if jump[t]] + [v]; out += [(int(road[a]), p[s:t], d[:, s:t], unsure[a + s:a + t]) for s, t in zip(c, c[1:]) if t - s >= 3]
    return out


def _whole(on):
    """a gap of up to 10 m inside a piece counts to it"""
    from scipy.ndimage import binary_closing
    return binary_closing(np.pad(on, 6), np.ones(6))[6:-6] if on.any() else on


def pieces(S):
    """-> [stretch, hour, first point, last point, kind, deepest]: kind 2 is 30 cm or more, 1 is 15 cm or more, 3 is 30 cm or more where the model floods the road in ordinary rain too (rules/closed.md). At least 6 m long; a gap of up to 10 m inside a piece counts to it."""
    out = []
    for k, (_, _, d, *no) in enumerate(S):
        no = no[0] if no else np.zeros(d.shape[1], bool)
        for h in range(len(d)):
            for kind, on in ((1, _whole(d[h] >= 15) & ~no), (2, _whole(d[h] >= 30) & ~no), (3, _whole(d[h] >= 30) & no)): out += [(k, h, a, b - 1, kind, min(int(d[h, a:b].max()), 9999)) for a, b in runs(on) if b - a >= 3]
    return np.array(out, 'i4').reshape(-1, 6)


def over(d, no=None):
    """The road's water in every hour: the depth that at least 6 m of a stretch have (three points in a row). A single deep point does not close a road; a piece of `pieces` does, also where it bridges a short gap. d: cm [hour, point]; no: points that can't be believed"""
    no = np.zeros(d.shape[1], bool) if no is None else no; t = np.where(no, 0, d); m = np.lib.stride_tricks.sliding_window_view(t, 3, axis=1).min(2).max(1)
    for h in np.flatnonzero((m < 30) & ((d >= 30).sum(1) > 1)): m[h] = 30 if any(b - a >= 3 for a, b in runs(_whole(d[h] >= 30) & ~no)) else m[h]
    return m


def rain_grid(storm):
    """The storm's rain on a 1 km net in map metres."""
    from pyproj import Transformer; from scipy.ndimage import map_coordinates
    z = np.load(core.HERE / f'data/storms/{storm}.npz'); U = base.outline().bounds; x0, y0 = (int(v // 1000) * 1000 - 24000 for v in U[:2]); nx, ny = int((U[2] - x0) // 1000) + 25, int((U[3] - y0) // 1000) + 25; X, Y = np.meshgrid(x0 + np.arange(nx) * 1000., y0 + np.arange(ny) * 1000.); lo, la = Transformer.from_crs(6348, 4326, always_xy=True).transform(X, Y); i = (la - z['lat'][0]) / (z['lat'][1] - z['lat'][0]); j = (lo - z['lon'][0]) / (z['lon'][1] - z['lon'][0])
    ny0, nx0 = z['rain'].shape[1:]; edge = np.clip(np.minimum.reduce([i, j, ny0 - 1 - i, nx0 - 1 - j]) / 7, 0, 1); R = np.stack([map_coordinates(r / 100., [i, j], order=1, mode='nearest') for r in z['rain']]); return R, edge, (x0, y0), str(z['t0'])


def water(F, storm, out, first, last, calm=None):
    H = None; files = [(f, np.load(f)) for f in F]; box = {f: z['box'] for f, z in files}; tot = 0
    A = {b: None for b in base.BLOCKS}
    for f, z in files:
        on = np.isfinite(z['low']); D = z['depth'][np.r_[0, first + 1:last + 2]].copy(); D[0] = np.maximum(D[0], (calm or {}).get(f.stem.split('_')[1], 0)); D = pack.code(D);      # what stands there in ordinary rain counts as water of every day
        X, Y, w, h = box[f]; ny, nx = on.shape; H = len(D)
        for b in A:
            c0, r0 = int(X - b[0] * 9000) // 20 + 1, int(Y - b[1] * 9000) // 20 + 1; r1, r2, c1, c2 = max(r0, 0), min(r0 + ny, M), max(c0, 0), min(c0 + nx, M)
            if r2 <= r1 or c2 <= c1: continue
            s = np.s_[r1 - r0:r2 - r0, c1 - c0:c2 - c0]
            if not on[s].any(): continue
            if A[b] is None: A[b] = np.zeros((H, M, M), 'u1')
            t = A[b][:, r1:r2, c1:c2]; t[:, on[s]] = D[(slice(None), *s)][:, on[s]]
    for (i, j), a in A.items():
        if a is not None: tot += pack.write(Path(out) / f'w_{i}_{j}.bin', depth=pack.steps(pack.calm(np.moveaxis(a, 0, 2)), 2))
    return tot, [b for b in A if A[b] is None]


near = lambda r, p: list(zip(r.tolist(), np.round(p[:, 0] * 10).astype(int).tolist(), np.round(p[:, 1] * 10).astype(int).tolist()))      # a road point by its road and place


def finer(z, name, W):
    """The road points of a basin, with those inside a street view (streets.py, q_<basin>_<k>.npz) taken from there for the hours it covers: one street, one answer. Windows that overlap: the deeper one. Where a brook too big for its culvert runs over the road, the run's own depth stays: a street view does not compute culverts."""
    road, xy, cm, more = heights.again(z, name)
    if not W: return road, xy, cm
    R, P = places.road_points(places.touching(name)); key = near; order = {k: i for i, k in enumerate(key(R, P))}; at = [order.get(k, -1) for k in key(road, xy)]; assert min(at, default=0) >= 0, 'road points of the run are not those of the map'
    got = dict(zip(at, cm.T.copy())); new = {}
    for f in W:
        q = np.load(f); c = q['cm'].astype(int)
        for i, k in enumerate(key(q['road'], q['xy'])):
            n = order[k]
            if k in more['false']: c[:, i] = np.minimum(c[:, i], more['false'][k][q['hour']])      # street views made before 30 Dec 2026, 18Z took this water
            if n not in new: new[n] = got.get(n, np.zeros(len(cm), int)).copy(); new[n][q['hour']] = c[:, i]
            else: new[n][q['hour']] = np.maximum(new[n][q['hour']], c[:, i])
    got.update(new); C = more['culvert']
    for i in np.flatnonzero(C.any(0)): got[at[i]] = np.maximum(got[at[i]], C[:, i])
    I = sorted(i for i, v in got.items() if v.max() >= 5); return R[I], P[I], np.stack([got[i] for i in I], 1)


def ranking(storm, F):
    """The frozen ranking with the new model's water alone, for a storm that has no list of its own."""
    from flood import rank; m = {}
    for f in F:
        z = np.load(f); c = z['cm'].max(0).astype(float) if z['cm'].size else np.zeros(0)
        for r, v in zip(z['road'].tolist(), c.tolist()): m[r] = max(m.get(r, 0.), v)
    n = len(places._roads()); v = rank.second(storm, m, list(range(n))); return sorted(v, key=lambda r: -v[r])[:3000]


def main(folder, storm, out, rank, reports=None, first=0, last=None, windows=None, usual=None, **say):
    """first, last: the hours of the storm the page shows; windows: folder with the q files of the street views; usual: hours folder of the ordinary rain (trust.py)"""
    from flood.site import trust
    last = len(np.load(core.HERE / f'data/storms/{storm}.npz')['rain']) - 1 if last is None else last; F = sorted(Path(folder).glob(f'hours_*_{storm}.npz')); out = Path(out) / f's_{storm}'; out.mkdir(parents=True, exist_ok=True); size, dry = water(F, storm, out, first, last, trust.usual(usual)[1] if usual else None); print(len(F), 'basins, water', round(size / 1e6, 1), 'MB, squares without a run', dry); S = []
    for f in F:
        b = f.stem.split('_')[1]; r, p, d = finer(np.load(f), b, sorted(Path(windows).glob(f'q_{b}_*.npz')) if windows else []); d, no = trust.believe(storm, usual, r, p, d) if usual and len(r) else (d, None); S += spans(r, p, d, unsure=no)
    _, _, R = base.roads(); TT = [t['n'] for t in base.towns()[0] if t['d3']]; foot = base.paths(); S = [s for s in S if s[0] not in foot and (R['town'][s[0]] or '').title() in TT]; P = pieces(S); ids = sorted({s[0] for s in S}); at = {r: k for k, r in enumerate(ids)}; own = np.array([at[s[0]] for s in S]); H = len(S[0][2]); cm = np.zeros((len(ids), H), 'i4')
    for k, s in zip(own, S): cm[k] = np.maximum(cm[k], over(s[2], s[3]))
    best = {}
    for k, (r, p, d, no) in enumerate(S): d = np.where(no, 0, d); q = np.lib.stride_tricks.sliding_window_view(d, 3, axis=1).min(2).max(0); q[q.argmax()] = max(q.max(), over(d).max()); a = int(q.argmax()) + 1; best[r] = max(best.get(r, (-1,)), (int(q[a - 1]), round(float(p[a, 0])), round(float(p[a, 1]))))
    closed = {r for r in ids if cm[at[r]].max() >= 30}; order = [r for r in (json.loads(Path(rank).read_text()) if Path(rank).exists() else ranking(storm, F)) if r in closed]; place = {r: k + 1 for k, r in enumerate(order)}; rain, edge, corner, t0 = rain_grid(storm); names = sorted({R['name'][r] for r in ids}); na = {n: k for k, n in enumerate(names)}; n, xy = base.chain([s[1] for s in S], corner[0], corner[1]); inside = base_mask(corner, rain.shape[1:]); L = json.loads(Path(reports).read_text()) if reports else []
    sure = set(P[P[:, 4] == 2][:, 0].tolist()); unsure = sorted({S[k][0] for k in P[P[:, 4] == 3][:, 0].tolist()} - {S[k][0] for k in sure}); print('not sure', len(unsure)); about = dict(id=storm, **(dict(unsure=unsure) if usual else {}), first=first, last=last, t0=t0, hours=len(rain), corner=corner, side=1000, net=rain.shape[1:], deep=len(closed), towns=TT, names=names, dry=dry, reports=L, **say)
    print('storm', pack.write(out / 'storm.bin', about=about, rain=pack.steps(np.round(rain * 10).astype('u2'), 2), edge=(edge * 255).astype('u1'), heavy=np.round(rain[:, inside].max(1) * 10).astype('u2'), road=np.array(ids, 'i4'), name=np.array([na[R['name'][r]] for r in ids], 'u2'), town=np.array([TT.index((R['town'][r] or '').title()) for r in ids], 'u1'), cls=np.array([R['cls'][r] for r in ids], 'u1'), cars=np.array([R['cars'][r] for r in ids], 'i4'), rank=np.array([place.get(r, 0) for r in ids], 'u2'), spot=np.array([best[r][1:] for r in ids], 'i4'), cm=pack.steps(np.minimum(cm, 9999).astype('u2'), 1), span_road=own.astype('u2'), span_n=n, span_xy=xy, piece=P.astype('i4')), len(ids), 'roads', len(closed), 'closed', len(P), 'pieces')


def base_mask(corner, shape):
    import shapely
    U = base.outline(); shapely.prepare(U); X, Y = np.meshgrid(corner[0] + np.arange(shape[1]) * 1000., corner[1] + np.arange(shape[0]) * 1000.); return shapely.contains_xy(U, X, Y)


def deepest(out, *folders):
    D = {}
    for d in folders:
        for f in sorted(Path(d).glob('hours_*.npz')): z = np.load(f); b = f.stem.split('_')[1]; m = np.minimum(-(-z['depth'].max(0).astype(int) // 5), 255).astype('u1'); D[b] = np.maximum(D[b], m) if b in D else m
    np.savez_compressed(out, **D); print(len(D), 'basins')


if __name__ == '__main__':
    if sys.argv[1] == 'deepest': deepest(*sys.argv[2:])
    else:
        a = [v for v in sys.argv[1:] if '=' not in v]; main(*a, **{k: json.loads(v) if v[:1] in '[{0123456789tf"' else v for k, v in (q.split('=', 1) for q in sys.argv[1:] if '=' in q)})
