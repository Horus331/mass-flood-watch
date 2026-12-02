"""Candidate method change (TAB_BOARD round 2, N2; Mo 2 Dec 11:56: yes in principle after the diff list): access and isolation with closed
segments split at their flooded stretch, over the whole storm. Branch `split-access` only; nothing live, nothing published changes.

Same definitions as proto/cascade.py (losing = within the standard dry, not now; isolated = no route to any open facility and not isolated
dry; 2020 Census blocks on their nearest road point), except that a closed segment is replaced by its dry end pieces and the flooded
stretch (docs/proto/network/SEGSPLIT_PREREG.md + amendment 1: stretch from the run's peak-depth grid, first to last road point >= 30 cm;
neighbours attach to the piece on their side of the stretch). A resident whose road point lies on a dry piece keeps the network.
Delay (vehicle-hours) is not recomputed: through traffic still cannot cross the flooded stretch, and the delay step routes through
traffic only, so its numbers do not change under the split.

    python proto/cascade_split.py d3_sep2023_t2 d3_sep2021_t2   # -> docs/proto/network/cascade_split_<run>.json
"""
import json, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..')); sys.path.insert(0, HERE)
import resilience as RS
import segsplit as SS
IM = RS.IM
OUT = os.path.join(ROOT, 'docs', 'proto', 'network')
SV = ('hospital', 'fire_station', 'police')


def run(name):
    t_start = time.time(); d = os.path.join(ROOT, 'docs', 'proto', 'turing', name)
    summ, S, inbox, hours, D, props, P = RS.load_inputs(d, SS.SEGS); D[:, ~inbox] = 0; n = S['n']; T = len(hours)
    hours = np.asarray(hours, float); dt = np.gradient(hours) if T > 1 else np.full(T, 0.5)
    if T > 1: dt[0] = (hours[1] - hours[0]) / 2; dt[-1] = (hours[-1] - hours[-2]) / 2
    net = RS.Net(S); geom = RS.seg_geometry(S)
    fac = json.load(open(os.path.join(ROOT, 'docs', 'network', 'facilities.json')))['facilities']; FS = RS.snap_facilities(fac, geom)
    allsrc = sorted(set().union(*[set(v.tolist()) for v in FS.values()]))
    G0 = net.graph(np.ones(n)); acc0 = {s: RS.access_minutes(net, G0, FS[s]) for s in RS.ACCESS_MIN}
    ok0 = {s: acc0[s] <= RS.ACCESS_MIN[s] for s in RS.ACCESS_MIN}; iso0 = RS.isolated_mask(net, np.ones(n), allsrc)
    # blocks -> nearest road point (as cascade.block_table: populated blocks in the box)
    import census_blocks as CB
    from pyproj import Transformer
    from scipy.spatial import cKDTree
    B = CB.load(RS.BLOCKS); x, y = Transformer.from_crs(4326, 26986, always_xy=True).transform(B['lon'], B['lat']); box = summ['box_epsg26986']
    kb = (x >= box[0]) & (x < box[2]) & (y >= box[1]) & (y < box[3]) & (B['pop'] > 0)
    _, bp = cKDTree(np.column_stack([P['x'], P['y']])).query(np.column_stack([x[kb], y[kb]])); bpop = B['pop'][kb].astype(float)
    pt_seg = np.asarray(P['seg']).astype(int); bseg = pt_seg[bp]
    # flooded stretch and neighbour attachment for every segment closed at any frame (stretch from the peak-depth grid: frame-independent)
    closed_any = np.zeros(n, bool); CL = []
    for k in range(T):
        mult, _ = RS.speed_mult(D[k].astype(float), RS.CLOSE_CM); c = inbox & ~np.isfinite(mult); CL.append(c); closed_any |= c
    ever = np.nonzero(closed_any)[0]
    H = np.load(os.path.join(d, 'hmax_cm.npz'))['hmax_cm']; V, C = SS.seg_vertices(S); TT = SS.touches(S, V, C, ever)
    r, c_ = np.asarray(P['r']), np.asarray(P['c']); X = np.column_stack([P['x'], P['y']])
    pieces, attach = {}, {}; side_pt = np.zeros(len(pt_seg), np.int8)    # 0 inside stretch (or not on a closed seg), 1 = A side, 2 = B side
    flooded_len = 0.0; closed_len = 0.0
    for s in ever:
        idx = np.nonzero(pt_seg == s)[0]; tot = float(C[s][-1]) if len(C[s]) else 0.0
        if len(idx) == 0 or tot <= 0: pieces[s] = (0.0, 0.0); attach[s] = {j: None for j in TT.get(s, {})}; continue
        _, kv = cKDTree(V[s]).query(X[idx]); pos = C[s][kv]; wet = H[r[idx], c_[idx]] >= RS.CLOSE_CM
        p0, p1 = (float(pos[wet].min()), float(pos[wet].max())) if wet.any() else (0.0, tot)
        pieces[s] = (p0 / tot, (tot - p1) / tot); attach[s] = {j: ('A' if q < p0 else 'B' if q > p1 else None) for j, q in TT.get(s, {}).items()}
        side_pt[idx[pos < p0]] = 1; side_pt[idx[pos > p1]] = 2
    ser = {k: np.zeros(T) for k in ['pop_lost_any', 'pop_isolated', 'pop_on_flooded_stretch'] + [f'pop_lost_{s}' for s in SV]}
    whole = {k: np.zeros(T) for k in ['pop_lost_any', 'pop_isolated'] + [f'pop_lost_{s}' for s in SV]}
    cache_key = None
    for k in range(T):
        closed = CL[k]; mult, _ = RS.speed_mult(D[k].astype(float), RS.CLOSE_CM)
        key = (np.nonzero(closed)[0].tobytes(), np.round(np.where(np.isfinite(mult), mult, -1), 2).tobytes())
        if key != cache_key:
            cl = np.nonzero(closed)[0]
            # whole-segment removal (published method), recomputed here as the check
            G = net.graph(mult); Lw = {}
            for s in SV:
                A = RS.access_minutes(net, G, [j for j in FS[s] if np.isfinite(mult[j])]); Lw[s] = ok0[s] & ~((A <= RS.ACCESS_MIN[s]) & ~closed)
            Iw = RS.isolated_mask(net, mult, allsrc) & ~iso0
            # split network
            SN, piece = SS.build_split(net, cl, {s: pieces[s] for s in cl}, {s: attach[s] for s in cl})
            multS = np.r_[mult, np.ones(SN.n - n)]; GS = SN.graph(multS)
            on_cl = closed[pt_seg]; node = pt_seg.copy(); removed = on_cl.copy()
            for (s_, tag), kk in piece.items():
                m = (pt_seg == s_) & (side_pt == (1 if tag == 'A' else 2)); node[m] = kk; removed[m] = False
            bn = node[bp]; br = removed[bp]
            Ls = {}
            for s in SV:
                A = RS.access_minutes(SN, GS, [j for j in FS[s] if np.isfinite(multS[j])])
                Ls[s] = ok0[s][bseg] & ~((A[bn] <= RS.ACCESS_MIN[s]) & ~br)
            imS = RS.isolated_mask(SN, multS, allsrc); Is = (imS[bn] | br) & ~iso0[bseg]
            cache_key = key; cache = (Lw, Iw, Ls, Is, br)
        Lw, Iw, Ls, Is, br = cache
        la_w = np.zeros(len(bpop), bool); la_s = np.zeros(len(bpop), bool)
        for s in SV:
            Lb = Lw[s][bseg]; whole[f'pop_lost_{s}'][k] = bpop[Lb].sum(); la_w |= Lb
            ser[f'pop_lost_{s}'][k] = bpop[Ls[s]].sum(); la_s |= Ls[s]
        whole['pop_lost_any'][k] = bpop[la_w].sum(); whole['pop_isolated'][k] = bpop[Iw[bseg]].sum()
        ser['pop_lost_any'][k] = bpop[la_s].sum(); ser['pop_isolated'][k] = bpop[Is].sum(); ser['pop_on_flooded_stretch'][k] = bpop[br].sum()
    def summary(sr):
        return dict(peak={kk: int(v.max()) for kk, v in sr.items()}, peak_h={kk: (round(float(hours[int(np.argmax(v))]), 2) if v.any() else None) for kk, v in sr.items()},
                    person_hours={kk: round(float((v * dt).sum())) for kk, v in sr.items()})
    Cc = json.load(open(os.path.join(d, 'cascade.json'))); pk = Cc['totals']['peak']
    pub = dict(peak={kk: pk.get(kk) for kk in whole}, person_hours=Cc['totals'].get('person_hours_lost') or {})
    res = dict(made_by='proto/cascade_split.py (branch split-access)', run=name, method=__doc__.strip().split('\n\n')[1], frames=T,
               segments_ever_closed=int(len(ever)), whole_recomputed=summary(whole), split=summary(ser), published_cascade=pub,
               whole_equals_published=all(int(whole[kk].max()) == int(pk.get(kk, -1)) for kk in whole),
               series=dict(t_h=[round(float(h), 2) for h in hours], whole_any=[int(v) for v in whole['pop_lost_any']], split_any=[int(v) for v in ser['pop_lost_any']]),
               runtime_s=round(time.time() - t_start, 1))
    os.makedirs(OUT, exist_ok=True); json.dump(res, open(f'{OUT}/cascade_split_{name}.json', 'w'), indent=1)
    print(json.dumps({k: res[k] for k in ('run', 'whole_recomputed', 'split', 'published_cascade', 'whole_equals_published', 'runtime_s')}, indent=1)); return res


if __name__ == '__main__':
    for a in sys.argv[1:]: run(a)
