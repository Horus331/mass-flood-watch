"""Segment-length check (docs/proto/network/SEGSPLIT_PREREG.md, frozen b910ad105b before any number).

    python proto/segsplit.py ends                       # Part 1 -> docs/proto/network/segsplit_ends.json
    python proto/segsplit.py split d3_sep2023_t2 ...    # Part 2 -> docs/proto/network/segsplit_<run>.json
"""
import json, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..')); sys.path.insert(0, HERE)
import resilience as RS
IM = RS.IM
OUT = os.path.join(ROOT, 'docs', 'proto', 'network')
SEGS = os.path.join(ROOT, 'docs', 'graph_segments.json')
END_M = 20.0
D3BOX = [128000.0, 856000.0, 206000.0, 946000.0]


def seg_vertices(S):
    """Per segment: projected vertices (parts concatenated in stored order) and cumulative length along them (m)."""
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); lo, la, own = [], [], []
    for i, parts in enumerate(S['geo']):
        for d in parts:
            a = np.cumsum(d[0::2]) / 1e5; b = np.cumsum(d[1::2]) / 1e5; lo.append(a); la.append(b); own.append(np.full(len(a), i, np.int64))
    x, y = tr.transform(np.concatenate(lo), np.concatenate(la)); own = np.concatenate(own)
    cut = np.r_[0, np.cumsum(np.bincount(own, minlength=S['n']))]
    V = [np.column_stack([x[cut[i]:cut[i + 1]], y[cut[i]:cut[i + 1]]]) for i in range(S['n'])]
    C = [np.r_[0.0, np.cumsum(np.hypot(*np.diff(v, axis=0).T))] if len(v) > 1 else np.zeros(len(v)) for v in V]
    return V, C


def touches(S, V, C, segs):
    """For each segment in segs and each linked neighbour j: position (m along s) where j touches s."""
    from scipy.spatial import cKDTree
    L = np.asarray(S['links'], np.int64).reshape(-1, 2); nb = {}
    for a, b in L:
        if a != b: nb.setdefault(int(a), set()).add(int(b)); nb.setdefault(int(b), set()).add(int(a))
    T = {}; out = {}
    for s in segs:
        if not len(V[s]): continue
        Ts = T.setdefault(s, cKDTree(V[s])); row = {}
        for j in nb.get(s, ()):
            d, k = Ts.query(V[j]); row[j] = float(C[s][k[np.argmin(d)]])
        out[s] = row
    return out


def ends():
    S = json.load(open(SEGS)); geom = RS.seg_geometry(S); V, C = seg_vertices(S)
    mid = geom['mid']; inb = np.nonzero((mid[:, 0] >= D3BOX[0]) & (mid[:, 0] < D3BOX[2]) & (mid[:, 1] >= D3BOX[1]) & (mid[:, 1] < D3BOX[3]))[0]
    TT = touches(S, V, C, inb); L = np.array([C[s][-1] if len(C[s]) else 0 for s in range(S['n'])])
    nlink = nmid = 0; seg_mid = []; endc = []
    for s in inb:
        row = TT.get(s, {}); tot = L[s]; m = 0; e0 = e1 = 0
        for j, pos in row.items():
            nlink += 1
            if pos <= END_M: e0 += 1
            elif pos >= tot - END_M: e1 += 1
            else: m += 1
        nmid += m; seg_mid.append(m > 0); endc += [e0, e1]
    seg_mid = np.array(seg_mid); endc = np.array(endc); Lb = L[inb]
    cls = np.where(endc >= 2, 'junction', np.where(endc == 1, 'continuation', 'dead_end'))
    out = dict(prereg='docs/proto/network/SEGSPLIT_PREREG.md (amendment 1)', segments=int(len(inb)), links_touching_box_segments=nlink,
               share_links_touching_mid_segment=round(nmid / max(nlink, 1), 4), share_segments_with_mid_touch=round(float(seg_mid.mean()), 4),
               end_share={k: round(float((cls == k).mean()), 4) for k in ('junction', 'continuation', 'dead_end')},
               length_m_all=dict(median=round(float(np.median(Lb)), 1), p90=round(float(np.percentile(Lb, 90)), 1)),
               length_m_with_mid_touch=dict(median=round(float(np.median(Lb[seg_mid])), 1), p90=round(float(np.percentile(Lb[seg_mid], 90)), 1), n=int(seg_mid.sum())),
               length_m_without_mid_touch=dict(median=round(float(np.median(Lb[~seg_mid])), 1), n=int((~seg_mid).sum())),
               share_over_1km_with_mid_touch=round(float(seg_mid[Lb > 1000].mean()), 4), segments_over_1km=int((Lb > 1000).sum()))
    os.makedirs(OUT, exist_ok=True); json.dump(out, open(f'{OUT}/segsplit_ends.json', 'w'), indent=1); print(json.dumps(out, indent=1))


def access_lost(net, mult, closed, FS, pop_pt, pt_ok, pt_node, acc0_ok_pt, nodes_closed_pt):
    """Residents (per road point population) losing timely access: within the limit dry, not now. A point on a removed node loses it."""
    G = net.graph(mult); lost = {}; any_l = np.zeros(len(pop_pt), bool)
    for s, lim in RS.ACCESS_MIN.items():
        src = [j for j in FS[s] if np.isfinite(mult[j])]; A = RS.access_minutes(net, G, src)
        okt = (A[pt_node] <= lim) & ~nodes_closed_pt
        l = acc0_ok_pt[s] & ~okt; lost[s] = float(pop_pt[l].sum()); any_l |= l
    lost['any'] = float(pop_pt[any_l].sum())
    allsrc = [j for s in RS.ACCESS_MIN for j in FS[s]]
    im = RS.isolated_mask(net, mult, allsrc); lost['isolated'] = float(pop_pt[im[pt_node]].sum())
    return lost, any_l


def build_split(net, cl, pieces, attach):
    """Copy of the network: each closed s keeps its (removed) node; dry pieces A (start side) and B (end side) are new nodes linked to the
    neighbours attached on their side. attach[s][j] = 'A' / 'B' / None. Closed neighbour j: link to j's piece on the side touching s."""
    import copy
    N = copy.copy(net); n0 = net.n; t0 = list(net.t0); a, b = list(net.a), list(net.b); piece = {}
    for s in cl:
        fa, fb = pieces[s]
        for tag, frac in (('A', fa), ('B', fb)):
            if frac > 0: piece[(s, tag)] = len(t0); t0.append(net.t0[s] * frac)
    closed = set(int(x) for x in cl)
    for s in cl:
        for j, side in attach[s].items():
            if side is None or (s, side) not in piece: continue
            if j in closed:
                sj = attach[j].get(s)
                if sj is None or (j, sj) not in piece: continue
                if s < j: a += [piece[(s, side)], piece[(j, sj)]]; b += [piece[(j, sj)], piece[(s, side)]]
            else:
                a += [piece[(s, side)], j]; b += [j, piece[(s, side)]]
    N.n = len(t0); N.t0 = np.asarray(t0); N.a = np.asarray(a); N.b = np.asarray(b)
    return N, piece


def split(run):
    d = os.path.join(ROOT, 'docs', 'proto', 'turing', run)
    summ, S, inbox, hours, D, props, P = RS.load_inputs(d, SEGS)
    D[:, ~inbox] = 0
    k = int(np.argmax(summ['closed_per_frame'])); dk = D[k].astype(float)
    net = RS.Net(S); geom = RS.seg_geometry(S); n = net.n
    mult, _ = RS.speed_mult(dk, RS.CLOSE_CM); closed = inbox & ~np.isfinite(mult); cl = np.nonzero(closed)[0]
    fac = json.load(open(os.path.join(ROOT, 'docs', 'network', 'facilities.json')))['facilities']; FS = RS.snap_facilities(fac, geom)
    H = np.load(os.path.join(d, 'hmax_cm.npz'))['hmax_cm']
    V, C = seg_vertices(S); TT = touches(S, V, C, cl)
    import census_blocks as CB
    from pyproj import Transformer
    from scipy.spatial import cKDTree
    B = CB.load(RS.BLOCKS); x, y = Transformer.from_crs(4326, 26986, always_xy=True).transform(B['lon'], B['lat']); box = summ['box_epsg26986']
    kb = (x >= box[0]) & (x < box[2]) & (y >= box[1]) & (y < box[3])
    _, jp = cKDTree(np.column_stack([P['x'], P['y']])).query(np.column_stack([x[kb], y[kb]]))
    pop_pt = np.bincount(jp, B['pop'][kb], minlength=len(P['x'])).astype(float); pt_seg = np.asarray(P['seg']).astype(int)
    r, c = np.asarray(P['r']), np.asarray(P['c']); X = np.column_stack([P['x'], P['y']])
    G0 = net.graph(np.ones(n)); acc0 = {s: RS.access_minutes(net, G0, FS[s]) for s in RS.ACCESS_MIN}
    acc0_ok_pt = {s: acc0[s][pt_seg] <= RS.ACCESS_MIN[s] for s in RS.ACCESS_MIN}
    whole, wl = access_lost(net, mult, closed, FS, pop_pt, None, pt_seg, acc0_ok_pt, closed[pt_seg])
    # flooded stretch [p0, p1] (m along s) from road points with hmax >= 30 cm; road point position = nearest vertex's position
    pieces, stretch, attach = {}, {}, {}; pt_node = pt_seg.copy(); pt_removed = closed[pt_seg].copy()
    for s in cl:
        idx = np.nonzero(pt_seg == s)[0]; tot = float(C[s][-1]) if len(C[s]) else 0.0
        if len(idx) == 0 or tot <= 0: pieces[s] = (0.0, 0.0); stretch[s] = (0.0, tot); attach[s] = {j: None for j in TT.get(s, {})}; continue
        _, kv = cKDTree(V[s]).query(X[idx]); pos = C[s][kv]
        wet = H[r[idx], c[idx]] >= RS.CLOSE_CM
        p0, p1 = (float(pos[wet].min()), float(pos[wet].max())) if wet.any() else (0.0, tot)
        stretch[s] = (p0, p1); pieces[s] = (p0 / tot, (tot - p1) / tot)
        attach[s] = {j: ('A' if q < p0 else 'B' if q > p1 else None) for j, q in TT.get(s, {}).items()}
        for ii, q in zip(idx, pos):
            if q < p0: pt_removed[ii] = False; pt_node[ii] = -1 - 0   # filled below
            elif q > p1: pt_removed[ii] = False; pt_node[ii] = -2
        pt_node[idx[(pos < p0)]] = -(10 * s + 1); pt_node[idx[(pos > p1)]] = -(10 * s + 2)
    SN, piece = build_split(net, cl, pieces, attach)
    for (s, tag), kk in piece.items(): pt_node[pt_node == -(10 * s + (1 if tag == 'A' else 2))] = kk
    bad = pt_node < 0; pt_removed[bad] = True; pt_node[bad] = pt_seg[bad]   # a dry point with no piece (zero length) stays removed
    multS = np.r_[mult, np.ones(SN.n - n)]
    spl, sl = access_lost(SN, multS, None, FS, pop_pt, None, pt_node, acc0_ok_pt, pt_removed)
    Lc = np.array([float(C[s][-1]) for s in cl]); fl = np.array([stretch[s][1] - stretch[s][0] for s in cl])
    on_cl = closed[pt_seg]; on_long = on_cl & (np.array([float(C[s][-1]) if len(C[s]) else 0 for s in range(n)]) > 1000)[pt_seg]
    res = dict(prereg='docs/proto/network/SEGSPLIT_PREREG.md (amendment 1)', run=run, frame=k, frame_h=float(hours[k]), closed_segments=int(len(cl)),
               closed_km=round(float(Lc.sum()) / 1000, 2), closed_segments_over_1km=int((Lc > 1000).sum()),
               flooded_share_of_closed_length=round(float(fl.sum() / Lc.sum()), 4),
               neighbours_of_closed=int(sum(len(v) for v in attach.values())), neighbours_touching_inside_stretch=int(sum(1 for v in attach.values() for q in v.values() if q is None)),
               residents_on_closed_segments=round(float(pop_pt[on_cl].sum())), residents_on_flooded_stretches=round(float(pop_pt[pt_removed].sum())),
               residents_losing_whole={k_: round(v) for k_, v in whole.items()}, residents_losing_split={k_: round(v) for k_, v in spl.items()},
               any_lost_on_closed_segments=dict(whole=round(float(pop_pt[wl & on_cl].sum())), split=round(float(pop_pt[sl & on_cl].sum()))),
               any_lost_on_long_closed=dict(whole=round(float(pop_pt[wl & on_long].sum())), split=round(float(pop_pt[sl & on_long].sum()))))
    Cc = json.load(open(os.path.join(d, 'cascade.json')))
    ser = Cc.get('series', {}); res['published_cascade_at_frame'] = {kk: ser[kk][k] for kk in ser if isinstance(ser[kk], list) and len(ser[kk]) > k and 'pop' in kk.lower()}
    os.makedirs(OUT, exist_ok=True); json.dump(res, open(f'{OUT}/segsplit_{run}.json', 'w'), indent=1); print(json.dumps(res, indent=1))


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['ends']: ends()
    elif a[:1] == ['split']: [split(r) for r in a[1:]]
    else: print(__doc__)

# ---------------------------------------------------------------- v2 (docs/proto/network/SEGSPLIT_PREREG_V2.md, opt-in PROTO_SEGSPLIT_V2=1)
GAP_M = 20.0        # runs of flooded points closer than this are one stretch
PAD_M = 5.0         # each stretch reaches half a 10 m point spacing beyond its first and last point


def stretches_v2(pos, dep, total, thr=30.0, gap=GAP_M, pad=PAD_M):
    """Flooded stretches of one segment at one snapshot: pos = road-point positions (m along the segment), dep = storm-added depth (cm)
    at those points.  -> list of (a, b) in metres, clipped to [0, total], sorted; runs closer than `gap` joined."""
    pos = np.asarray(pos, float); dep = np.asarray(dep, float); o = np.argsort(pos); pos, dep = pos[o], dep[o]
    wet = pos[dep >= thr]
    if not len(wet): return []
    out = [[wet[0], wet[0]]]
    for q in wet[1:]:
        if q - out[-1][1] < gap: out[-1][1] = q
        else: out.append([q, q])
    return [(max(0.0, a - pad), min(float(total), b + pad)) for a, b in out]


def dry_pieces(stretch, total):
    """Dry intervals of a segment between its stretches (zero-length ones dropped)."""
    out, x = [], 0.0
    for a, b in stretch:
        if a > x: out.append((x, a))
        x = max(x, b)
    if x < total: out.append((x, float(total)))
    return out


def piece_of(q, dry):
    """Index of the dry interval holding position q (m), or None when q lies on a stretch."""
    for i, (a, b) in enumerate(dry):
        if a <= q <= b: return i
    return None


def build_split_v2(net, cl, dry, attach_pos, tot):
    """Copy of the network where each closed segment s is replaced by its dry intervals dry[s] (list of (a, b) m); a neighbour j that
    touches s at position attach_pos[s][j] links to the interval holding that position (none if it lies on a stretch).  Two closed
    neighbours link piece to piece.  tot[s] = geometric length (m) the positions are measured on; a piece takes that share of t0.
    -> (network, {(s, i): node})."""
    import copy
    N = copy.copy(net); t0 = list(net.t0); a, b = list(net.a), list(net.b); piece = {}; closed = set(int(x) for x in cl)
    for s in cl:
        L = float(tot[s]) if tot[s] > 0 else 1.0
        for i, (q0, q1) in enumerate(dry[s]):
            if q1 > q0: piece[(s, i)] = len(t0); t0.append(net.t0[s] * (q1 - q0) / L)
    for s in cl:
        for j, q in attach_pos[s].items():
            i = piece_of(q, dry[s])
            if i is None or (s, i) not in piece: continue
            if j in closed:
                qj = attach_pos.get(j, {}).get(s)
                ij = piece_of(qj, dry[j]) if qj is not None else None
                if ij is None or (j, ij) not in piece: continue
                if s < j: a += [piece[(s, i)], piece[(j, ij)]]; b += [piece[(j, ij)], piece[(s, i)]]
            else:
                a += [piece[(s, i)], j]; b += [j, piece[(s, i)]]
    N.n = len(t0); N.t0 = np.asarray(t0); N.a = np.asarray(a); N.b = np.asarray(b)
    return N, piece


def part_breaks(S, s):
    """Vertex indices where a new part of segment s starts in seg_vertices order (parts are concatenated, not joined)."""
    out, k = [], 0
    for d in S['geo'][s]:
        if k: out.append(k)
        k += len(d[0::2])
    return out


def cut_line(V_s, C_s, a, b, breaks=()):
    """Piece of a segment's projected line between positions a and b (m along it) -> list of polylines [(x, y) ...]; a part boundary
    (breaks: first vertex index of each later part) ends one polyline and starts the next, so no line is drawn across a gap."""
    if len(V_s) < 2 or b <= a: return []
    a, b = max(0.0, float(a)), min(float(C_s[-1]), float(b))
    if b <= a: return []
    br = set(int(i) for i in breaks); lines, cur = [], []
    def at(q):
        i = int(np.clip(np.searchsorted(C_s, q, side='right') - 1, 0, len(C_s) - 2)); L = C_s[i + 1] - C_s[i]
        f = 0.0 if L <= 0 else (q - C_s[i]) / L; return (float(V_s[i][0] + f * (V_s[i + 1][0] - V_s[i][0])), float(V_s[i][1] + f * (V_s[i + 1][1] - V_s[i][1])))
    cur.append(at(a))
    for i in range(1, len(C_s)):
        if C_s[i] <= a: continue
        if C_s[i] >= b: break
        if i in br:
            if len(cur) > 1: lines.append(cur)
            cur = []
        cur.append((float(V_s[i][0]), float(V_s[i][1])))
    cur.append(at(b))
    if len(cur) > 1: lines.append(cur)
    return lines


def selftest_v2():
    st = stretches_v2([0, 10, 20, 30, 40, 50, 60, 70, 80, 90], [0, 35, 40, 0, 0, 0, 31, 0, 0, 0], 95)
    assert st == [(5.0, 25.0), (55.0, 65.0)], st
    st2 = stretches_v2([0, 10, 20, 30], [40, 0, 40, 0], 35); assert st2 == [(0.0, 5.0), (15.0, 25.0)], st2   # gap of exactly 20 m is not joined
    st3 = stretches_v2([0, 10, 20, 30], [40, 0, 0, 40], 35); assert st3 == [(0.0, 5.0), (25.0, 35.0)], st3
    assert dry_pieces([(5.0, 25.0), (55.0, 65.0)], 95) == [(0.0, 5.0), (25.0, 55.0), (65.0, 95.0)]
    assert piece_of(30, [(0.0, 5.0), (25.0, 55.0)]) == 1 and piece_of(10, [(0.0, 5.0), (25.0, 55.0)]) is None
    class Net: pass
    n = Net(); n.n = 3; n.t0 = np.array([1.0, 1.0, 1.0]); n.len_m = np.array([100.0, 100.0, 100.0]); n.a = np.array([0, 1, 1, 2]); n.b = np.array([1, 0, 2, 1])
    N, pc = build_split_v2(n, [1], {1: [(0.0, 40.0), (60.0, 100.0)]}, {1: {0: 0.0, 2: 100.0}}, {1: 100.0})
    assert N.n == 5 and set(pc) == {(1, 0), (1, 1)} and abs(N.t0[3] - 0.4) < 1e-9
    V_ = np.array([[0.0, 0.0], [100.0, 0.0], [100.0, 50.0]]); C_ = np.array([0.0, 100.0, 150.0])
    L_ = cut_line(V_, C_, 50, 120); assert len(L_) == 1 and L_[0] == [(50.0, 0.0), (100.0, 0.0), (100.0, 20.0)], L_
    assert len(cut_line(V_, C_, 50, 120, breaks=[1])) == 1 and cut_line(V_, C_, 50, 120, breaks=[2]) == [[(50.0, 0.0), (100.0, 0.0), (100.0, 20.0)]]
    print('segsplit v2 selftest ok')
