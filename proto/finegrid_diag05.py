"""P1 diagnostic of the 1 m -> 0.5 m step (RESULT_P1.md §3, reporting only; no rule or setting is chosen from it).

For one box, compares two finished runs (the 1 m and the 0.5 m MassGIS runs) at the fixed 10 m road points of the P1 readout:
  * segments closed at 0.5 m but not at 1 m (and the reverse), with road name and deepest point;
  * at each such point: closure depth, raw lidar and model terrain (after channel burn / notches / breaching), water/channel mask,
    first time >= 30 cm (timing.npz tarr30), start-up depth (first snapshot at rain onset), all in both runs;
  * the share of wet road points that sit on model-terrain cells lowered below the raw lidar (burnt channels, notches, breaching).

    python proto/finegrid_diag05.py --box L2 --storm sep2023 --a fg_L2_1m_mg --b fg_L2_0p5m_r3 --out results/finegrid/L2_diag05.json
"""
import os, sys, json, argparse
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab')); sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra'))
from finegrid_dem import BOXES
from finegrid_nest import run_box, STEP_M


def npz(p, k):
    try:
        return np.load(p)[k]
    except Exception:
        return None


def load(od):
    import impacts as IM, prototype as PT
    Rn = IM.load_run(os.path.basename(od.rstrip('/')), local=od); m = Rn['meta']; He, info = PT.res_consistent_depth(Rn['H'], od)
    zr = npz(os.path.join(od, 'z_raw.npz'), 'z_raw'); wm = np.load(os.path.join(od, 'watermask.npy')) if os.path.exists(os.path.join(od, 'watermask.npy')) else None
    ta = npz(os.path.join(od, 'timing.npz'), 'tarr30')
    h0 = None
    if 'start_k' in info:
        F = np.load(os.path.join(od, 'frames_cm.npz')); h0 = F['depth_cm'][info['start_k']].astype(np.float32) / 100.0
    return dict(meta=m, He=He, H=Rn['H'], Z=Rn['Z'], Zraw=zr, wm=wm, tarr30=ta, h0=h0, info=info, files=sorted(os.listdir(od)))


def sample(R, px, py, A):
    if A is None: return np.full(len(px), np.nan)
    bx0, by0, bx1, by1 = R['meta']['box']; res = R['meta']['res_m']; ny, nx = A.shape
    r = np.floor((by1 - py) / res).astype(int); c = np.floor((px - bx0) / res).astype(int); ok = (r >= 0) & (r < ny) & (c >= 0) & (c < nx)
    v = np.full(len(px), np.nan); v[ok] = A[r[ok], c[ok]]; return v


def nbr_min(R, px, py, A, rad_m=2.0):
    """Lowest value of A within rad_m of each point (cells of that run): shows a narrow cut the point sits beside."""
    if A is None: return np.full(len(px), np.nan)
    bx0, by0, bx1, by1 = R['meta']['box']; res = R['meta']['res_m']; ny, nx = A.shape; k = max(1, int(round(rad_m / res)))
    r = np.floor((by1 - py) / res).astype(int); c = np.floor((px - bx0) / res).astype(int); out = np.full(len(px), np.nan)
    for i in range(len(px)):
        r0, r1, c0, c1 = max(0, r[i] - k), min(ny, r[i] + k + 1), max(0, c[i] - k), min(nx, c[i] + k + 1)
        if r0 < r1 and c0 < c1: out[i] = float(np.nanmin(A[r0:r1, c0:c1]))
    return out


def main():
    import impacts as IM
    from pyproj import Transformer
    ap = argparse.ArgumentParser(); ap.add_argument('--box', choices=sorted(BOXES), required=True); ap.add_argument('--storm', required=True)
    ap.add_argument('--a', required=True); ap.add_argument('--b', required=True); ap.add_argument('--results', default='results'); ap.add_argument('--out', required=True)
    a = ap.parse_args(); os.environ.setdefault('PROTO_RC_START_H', 'rain')
    work = os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood'))
    S = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); x0, y0, x1, y1 = BOXES[a.box]; rb = run_box(a.box)
    nb = dict(box=[x0, y0, x1, y1], res_m=STEP_M, shape=[int((y1 - y0) / STEP_M), int((x1 - x0) / STEP_M)])
    P = IM.road_points(S, nb, step=STEP_M); px, py, ps = P['x'], P['y'], P['seg']
    RA = load(os.path.join(work, f'run_{a.storm}_proto_{a.a}', 'out')); RB = load(os.path.join(work, f'run_{a.storm}_proto_{a.b}', 'out'))
    dec = {}
    for nm in (a.a, a.b):
        D = json.load(open(os.path.join(a.results, nm, 'seg.json'))); dec[nm] = {s: p >= 0.5 for s, p in zip(D['inbox'], D['p_depth'])}
    cols = {}
    for tag, R in (('a', RA), ('b', RB)):
        cols[tag] = dict(d=sample(R, px, py, R['He']), hmax=sample(R, px, py, R['H']), z=sample(R, px, py, R['Z']), zraw=sample(R, px, py, R['Zraw']),
                         zmin2=nbr_min(R, px, py, R['Z']), wm=sample(R, px, py, R['wm']), t30=sample(R, px, py, R['tarr30']), h0=sample(R, px, py, R['h0']))
    names = S['props']['road']; towns = S['props']['town']
    inv = Transformer.from_crs(26986, 4326, always_xy=True)
    rows = []
    for s in sorted(set(ps.tolist())):
        ca, cb = dec[a.a].get(s, False), dec[a.b].get(s, False)
        if ca == cb: continue
        k = np.nonzero(ps == s)[0]; db = cols['b']['d'][k]; i = int(k[np.nanargmax(db)]) if np.isfinite(db).any() else int(k[0])
        lon, lat = inv.transform(px[i], py[i]); r = dict(seg=int(s), road=names[s], town=towns[s], closed_1m=bool(ca), closed_05m=bool(cb),
                                                          lon=round(lon, 6), lat=round(lat, 6), points=int(len(k)))
        for tag in ('a', 'b'):
            C = cols[tag]; lab = '1m' if tag == 'a' else '05m'
            for f in ('d', 'hmax', 'z', 'zraw', 'zmin2', 'wm', 't30', 'h0'):
                v = C[f][i]; r[f'{f}_{lab}'] = None if not np.isfinite(v) else round(float(v), 3)
            r[f'pts_ge30_{lab}'] = int(np.nansum(C['d'][k] >= 0.30))
        rows.append(r)
    summ = {}
    for tag in ('a', 'b'):
        C = cols[tag]; wet = C['d'] >= 0.05; low = (C['zraw'] - C['z']) > 0.05
        summ[tag] = dict(run=a.a if tag == 'a' else a.b, res_m=(RA if tag == 'a' else RB)['meta']['res_m'], wet_points=int(wet.sum()), ge30_points=int((C['d'] >= 0.30).sum()),
                         wet_on_lowered_terrain=int((wet & low).sum()), wet_on_watermask=int((wet & (C['wm'] > 0)).sum()),
                         ge30_before_1h=int(np.nansum(C['t30'] <= 1.0)), startup_ge30_points=int(np.nansum(C['h0'] >= 0.30)),
                         rc=(RA if tag == 'a' else RB)['info'], files=(RA if tag == 'a' else RB)['files'])
    J = dict(box=a.box, storm=a.storm, a=a.a, b=a.b, road_points=int(len(px)), summary=summ, changed_segments=rows,
             note='reporting only (RESULT_P1 §3); d = deployed closure depth (start-up at rain onset removed); z = model terrain, zraw = lidar before burn/notch/breach, '
                  'zmin2 = lowest model terrain within 2 m; wm = water|channel|carved mask; t30 = first hour with >= 30 cm; h0 = start-up depth')
    json.dump(J, open(a.out, 'w'), indent=1, default=float)
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk not in ('files', 'rc')} for k, v in summ.items()}, indent=1)); print(len(rows), 'changed segments')


if __name__ == '__main__':
    main()
