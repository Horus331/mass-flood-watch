"""Cascade engine: how road flooding spreads its consequences across the network, frame by frame.

    python proto/cascade.py pack <site key> [<site key> ...]   # from the public replay packs docs/site/data/<key>/ -> docs/site/data/<key>/cascade.json
    python proto/cascade.py outdir <prototype --out folder>     # from a prototype.py output (segments.geojson 'd' + summary.json) -> <out>/cascade.json
    python proto/cascade.py stretches <site key> <pt_frames.npz> [<out.json>]   # map layer only: the v2 impassable stretches of a replay pack
    python proto/cascade.py --selftest                          # offline, synthetic ladder network

Write-up: docs/proto/cascade/CASCADE.md.  Nothing here changes p_close or any prototype / resilience output.  proto/prototype.py calls
`from_outdir` after a run only when PROTO_CASCADE=1 (opt-in).

Per output frame k (every 30 min of model time; the 5-min packs are sampled every 6th frame, frame ids are the viewer's):
  closed        road depth d >= 30 cm (= the deployed rule p_close = Phi((d - 0.30) / 0.10) >= 0.5)
  slowed        5 cm <= d < 30 cm: speed x f(d), Pregnolato et al. (2017) f = (0.0009 d^2 - 0.5529 d + 86.94) / 86.94 (d in mm), 0 at 30 cm
  detours       closed segments that touch form one stretch; its through traffic (largest AADT in the stretch) re-routes from the busiest open
                entry to the busiest open exit at another junction on the wet shortest path (whole District 3 graph, node-weighted by free-flow
                minutes x 1/f); extra minutes = wet - dry shortest time, capped at 30 min (no route within the cap: trips unserved)
                (proto/resilience.py closure_detours, extended here to return the detour path)
  delay         vehicle-hours per hour = sum_stretches q_s dt_s / 60 + sum_slowed q_i t0_i (1/f_i - 1) / 60, q = AADT / 24 (flat day)
  overload      every detour path carries its stretch's daytime volume H x AADT (H = 0.06 of AADT per daytime hour); per segment
                V/C = H (AADT_j + sum of detour AADT through j) / CAP[class]; overloaded when V/C > 1 and it carries detour traffic
  connectivity  2020 Census blocks (pop > 0) in the box on their nearest road segment; a block loses a service when it was within the standard
                dry (hospital 30 min, fire 8 min (NFPA 1710 travel), police 4 min, Chung et al. 2024) and is not now (its own segment closed, or no open
                facility within the standard); isolated = no route to any open hospital / fire / police (resilience.isolated_mask)
  culverts      road-stream crossings (docs/network/crossings_all.json) within 30 m of an in-box road: overtopped from the first frame the
                road there carries >= 15 cm (risk.py's 'water on the road within 30 m' rule, P = Phi((d - 0.15) / 0.10) >= 0.5).  Repair-cost
                exposure = risk.culvert_cost range of every crossing overtopped so far.  Stream knock-on: crossings on the same named stream
                within 3 km (downstream = larger drainage area drn_km2 where both have one, ~1 % of crossings; otherwise direction unresolved);
                reported whether they overtop too, the lag, and the linked crossings that stay dry (exposed to debris / surge, not modelled)
Outputs: cascade.json (per-frame series, totals, top closures / detour corridors with graph segment ids, cut-off census blocks as centroids with
frame intervals, overtopped culverts with downstream links); kept < 3 MB.
"""
import argparse
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra'))
import impacts as IM  # noqa: E402
import resilience as RS  # noqa: E402

SITE = os.path.join(ROOT, 'docs', 'site', 'data')
SEGMENTS = os.path.join(ROOT, 'docs', 'graph_segments.json')
FACILITIES = os.path.join(ROOT, 'docs', 'network', 'facilities.json')
CROSSINGS = os.path.join(ROOT, 'docs', 'network', 'crossings_all.json')
CLOSE_CM = 30.0                 # deployed closure rule
SLOW_CM = 5.0                   # Pregnolato: no effect below 5 cm
CULVERT_CM = 15.0               # risk.py: overtopped from the water on the road within 30 m
XING_SNAP_M = 30.0
DOWN_M = 3000.0                 # same-named-stream link radius (drainage area, hence direction, is known for ~1 % of crossings)
OUT_MIN = 30.0                  # output cadence (model minutes)
H_DAY = 0.06                    # daytime hourly share of AADT (between 1 / 24 = 0.042 and a K30 design-hour factor ~0.09)
CAP_VPH = (1000.0, 2000.0, 4000.0)   # per graph segment: local / collector, arterial, highway (one segment per direction on divided roads)
TOP = 25
MAX_BLOCKS = 1500
OCC, VOT = 1.67, 18.13          # proto/risk.py: persons per vehicle (NHTS 2017), $ per person-hour (USDOT, 2023 $)


# ------------------------------------------------------------------------------------------------ inputs
def box_from_corners(C):
    from pyproj import Transformer
    x, y = Transformer.from_crs(4326, 26986, always_xy=True).transform([c[0] for c in C], [c[1] for c in C])
    return [round(min(x), -1), round(min(y), -1), round(max(x), -1), round(max(y), -1)]


def load_pack(key, n):
    """Public replay pack -> (frame ids, hours, D (frames x n) cm, box, meta)."""
    d = os.path.join(SITE, key); meta = json.load(open(os.path.join(d, 'meta.json'))); R = json.load(open(os.path.join(d, 'roads.json')))['features']
    nf = int(meta['nf']); fm = float(meta['frame_min']); step = max(1, int(round(OUT_MIN / fm)))
    fr = list(range(0, nf, step)); fr += [nf - 1] if fr[-1] != nf - 1 else []
    D = np.zeros((len(fr), n), np.float32); have = 0
    for f in R:
        dd = f['properties'].get('d')
        if not dd: continue
        a = np.asarray(dd, np.float32)
        if len(a) < nf: a = np.r_[a, np.full(nf - len(a), a[-1] if len(a) else 0, np.float32)]
        D[:, int(f['id'])] = a[fr]; have += 1
    return fr, np.array(fr) * fm / 60.0, D, box_from_corners(meta['corners']), dict(meta, series_segments=have, frame_step=step)


def load_outdir(out, n):
    summ = json.load(open(os.path.join(out, 'summary.json'))); hours = np.asarray(summ.get('frame_hours') or [], float)
    D = np.zeros((len(hours), n), np.float32); have = 0
    for f in json.load(open(os.path.join(out, 'segments.geojson')))['features']:
        p = f['properties']
        if p.get('d') is not None and len(p['d']) == len(hours): D[:, int(p['segment'])] = p['d']; have += 1
    return list(range(len(hours))), hours, D, summ['box_epsg26986'], dict(storm_start=summ.get('storm_start'), frame_min=None, series_segments=have, frame_step=1)


def load_crossings(box, path=CROSSINGS):
    if not os.path.exists(path): return []
    from pyproj import Transformer
    X = json.load(open(path)); c = X['columns']; ix = {k: c.index(k) for k in ('lon', 'lat', 'id', 'road', 'stream', 'span_m', 'bf_w', 'drn_km2')}
    lon = np.array([r[ix['lon']] for r in X['rows']], float); lat = np.array([r[ix['lat']] for r in X['rows']], float)
    x, y = Transformer.from_crs(4326, 26986, always_xy=True).transform(lon, lat)
    k = np.nonzero((x >= box[0]) & (x < box[2]) & (y >= box[1]) & (y < box[3]))[0]
    return [dict(i=int(i), lon=float(lon[i]), lat=float(lat[i]), x=float(x[i]), y=float(y[i]), **{f: X['rows'][i][ix[f]] for f in ('id', 'road', 'stream', 'span_m', 'bf_w', 'drn_km2')}) for i in k]


def block_table(box, P, n):
    """Populated 2020 Census blocks in the box -> (lon, lat, pop, segment)."""
    import census_blocks as CB
    from pyproj import Transformer
    from scipy.spatial import cKDTree
    B = CB.load(RS.BLOCKS)
    if B is None or not len(P['x']): return None
    x, y = Transformer.from_crs(4326, 26986, always_xy=True).transform(B['lon'], B['lat'])
    k = (x >= box[0]) & (x < box[2]) & (y >= box[1]) & (y < box[3]) & (B['pop'] > 0)
    if not k.any(): return None
    _, j = cKDTree(np.column_stack([P['x'], P['y']])).query(np.column_stack([x[k], y[k]]))
    return dict(lon=B['lon'][k], lat=B['lat'][k], pop=B['pop'][k], seg=np.asarray(P['seg'])[j].astype(np.int64), pt=np.asarray(j, np.int64))


# ------------------------------------------------------------------------------------------------ mechanics
def detours(net, G, G0, mult, closed, cap=RS.DETOUR_CAP_MIN):
    """resilience.closure_detours with the detour path: [(stretch segs, AADT, extra min, served, path segs)]."""
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import dijkstra, connected_components
    idx = np.nonzero(closed)[0]
    if not len(idx): return []
    m = -np.ones(net.n, np.int64); m[idx] = np.arange(len(idx)); k = (m[net.a] >= 0) & (m[net.b] >= 0)
    _, lab = connected_components(csr_matrix((np.ones(k.sum()), (m[net.a[k]], m[net.b[k]])), shape=(len(idx), len(idx))), directed=False)
    out = []
    for c in np.unique(lab):
        K = idx[lab == c]; Ks = set(K.tolist()); q = float(net.aadt[K].max())
        fr = sorted({j for i in K for j in net.nbr[i] if j not in Ks and np.isfinite(mult[j])})
        if not fr: out.append((K, q, cap, False, [])); continue
        u = max(fr, key=lambda j: (net.aadt[j], -j)); nu = set(net.nbr[u]); cand = [j for j in fr if j != u and j not in nu]
        if not cand: out.append((K, q, cap, False, [])); continue
        v = max(cand, key=lambda j: (net.aadt[j], -j))
        d0 = dijkstra(G0, directed=True, indices=u, limit=600.0)[v]
        if not np.isfinite(d0): out.append((K, q, cap, False, [])); continue
        d1, pr = dijkstra(G, directed=True, indices=u, limit=d0 * max(1.0, float(mult[v])) + cap + 1.0, return_predecessors=True)
        ex = float(d1[v] - d0) if np.isfinite(d1[v]) else np.inf
        path = []
        if ex <= cap:
            j = v
            while j >= 0 and j != u: path.append(int(j)); j = pr[j]
            path.append(int(u))
        out.append((K, q, min(max(ex, 0.0), cap), bool(ex <= cap), path[::-1]))
    return out


def intervals(mask):
    """bool per output frame -> [[k0, k1], ...] inclusive output-frame index runs."""
    out = []; k0 = None
    for k, v in enumerate(mask):
        if v and k0 is None: k0 = k
        if not v and k0 is not None: out.append([k0, k - 1]); k0 = None
    if k0 is not None: out.append([k0, len(mask) - 1])
    return out


def split_setup(S, P, closed_any, hpt):
    """Flooded stretch of every segment closed at any frame (docs/proto/network/SEGSPLIT_PREREG.md + amendment 1; method switched
    3 Dec 2026, Mo's yes, TAB_BOARD Round 3 R1): stretch = first to last road point with peak depth >= 30 cm; the dry end pieces stay in the
    network and neighbours attach to the piece on their side. hpt = peak depth (cm) per road point of P.
    -> pieces {s: (frac A, frac B)}, attach {s: {j: 'A'/'B'/None}}, side_pt (0 on the stretch or not on a closed segment, 1 = A, 2 = B)."""
    import segsplit as SS
    from scipy.spatial import cKDTree
    ever = np.nonzero(closed_any)[0]; V, C = SS.seg_vertices(S); TT = SS.touches(S, V, C, ever)
    pt_seg = np.asarray(P['seg']).astype(int); X = np.column_stack([P['x'], P['y']]); side_pt = np.zeros(len(pt_seg), np.int8)
    pieces, attach = {}, {}
    for s in ever:
        idx = np.nonzero(pt_seg == s)[0]; tot = float(C[s][-1]) if len(C[s]) else 0.0
        if len(idx) == 0 or tot <= 0: pieces[s] = (0.0, 0.0); attach[s] = {j: None for j in TT.get(s, {})}; continue
        _, kv = cKDTree(V[s]).query(X[idx]); pos = C[s][kv]; wet = hpt[idx] >= CLOSE_CM
        p0, p1 = (float(pos[wet].min()), float(pos[wet].max())) if wet.any() else (0.0, tot)
        pieces[s] = (p0 / tot, (tot - p1) / tot); attach[s] = {j: ('A' if q < p0 else 'B' if q > p1 else None) for j, q in TT.get(s, {}).items()}
        side_pt[idx[pos < p0]] = 1; side_pt[idx[pos > p1]] = 2
    return pieces, attach, side_pt


def load_ptframes(path):
    """pt_frames.npz (prototype.py PROTO_PTFRAMES=1): x, y, seg, dep_cm (snapshots x points, storm-added cm) -> dict or None."""
    if not path or not os.path.exists(path): return None
    Z = np.load(path); return dict(x=Z['x'], y=Z['y'], seg=Z['seg'].astype(int), dep_cm=Z['dep_cm'].astype(np.float32))


def v2_setup(S, P, D, inbox, ptf):
    """Positions along each ever-closed segment of the per-point depths (ptf) and of the road points P (blocks), and the junction positions."""
    import segsplit as SS
    from scipy.spatial import cKDTree
    closed_any = np.zeros(S['n'], bool)
    for k in range(len(D)): m_, _ = RS.speed_mult(D[k].astype(float), CLOSE_CM); closed_any |= inbox & ~np.isfinite(m_)
    ever = np.nonzero(closed_any)[0]; V, C = SS.seg_vertices(S); TT = SS.touches(S, V, C, ever)
    proj = lambda s, X: cKDTree(V[s]).query(X)[1]
    tot = {int(s): float(C[s][-1]) if len(C[s]) else 0.0 for s in ever}
    qseg = np.asarray(ptf['seg']).astype(int); QX = np.column_stack([ptf['x'], ptf['y']]); pt_seg = np.asarray(P['seg']).astype(int); XP = np.column_stack([P['x'], P['y']])
    qidx = {int(s): np.nonzero(qseg == s)[0] for s in ever}; pidx = {int(s): np.nonzero(pt_seg == s)[0] for s in ever}
    qpos = {s: (C[s][proj(s, QX[i])] if len(i) and len(V[s]) else np.zeros(0)) for s, i in qidx.items()}
    ppos = {s: (C[s][proj(s, XP[i])] if len(i) and len(V[s]) else np.zeros(0)) for s, i in pidx.items()}
    return dict(SS=SS, TT=TT, tot=tot, qidx=qidx, qpos=qpos, pidx=pidx, ppos=ppos, pt_seg=pt_seg, dep=np.asarray(ptf['dep_cm'], float), log={}, V=V, C=C)


def v2_stretches(V2, k, cl):
    """Stretches (m along the segment) of every closed segment at snapshot k, and its dry pieces. No per-point depth: the whole segment."""
    SS = V2['SS']; stl, dry = {}, {}
    for s in cl:
        s = int(s); tot = V2['tot'].get(s, 0.0); i = V2['qidx'].get(s, ())
        st = SS.stretches_v2(V2['qpos'][s], V2['dep'][k, i], tot) if len(i) else []
        if not st: st = [(0.0, tot)]
        stl[s] = [(round(a, 1), round(b, 1)) for a, b in st]; dry[s] = SS.dry_pieces(st, tot)
    return stl, dry


def stretches_geo(S, log, frames, V=None, C=None):
    """Per-snapshot stretches -> map layer: one line per distinct stretch with the frame intervals it is impassable (viewer frame ids)."""
    import segsplit as SS
    from pyproj import Transformer
    if V is None: V, C = SS.seg_vertices(S)
    inv = Transformer.from_crs(26986, 4326, always_xy=True); on = {}
    for k in sorted(log):
        for s, st in log[k].items():
            for a, b in st: on.setdefault((int(s), float(a), float(b)), []).append(int(k))
    seg, lines, iv = [], [], []
    for (s, a, b), ks in sorted(on.items()):
        ivs = intervals(np.isin(np.arange(max(ks) + 1), ks))      # a snapshot stands until the next one (5-min packs: 6 frames)
        fi = [[int(frames[x]), int(frames[y + 1]) - 1 if y + 1 < len(frames) else int(frames[y])] for x, y in ivs]
        for ln in SS.cut_line(V[s], C[s], a, b, SS.part_breaks(S, s)):
            lo, la = inv.transform([p[0] for p in ln], [p[1] for p in ln])
            seg.append(s); lines.append([[round(x, 5), round(y, 5)] for x, y in zip(lo, la)]); iv.append(fi)
    return dict(about='impassable stretches per snapshot (segment split v2, docs/proto/network/SEGSPLIT_PREREG_V2.md; proto/cascade.py): '
                      'iv = viewer frame intervals when the stretch is closed to traffic; the same stretches the access step removes', seg=seg, lines=lines, iv=iv)


def cascade(D, hours, frames, box, S=None, facilities=FACILITIES, crossings=CROSSINGS, label='', verbose=True, hmax=None, ptf=None, split=None):
    t_start = time.time(); S = S or json.load(open(SEGMENTS)); n = S['n']
    meta = dict(box=box, res_m=20.0, shape=[int(round((box[3] - box[1]) / 20.0)), int(round((box[2] - box[0]) / 20.0))])
    P = IM.road_points(S, meta); inbox = np.bincount(P['seg'], minlength=n)[:n] > 0
    D = D.copy(); D[:, ~inbox] = 0; T = len(hours); hours = np.asarray(hours, float)
    dt = np.gradient(hours) if T > 1 else np.full(T, 0.5)          # hours each output frame stands for (trapezoid weights)
    if T > 1: dt[0] = (hours[1] - hours[0]) / 2; dt[-1] = (hours[-1] - hours[-2]) / 2
    net = RS.Net(S); geom = RS.seg_geometry(S)
    fac = json.load(open(facilities))['facilities'] if facilities and os.path.exists(facilities) else {}
    FS = RS.snap_facilities(fac, geom); allsrc = sorted(set().union(*[set(v.tolist()) for v in FS.values()]))
    G0 = net.graph(np.ones(n)); acc0 = {s: RS.access_minutes(net, G0, FS[s]) for s in RS.ACCESS_MIN}
    ok0 = {s: acc0[s] <= RS.ACCESS_MIN[s] for s in RS.ACCESS_MIN}; iso0 = RS.isolated_mask(net, np.ones(n), allsrc)
    BT = block_table(box, P, n); nb = 0 if BT is None else len(BT['pop'])
    # access step: closed segments split at their flooded stretch when the peak depth per road point is known (hpt), else whole-segment removal
    SPL = None; hpt = None
    if hmax is not None and tuple(np.shape(hmax)) != tuple(meta['shape']):     # coarser run grid (e.g. 40 m): repeat each cell onto the 20 m road-point grid
        f0, f1 = meta['shape'][0] / np.shape(hmax)[0], meta['shape'][1] / np.shape(hmax)[1]
        if f0 == f1 and f0 == int(f0) and f0 > 1: hmax = np.kron(np.asarray(hmax, float), np.ones((int(f0), int(f0))))
    if hmax is not None and tuple(np.shape(hmax)) == tuple(meta['shape']): hpt = np.asarray(hmax, float)[np.asarray(P['r']), np.asarray(P['c'])]
    elif hmax is not None: print(f'cascade: peak-depth grid {np.shape(hmax)} does not match the box grid {meta["shape"]}; whole-segment access')
    # v2 (docs/proto/network/SEGSPLIT_PREREG_V2.md): per snapshot, the stretch is the road points with >= 30 cm of storm-added depth at that
    # snapshot (ptf = the per-point depth behind series d, prototype.py PROTO_PTFRAMES=1), runs < 20 m apart joined, padded 5 m. Chosen with
    # split='v2' or CASCADE_SPLIT=v2; falls back to v1 / whole segment without ptf.
    V2 = None; split = split or os.environ.get('CASCADE_SPLIT', 'v2')   # v2 live 12 Dec 2026 (Mo: yes); v1 / whole with CASCADE_SPLIT
    if split == 'v2' and ptf is not None and nb:
        if np.shape(ptf['dep_cm'])[0] != T: print(f'cascade: per-point depth has {np.shape(ptf["dep_cm"])[0]} snapshots, series {T}; v2 off')
        else: V2 = v2_setup(S, P, D, inbox, ptf)
    if V2 is None and hpt is not None and nb:
        import segsplit as SS
        closed_any = np.zeros(n, bool)
        for k in range(T): m_, _ = RS.speed_mult(D[k].astype(float), CLOSE_CM); closed_any |= inbox & ~np.isfinite(m_)
        pieces, attach, side_pt = split_setup(S, P, closed_any, np.asarray(hpt, float))
        pt_seg = np.asarray(P['seg']).astype(int); SPL = (SS, pieces, attach, side_pt, pt_seg, BT['pt'])
    cap = np.array(CAP_VPH)[np.minimum(net.cls, 2)]; q = net.aadt / 24.0
    SV = ('hospital', 'fire_station', 'police')
    ser = {k: np.zeros(T) for k in ('closed_n', 'closed_km', 'slowed_n', 'slowed_km', 'stretches', 'delay_vehh_per_h', 'detour_vehh_per_h', 'slow_vehh_per_h',
                                    'unserved_aadt', 'detour_segments', 'overloaded_n', 'pop_lost_any', 'pop_isolated', 'pop_lost_dry_segment',
                                    'blocks_lost_any', 'culverts_overtopped', 'culvert_cost_lo', 'culvert_cost_hi')}
    for s in SV: ser[f'pop_lost_{s}'] = np.zeros(T)
    vh_det = np.zeros(n); vh_slow = np.zeros(n); hrs_closed = np.zeros(n); det_max = np.zeros(n)
    add_peak = np.zeros(n); vc_peak = np.zeros(n); over_h = np.zeros(n); add_vh = np.zeros(n); over_mask = np.zeros((T, n), bool) if T * n < 4e7 else None
    over_first = np.full(n, np.inf)
    blk_lost = np.zeros((T, nb), bool); blk_iso = np.zeros((T, nb), bool); blk_mask = np.zeros(nb, np.int64)
    cache_key = None; cache = None
    for k in range(T):
        d = D[k].astype(float); mult, f = RS.speed_mult(d, CLOSE_CM); closed = inbox & ~np.isfinite(mult); slowed = inbox & np.isfinite(mult) & (mult > 1.0)
        key = (np.nonzero(closed)[0].tobytes(), np.round(np.where(slowed, mult, 1.0), 2).tobytes())
        if V2 is not None:
            stl, dry = v2_stretches(V2, k, np.nonzero(closed)[0]); V2['log'][k] = stl; key += (json.dumps(stl, sort_keys=True),)
        if key != cache_key:
            G = net.graph(mult); DT = detours(net, G, G0, mult, closed)
            added = np.zeros(n)
            for K, qa, ex, served, path in DT:
                if served and len(path) > 2: added[np.asarray(path[1:-1], int)] += qa
            lost = {}
            for s in SV:
                src = [j for j in FS[s] if np.isfinite(mult[j])]; A = RS.access_minutes(net, G, src)
                lost[s] = ok0[s] & ~((A <= RS.ACCESS_MIN[s]) & ~closed)
            iso = RS.isolated_mask(net, mult, allsrc) & ~iso0
            onst = None
            if SPL is not None:     # per block: access over the split network (blocks on a dry piece keep it; blocks on the flooded stretch lose it)
                SS_, pieces, attach, side_pt, pt_seg, bpt = SPL; cl = np.nonzero(closed)[0]; bseg = BT['seg']
                SN, piece = SS_.build_split(net, cl, {s_: pieces[s_] for s_ in cl}, {s_: attach[s_] for s_ in cl})
                multS = np.r_[mult, np.ones(SN.n - n)]; GS = SN.graph(multS)
                node = pt_seg.copy(); removed = closed[pt_seg].copy()
                for (s_, tag), kk in piece.items():
                    m_ = (pt_seg == s_) & (side_pt == (1 if tag == 'A' else 2)); node[m_] = kk; removed[m_] = False
                bn = node[bpt]; onst = removed[bpt]
                for s in SV:
                    A = RS.access_minutes(SN, GS, [j for j in FS[s] if np.isfinite(multS[j])])
                    lost[s] = ok0[s][bseg] & ~((A[bn] <= RS.ACCESS_MIN[s]) & ~onst)
                iso = (RS.isolated_mask(SN, multS, allsrc)[bn] | onst) & ~iso0[bseg]
            if V2 is not None:      # per block: access over the v2 split network of this snapshot
                SS_ = V2['SS']; cl = np.nonzero(closed)[0]; bseg = BT['seg']; pt_seg = V2['pt_seg']
                SN, pc2 = SS_.build_split_v2(net, cl, dry, {int(s_): V2['TT'].get(s_, {}) for s_ in cl}, V2['tot'])
                multS = np.r_[mult, np.ones(SN.n - n)]; GS = SN.graph(multS)
                node = pt_seg.copy(); removed = closed[pt_seg].copy()
                for s_ in cl:
                    s_ = int(s_)
                    for jj, q_ in zip(V2['pidx'][s_], V2['ppos'][s_]):
                        pi = SS_.piece_of(q_, dry[s_])
                        if pi is not None and (s_, pi) in pc2: node[jj] = pc2[(s_, pi)]; removed[jj] = False
                bpt = BT['pt']; bn = node[bpt]; onst = removed[bpt]
                for s in SV:
                    A = RS.access_minutes(SN, GS, [j for j in FS[s] if np.isfinite(multS[j])])
                    lost[s] = ok0[s][bseg] & ~((A[bn] <= RS.ACCESS_MIN[s]) & ~onst)
                iso = (RS.isolated_mask(SN, multS, allsrc)[bn] | onst) & ~iso0[bseg]
            cache_key = key; cache = (DT, added, lost, iso, onst)
        DT, added, lost, iso, onst = cache
        lw = net.len_m / 1000.0
        ser['closed_n'][k] = closed.sum(); ser['closed_km'][k] = lw[closed].sum(); ser['slowed_n'][k] = slowed.sum(); ser['slowed_km'][k] = lw[slowed].sum()
        ser['stretches'][k] = len(DT)
        sv = q[slowed] * net.t0[slowed] * (mult[slowed] - 1.0) / 60.0; vh_slow[slowed] += sv * dt[k]; ser['slow_vehh_per_h'][k] = sv.sum()
        det = 0.0; uns = 0.0
        for K, qa, ex, served, path in DT:
            v = qa / 24.0 * ex / 60.0; det += v
            wK = net.aadt[K] * net.len_m[K]; wK = wK / wK.sum() if wK.sum() > 0 else np.full(len(K), 1.0 / len(K))
            vh_det[K] += v * dt[k] * wK; det_max[K] = np.maximum(det_max[K], ex)
            if not served: uns += qa
        hrs_closed[closed] += dt[k]
        ser['detour_vehh_per_h'][k] = det; ser['delay_vehh_per_h'][k] = det + sv.sum(); ser['unserved_aadt'][k] = uns
        vc = H_DAY * (net.aadt + added) / cap; ov = (added > 0) & (vc > 1.0) & ~closed
        ser['detour_segments'][k] = (added > 0).sum(); ser['overloaded_n'][k] = ov.sum()
        add_peak = np.maximum(add_peak, H_DAY * added); vc_peak = np.where(added > 0, np.maximum(vc_peak, vc), vc_peak)
        over_h[ov] += dt[k]; add_vh += H_DAY * added * dt[k]; over_first[ov & ~np.isfinite(over_first)] = hours[k]
        if over_mask is not None: over_mask[k] = ov
        if nb:
            bs = BT['seg']; la = np.zeros(nb, bool)
            for bit, s in enumerate(SV):
                L = lost[s] if onst is not None else lost[s][bs]; ser[f'pop_lost_{s}'][k] = BT['pop'][L].sum(); la |= L; blk_mask[L] |= 1 << bit
            bi = iso if onst is not None else iso[bs]; blk_mask[bi] |= 8; blk_lost[k] = la; blk_iso[k] = bi
            ser['pop_lost_any'][k] = BT['pop'][la].sum(); ser['pop_isolated'][k] = BT['pop'][bi].sum(); ser['blocks_lost_any'][k] = la.sum()
            wetroad = onst if onst is not None else closed[bs]      # block on a flooded road: the flooded stretch (split) or the closed segment (whole)
            ser['pop_lost_dry_segment'][k] = BT['pop'][la & ~wetroad].sum()
        if verbose and k % 16 == 0:
            print(f'  {label} t={hours[k]:5.1f} h closed {int(closed.sum()):4d} stretches {len(DT):3d} delay {ser["delay_vehh_per_h"][k]:8.1f} veh-h/h '
                  f'overloaded {int(ov.sum()):3d} pop lost {int(ser["pop_lost_any"][k]):6d} isolated {int(ser["pop_isolated"][k]):5d}', flush=True)
    # culverts: overtopping timeline and downstream knock-on
    import risk as RK
    from scipy.spatial import cKDTree
    X = load_crossings(box, crossings) if crossings else []; cul = []
    if X and len(P['x']):
        dd, jj = cKDTree(np.column_stack([P['x'], P['y']])).query(np.array([[c['x'], c['y']] for c in X]))
        for c, di, ji in zip(X, dd, jj):
            if di > XING_SNAP_M: continue
            sg = int(P['seg'][ji]); wet = np.nonzero(D[:, sg] >= CULVERT_CM)[0]
            if not len(wet): continue
            lab, (lo, hi), need = RK.culvert_cost(c['span_m'], c['bf_w'])
            cul.append(dict(c, seg=sg, k0=int(wet[0]), t0=float(hours[wet[0]]), cost=(lo, hi), size=lab))
        allX = {c['i']: c for c in X}
        for c in cul:
            ds = []
            if c['stream']:
                for o in X:
                    if o['i'] == c['i'] or o['stream'] != c['stream'] or np.hypot(o['x'] - c['x'], o['y'] - c['y']) > DOWN_M: continue
                    if c['drn_km2'] and o['drn_km2']:
                        if o['drn_km2'] > c['drn_km2']: ds.append((o['i'], True))           # resolved: larger drainage area = downstream
                    else: ds.append((o['i'], False))                                           # same stream, direction unresolved
            c['down'] = ds
        t_of = {c['i']: c['t0'] for c in cul}
        for k in range(T):
            on = [c for c in cul if c['k0'] <= k]
            ser['culverts_overtopped'][k] = len(on); ser['culvert_cost_lo'][k] = sum(c['cost'][0] for c in on); ser['culvert_cost_hi'][k] = sum(c['cost'][1] for c in on)
    # ---------------------------------------------------------------- summary
    nm = S['props']['road']; tw = S['props']['town']
    vh_tot = float(vh_det.sum() + vh_slow.sum())
    closures = []
    for i in np.argsort(-(vh_det + vh_slow))[:TOP]:
        if vh_det[i] + vh_slow[i] <= 0: break
        closures.append(dict(seg=int(i), road=nm[i] or '', town=tw[i] or '', cls=int(net.cls[i]), aadt=int(net.aadt[i]), hours_closed=round(float(hrs_closed[i]), 1),
                             max_detour_min=round(float(det_max[i]), 1), vehh_detour=round(float(vh_det[i]), 1), vehh_slow=round(float(vh_slow[i]), 1)))
    corridors = []
    for i in np.argsort(-add_vh)[:TOP]:
        if add_vh[i] <= 0: break
        corridors.append(dict(seg=int(i), road=nm[i] or '', town=tw[i] or '', cls=int(net.cls[i]), aadt=int(net.aadt[i]), peak_detour_vph=round(float(add_peak[i])),
                              detour_veh=round(float(add_vh[i])), peak_vc=round(float(vc_peak[i]), 2), hours_over_capacity=round(float(over_h[i]), 1),
                              first_over_h=None if not np.isfinite(over_first[i]) else round(float(over_first[i]), 2),
                              over=intervals(over_mask[:, i]) if over_mask is not None else None))
    areas = []
    if nb:
        hrs_b = (blk_lost * dt[:, None]).sum(0); ever = np.nonzero(blk_lost.any(0) | blk_iso.any(0))[0]
        ever = ever[np.argsort(-(BT['pop'][ever] * hrs_b[ever]))][:MAX_BLOCKS]
        for b in ever:
            areas.append([round(float(BT['lon'][b]), 5), round(float(BT['lat'][b]), 5), int(BT['pop'][b]), int(blk_mask[b]), round(float(hrs_b[b]), 1),
                          intervals(blk_lost[:, b] | blk_iso[:, b])])
    culverts = []
    if cul:
        idx_of = {c['i']: j for j, c in enumerate(sorted(cul, key=lambda c: c['t0']))}
        for c in sorted(cul, key=lambda c: c['t0']):
            dl = [dict(lon=round(allX[o]['lon'], 5), lat=round(allX[o]['lat'], 5), road=allX[o]['road'] or '', downstream=dr, overtops_h=None if o not in t_of else round(t_of[o], 2),
                       lag_h=None if o not in t_of else round(t_of[o] - c['t0'], 2)) for o, dr in c['down']]
            culverts.append(dict(lon=round(c['lon'], 5), lat=round(c['lat'], 5), id=c['id'], road=c['road'] or '', stream=c['stream'] or '', seg=c['seg'], first_h=round(c['t0'], 2),
                                 size=c['size'], cost_usd=[round(c['cost'][0], -3), round(c['cost'][1], -3)], downstream=dl))
    downs = [o for c in culverts for o in c['downstream']]
    def tpeak(a): return None if not a.any() else round(float(hours[int(np.argmax(a))]), 2)
    first_close = np.nonzero(ser['closed_n'] > 0)[0]
    direct_people = float((ser['pop_lost_any'] - ser['pop_lost_dry_segment']).max()) if nb else 0.0
    totals = dict(
        segments_in_box=int(inbox.sum()), road_km_in_box=round(float((net.len_m[inbox] / 1000).sum()), 1), output_frames=T, window_h=round(float(hours[-1] - hours[0]), 2),
        first_closure_h=None if not len(first_close) else round(float(hours[first_close[0]]), 2),
        peak=dict(closed_n=int(ser['closed_n'].max()), closed_h=tpeak(ser['closed_n']), delay_vehh_per_h=round(float(ser['delay_vehh_per_h'].max()), 1),
                  delay_h=tpeak(ser['delay_vehh_per_h']), overloaded_n=int(ser['overloaded_n'].max()), overloaded_h=tpeak(ser['overloaded_n']),
                  pop_lost_any=int(ser['pop_lost_any'].max()), pop_lost_h=tpeak(ser['pop_lost_any']), pop_isolated=int(ser['pop_isolated'].max()),
                  pop_isolated_h=tpeak(ser['pop_isolated']), **{f'pop_lost_{s}': int(ser[f'pop_lost_{s}'].max()) for s in SV}),
        vehicle_hours=dict(total=round(vh_tot), detour=round(float(vh_det.sum())), slow_wet=round(float(vh_slow.sum())),
                           user_cost_usd=round(vh_tot * OCC * VOT, -3), unserved_aadt_hours=round(float((ser['unserved_aadt'] * dt).sum()))),
        person_hours_lost={s: round(float((ser[f'pop_lost_{s}'] * dt).sum())) for s in SV} | dict(any=round(float((ser['pop_lost_any'] * dt).sum())),
                                                                                               isolated=round(float((ser['pop_isolated'] * dt).sum()))),
        detour=dict(segments_ever_carrying=int((add_vh > 0).sum()), segments_ever_over_capacity=int((over_h > 0).sum()), segments_ever_closed=int((hrs_closed > 0).sum())),
        knock_on=dict(
            spread_ratio=round(float(((add_vh > 0) | (hrs_closed > 0)).sum() / max((hrs_closed > 0).sum(), 1)), 2),
            people_losing_access_on_dry_roads_peak=int(ser['pop_lost_dry_segment'].max()) if nb else 0,
            people_losing_access_on_flooded_roads_peak=int(direct_people),
            share_of_person_hours_on_dry_roads=round(float((ser['pop_lost_dry_segment'] * dt).sum() / max((ser['pop_lost_any'] * dt).sum(), 1e-9)), 3) if nb else None,
            lag_first_closure_to_peak_access_loss_h=None if not len(first_close) or not nb else round(float(hours[int(np.argmax(ser['pop_lost_any']))] - hours[first_close[0]]), 2),
            lag_first_closure_to_peak_delay_h=None if not len(first_close) else round(float(hours[int(np.argmax(ser['delay_vehh_per_h']))] - hours[first_close[0]]), 2)),
        culverts=dict(overtopped=len(culverts), cost_exposure_usd=[round(float(ser['culvert_cost_lo'][-1]), -3), round(float(ser['culvert_cost_hi'][-1]), -3)] if culverts else [0, 0],
                      with_stream_links=sum(1 for c in culverts if c['downstream']), stream_links=len(downs), links_direction_resolved=sum(1 for o in downs if o['downstream']),
                      linked_crossings_not_overtopped=len({(o['lon'], o['lat']) for o in downs if o['overtops_h'] is None}),
                      links_also_overtopped=sum(1 for o in downs if o['overtops_h'] is not None),
                      links_overtopped_later=sum(1 for o in downs if o['lag_h'] is not None and o['lag_h'] > 0),
                      median_positive_lag_h=None if not any(o['lag_h'] is not None and o['lag_h'] > 0 for o in downs) else round(float(np.median([o['lag_h'] for o in downs if o['lag_h'] is not None and o['lag_h'] > 0])), 2)))
    rnd = {k: (np.round(v, 1) if k.endswith(('km', 'per_h')) else np.round(v)).tolist() for k, v in ser.items()}
    res = dict(made_by='proto/cascade.py', made=time.strftime('%Y-%m-%d %H:%M'), box_epsg26986=box, frames=[int(x) for x in frames], t_h=[round(float(h), 2) for h in hours],
               params=dict(access_closure=('split at the flooded stretches of each snapshot (v2: road points >= 30 cm storm-added depth now, runs < 20 m apart joined, padded 5 m)' if V2 is not None
                                          else 'split at the flooded stretch (road points >= 30 cm at peak)' if SPL is not None else 'whole segment'), split='v2' if V2 is not None else 'v1' if SPL is not None else 'whole', close_cm=CLOSE_CM, slow_cm=SLOW_CM, culvert_cm=CULVERT_CM, access_min=RS.ACCESS_MIN, detour_cap_min=RS.DETOUR_CAP_MIN, daytime_share=H_DAY,
                           cap_vph=dict(zip(('local_collector', 'arterial', 'highway'), CAP_VPH)), downstream_m=DOWN_M, occupancy=OCC, vot_usd=VOT),
               series=rnd, totals=totals, closures=closures, corridors=corridors,
               areas=dict(columns=['lon', 'lat', 'pop', 'lost_mask(1 hospital, 2 fire, 4 police, 8 isolated)', 'hours_lost', 'intervals(output frame idx)'], rows=areas,
                          blocks_ever=int((blk_lost.any(0) | blk_iso.any(0)).sum()) if nb else 0),
               culverts=culverts, runtime_s=round(time.time() - t_start, 1),
               notes=['closures are the deployed rule (depth >= 30 cm) on the modelled depth; segments outside the pack/series are dry',
                      'no traffic assignment: detour volumes are added on the single wet shortest path, so overload is an upper bound per corridor and delay a lower bound overall',
                      'AADT of most local roads is the 1,000 vpd default of graph_segments.json; population is night-time (2020 Census blocks)',
                      'culvert overtopping uses the water-on-road proxy (no headwater series in the packs); cost is replacement-cost exposure, not expected loss'])
    if V2 is not None: res['_v2'] = dict(log=V2['log'], V=V2['V'], C=V2['C'])     # popped by the writers (stretches.json)
    return res


def write(res, path):
    s = json.dumps(res, separators=(',', ':'), default=float)
    if len(s) > 3e6:     # trim the long lists first
        res['areas']['rows'] = res['areas']['rows'][:500]; s = json.dumps(res, separators=(',', ':'), default=float)
    open(path, 'w').write(s); return len(s)


def pack_hmax(key, meta):
    """Peak water class per 20 m cell over all frames of a replay pack (depth sheets: 0 dry, 1 >= 5, 2 >= 15, 3 >= 30 cm) -> cm floor (0/5/15/30)."""
    d = os.path.join(SITE, key)
    if not meta.get('sheets'): return None
    sys.path.insert(0, os.path.join(ROOT, 'docs', 'site'))
    try:
        from build_data import sheet_frames
    except Exception as e:
        print('cascade: depth sheets not readable', e); return None
    M = None
    for f in sheet_frames(d, meta): M = f if M is None else np.maximum(M, f)
    return None if M is None else np.array([0.0, 5.0, 15.0, 30.0, 30.0])[np.minimum(M, 4)]


def pack_ptframes(key, fr):
    """Per-point depth of a replay pack (pt_frames.npz in the pack folder, copied from its run's post output), sampled at the cascade frames."""
    Z = load_ptframes(os.path.join(SITE, key, 'pt_frames.npz'))
    if Z is None: return None
    if Z['dep_cm'].shape[0] != len(fr):
        if Z['dep_cm'].shape[0] <= max(fr): print('cascade: pack pt_frames too short; v2 off'); return None
        Z['dep_cm'] = Z['dep_cm'][np.asarray(fr)]
    return Z


def sub_ptframes(Z, fr):
    """Per-point depth at the cascade frames (a 5-min pack's pt_frames has every frame; the cascade reads every 6th)."""
    if Z is None: return None
    if Z['dep_cm'].shape[0] != len(fr):
        if Z['dep_cm'].shape[0] <= max(fr): print(f"cascade: pt_frames has {Z['dep_cm'].shape[0]} snapshots, pack frames up to {max(fr)}; v2 off"); return None
        Z = dict(Z, dep_cm=Z['dep_cm'][np.asarray(fr)])
    return Z


def stretches_only(key, ptf_path, out=None, S=None):
    """Map layer of segment split v2 for a replay pack, without the access step: per cascade frame, the closed segments (d >= 30 cm, as in
    cascade()) and their impassable stretches from the per-point depth (prototype.py PROTO_PTFRAMES=1 on the pack's run) -> stretches.json."""
    S = S or json.load(open(SEGMENTS)); fr, h, D, box, meta = load_pack(key, S['n'])
    ptf = sub_ptframes(load_ptframes(ptf_path), fr)
    if ptf is None: print('cascade stretches: no usable pt_frames for', key); return None
    mt = dict(box=box, res_m=20.0, shape=[int(round((box[3] - box[1]) / 20.0)), int(round((box[2] - box[0]) / 20.0))])
    P = IM.road_points(S, mt); inbox = np.bincount(P['seg'], minlength=S['n'])[:S['n']] > 0
    D = D.copy(); D[:, ~inbox] = 0; V2 = v2_setup(S, P, D, inbox, ptf); log = {}; n_cl = n_whole = 0
    for k in range(len(fr)):
        mult, _ = RS.speed_mult(D[k].astype(float), CLOSE_CM); cl = np.nonzero(inbox & ~np.isfinite(mult))[0]
        stl, _ = v2_stretches(V2, k, cl); log[k] = stl; n_cl += len(cl)
        n_whole += sum(1 for s_ in cl if stl[int(s_)] == [(0.0, round(V2['tot'].get(int(s_), 0.0), 1))])
    g = stretches_geo(S, log, fr, V2['V'], V2['C'])
    g['check'] = dict(closed_segment_snapshots=n_cl, whole_segment_fallback=n_whole, frames=len(fr), made=time.strftime('%Y-%m-%d %H:%M'))
    out = out or os.path.join(SITE, key, 'stretches.json'); json.dump(g, open(out, 'w'), separators=(',', ':'))
    print(f'wrote {out}: {len(g["seg"])} stretches; {n_cl} closed segment-snapshots, {n_whole} drawn whole (no wet point)'); return g


def from_pack(key, S=None):
    S = S or json.load(open(SEGMENTS)); fr, h, D, box, meta = load_pack(key, S['n'])
    res = cascade(D, h, fr, box, S, label=key, hmax=pack_hmax(key, meta), ptf=pack_ptframes(key, fr)); v2 = res.pop('_v2', None); res.update(run=key, storm_start=meta.get('storm_start'), viewer_frame_min=meta.get('frame_min'),
                                                           frame_step=meta['frame_step'], series_segments=meta['series_segments'], source='docs/site/data/%s/roads.json' % key)
    if v2 is not None: json.dump(stretches_geo(S, v2['log'], fr, v2['V'], v2['C']), open(os.path.join(SITE, key, 'stretches.json'), 'w'), separators=(',', ':'))
    p = os.path.join(SITE, key, 'cascade.json'); nbytes = write(res, p); print(f'wrote {p} ({nbytes / 1e6:.2f} MB, {res["runtime_s"]} s)'); return res


def from_outdir(out, S=None):
    S = S or json.load(open(SEGMENTS)); fr, h, D, box, meta = load_outdir(out, S['n'])
    if not len(h) or not D.any(): print('cascade: no depth series in', out); return None
    hp = os.path.join(out, 'hmax_cm.npz'); hm = np.load(hp)['hmax_cm'] if os.path.exists(hp) else None
    ptf = load_ptframes(os.path.join(out, 'pt_frames.npz'))
    res = cascade(D, h, fr, box, S, label=os.path.basename(out.rstrip('/')), hmax=hm, ptf=ptf); res.update(run=os.path.basename(out.rstrip('/')), storm_start=meta.get('storm_start'), source=out)
    v2 = res.pop('_v2', None)
    if v2 is not None:
        json.dump(stretches_geo(S, v2['log'], fr, v2['V'], v2['C']), open(os.path.join(out, 'stretches.json'), 'w'), separators=(',', ':'))
        json.dump({str(k): v for k, v in v2['log'].items() if v}, open(os.path.join(out, 'stretches_m.json'), 'w'), separators=(',', ':'))
    p = os.path.join(out, 'cascade.json'); write(res, p); print('wrote', p); return res


def selftest():
    """Ladder: two parallel streets (A: 0-9, B: 10-19) joined by rungs 20-24 at nodes 0, 2, 4, 6, 9.  Close A3: detour runs over B and two rungs."""
    from pyproj import Transformer
    tr = Transformer.from_crs(26986, 4326, always_xy=True); geo = []; props = dict(road=[], town=[], cls=[], low=[], len=[], aadt=[]); links = []
    def seg(x0, y0, x1, y1, name, aadt, cls=0):
        lo, la = tr.transform([x0, x1], [y0, y1]); a = [round(lo[0] * 1e5), round(la[0] * 1e5)]; b = [round(lo[1] * 1e5), round(la[1] * 1e5)]
        geo.append([[a[0], a[1], b[0] - a[0], b[1] - a[1]]]); props['road'].append(name); props['town'].append('T'); props['cls'].append(cls)
        props['low'].append(0); props['len'].append(int(np.hypot(x1 - x0, y1 - y0))); props['aadt'].append(aadt)
    X0, Y0 = 150000.0, 905000.0
    for i in range(10): seg(X0 + 200 * i, Y0, X0 + 200 * (i + 1), Y0, 'A St', 20000, 1)
    for i in range(10): seg(X0 + 200 * i, Y0 + 400, X0 + 200 * (i + 1), Y0 + 400, 'B St', 1000)
    rung_at = [0, 2, 4, 6, 9]
    for r in rung_at: seg(X0 + 200 * r, Y0, X0 + 200 * r, Y0 + 400, 'Rung', 500)
    for i in range(9): links += [[i, i + 1], [10 + i, 11 + i]]
    for j, r in enumerate(rung_at):
        for s in ([r - 1, r] if r > 0 else [r]): links.append([20 + j, s]); links.append([20 + j, 10 + s])
    S = dict(n=25, geo=geo, props=props, links=links); box = [X0 - 100, Y0 - 100, X0 + 2200, Y0 + 600]
    D = np.zeros((3, 25), np.float32); D[1, 3] = 50; D[1, 12] = 10; D[2, 3] = 20
    res = cascade(D, np.array([0.0, 0.5, 1.0]), [0, 1, 2], box, S, facilities=None, crossings=None, verbose=False)
    s = res['series']; ok = s['closed_n'] == [0, 1, 0] and s['slowed_n'] == [0, 1, 1]
    ok &= s['detour_vehh_per_h'][1] > 0 and s['detour_vehh_per_h'][0] == 0 and s['detour_vehh_per_h'][2] == 0
    segs = {c['seg'] for c in res['corridors']}; ok &= 3 not in segs and bool(segs & set(range(10, 20))) and bool(segs & set(range(20, 25)))
    ok &= res['closures'][0]['seg'] == 3 and res['totals']['detour']['segments_ever_closed'] == 1
    ok &= intervals([0, 1, 1, 0, 1]) == [[1, 2], [4, 4]]
    print('selftest', 'PASS' if ok else 'FAIL', json.dumps(dict(series={k: s[k] for k in ('closed_n', 'slowed_n', 'detour_vehh_per_h', 'overloaded_n')},
                                                                 corridors=[(c['seg'], c['peak_vc']) for c in res['corridors']]))[:600])
    return ok


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); ap.add_argument('cmd', nargs='?', choices=['pack', 'outdir', 'stretches']); ap.add_argument('args', nargs='*')
    ap.add_argument('--selftest', action='store_true'); a = ap.parse_args()
    if a.selftest: sys.exit(0 if selftest() else 1)
    S = json.load(open(SEGMENTS))
    if a.cmd == 'stretches': sys.exit(0 if stretches_only(a.args[0], a.args[1], a.args[2] if len(a.args) > 2 else None, S) is not None else 1)
    for x in a.args: (from_pack if a.cmd == 'pack' else from_outdir)(x, S)
