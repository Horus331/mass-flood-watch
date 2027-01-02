"""What does not change from one forecast to the next: ground, rivers, buildings, soil, drains, roads.
    python floodmap/static.py <domain>      -> floodmap/static/<domain>/ (needs the project's data store)"""
import csv, json, os, sys, time
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from floodmap.common import CFG, HERE, ROOT, RES, Grid, domain, log, segments, walk
import w9_lisflood as W

STORE = W.REPO


def get(f):
    from huggingface_hub import hf_hub_download
    return hf_hub_download(STORE, 'data/' + f, repo_type='dataset', token=os.environ.get('HF_TOKEN'))


def ground10(box):
    """10 m elevation of a box, from the store's 20 km tiles."""
    x0, y0, x1, y1 = [int(v) for v in box]; idx = json.load(open(get('dem10/index.json'))); Z = np.full(((y1 - y0) // 10, (x1 - x0) // 10), np.nan, 'f4')
    for k, v in idx.items():
        if v['valid'] <= 0 or v['x'] >= x1 or v['x'] + 20000 <= x0 or v['y'] >= y1 or v['y'] + 20000 <= y0: continue
        a = np.load(get(f'dem10/{k}.npy')); c0, r0 = (v['x'] - x0) // 10, (y1 - v['y'] - 20000) // 10
        r, c = max(r0, 0), max(c0, 0); R, C = min(r0 + a.shape[0], Z.shape[0]), min(c0 + a.shape[1], Z.shape[1]); Z[r:R, c:C] = a[r - r0:R - r0, c - c0:C - c0]
    if np.isnan(Z).any(): raise SystemExit(f'{np.isnan(Z).mean():.2%} of the box has no elevation')
    return Z


def roofs(G):
    """Share of each cell under a roof (MassGIS building outlines, 2 m samples)."""
    from PIL import Image, ImageDraw; from pyproj import Transformer
    Z = np.load(HERE / 'data/buildings.npz'); to = Transformer.from_crs(26919, 26986, always_xy=True); k = int(RES // 2); out = np.zeros(G.shape, 'f4'); n = 0
    for f in Z.files:
        if not f.startswith('n_'): continue
        i, j = map(int, f[2:].split('_')); m = Z[f].astype(int); q = Z['xy_' + f[2:]].reshape(-1, 2).astype('i8'); e = np.r_[0, np.cumsum(m)]
        cx, cy = to.transform(np.array([i, i + 1, i, i + 1]) * 9000., np.array([j, j, j + 1, j + 1]) * 9000.)
        r0, c0 = G.rc(min(cx) - 200, max(cy) + 200); r1, c1 = G.rc(max(cx) + 200, min(cy) - 200); r0, c0, r1, c1 = max(r0, 0), max(c0, 0), min(r1 + 1, G.ny), min(c1 + 1, G.nx)
        if r0 >= r1 or c0 >= c1: continue
        s = np.cumsum(q, 0); first = s[e[:-1]] - q[e[:-1]]; s = s - np.repeat(first, m, 0); X, Y = to.transform(i * 9000 + s[:, 0] / 10, j * 9000 + s[:, 1] / 10)
        px = (np.asarray(X) - G.box[0] - c0 * RES) / 2; py = (G.box[3] - r0 * RES - np.asarray(Y)) / 2; A = np.zeros(((r1 - r0) * k, (c1 - c0) * k), bool)
        for a, b in zip(e[:-1], e[1:]):      # even-odd fill: a courtyard drawn after its roof opens it again
            x, y = px[a:b], py[a:b]
            if b - a < 3 or x.max() < 0 or y.max() < 0 or x.min() > A.shape[1] or y.min() > A.shape[0]: continue
            u, v = int(max(x.min(), 0)), int(max(y.min(), 0)); w, h = int(min(x.max(), A.shape[1] - 1)) - u + 1, int(min(y.max(), A.shape[0] - 1)) - v + 1
            if w < 1 or h < 1: continue
            im = Image.new('1', (w, h)); ImageDraw.Draw(im).polygon(list(zip((x - u).tolist(), (y - v).tolist())), fill=1); A[v:v + h, u:u + w] ^= np.asarray(im); n += 1
        out[r0:r1, c0:c1] = np.maximum(out[r0:r1, c0:c1], A.reshape(r1 - r0, k, c1 - c0, k).mean((1, 3)))
    log(f'buildings: {n:,} outlines, {(out >= CFG["buildings"]["block_share"]).sum():,} cells at least half covered'); return out


def soils(G):
    """K (mm/h), suction x effective porosity (mm) and shallow-water-table flag, from SSURGO map units; the hydrologic group's rate where a unit has none."""
    import lf_greenampt as GA
    S = np.load(get('soils30/soils30.npz')); M = json.load(open(get('soils30/soils30_meta.json'))); hyd, wtd = (G.take(S[k], M['box'], M['res_m'], f) for k, f in (('hydgrp', 0), ('wtd', 200)))
    P = json.load(open(get('soils_ga/ga_params.json'))); mk = G.take(np.load(get('soils_ga/mukey30_d3.npz'))['mukey'], P['box'], P['res_m'], 0); s = CFG['soil']
    K, psi, room, st = GA.params_grid(mk, P['params'], hyd, np.full_like(wtd, 200), s['k_factor'], 0.0); shallow = wtd < 25      # room = the whole effective porosity: wetness is applied per forecast
    K = np.where(shallow, np.minimum(K, s['k_shallow_mmh']), K).astype('f4'); log(f'soil: K median {np.median(K):.1f} mm/h, {st["k_fallback_share"]:.0%} from the soil group, water table within 25 cm on {shallow.mean():.0%}')
    return K, (psi * room).astype('f4'), shallow, st


def drains(G, SEG, town, paved):
    """What drains take from standing water (mm/h over the whole cell), and where it comes from: 1 measured pipes, 2 estimated."""
    from scipy.spatial import cKDTree
    d = CFG['drains']; R = list(csv.DictReader(open(HERE / 'data/road_drains.csv'))); mm = np.array([float(r['pipe_mm_h']) for r in R]); has = np.array([r['source'] == 'mapped' for r in R]); pv = np.array([float(r['paved']) for r in R])
    cls = np.digitize(pv, [.1, .3]); T = np.array(town); L = np.zeros(len(R))
    for s, x, y in SEG: L[s] += np.hypot(np.diff(x), np.diff(y)).sum()
    full = np.isin(T, d['mapped_towns']); est, info = np.zeros(3), []
    for k in range(3):
        m = full & (cls == k); share = L[m & has].sum() / max(L[m].sum(), 1); med = float(np.median(np.minimum(mm[m & has], d['inlet_cap_mmh']))); est[k] = share * med; info.append(dict(paved_class=['under 10 %', '10 to 30 %', 'over 30 %'][k], share_with_pipe=round(float(share), 3), median_mmh=round(med, 1), km_mapped=round(L[m].sum() / 1e3)))
    rate = np.where(has, np.minimum(mm, d['inlet_cap_mmh']), np.where(full, 0, est[cls])) * (1 - d['clogging'])      # in a mapped town a street without a pipe has none
    px, py, ps = [], [], []
    for s, x, y in SEG: a, b, _ = walk(x, y, 20); r, c = G.rc(a, b); k = G.inside(r, c); px.append(a[k]); py.append(b[k]); ps.append(np.full(k.sum(), s))
    px, py, ps = map(np.concatenate, (px, py, ps)); r, c = np.nonzero(paved > 0); dist, i = cKDTree(np.c_[px, py]).query(np.c_[G.x[c], G.y[r]], distance_upper_bound=d['reach_m'], workers=-1); ok = np.isfinite(dist); r, c, s = r[ok], c[ok], ps[i[ok]]
    sink, src = np.zeros(G.shape, 'f4'), np.zeros(G.shape, 'u1'); sink[r, c] = rate[s] * paved[r, c]; src[r, c] = np.where(has[s] | full[s], 1, 2); src[sink == 0] = 0
    log('drain estimate by paved share:', info, 'cells measured', int((src == 1).sum()), 'estimated', int((src == 2).sum())); return sink, src, info


def build(name):
    from pyproj import Transformer
    t0 = time.time(); G, D = domain(name); c, rep = CFG, {}; ny, nx = G.shape; Z10 = ground10(G.box); B = Z10.reshape(ny, 2, nx, 2); Z = B.mean((1, 3)); raw = Z.copy(); log('ground', Z.shape, Z.min(), Z.max())
    ch = c['channels']['grid']; C = np.load(get(f'{ch}/channels30.npz')); M = json.load(open(get(f'{ch}/channels30_meta.json'))); g = lambda k: G.take(C[k], M['box'], M['res_m'])
    water = g('water').astype(bool); chan = g('chan').astype(bool); w = np.where(chan, g('width').astype('f4'), 0); dep = np.where(chan, g('depth').astype('f4'), 0); burn = (dep * np.minimum(w / RES, 1)).astype('f4'); Z = np.where(chan, Z - burn, Z).astype('f4')
    X = json.loads((ROOT / 'docs/network/crossings_all.json').read_text()); rows = [dict(zip(X['columns'], r)) for r in X['rows'] if r[0] is not None]; xx, yy = Transformer.from_crs(4326, 26986, always_xy=True).transform([r['lon'] for r in rows], [r['lat'] for r in rows])
    Z, _, XG = W.open_crossings(Z, rows, xx, yy, G.box, RES, int(np.ceil(40 / RES)), False, fix=True); log(len(XG), 'road crossings opened')
    roof = roofs(G); keep = water | chan
    for q in XG: keep[q['r0']:q['r1'], q['c0']:q['c1']] = True
    b = c['buildings']; block = (roof >= b['block_share']) & ~keep; Z = np.where(block, Z + b['block_height_m'], Z).astype('f4')
    CM = chan.copy()
    for q in XG: CM[q['r0']:q['r1'], q['c0']:q['c1']] = True
    Z, _, st = W.enforce_channels(Z, CM, c['channels']['enforce_max_m']); log('rivers kept flowing downhill', st)
    Z, _, st = W.breach_depressions(Z, c['channels']['breach_max_m'], None, None, d4=True, protect=block); log('hollows opened', st, f'{time.time() - t0:.0f} s')
    L = np.load(HERE / 'data/land20.npz'); paved = G.take(L['paved'], list(L['box']), 20., 0, south_up=True).astype('f4') / 100
    SEG, P, foot = segments(); town = P['town']; K, S0, shallow, sst = soils(G); drain, src, dinfo = drains(G, SEG, town, paved); off = water | chan
    for a in (K, drain): a[off] = 0      # rivers and lakes: no soaking in, no drains
    src[off] = 0; K[block] = 0; r = c['roughness']; n = (1 - paved) * r['land'] + paved * r['paved']; n = (1 - roof) * n + roof * b['roughness']; n = np.where(off, r['water'], n).astype('f4')
    start = np.where(chan & ~water, c['channels']['start_share'] * burn, 0).astype('f4')
    # roads: pieces of about 80 m, points every 10 m
    br = np.array([W.is_bridge(q) for q in rows]); from scipy.spatial import cKDTree
    KB = cKDTree(np.c_[xx, yy][br]); pr, pc, pz, pp, ids, ends = [], [], [], [], [], []; G10 = Grid(G.box, 10.); m = D['margin_m']; x0, y0, x1, y1 = G.box; skipped = 0; np_ = 0
    for s, x, y in SEG:
        a, d, t = walk(x, y, 10); ok = (a >= x0 + m) & (a < x1 - m) & (d >= y0 + m) & (d < y1 - m)
        if not ok.any(): continue
        k = np.minimum((t / max(t[-1], 1e-9) * max(round(t[-1] / c['roads']['piece_m']), 1)).astype(int), max(round(t[-1] / c['roads']['piece_m']), 1) - 1); rr, cc = G.rc(np.where(ok, a, x0), np.where(ok, d, y0 + 1)); near = KB.query(np.c_[a, d], distance_upper_bound=c['roads']['bridge_skip_m'])[0]
        use = ok & ~water[rr, cc] & ~np.isfinite(near); skipped += int((ok & ~use).sum())
        for j in np.unique(k):
            q = k == j; u = q & use
            if not (ok & q).any(): continue
            i0, i1 = np.nonzero(q)[0][[0, -1]]; i1 = min(i1 + 1, len(a) - 1); xs, ys = a[i0:i1 + 1], d[i0:i1 + 1]; ids.append(s); ends.append((xs, ys))
            pr.append(rr[u]); pc.append(cc[u]); r1, c1 = G10.rc(a[u], d[u]); pz.append(Z10[r1, c1]); pp.append(np.full(u.sum(), np_)); np_ += 1
    pr, pc, pz, pp = map(np.concatenate, (pr, pc, pz, pp)); log(f'{np_:,} road pieces, {len(pr):,} points, {skipped:,} points over water or at a bridge left out, {foot} footpaths left out')
    O = HERE / 'static' / name; O.mkdir(parents=True, exist_ok=True); base = float(np.floor(Z.min()))
    flag = (water * 1 + chan * 2 + block * 4 + shallow * 8).astype('u1'); cm = lambda v: np.round(v * 100)
    np.savez_compressed(O / 'ground.npz', z=cm(Z - base).astype('u2'), base=base, flag=flag, n=np.round(n * 1000).astype('u2'), start=np.round(start * 1000).astype('u2'))
    np.savez_compressed(O / 'soil.npz', k=np.round(K * 100).astype('u2'), room=np.round(np.minimum(S0, 650) * 100).astype('u2'), paved=np.round(paved * 100).astype('u1'), drain=np.round(drain * 100).astype('u2'), drain_src=src)
    lo = Transformer.from_crs(26986, 4326, always_xy=True); nv = np.array([len(e[0]) for e in ends]); ex, ey = np.concatenate([e[0] for e in ends]), np.concatenate([e[1] for e in ends]); lon, lat = lo.transform(ex, ey)
    np.savez_compressed(O / 'roads.npz', r=pr.astype('u2'), c=pc.astype('u2'), z=np.round((pz - base) * 100).astype('i4'), piece=pp.astype('i4'), seg=np.array(ids, 'i4'), nv=nv.astype('u2'), lon=np.round(lon * 1e5).astype('i4'), lat=np.round(lat * 1e5).astype('i4'))
    rep = dict(domain=name, box=G.box, shape=[ny, nx], margin_m=m, pieces=np_, roads=len(set(ids)), crossings=len(XG), blocked_cells=int(block.sum()), drains=dinfo, drain_cells=dict(measured=int((src == 1).sum()), estimated=int((src == 2).sum())), soil_from_group=sst['k_fallback_share'], built=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), seconds=round(time.time() - t0))
    (O / 'about.json').write_text(json.dumps(rep, indent=1)); log(rep); log({f.name: round(f.stat().st_size / 1e6, 1) for f in O.iterdir()})


if __name__ == '__main__': build(sys.argv[1])
