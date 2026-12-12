"""Segment split v2, development and held-out consistency read (docs/proto/network/SEGSPLIT_PREREG_V2.md). Reporting only; nothing live.

Per snapshot, three access variants on the same closed set (live rule, series d >= 30 cm):
  whole  closed segments removed over their whole length (published method before 4 Dec);
  v1     live since 4 Dec: one stretch per segment, first to last road point with PEAK total depth >= 30 cm (proto/cascade.py split_setup);
  v2     per snapshot: road points with storm-added depth >= 30 cm at that snapshot, runs closer than 20 m joined, each padded 5 m; dry
         pieces keep the junctions on them (proto/segsplit.py stretches_v2 / build_split_v2).
Residents losing timely access per service and isolated, as proto/cascade.py (2020 Census blocks on their nearest road point).
The four consistency conditions of the pre-registration are checked and reported.

    python proto/segsplit_v2_dev.py --rerun <prototype rerun dir with pt_frames.npz> --orig <the run's results dir> --out <json>
"""
import argparse, json, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..')); sys.path.insert(0, HERE)
import resilience as RS  # noqa: E402
import segsplit as SS  # noqa: E402
import cascade as CA  # noqa: E402
SV = ('hospital', 'fire_station', 'police')


def proj(V, C, s, X):
    """Positions (m along segment s) of points X by nearest vertex of the densified geometry (as cascade.split_setup)."""
    from scipy.spatial import cKDTree
    _, kv = cKDTree(V[s]).query(X); return C[s][kv]


def access(net, mult, FS, ok0, iso0, allsrc, bseg, node=None, removed=None):
    """Per block: lost access per service and isolated, on net with multipliers mult; node/removed map blocks to split nodes."""
    G = net.graph(mult); L = {}
    bn = bseg if node is None else node; br = np.zeros(len(bseg), bool) if removed is None else removed
    closed_b = ~np.isfinite(mult[bn]) | br
    for s in SV:
        A = RS.access_minutes(net, G, [j for j in FS[s] if np.isfinite(mult[j])])
        L[s] = ok0[s][bseg] & ~((A[bn] <= RS.ACCESS_MIN[s]) & ~closed_b)
    I = (RS.isolated_mask(net, mult, allsrc)[bn] | br) & ~iso0[bseg]
    return L, I


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--rerun', required=True); ap.add_argument('--orig', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--label', default=''); a = ap.parse_args(); t_start = time.time()
    summ, S, inbox, hours, D, props, P = RS.load_inputs(a.rerun, CA.SEGMENTS); n = S['n']; D[:, ~inbox] = 0; T = len(hours)
    _, _, _, hours_o, D_o, props_o, _ = RS.load_inputs(a.orig, CA.SEGMENTS); D_o[:, ~inbox] = 0
    hours = np.asarray(hours, float); dt = np.gradient(hours) if T > 1 else np.full(T, 0.5)
    if T > 1: dt[0] = (hours[1] - hours[0]) / 2; dt[-1] = (hours[-1] - hours[-2]) / 2
    box = summ['box_epsg26986']; net = RS.Net(S); geom = RS.seg_geometry(S)
    fac = json.load(open(CA.FACILITIES))['facilities']; FS = RS.snap_facilities(fac, geom); allsrc = sorted(set().union(*[set(v.tolist()) for v in FS.values()]))
    G0 = net.graph(np.ones(n)); acc0 = {s: RS.access_minutes(net, G0, FS[s]) for s in RS.ACCESS_MIN}
    ok0 = {s: acc0[s] <= RS.ACCESS_MIN[s] for s in RS.ACCESS_MIN}; iso0 = RS.isolated_mask(net, np.ones(n), allsrc)
    BT = CA.block_table(box, P, n); bpop = BT['pop'].astype(float); bseg = BT['seg']; bpt = BT['pt']; nb = len(bpop)
    pt_seg = np.asarray(P['seg']).astype(int); XP = np.column_stack([P['x'], P['y']])
    # live closed set per snapshot (rerun) and check 3 against the original run
    CL = []; closed_any = np.zeros(n, bool)
    for k in range(T):
        m_, _ = RS.speed_mult(D[k].astype(float), CA.CLOSE_CM); c = inbox & ~np.isfinite(m_); CL.append(c); closed_any |= c
    CLo = [inbox & ~np.isfinite(RS.speed_mult(D_o[k].astype(float), CA.CLOSE_CM)[0]) for k in range(len(hours_o))]
    pc = lambda pr: np.array([float((pr.get(i) or {}).get('p_close') or 0) for i in range(n)])
    chk3 = dict(same_snapshots=len(hours_o) == T, d_identical=bool(len(hours_o) == T and np.array_equal(D, D_o)),
                closed_counts_identical=bool(len(hours_o) == T and all(int(CL[k].sum()) == int(CLo[k].sum()) and np.array_equal(CL[k], CLo[k]) for k in range(T))),
                p_close_max_abs_diff=float(np.abs(pc(props) - pc(props_o)).max()))
    chk3['pass'] = chk3['closed_counts_identical'] and chk3['p_close_max_abs_diff'] < 1e-6
    # v1 (live): peak total depth per road point from the original run's hmax_cm.npz
    hp = os.path.join(a.orig, 'hmax_cm.npz')
    if not os.path.exists(hp): hp = os.path.join(a.rerun, 'hmax_cm.npz')    # runs kept slim: parity_pack of the same solver output, written by finegrid STEP=segsplit2
    hm = np.load(hp)['hmax_cm'].astype(float)
    hpt = hm[np.asarray(P['r']), np.asarray(P['c'])] if hm.shape == tuple(int(round(v)) for v in ((box[3] - box[1]) / summ['resolution_m'], (box[2] - box[0]) / summ['resolution_m'])) else None
    if hpt is None: raise SystemExit('hmax grid does not match the box grid')
    pieces1, attach1, side1 = CA.split_setup(S, P, closed_any, hpt)
    # v2 inputs: per-point storm-added depth behind series d
    Z = np.load(os.path.join(a.rerun, 'pt_frames.npz')); qx, qy, qseg, dep = Z['x'], Z['y'], Z['seg'].astype(int), Z['dep_cm'].astype(float)
    kpts = int(Z['k_points']) if 'k_points' in Z else 2
    if dep.shape[0] != T: raise SystemExit(f'pt_frames has {dep.shape[0]} snapshots, series {T}')
    ever = np.nonzero(closed_any)[0]; V, C = SS.seg_vertices(S); TT = SS.touches(S, V, C, ever)
    tot = {int(s): float(C[s][-1]) if len(C[s]) else 0.0 for s in ever}
    qidx = {int(s): np.nonzero(qseg == s)[0] for s in ever}; qpos = {s: (proj(V, C, s, np.column_stack([qx[i], qy[i]])) if len(i) else np.zeros(0)) for s, i in qidx.items()}
    pidx = {int(s): np.nonzero(pt_seg == s)[0] for s in ever}; ppos = {s: (proj(V, C, s, XP[i]) if len(i) else np.zeros(0)) for s, i in pidx.items()}
    # d reproduced from the per-point depth (k-th deepest point per segment) on every ever-closed segment and snapshot
    d_mis = 0
    for s in ever:
        i = qidx[int(s)]
        if not len(i): continue
        srt = -np.sort(-dep[:, i], axis=1); dd = srt[:, min(kpts, srt.shape[1]) - 1]
        d_mis += int((np.abs(dd - D[:, s]) > 0.5).sum())
    out_ser = {v: {kk: np.zeros(T) for kk in ['pop_lost_any', 'pop_isolated'] + [f'pop_lost_{s}' for s in SV]} for v in ('whole', 'v1', 'v2')}
    closed_m = {v: np.zeros(T) for v in ('whole', 'v1', 'v2')}
    blk_h = {v: np.zeros(nb) for v in ('whole', 'v1', 'v2')}
    c1_bad = 0; c1_n = 0; c2_bad = 0; c2_n = 0; c4_bad = []; wet_open = np.zeros(T, int); max_st = 0; multi = 0
    stretch_log = {}; cache = {}
    for k in range(T):
        closed = CL[k]; mult, _ = RS.speed_mult(D[k].astype(float), CA.CLOSE_CM); cl = np.nonzero(closed)[0]
        # v2 stretches at this snapshot
        dry, stl = {}, {}
        for s in cl:
            s = int(s); i = qidx.get(s, np.zeros(0, int)); st = SS.stretches_v2(qpos[s], dep[k, i], tot[s]) if len(i) else [(0.0, tot[s])]
            if not st: st = [(0.0, tot[s])]
            dry[s] = SS.dry_pieces(st, tot[s]); stl[s] = st; max_st = max(max_st, len(st)); multi += len(st) > 1
            # check 2: pieces + stretches add up to the segment length (1 m)
            un, x = 0.0, -1.0
            for a0, b0 in st: un += max(0.0, b0 - max(a0, x)); x = max(x, b0)
            c2_n += 1; c2_bad += abs(sum(q1 - q0 for q0, q1 in dry[s]) + un - tot[s]) > 1.0
            # check 1: no wet point (>= 30 cm now) on a dry piece
            w = qpos[s][dep[k, i] >= CA.CLOSE_CM] if len(i) else np.zeros(0)
            c1_n += len(w); c1_bad += sum(SS.piece_of(q, dry[s]) is not None for q in w)
        wet_open[k] = int(((dep[k] >= CA.CLOSE_CM) & ~closed[qseg]).sum())
        stretch_log[k] = {s: [(round(a0, 1), round(b0, 1)) for a0, b0 in v] for s, v in stl.items()}
        key = (cl.tobytes(), np.round(np.where(np.isfinite(mult), mult, -1), 2).tobytes(), json.dumps(stretch_log[k], sort_keys=True))
        if key not in cache:
            res = {}
            res['whole'] = access(net, mult, FS, ok0, iso0, allsrc, bseg)
            SN, pc1 = SS.build_split(net, cl, {s: pieces1[s] for s in cl}, {s: attach1[s] for s in cl}); m1 = np.r_[mult, np.ones(SN.n - n)]
            node = pt_seg.copy(); rem = closed[pt_seg].copy()
            for (s_, tag), kk in pc1.items():
                mm = (pt_seg == s_) & (side1 == (1 if tag == 'A' else 2)); node[mm] = kk; rem[mm] = False
            res['v1'] = access(SN, m1, FS, ok0, iso0, allsrc, bseg, node[bpt], rem[bpt])
            SN2, pc2 = SS.build_split_v2(net, cl, dry, {int(s): TT.get(s, {}) for s in cl}, tot); m2 = np.r_[mult, np.ones(SN2.n - n)]
            node = pt_seg.copy(); rem = closed[pt_seg].copy()
            for s in cl:
                s = int(s); ii = pidx[s]
                for jj, q in zip(ii, ppos[s]):
                    pi = SS.piece_of(q, dry[s])
                    if pi is not None and (s, pi) in pc2: node[jj] = pc2[(s, pi)]; rem[jj] = False
            res['v2'] = access(SN2, m2, FS, ok0, iso0, allsrc, bseg, node[bpt], rem[bpt])
            cache = {key: res}
        res = cache[key]
        for v in ('whole', 'v1', 'v2'):
            L, I = res[v]; la = np.zeros(nb, bool)
            for s in SV: out_ser[v][f'pop_lost_{s}'][k] = bpop[L[s]].sum(); la |= L[s]
            out_ser[v]['pop_lost_any'][k] = bpop[la].sum(); out_ser[v]['pop_isolated'][k] = bpop[I].sum(); blk_h[v] += la * dt[k]
        lw = net.len_m / 1000.0; closed_m['whole'][k] = lw[closed].sum()
        closed_m['v1'][k] = sum((1 - sum(pieces1[s])) * tot[int(s)] for s in cl) / 1000.0
        closed_m['v2'][k] = sum(sum(b0 - a0 for a0, b0 in stl[int(s)]) for s in cl) / 1000.0
        bad = [kk for kk in out_ser['v2'] if out_ser['v2'][kk][k] > out_ser['whole'][kk][k]]
        if bad: c4_bad.append(dict(t_h=float(hours[k]), series=bad))
    summ_ = lambda sr: dict(peak={kk: int(v.max()) for kk, v in sr.items()}, person_hours={kk: round(float((v * dt).sum())) for kk, v in sr.items()})
    diff = np.nonzero(np.abs(blk_h['v2'] - blk_h['whole']) > 1e-9)[0]
    res = dict(made_by='proto/segsplit_v2_dev.py', prereg='docs/proto/network/SEGSPLIT_PREREG_V2.md', run=a.label or os.path.basename(a.rerun.rstrip('/')), snapshots=T,
               segments_ever_closed=int(len(ever)), split_segments_with_2plus_stretches=int(multi), max_stretches_on_a_segment=int(max_st),
               checks=dict(c1_wet_point_on_dry_piece=dict(points_checked=int(c1_n), bad=int(c1_bad), pass_=c1_bad == 0),
                           c2_lengths_add_up=dict(segment_snapshots=int(c2_n), bad=int(c2_bad), pass_=c2_bad == 0),
                           c3_closures_identical=chk3, c4_v2_not_above_whole=dict(bad_snapshots=c4_bad[:20], n_bad=len(c4_bad), pass_=not c4_bad),
                           d_reproduced_from_points=dict(mismatches=int(d_mis)), wet_points_on_open_segments_peak=int(wet_open.max())),
               variants={v: summ_(out_ser[v]) for v in out_ser},
               closed_km=dict(peak={v: round(float(closed_m[v].max()), 2) for v in closed_m}, km_h={v: round(float((closed_m[v] * dt).sum()), 1) for v in closed_m}),
               series=dict(t_h=[round(float(h), 2) for h in hours], **{f'{v}_any': [int(x) for x in out_ser[v]['pop_lost_any']] for v in out_ser},
                           **{f'{v}_closed_km': [round(float(x), 3) for x in closed_m[v]] for v in closed_m}),
               diff_blocks=dict(n=int(len(diff)), lon=[round(float(BT['lon'][i]), 5) for i in diff], lat=[round(float(BT['lat'][i]), 5) for i in diff],
                                pop=[int(bpop[i]) for i in diff], h_whole=[round(float(blk_h['whole'][i]), 2) for i in diff],
                                h_v1=[round(float(blk_h['v1'][i]), 2) for i in diff], h_v2=[round(float(blk_h['v2'][i]), 2) for i in diff]),
               runtime_s=round(time.time() - t_start, 1))
    res['checks']['all_pass'] = all(res['checks'][c]['pass_'] if c != 'c3_closures_identical' else chk3['pass'] for c in ('c1_wet_point_on_dry_piece', 'c2_lengths_add_up', 'c3_closures_identical', 'c4_v2_not_above_whole'))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True); json.dump(res, open(a.out, 'w'), indent=1, default=float)
    json.dump({str(k): v for k, v in stretch_log.items() if v}, open(a.out.replace('.json', '_stretches.json'), 'w'), separators=(',', ':'))
    print(json.dumps({k: res[k] for k in ('run', 'checks', 'variants', 'closed_km', 'runtime_s')}, indent=1, default=float))


if __name__ == '__main__':
    main()
