"""Curbs step (a), docs/proto/curbs/LIDAR_CHECK.md: does the lidar ground grid already show the curb step?

    python proto/curbs_lidar.py run --grids DIR --out docs/proto/curbs     # DIR holds <box>_1m.npz and/or <box>_0p5m.npz
    python proto/curbs_lidar.py selftest

Each npz: z (rows north -> south), box (x0, y0, x1, y1, EPSG:26986), res_m. Data check only: nothing enters the model.
"""
import os, sys, json, gzip, argparse
import numpy as np

BOXES = {'L1': (176800, 918600, 178800, 920600), 'L2': (174000, 915500, 177000, 917500),
         'W1': (173000, 887200, 175000, 889200), 'M1': (196400, 898200, 198600, 900200)}
ROADS = 'docs/proto/curbs/road_inventory_d3.json.gz'
STEP_ALONG, END_GAP, OUT = 15.0, 12.0, 6.0
MIN_N, DIFF_MIN, S_MIN, SHARE_MIN = 30, 0.05, 0.10, 0.5


class Grid:
    def __init__(self, z, box, res):
        self.z, self.res = z, float(res); self.x0, self.y1 = float(box[0]), float(box[3])

    def at(self, x, y):
        c = np.floor((x - self.x0) / self.res).astype(int); r = np.floor((self.y1 - y) / self.res).astype(int)
        ok = (r >= 0) & (r < self.z.shape[0]) & (c >= 0) & (c < self.z.shape[1])
        out = np.full(np.shape(x), np.nan, np.float64); out[ok] = self.z[r[ok], c[ok]]; return out


def stations(part):
    """Points every STEP_ALONG m along a polyline, at least END_GAP m from its ends, with the unit tangent."""
    P = np.asarray(part, float)
    if len(P) < 2: return []
    seg = np.diff(P, axis=0); L = np.hypot(seg[:, 0], seg[:, 1]); cum = np.concatenate([[0], np.cumsum(L)]); tot = cum[-1]
    out = []
    for s in np.arange(END_GAP, tot - END_GAP + 1e-9, STEP_ALONG):
        i = min(np.searchsorted(cum, s, side='right') - 1, len(L) - 1)
        if L[i] <= 0: continue
        t = seg[i] / L[i]; out.append((P[i] + t * (s - cum[i]), t))
    return out


def side_stats(G, p, t, half, sign):
    """Step S and ridge H on one side (sign +1 = left of travel, -1 = right)."""
    n = np.array([-t[1], t[0]]) * sign; d = G.res / 2.0
    o = np.arange(max(half - 2.0, 0.5) - G.res, half + OUT + G.res, d)
    z = G.at(p[0] + n[0] * o, p[1] + n[1] * o)
    if np.isnan(z).mean() > 0.2: return None
    k = int(round(G.res / d)); win = (o >= half - 2.0) & (o <= half + 4.0)
    rise = np.full_like(z, np.nan); rise[k:-k] = z[2 * k:] - z[:-2 * k]
    S = np.nanmax(np.where(win, rise, np.nan))
    road = z[(o >= half - 2.0) & (o <= half - 0.5)]
    H = np.nanmax(np.where(win & (o >= half - 0.5), z, np.nan)) - np.nanmedian(road) if np.isfinite(road).any() else np.nan
    return (float(S), float(H)) if np.isfinite(S) and np.isfinite(H) else None


def measure(G, feats, box):
    x0, y0, x1, y1 = box; res = {}
    for f in feats:
        a = f['a']; cl = a.get('Curb'); w = a.get('Surface_Wd') or 0
        if cl is None or w <= 0: continue
        half = w * 0.3048 / 2
        for part in f['p']:
            for p, t in stations(part):
                if not (x0 + 20 <= p[0] <= x1 - 20 and y0 + 20 <= p[1] <= y1 - 20): continue
                for sg in (1, -1):
                    v = side_stats(G, p, t, half, sg)
                    if v: res.setdefault(int(cl), []).append(v)
    return res


def summ(v):
    if not v: return dict(n=0)
    A = np.array(v); S, H = A[:, 0], A[:, 1]
    q = lambda x, p: round(float(np.percentile(x, p)), 3)
    return dict(n=len(v), S_med=q(S, 50), S_p25=q(S, 25), S_p75=q(S, 75), share_S_ge_010=round(float((S >= S_MIN).mean()), 3),
                H_med=q(H, 50), H_p25=q(H, 25), H_p75=q(H, 75), share_H_ge_010=round(float((H >= S_MIN).mean()), 3))


def verdict(per_box):
    ok, used = 0, []
    for b, cls in per_box.items():
        c3, c0 = cls.get('3', {}), cls.get('0', {})
        if c3.get('n', 0) < MIN_N or c0.get('n', 0) < MIN_N: continue
        p = (c3['S_med'] - c0['S_med'] >= DIFF_MIN) and (c3['share_S_ge_010'] >= SHARE_MIN)
        used.append(dict(box=b, diff=round(c3['S_med'] - c0['S_med'], 3), share=c3['share_S_ge_010'], pass_=p)); ok += p
    return dict(boxes_used=used, boxes_pass=ok, shows_curbs=bool(ok >= 2) if len(used) >= 2 else None)


def cmd_run(a):
    d = json.load(gzip.open(ROADS)); feats = d['features']; out = dict(rule=dict(min_n=MIN_N, diff_min=DIFF_MIN, s_min=S_MIN, share_min=SHARE_MIN),
                                                                     roads=ROADS, layer=d.get('layer'), grids={})
    for tag in ('0p5m', '1m'):
        per = {}
        for b, box in BOXES.items():
            f = os.path.join(a.grids, f'{b}_{tag}.npz')
            if not os.path.exists(f): print('missing', f, flush=True); continue
            Z = np.load(f); G = Grid(Z['z'], Z['box'], float(Z['res_m']))
            inb = [ft for ft in feats if any(box[0] <= x <= box[2] and box[1] <= y <= box[3] for pt in ft['p'] for x, y in pt)]
            r = measure(G, inb, box); per[b] = {str(k): summ(v) for k, v in sorted(r.items())}
            print(tag, b, json.dumps(per[b]), flush=True)
        if per: out['grids'][tag] = dict(boxes=per, verdict=verdict(per))
        if per: print(tag, 'verdict', out['grids'][tag]['verdict'], flush=True)
    os.makedirs(a.out, exist_ok=True); json.dump(out, open(os.path.join(a.out, 'lidar_check.json'), 'w'), indent=1)


def cmd_burnstats(a):
    """What LF_CURBS would raise on each box's 1 m grid (sim/colab/lf_curbs.py; no channel or notch mask here, so an upper bound)."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sim', 'colab')); import lf_curbs
    roads = lf_curbs.load(ROADS); out = {}
    for b in BOXES:
        f = os.path.join(a.grids, f'{b}_1m.npz')
        if not os.path.exists(f): continue
        Z = np.load(f); z = Z['z'].astype(np.float32); z = np.where(np.isfinite(z), z, np.nanmin(z))
        _, M, info = lf_curbs.burn(z, roads, tuple(float(v) for v in Z['box']), float(Z['res_m']), np.zeros(z.shape, bool))
        out[b] = info; print(b, info, flush=True)
    os.makedirs(a.out, exist_ok=True); json.dump(out, open(os.path.join(a.out, 'burn_stats.json'), 'w'), indent=1)


def selftest():
    """Synthetic street: 10 m wide road, 0.15 m curb at the edge on one street, none on the other."""
    res = 0.5; n = 200; x = (np.arange(n) + 0.5) * res
    Zc = np.where(np.abs(x - 50) > 5, 0.15, 0.0)[None, :].repeat(n, 0).astype(np.float32)
    Zn = np.where(np.abs(x - 50) > 5, -0.02 * (np.abs(x - 50) - 5), 0.0)[None, :].repeat(n, 0).astype(np.float32)
    box = (0, 0, 100, 100); feat = lambda c: dict(a=dict(Curb=c, Surface_Wd=10 / 0.3048), p=[[[50, 2], [50, 98]]])
    rc = measure(Grid(Zc, box, res), [feat(3)], box)[3]; rn = measure(Grid(Zn, box, res), [feat(0)], box)[0]
    sc, sn = summ(rc), summ(rn)
    assert abs(sc['S_med'] - 0.15) < 1e-6 and abs(sc['H_med'] - 0.15) < 1e-6, sc
    assert sn['S_med'] < 0.01 and sn['H_med'] <= 0.0, sn
    v = verdict({'A': {'3': dict(sc, n=40), '0': dict(sn, n=40)}, 'B': {'3': dict(sc, n=40), '0': dict(sn, n=40)}})
    assert v['shows_curbs'] is True, v
    return [f"curb street S {sc['S_med']} H {sc['H_med']} m; no-curb street S {sn['S_med']} H {sn['H_med']} m; verdict ok"]


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd')
    r = sp.add_parser('run'); r.add_argument('--grids', required=True); r.add_argument('--out', default='docs/proto/curbs')
    k = sp.add_parser('burnstats'); k.add_argument('--grids', required=True); k.add_argument('--out', default='docs/proto/curbs')
    sp.add_parser('selftest'); a = ap.parse_args()
    if a.cmd == 'run': cmd_run(a)
    elif a.cmd == 'burnstats': cmd_burnstats(a)
    else: print(selftest())
