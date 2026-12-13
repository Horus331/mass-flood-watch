"""Fast picture: the 20 m water surface drawn on 1 m ground (docs/proto/statewide/PREREG_FASTMAP.md).

    python proto/fastmap.py selftest
    python proto/fastmap.py check --box L1 --storm sep2023 --parent fg_sep2023_20m --truth fg_L1_1m_bld3 --out results/finegrid/L1_fastmap.json

`downscale` is the drawing itself (PREREG section 2) and is what the map pipeline will call; `check` scores it and the 20 m blocks
against a finished 1 m run with buildings (sections 3-5).  Written after the pre-registration, before any run of it.
"""
import os, sys, json, argparse
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab')); sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra'))

WET = 0.03     # m, wet threshold for the surface and the picture
CARRY = 2      # 20 m cells the surface is carried into dry ground
RAIN_ONSET_MM = 1.0


def carry_surface(S, wet, n=CARRY):
    """S on wet cells; carried into dry cells within n cells (Chebyshev... Euclidean <= n cells) with the nearest wet cell's value."""
    from scipy import ndimage
    if not wet.any(): return np.full(S.shape, np.nan, np.float32)
    d, (ri, ci) = ndimage.distance_transform_edt(~wet, return_indices=True)
    out = S[ri, ci].astype(np.float32); out[d > n] = np.nan; return out


def bilinear_to(S, m_src, m_dst):
    """Bilinear interpolation of the cell-centre field S (grid m_src: box, res_m) onto the cell centres of m_dst; NaN-aware (falls back to
    the nearest source cell where any of the four neighbours has no value)."""
    sx0, sy0, sx1, sy1 = m_src['box']; sr = float(m_src['res_m']); ny, nx = S.shape
    x0, y0, x1, y1 = m_dst['box']; r = float(m_dst['res_m']); my, mx = m_dst['shape']
    xs = x0 + (np.arange(mx) + 0.5) * r; ys = y1 - (np.arange(my) + 0.5) * r
    fc = (xs - sx0) / sr - 0.5; fr = (sy1 - ys) / sr - 0.5
    c0 = np.clip(np.floor(fc).astype(int), 0, nx - 1); r0 = np.clip(np.floor(fr).astype(int), 0, ny - 1)
    c1 = np.clip(c0 + 1, 0, nx - 1); r1 = np.clip(r0 + 1, 0, ny - 1)
    wc = np.clip(fc - np.floor(fc), 0, 1)[None, :]; wr = np.clip(fr - np.floor(fr), 0, 1)[:, None]
    a = S[r0][:, c0]; b = S[r0][:, c1]; c = S[r1][:, c0]; d = S[r1][:, c1]
    out = (1 - wr) * ((1 - wc) * a + wc * b) + wr * ((1 - wc) * c + wc * d)
    rn = np.clip(np.floor(fr + 0.5).astype(int), 0, ny - 1); cn = np.clip(np.floor(fc + 0.5).astype(int), 0, nx - 1)
    near = S[rn][:, cn]; bad = ~np.isfinite(out); out[bad] = near[bad]
    inside = ((fr >= -0.5) & (fr < ny - 0.5))[:, None] & ((fc >= -0.5) & (fc < nx - 0.5))[None, :]
    out[~inside] = np.nan; return out.astype(np.float32)


def nearest_to(A, m_src, m_dst, fill=0.0):
    import impacts as IM
    rr, cc, ok = IM.grid_index(dict(box=m_src['box'], res_m=m_src['res_m'], shape=list(A.shape)), m_dst)
    out = A[np.clip(rr, 0, A.shape[0] - 1)][:, np.clip(cc, 0, A.shape[1] - 1)]; return np.where(ok, out, fill)


def downscale(H20, Z20, m20, Z1, m1):
    """PREREG section 2.  H20, Z20: 20 m depth and ground; Z1: 1 m ground (buildings raised).  m*: dict(box, res_m, shape).  -> 1 m depth."""
    from scipy import ndimage
    wet20 = H20 >= WET; S = np.where(wet20, Z20 + H20, np.nan).astype(np.float32)
    S1 = bilinear_to(carry_surface(S, wet20), m20, m1)
    D = np.where(np.isfinite(S1), S1 - Z1, 0.0).astype(np.float32); keep = D >= WET
    seed = nearest_to(wet20.astype(np.uint8), m20, m1, 0).astype(bool) & keep
    lab, n = ndimage.label(keep, structure=np.ones((3, 3), bool))
    ok = np.zeros(n + 1, bool); ok[np.unique(lab[seed])] = True; ok[0] = False
    return np.where(ok[lab], D, 0.0).astype(np.float32)


def blocks(H20, m20, m1):
    return nearest_to(H20.astype(np.float32), m20, m1, 0.0).astype(np.float32)


def csi(a, b):
    h = int((a & b).sum()); m = int((~a & b).sum()); f = int((a & ~b).sum())
    return dict(csi=round(h / (h + m + f), 4) if h + m + f else None, hits=h, misses=m, false=f)


def startup_mask(run_dir, shape):
    """Cells wet >= WET in the first snapshot at or after rain onset (permanent water; PREREG section 3)."""
    import prototype as PT
    F = PT.load_npz(os.path.join(run_dir, 'frames_cm.npz')); R = PT.load_npz(os.path.join(run_dir, 'rainstats.npz'))
    if F is None or F['depth_cm'].shape[1:] != tuple(shape): return np.zeros(shape, bool), None
    hrs = np.asarray(F['hours'], float); hm = np.asarray(R['hourly_mean'], float) if R is not None and 'hourly_mean' in R else np.zeros(0)
    k = np.nonzero(np.cumsum(np.nan_to_num(hm)) >= RAIN_ONSET_MM)[0]; onset = float(k[0]) if len(k) else 0.0
    j = np.nonzero(hrs >= onset)[0]; j = int(j[0]) if len(j) else 0
    return F['depth_cm'][j] / 100.0 >= WET, dict(onset_h=onset, snapshot_h=float(hrs[j]))


def sub(m, box):
    """Row/col slice of grid m covering box (inside cells)."""
    x0, y0, x1, y1 = m['box']; r = float(m['res_m'])
    c0 = int(round((box[0] - x0) / r)); c1 = int(round((box[2] - x0) / r)); r0 = int(round((y1 - box[3]) / r)); r1 = int(round((y1 - box[1]) / r))
    return slice(max(r0, 0), r1), slice(max(c0, 0), c1)


def check(box, storm, parent, truth, out, work=None):
    import impacts as IM, prototype as PT
    from finegrid_dem import BOXES
    os.environ.setdefault('PROTO_RC_START_H', 'rain')
    work = work or os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood'))
    od = lambda n: os.path.join(work, f'run_{storm}_proto_{n}', 'out')
    J = dict(box=box, storm=storm, parent=parent, truth=truth, prereg='docs/proto/statewide/PREREG_FASTMAP.md', missing=[])
    for n in (parent, truth):
        if not os.path.exists(os.path.join(od(n), 'hmax.npy')): J['missing'].append(n)
    if J['missing']:
        json.dump(J, open(out, 'w'), indent=1); print('missing', J['missing']); return J
    P20 = IM.load_run(parent, local=od(parent)); T = IM.load_run(truth, local=od(truth))
    H20, _ = PT.res_consistent_depth(P20['H'], od(parent)); HT, _ = PT.res_consistent_depth(T['H'], od(truth))
    m20 = dict(box=P20['meta']['box'], res_m=P20['meta']['res_m'], shape=list(H20.shape))
    m1 = dict(box=T['meta']['box'], res_m=T['meta']['res_m'], shape=list(HT.shape))
    Z20 = P20['Z']; Z1 = T['Z']
    assert Z20 is not None and Z1 is not None and Z1.shape == HT.shape, 'z.npy missing or shape mismatch'
    bfile = os.path.join(od(truth), 'buildings.npy'); BLD = np.load(bfile).astype(bool) if os.path.exists(bfile) else np.zeros(HT.shape, bool)
    PERM, pinfo = startup_mask(od(truth), HT.shape)
    DP = downscale(H20, Z20, m20, Z1, m1); DB = np.where(BLD, 0.0, blocks(H20, m20, m1))
    rs, cs = sub(m1, BOXES[box]); keep = ~(BLD | PERM)[rs, cs]
    t, p, b = HT[rs, cs][keep], DP[rs, cs][keep], DB[rs, cs][keep]
    arms = {}
    for name, A in (('picture', p), ('blocks', b)):
        arms[name] = dict(csi10=csi(A >= 0.10, t >= 0.10), csi30=csi(A >= 0.30, t >= 0.30))
    # road points: the P1 readout points (finegrid_nest.readout), depth at the 1 m cell holding each point
    S = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); x0, y0, x1, y1 = BOXES[box]
    nb = dict(box=[x0, y0, x1, y1], res_m=10.0, shape=[int((y1 - y0) / 10), int((x1 - x0) / 10)])
    PTS = IM.road_points(S, nb, step=10.0); px, py = PTS['x'], PTS['y']
    bx0, by0, bx1, by1 = m1['box']; r1 = float(m1['res_m'])
    rr = np.floor((by1 - py) / r1).astype(int); cc = np.floor((px - bx0) / r1).astype(int)
    ok = (rr >= 0) & (rr < HT.shape[0]) & (cc >= 0) & (cc < HT.shape[1]); rr, cc = rr[ok], cc[ok]
    tv = HT[rr, cc]
    for name, A in (('picture', DP), ('blocks', DB)):
        v = A[rr, cc]; dd = np.abs(v - tv)
        arms[name]['road'] = dict(points=int(len(v)), median_abs_dd_cm=round(float(np.median(dd)) * 100, 2) if len(v) else None,
                                  same_30cm_share=round(float(((v >= 0.30) == (tv >= 0.30)).mean()), 4) if len(v) else None)
    wet20 = int((H20 >= WET).sum())
    J.update(arms=arms, cells_scored=int(keep.sum()), building_cells=int(BLD[rs, cs].sum()), permanent_water_cells=int(PERM[rs, cs].sum()),
             permanent_water_info=pinfo,
             bytes=dict(surface_20m_wet_cells=wet20, surface_20m_bytes_2B_per_wet=2 * wet20,
                        depth_1m_wet_cells_box=int((DP >= WET).sum()), depth_1m_bytes_1B_per_wet=int((DP >= WET).sum())),
             pass_csi10=bool(arms['picture']['csi10']['csi'] is not None and arms['blocks']['csi10']['csi'] is not None
                             and arms['picture']['csi10']['csi'] >= arms['blocks']['csi10']['csi']),
             pass_road=bool(arms['picture']['road']['median_abs_dd_cm'] is not None
                            and arms['picture']['road']['median_abs_dd_cm'] <= arms['blocks']['road']['median_abs_dd_cm'] + 1.0))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    json.dump(J, open(out, 'w'), indent=1, default=float); print(json.dumps({k: J[k] for k in ('box', 'arms', 'pass_csi10', 'pass_road')}, indent=1))
    return J


def selftest():
    """A tilted valley at 20 m with water in the channel; 1 m ground with a building beside the channel."""
    n20 = 10; m20 = dict(box=[0, 0, 200, 200], res_m=20.0, shape=[n20, n20])
    x = (np.arange(n20) + 0.5) * 20; Z20 = np.tile(np.abs(x - 100) / 20.0, (n20, 1)).astype(np.float32)   # V valley, 1 m per cell
    H20 = np.zeros_like(Z20); H20[:, 4:6] = 0.6                                                      # channel cells (Z 0.5) wet 0.6 m
    m1 = dict(box=[0, 0, 200, 200], res_m=1.0, shape=[200, 200])
    x1 = np.arange(200) + 0.5; Z1 = np.tile(np.abs(x1 - 100) / 20.0, (200, 1)).astype(np.float32)
    Z1[90:110, 104:110] += 10.0                                                                        # a building on the bank
    D = downscale(H20, Z20, m20, Z1, m1)
    assert D[100, 100] > 0.9 and D[100, 100] < 1.2, D[100, 100]      # surface 1.1, ground 0.025
    assert D[100, 106] == 0.0, 'building must be dry'
    assert D[50, 106] > 0.0, 'bank beside the building is wet (surface carried 40 m)'
    assert D[100, 140] == 0.0 and D[100, 60] == 0.0, 'far bank dry'
    B = blocks(H20, m20, m1); assert B[100, 100] == np.float32(0.6) and B[100, 70] == 0.0
    print('selftest ok', round(float(D[100, 100]), 3), int((D > 0).sum()), 'wet 1 m cells')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd'); ap.add_argument('--box'); ap.add_argument('--storm'); ap.add_argument('--parent')
    ap.add_argument('--truth'); ap.add_argument('--out')
    a = ap.parse_args()
    if a.cmd == 'selftest': selftest()
    elif a.cmd == 'check': check(a.box, a.storm, a.parent, a.truth, a.out)
    else: raise SystemExit('cmd: selftest | check')
