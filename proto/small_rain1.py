"""SMALL_RAIN1 (docs/agent/BACKLOG.md, marks fixed 29 Dec 16:51Z; method fixed 30 Dec before any value is read): in the open-storm runs that
already exist (open_base_v1, LISFLOOD-FP at the deployed settings, 20 km boxes), how many roads at the red line closed on little rain?

    python proto/small_rain1.py turing small_rain1   (Turing, proto/turing/site_readout.slurm SCRIPT=small_rain1) -> results/small_rain1/
    python proto/small_rain1.py selftest

Closed road (stand-in for the red line, P >= 0.5): a segment whose highest non-water road point (sim/infra/impacts.road_points) reaches
30 cm in hmax.  Crossing hour t30 = earliest timing.npz tarr30 over its points.  The runs keep only storm totals of rain per cell
(rainstats.npz), not hourly grids, so two counts:
  sure     local storm total (highest over the segment's points at 30 cm or more) under 15 mm: certainly under 15 mm before t30
  estimate total x the share of the box-mean rain fallen by t30 (rainstats hourly_mean)
Stays closed: depth 30 cm or more at any of its points in the frame nearest 12 h after the last hour with box-mean rain 0.1 mm or more
(n/a when the run ends earlier).  Ordinary storms (the rebuild's definition) reported beside: box rain 35 mm or less at the 90th percentile
and peak hour 10 mm/h or less.  Worcester apart.
Decision (BACKLOG marks): share = small-rain closed roads / closed roads, pooled over storms.  sure >= 5 %: 5 % or more (list them, test
a fix by the 3 % rate).  estimate < 5 %: under 5 %, leave it.  Otherwise inconclusive: exact hourly rain needed.
Storms: open_base_v1 tasks only (never the sealed 23, the PROTOCOL-locked five, or the 24 / 28 Dec storms).
"""
import glob, json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOCKED = {'aug2015', 'aug2018', 'aug2020', 'jul2018', 'oct2016'}


def seg_stats(seg, r, c, hmax, tarr, total, wm, frame=None):
    """per segment: max depth, earliest t30, max total rain, depth in one frame (all over non-water points)"""
    ok = ~wm[r, c]; seg, r, c = seg[ok], r[ok], c[ok]; out = {}
    if not len(seg): return out
    order = np.argsort(seg, kind='stable'); seg, r, c = seg[order], r[order], c[order]
    cut = np.flatnonzero(np.diff(seg)) + 1
    for s_, rr, cc in zip(np.split(seg, cut), np.split(r, cut), np.split(c, cut)):
        h = hmax[rr, cc]
        if h.max() < 0.30: continue
        t = tarr[rr, cc]; t = t[np.isfinite(t)]
        out[int(s_[0])] = dict(depth_m=float(h.max()), t30_h=float(t.min()) if len(t) else None, total_mm=float(total[rr, cc][h >= 0.30].max()),
                               frame_m=None if frame is None else float(frame[rr, cc].max()))
    return out


def classify(st, hourly_mean):
    cum = np.cumsum(hourly_mean); tot = cum[-1] if len(cum) and cum[-1] > 0 else 1.0
    for v in st.values():
        f = 1.0 if v['t30_h'] is None else float(cum[min(len(cum) - 1, max(0, int(np.ceil(v['t30_h'])) - 1))] / tot) if v['t30_h'] > 0 else 0.0
        v['est_mm'] = v['total_mm'] * f; v['sure'] = v['total_mm'] < 15.0; v['est'] = v['est_mm'] < 15.0
    return st


def decide(n_closed, n_sure, n_est):
    if not n_closed: return 'no closed roads'
    if n_sure / n_closed >= 0.05: return '5 % or more'
    if n_est / n_closed < 0.05: return 'under 5 %'
    return 'inconclusive'


def turing(name):
    sys.path.insert(0, os.path.join(ROOT, 'sim')); from infra import impacts as IM
    S = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); town = S['props']['town']; road = S['props']['road']
    P = json.load(open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'open_base_v1.json'))); root = os.path.join(os.environ['LF_WORK'], P['results_root'])
    rows, storms, R = [], [], os.path.join('results', name); os.makedirs(R, exist_ok=True)
    for t in P['tasks']:
        if t['storm'] in LOCKED: continue
        out = os.path.join(root, f"work_{t['name']}", f"run_{t['storm']}_proto_{t['name']}", 'out')
        need = ['meta.json', 'hmax.npy', 'timing.npz', 'rainstats.npz', 'watermask.npy']
        if not all(os.path.exists(os.path.join(out, f)) for f in need): storms.append(dict(storm=t['storm'], skip='no kept run')); continue
        meta = json.load(open(os.path.join(out, 'meta.json'))); H = np.load(os.path.join(out, 'hmax.npy')); T = np.load(os.path.join(out, 'timing.npz'))
        RS = np.load(os.path.join(out, 'rainstats.npz')); WM = np.load(os.path.join(out, 'watermask.npy')).astype(bool)
        hm = RS['hourly_mean']; wet = np.flatnonzero(hm >= 0.1); dry_end = int(wet[-1]) + 1 if len(wet) else 0
        fr = None; fpath = os.path.join(out, 'frames_cm.npz')
        if os.path.exists(fpath):
            F = np.load(fpath); hrs = F['hours']; tgt = dry_end + 12
            if len(hrs) and hrs[-1] >= tgt - 0.25: fr = F['depth_cm'][int(np.argmin(np.abs(hrs - tgt)))].astype(np.float32) / 100.0
        Pt = IM.road_points(S, meta); r = Pt['r'].astype(int); c = Pt['c'].astype(int); ny, nx = H.shape
        ok = (r >= 0) & (r < ny) & (c >= 0) & (c < nx)
        st = classify(seg_stats(Pt['seg'][ok].astype(int), r[ok], c[ok], H, T['tarr30'], RS['total'], WM, fr), hm)
        p90 = float(np.percentile(RS['total'], 90)); pk = float(RS['hourly_max'].max()) if 'hourly_max' in RS else None
        ordinary = p90 <= 35.0 and (pk is None or pk <= 10.0)
        storms.append(dict(storm=t['storm'], closed=len(st), sure=sum(v['sure'] for v in st.values()), est=sum(v['est'] for v in st.values()),
                           box_p90_mm=round(p90, 1), peak_hour_max_mm=None if pk is None else round(pk, 1), ordinary=ordinary,
                           dry_frame=fr is not None))
        for s_, v in st.items():
            rows.append(dict(storm=t['storm'], seg=s_, road=road[s_], town=town[s_], ordinary=ordinary, **{k: (round(x, 2) if isinstance(x, float) else x) for k, x in v.items()}))
    def pool(rs):
        n = len(rs); a = sum(x['sure'] for x in rs); b = sum(x['est'] for x in rs)
        kept = [x for x in rs if x['est'] and x['frame_m'] is not None]
        return dict(closed=n, sure=a, est=b, sure_pct=round(100 * a / n, 1) if n else None, est_pct=round(100 * b / n, 1) if n else None,
                    decision=decide(n, a, b), est_with_dry_frame=len(kept), est_still_closed_12h_dry=sum(x['frame_m'] >= 0.30 for x in kept))
    wor = [x for x in rows if (x['town'] or '').upper() == 'WORCESTER']
    res = dict(rule='SMALL_RAIN1 (BACKLOG 29 Dec 16:51Z; method in proto/small_rain1.py)', all=pool(rows), ordinary_storms=pool([x for x in rows if x['ordinary']]),
               worcester=pool(wor), outside_worcester=pool([x for x in rows if x not in wor]), storms=storms,
               small_rain_roads=sorted([x for x in rows if x['est']], key=lambda x: x['est_mm'])[:300])
    json.dump(res, open(os.path.join(R, 'small_rain1.json'), 'w'), indent=1)
    L = ['# SMALL_RAIN1: roads closed on little rain (open storms, deployed model)', '',
         f"All: {res['all']}", f"Ordinary storms: {res['ordinary_storms']}", f"Worcester: {res['worcester']}", f"Outside Worcester: {res['outside_worcester']}", '',
         '| storm | closed | sure | estimate | box p90 mm | peak hour mm | ordinary |', '|---|---|---|---|---|---|---|']
    L += [f"| {s['storm']} | {s.get('closed', s.get('skip'))} | {s.get('sure', '')} | {s.get('est', '')} | {s.get('box_p90_mm', '')} | {s.get('peak_hour_max_mm', '')} | {s.get('ordinary', '')} |" for s in storms]
    open(os.path.join(R, 'small_rain1.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:8]))


def turing2(name):
    """SMALL_RAIN1 rerun (30 Dec, after PRERAIN_PEAK1): closed roads = deployed closure depth 30 cm or more in the PROTO_RC_PEAK=after_onset
    re-post (segpd.json of open_base_v1_rcpeak), so only water that came after the rain onset counts.  Crossing hour = first 30-min frame at
    or after the onset frame (the prototype's rule: box-mean rain since the start first reaches 1 mm, not before 0.5 h) where the road's
    highest non-water point stands 30 cm above its onset depth.  Rain: local storm total at those points (sure) and total x box-mean share by
    the crossing hour (estimate), as in v1.  Same decision rule."""
    sys.path.insert(0, os.path.join(ROOT, 'sim')); from infra import impacts as IM
    S = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); town = S['props']['town']; road = S['props']['road']
    P = json.load(open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'open_base_v1.json'))); root = os.path.join(os.environ['LF_WORK'], P['results_root'])
    rc = os.path.join(os.environ['LF_WORK'], 'open_base_v1_rcpeak'); rows, storms, R = [], [], os.path.join('results', name); os.makedirs(R, exist_ok=True)
    for t in P['tasks']:
        if t['storm'] in LOCKED: continue
        out = os.path.join(root, f"work_{t['name']}", f"run_{t['storm']}_proto_{t['name']}", 'out'); sp = os.path.join(rc, t['name'], 'segpd.json')
        need = [os.path.join(out, f) for f in ('meta.json', 'frames_cm.npz', 'rainstats.npz', 'watermask.npy')] + [sp]
        if not all(os.path.exists(f) for f in need): storms.append(dict(storm=t['storm'], skip='no kept run or no re-post')); continue
        g = json.load(open(sp)); closed = {int(s_) for s_, d_ in zip(g['segment'], g['depth']) if d_ >= 0.30}
        meta = json.load(open(os.path.join(out, 'meta.json'))); F = np.load(os.path.join(out, 'frames_cm.npz')); DC = F['depth_cm']; hrs = np.asarray(F['hours'], float)
        RS = np.load(os.path.join(out, 'rainstats.npz')); WM = np.load(os.path.join(out, 'watermask.npy')).astype(bool); hm = np.asarray(RS['hourly_mean'], float)
        k_ = np.nonzero(np.cumsum(np.nan_to_num(hm)) >= 1.0)[0]; h_on = max(0.5, float(k_[0])) if len(k_) else float('inf')
        j = np.nonzero(hrs >= h_on - 1e-6)[0]; k0 = int(j[0]) if len(j) else len(hrs) - 1
        cum = np.cumsum(hm); tot_all = cum[-1] if len(cum) and cum[-1] > 0 else 1.0
        p90 = float(np.percentile(RS['total'], 90)); pk = float(RS['hourly_max'].max()) if 'hourly_max' in RS else None
        ordinary = p90 <= 35.0 and (pk is None or pk <= 10.0)
        n_ = 0
        if closed:
            Pt = IM.road_points(S, meta); r = Pt['r'].astype(int); c = Pt['c'].astype(int); ny, nx = WM.shape
            ok = (r >= 0) & (r < ny) & (c >= 0) & (c < nx); ok[ok] &= ~WM[r[ok], c[ok]]; sg = Pt['seg'].astype(int)
            for s_ in closed:
                m = ok & (sg == s_)
                if not m.any(): continue
                rr, cc = r[m], c[m]; base = DC[k0][rr, cc].astype(np.float32); kk = None
                for k in range(k0, len(DC)):
                    if (DC[k][rr, cc].astype(np.float32) - base).max() >= 30: kk = k; break
                if kk is None: continue
                at = (DC[kk][rr, cc].astype(np.float32) - base) >= 30; tot = float(RS['total'][rr, cc][at].max()); t30 = float(hrs[kk])
                f = float(cum[min(len(cum) - 1, max(0, int(np.ceil(t30)) - 1))] / tot_all) if t30 > 0 else 0.0
                rows.append(dict(storm=t['storm'], seg=s_, road=road[s_], town=town[s_], ordinary=ordinary, t30_h=round(t30, 2), onset_h=round(float(hrs[k0]), 2),
                                 total_mm=round(tot, 1), est_mm=round(tot * f, 1), sure=tot < 15.0, est=tot * f < 15.0)); n_ += 1
        storms.append(dict(storm=t['storm'], closed=len(closed), crossed_after_onset=n_, box_p90_mm=round(p90, 1), peak_hour_max_mm=None if pk is None else round(pk, 1), ordinary=ordinary))
    def pool(rs):
        n = len(rs); a = sum(x['sure'] for x in rs); b = sum(x['est'] for x in rs)
        return dict(closed=n, sure=a, est=b, sure_pct=round(100 * a / n, 1) if n else None, est_pct=round(100 * b / n, 1) if n else None, decision=decide(n, a, b))
    wor = [x for x in rows if (x['town'] or '').upper() == 'WORCESTER']
    res = dict(rule='SMALL_RAIN1 rerun on the deployed depth, crossings after the onset only (proto/small_rain1.py turing2)', all=pool(rows),
               ordinary_storms=pool([x for x in rows if x['ordinary']]), worcester=pool(wor), outside_worcester=pool([x for x in rows if x not in wor]),
               storms=storms, roads=sorted(rows, key=lambda x: x['est_mm']))
    json.dump(res, open(os.path.join(R, 'small_rain1.json'), 'w'), indent=1)
    L = ['# SMALL_RAIN1 rerun: deployed depth, crossings after the rain onset (open storms)', '', f"All: {res['all']}", f"Ordinary storms: {res['ordinary_storms']}",
         f"Worcester: {res['worcester']}", f"Outside Worcester: {res['outside_worcester']}", '', '| road | town | storm | crossing h | onset h | local total mm | estimate mm |', '|---|---|---|---|---|---|---|']
    L += [f"| {x['road']} | {x['town']} | {x['storm']} | {x['t30_h']} | {x['onset_h']} | {x['total_mm']} | {x['est_mm']} |" for x in res['roads'][:40]]
    open(os.path.join(R, 'small_rain1.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:7]))


def selftest():
    H = np.zeros((4, 4), np.float32); H[1, 1] = 0.5; H[2, 2] = 0.2; H[3, 3] = 0.9
    T = np.full((4, 4), np.nan, np.float32); T[1, 1] = 3.0; T[3, 3] = 10.0
    tot = np.full((4, 4), 40.0, np.float32); tot[1, 1] = 12.0; WM = np.zeros((4, 4), bool); WM[3, 3] = True
    st = seg_stats(np.array([0, 0, 1, 2]), np.array([1, 0, 2, 3]), np.array([1, 0, 2, 3]), H, T, tot, WM, frame=H)
    assert set(st) == {0} and st[0]['t30_h'] == 3.0 and st[0]['total_mm'] == 12.0, st          # seg 1 under 30 cm; seg 2 on water
    st = classify(st, np.array([1.0, 1.0, 2.0, 4.0, 2.0]))
    assert st[0]['sure'] and abs(st[0]['est_mm'] - 12.0 * 4 / 10) < 1e-6
    assert decide(100, 5, 9) == '5 % or more' and decide(100, 1, 4) == 'under 5 %' and decide(100, 1, 7) == 'inconclusive'
    print('selftest ok')


if __name__ == '__main__':
    a = sys.argv[1:] or ['selftest']
    if a[0] == 'turing': (turing2 if (a[1] if len(a) > 1 else '') == 'small_rain2' else turing)(a[1] if len(a) > 1 else 'small_rain1')
    else: selftest()
