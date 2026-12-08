"""P1.3 diagnostic (reporting only, PREREG_P13_BUILDINGS.md section 4: "the failure and its cause are reported"): why a building run fails
check 2 (road points on raised cells) or check 3 (water >= 0.30 m on a raised cell).  Chooses nothing, changes nothing.

    python proto/finegrid_blddiag.py --box L1 --storm sep2023 --bld fg_L1_1m_bld --out results/finegrid/L1_blddiag.json

Check 3: raised cells with peak depth >= 0.30 m are grouped into face-connected clusters.  Per cluster: cells, deepest raw hmax, the deepest
30-min snapshot peak (hsnap) and the hour it is first >= 0.30 m in the saved frames, model ground (z.npy) minus the lidar crest (z_raw), whether
the cluster touches a cell that was not raised (edge of the outline) and its distance to the nearest inflow point and to the run-box edge.
Check 2: the readout road points that fall on raised cells, by segment.
"""
import os, sys, json, argparse
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra'))


def clusters(mask):
    from scipy import ndimage
    lab, n = ndimage.label(mask); return lab, n


def main(a):
    import impacts as IM
    from finegrid_nest import BOXES, STEP_M
    work = os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood'))
    od = os.path.join(work, f'run_{a.storm}_proto_{a.bld}', 'out')
    B = np.load(os.path.join(od, 'buildings.npy')).astype(bool); Rn = IM.load_run(a.bld, local=od); m = Rn['meta']; H = Rn['H']
    bx0, by0, bx1, by1 = m['box']; res = m['res_m']; ny, nx = B.shape
    hs = np.load(os.path.join(od, 'hsnap.npy')) if os.path.exists(os.path.join(od, 'hsnap.npy')) else None
    Z = np.load(os.path.join(od, 'z.npy')) if os.path.exists(os.path.join(od, 'z.npy')) else None
    ZR = None
    if os.path.exists(os.path.join(od, 'z_raw.npz')):
        with np.load(os.path.join(od, 'z_raw.npz')) as q: ZR = q[q.files[0]]
    FR = FT = None
    if os.path.exists(os.path.join(od, 'frames_cm.npz')):
        with np.load(os.path.join(od, 'frames_cm.npz')) as q: FR, FT = q['depth_cm'], q['hours']
    inflow = []
    fp = os.path.expanduser(f'~/scratch/finegrid/{a.box}_inflows.json')
    if os.path.exists(fp): inflow = [(p['x'], p['y']) for p in json.load(open(fp)).get('points', [])]
    deep = B & (H >= 0.30); lab, n = clusters(deep); out = []
    from scipy import ndimage
    grow = ndimage.binary_dilation
    for k in range(1, n + 1):
        cm = lab == k; rr, cc = np.nonzero(cm); x = bx0 + (cc.mean() + 0.5) * res; y = by1 - (rr.mean() + 0.5) * res
        ring = grow(cm) & ~cm
        d = dict(cells=int(cm.sum()), x=round(float(x), 1), y=round(float(y), 1), hmax_max_m=round(float(H[cm].max()), 3),
                 hsnap_max_m=round(float(hs[cm].max()), 3) if hs is not None else None,
                 touches_unraised=bool((ring & ~B).any()), ring_hmax_max_m=round(float(H[ring & ~B].max()), 3) if (ring & ~B).any() else None,
                 dist_box_edge_m=round(float(min(x - bx0, bx1 - x, y - by0, by1 - y)), 1),
                 dist_inflow_m=round(float(min(np.hypot(x - px, y - py) for px, py in inflow)), 1) if inflow else None)
        if Z is not None and ZR is not None and ZR.shape == Z.shape: d['z_minus_zraw_m'] = round(float(np.median(Z[cm] - ZR[cm])), 2)
        if FR is not None and FR.shape[1:] == B.shape:
            ser = FR[:, rr, cc].max(1) / 100.0; hit = np.nonzero(ser >= 0.30)[0]
            d['first_frame_h_ge_030'] = float(FT[hit[0]]) if len(hit) else None; d['frames_ge_030'] = int(len(hit))
        out.append(d)
    out.sort(key=lambda d: -d['cells'])
    S = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); x0, y0, x1, y1 = BOXES[a.box]
    nb = dict(box=[x0, y0, x1, y1], res_m=STEP_M, shape=[int((y1 - y0) / STEP_M), int((x1 - x0) / STEP_M)])
    P = IM.road_points(S, nb, step=STEP_M); r = np.floor((by1 - P['y']) / res).astype(int); c = np.floor((P['x'] - bx0) / res).astype(int)
    ok = (r >= 0) & (r < ny) & (c >= 0) & (c < nx); on = np.zeros(len(r), bool); on[ok] = B[r[ok], c[ok]]
    segs = {}
    for s, xx, yy in zip(P['seg'][on], P['x'][on], P['y'][on]): segs.setdefault(int(s), []).append([round(float(xx), 1), round(float(yy), 1)])
    def merr(n):
        # the CUDA solver books neither rain nor outflow in the .mass file (both columns 0), so the water balance of check 1 cannot be formed
        # from it; reported instead: the solver's own error columns, summed (Verror m3 per mass interval), and the final stored volume
        p = os.path.join(work, f'run_{a.storm}_proto_{n}', 'out', 'lisflood.mass')
        if not os.path.exists(p): return None
        L = [l.split() for l in open(p) if l.strip()]; hdr = L[0]; cI = {k: i for i, k in enumerate(hdr)}
        A = np.array([[float(v) for v in r] for r in L[1:] if len(r) == len(hdr)])
        return dict(sum_verror_m3=round(float(A[:, cI['Verror']].sum()), 1), sum_abs_verror_m3=round(float(np.abs(A[:, cI['Verror']]).sum()), 1),
                    vol_end_m3=round(float(A[-1, cI['Vol']]), 1), vol_peak_m3=round(float(A[:, cI['Vol']].max()), 1),
                    rain_column_end=float(A[-1, [i for k, i in cI.items() if k.startswith('Rain')][0]]), qout_column_max=float(A[:, cI['Qout']].max()))
    J = dict(box=a.box, run=a.bld, mass_bld=merr(a.bld), mass_ref=merr(a.ref) if a.ref else None, raised_cells=int(B.sum()), deep_raised_cells=int(deep.sum()), clusters=n, cluster_list=out[:60],
             road_points_on_raised=int(on.sum()), road_points=int(ok.sum()),
             segments_with_points_on_raised=[dict(seg=s, points=len(v), first=v[0]) for s, v in sorted(segs.items(), key=lambda kv: -len(kv[1]))],
             note='reporting only (PREREG_P13_BUILDINGS.md section 4); nothing chosen or changed here')
    json.dump(J, open(a.out, 'w'), indent=1); print(json.dumps({k: v for k, v in J.items() if k != 'cluster_list'}, indent=1)[:3000])
    print(json.dumps(out[:10], indent=1))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--box', required=True); ap.add_argument('--storm', required=True)
    ap.add_argument('--bld', required=True); ap.add_argument('--ref'); ap.add_argument('--out', required=True); main(ap.parse_args())
