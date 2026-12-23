"""HAND2 build (docs/proto/hand/PREREG_HAND2.md): height above the nearest drainage along the D8 flow path, streams from NHDPlus HR
flowlines only (channels30 'chan', no water-body polygons), plus two sensitivity versions with streams from flow accumulation (0.25 and
1 km2).  Ground: data/dem10 averaged to 20 m over District 3 + 10 km; pysheds fill pits / depressions / flats, D8.  Reads only.

    python proto/hand2.py run --out docs/proto/hand        (GitHub Actions: HF_TOKEN)
    python proto/hand2.py check --out docs/proto/hand      (local: checks (a)-(d) from hand2_segments.csv + hand2_sites.json)
    python proto/hand2.py selftest
Outputs: hand2_segments.csv (segment, n_pts, hand_med, hand_min, hand_med_a025, hand_med_a1, near_water, near_chan), HAND2_BUILD.json.
"""
import os, sys, json, math, time, csv, argparse
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
REPO = 'mohabeldokla/mass-flood-watch-tiles'
D3 = (128000.0, 856000.0, 206000.0, 946000.0); PAD = 10000.0; RES = 20.0; NODATA = -9999.0
H0 = 0.05          # "HAND 0": under 5 cm


def log(*a): print(time.strftime('%H:%M:%S'), *a, flush=True)


def seg_points(geo):
    pts = []
    for g in geo:
        x, y = g[0], g[1]; pts.append((x / 1e5, y / 1e5))
        for i in range(2, len(g) - 1, 2):
            x += g[i]; y += g[i + 1]; pts.append((x / 1e5, y / 1e5))
    return pts


def densify(xy, step=10.0):
    out = [xy[0]]
    for (x0, y0), (x1, y1) in zip(xy[:-1], xy[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) // step))
        out += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(1, n + 1)]
    return out


def ground(box):
    from huggingface_hub import hf_hub_download
    TOK = os.environ.get('HF_TOKEN'); T = 20000; x0, y0, x1, y1 = box
    idx = json.load(open(hf_hub_download(REPO, 'data/dem10/index.json', repo_type='dataset', token=TOK)))
    nx10, ny10 = int((x1 - x0) / 10), int((y1 - y0) / 10); Z10 = np.full((ny10, nx10), np.nan, np.float32); n = 0
    for key, v in idx.items():
        if v['valid'] > 0 and v['x'] < x1 and v['x'] + T > x0 and v['y'] < y1 and v['y'] + T > y0:
            a = np.load(hf_hub_download(REPO, f'data/dem10/{key}.npy', repo_type='dataset', token=TOK)); n += 1
            c0 = int((v['x'] - x0) / 10); r0 = int((y1 - (v['y'] + T)) / 10)
            rs, cs = max(r0, 0), max(c0, 0); re_, ce = min(r0 + a.shape[0], ny10), min(c0 + a.shape[1], nx10)
            Z10[rs:re_, cs:ce] = a[rs - r0:re_ - r0, cs - c0:ce - c0]
    log('dem10 tiles', n)
    k = int(RES // 10); ny, nx = ny10 // k, nx10 // k
    with np.errstate(all='ignore'):
        import warnings; warnings.simplefilter('ignore')
        Z = np.nanmean(Z10[:ny * k, :nx * k].reshape(ny, k, nx, k), axis=(1, 3))
    return Z.astype(np.float64)


def channels(box, shape):
    from huggingface_hub import hf_hub_download
    TOK = os.environ.get('HF_TOKEN')
    D = np.load(hf_hub_download(REPO, 'data/channels30/channels30.npz', repo_type='dataset', token=TOK))
    M = json.load(open(hf_hub_download(REPO, 'data/channels30/channels30_meta.json', repo_type='dataset', token=TOK)))
    sx0, sy0, sx1, sy1 = M['box']; sres = M['res_m']; x0, y0, x1, y1 = box; ny, nx = shape
    rr = np.clip(((sy1 - (y1 - (np.arange(ny) + 0.5) * RES)) / sres).astype(int), 0, M['shape'][0] - 1)
    cc = np.clip(((x0 + (np.arange(nx) + 0.5) * RES - sx0) / sres).astype(int), 0, M['shape'][1] - 1)
    log('channels30 layers', list(D.keys()))
    return D['chan'][np.ix_(rr, cc)].astype(bool), D['water'][np.ix_(rr, cc)].astype(bool)


def hand_grids(Z, box, chan):
    from pysheds.sview import Raster, ViewFinder
    from pysheds.grid import Grid
    from affine import Affine
    nd = ~np.isfinite(Z); Zn = np.where(nd, NODATA, Z)
    vf = ViewFinder(affine=Affine(RES, 0, box[0], 0, -RES, box[3]), shape=Z.shape, nodata=NODATA)
    raw = Raster(Zn, viewfinder=vf); g = Grid(viewfinder=vf); t = time.time()
    dem = g.fill_pits(raw); dem = g.fill_depressions(dem); log('filled', round(time.time() - t))
    dem = g.resolve_flats(dem); fd = g.flowdir(dem, nodata_out=np.int64(0)); log('flowdir', round(time.time() - t))
    acc = np.asarray(g.accumulation(fd, nodata_out=0.0), float) * RES * RES / 1e6; log('acc', round(time.time() - t))
    out = {}
    for name, mask in (('chan', chan), ('a025', acc >= 0.25), ('a1', acc >= 1.0)):
        vfb = ViewFinder(affine=vf.affine, shape=Z.shape, nodata=False)     # a boolean raster needs a boolean nodata
        m = Raster((mask & ~nd).astype(bool), viewfinder=vfb)
        h = np.asarray(g.compute_hand(fd, raw, m, nodata_out=np.nan), float)     # height of the raw ground above the stream cell its D8 path reaches
        out[name] = np.where(np.isfinite(h), np.maximum(h, 0.0), np.nan); log('hand', name, round(time.time() - t), 'stream cells', int(m.sum()))
    return out, acc


def per_segment(H, chan, water, box, S, tf):
    x0, y0, x1, y1 = box; ny, nx = chan.shape
    from scipy.ndimage import binary_dilation
    nearW = binary_dilation(water, iterations=2); nearC = binary_dilation(chan, iterations=2)     # within ~40 m
    rows = []
    for i, g in enumerate(S['geo']):
        ll = seg_points(g)
        if not ll: continue
        xs, ys = tf.transform([p[0] for p in ll], [p[1] for p in ll]); xy = densify(list(zip(xs, ys)))
        rc = [(int((y1 - y) // RES), int((x - x0) // RES)) for x, y in xy]
        rc = [(r, c) for r, c in rc if 0 <= r < ny and 0 <= c < nx]
        if not rc: continue
        r = np.array([a for a, _ in rc]); c = np.array([b for _, b in rc])
        v = {k: H[k][r, c] for k in H}
        if not np.isfinite(v['chan']).any(): continue
        rows.append(dict(segment=i, n_pts=len(r), hand_med=round(float(np.nanmedian(v['chan'])), 2), hand_min=round(float(np.nanmin(v['chan'])), 2),
                         hand_med_a025=round(float(np.nanmedian(v['a025'])), 2) if np.isfinite(v['a025']).any() else None,
                         hand_med_a1=round(float(np.nanmedian(v['a1'])), 2) if np.isfinite(v['a1']).any() else None,
                         near_water=bool(nearW[r, c].any()), near_chan=bool(nearC[r, c].any()), cx=round(float(np.mean(xs)), 1), cy=round(float(np.mean(ys)), 1)))
    return rows


def cmd_run(a):
    from pyproj import Transformer
    tf = Transformer.from_crs(4326, 26986, always_xy=True)
    box = (D3[0] - PAD, D3[1] - PAD, D3[2] + PAD, D3[3] + PAD)
    Z = ground(box); log('grid', Z.shape, 'nan share', round(float(np.isnan(Z).mean()), 4))
    chan, water = channels(box, Z.shape); log('chan cells', int(chan.sum()), 'water cells', int(water.sum()))
    H, acc = hand_grids(Z, box, chan); del acc
    S = json.load(open(os.path.join(ROOT, 'docs/graph_segments.json')))
    rows = per_segment(H, chan, water, box, S, tf); log('segments', len(rows))
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, 'hand2_segments.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); [w.writerow(r) for r in rows]
    json.dump(dict(prereg='docs/proto/hand/PREREG_HAND2.md', box=box, res_m=RES, grid=list(Z.shape), chan_cells=int(chan.sum()),
                   water_cells=int(water.sum()), segments=len(rows), made_utc=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime())),
              open(os.path.join(a.out, 'HAND2_BUILD.json'), 'w'), indent=1)


def in_d3(r):
    return D3[0] <= r['cx'] < D3[2] and D3[1] <= r['cy'] < D3[3]


def cmd_check(a):
    R = {int(r['segment']): r for r in csv.DictReader(open(os.path.join(a.out, 'hand2_segments.csv')))}
    for r in R.values():
        for k in ('hand_med', 'hand_min', 'cx', 'cy'): r[k] = float(r[k])
        r['near_water'] = r['near_water'] == 'True'; r['near_chan'] = r['near_chan'] == 'True'
    D = [r for r in R.values() if in_d3(r)]
    a0 = sum(r['hand_med'] < H0 for r in D) / len(D)
    sens = {k: sum(float(r[k]) < H0 for r in D if r[k] not in ('', None)) / len(D) for k in ('hand_med_a025', 'hand_med_a1')}
    SI = json.load(open(os.path.join(a.out, 'hand2_sites.json')))
    site = []
    for s in SI:
        v = [R[g]['hand_med'] for g in s['segments'] if g in R]
        site.append(dict(s, hand_v2=min(v) if v else None))
    b0 = sum(1 for s in site if s['hand_v2'] is not None and s['hand_v2'] < H0); on = sum(s['on_stream'] for s in SI)
    lake = [r for r in D if r['near_water'] and not r['near_chan']]
    c0 = [r for r in lake if r['hand_med'] < H0]
    ash = {g: R[g]['hand_med'] for g in (25330, 25331) if g in R}
    res = dict(segments_d3=len(D), check_a=dict(hand0_share=round(a0, 4), pass_=a0 <= 0.10, sensitivity_a025=round(sens['hand_med_a025'], 4),
                                                sensitivity_a1=round(sens['hand_med_a1'], 4), before='about half (hand_m v1)'),
               check_b=dict(sites=len(site), hand0_v2=b0, hand0_v1=sum(s['hand_v1'] == 0 for s in SI), on_stream=on, limit=on + 10, pass_=b0 <= on + 10),
               check_c=dict(segments_by_water_not_by_flowline=len(lake), hand0=len(c0), ash_street=ash,
                            pass_=len(c0) == 0 and all(v >= H0 for v in ash.values()),
                            examples=[dict(segment=r['segment'], hand=r['hand_med']) for r in c0[:15]]),
               sites=site)
    res['all_pass'] = res['check_a']['pass_'] and res['check_b']['pass_'] and res['check_c']['pass_']
    json.dump(res, open(os.path.join(a.out, 'HAND2_CHECKS.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != 'sites'}, indent=1))


def cmd_selftest(a):
    # densify and seg_points only (pysheds runs on Actions)
    p = seg_points([[-7168667, 4241907, 56, -2, 1, 32]]); assert len(p) == 3
    d = densify([(0, 0), (35, 0)]); assert len(d) == 4 and d[-1] == (35, 0), d
    print('hand2 selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    for n in ('run', 'check'): p = sp.add_parser(n); p.add_argument('--out', default='docs/proto/hand')
    sp.add_parser('selftest')
    a = ap.parse_args(); dict(run=cmd_run, check=cmd_check, selftest=cmd_selftest)[a.cmd](a)
