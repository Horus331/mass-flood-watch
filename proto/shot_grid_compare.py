"""Side-by-side picture of one street at one moment: a coarse run (deployed 20 m) vs a fine run (1 m with buildings + inlets).
Reporting only (work board card shot-20m-vs-1m, Mo 10 Dec 2026).  Runs on Turing, where the run folders are.

    python proto/shot_grid_compare.py --box W1 --storm aug2021 --coarse dm_aug2021_ref --fine fg_W1_1m_bi2 --out results/finegrid/W1_shot_20m_vs_1m.png

Moment: the snapshot hour of the fine run with the largest wetted area (>= 5 cm) inside the PREREG box; the coarse run is shown at the
same clock time (nearest snapshot).  Street: the closed segment (P >= 0.5, fine run) with the deepest road point inside the box, unless
--seg is given; window --half metres around its middle.  Water = snapshot depth (map classes 5 / 15 / 30 / 100 cm, the live map's blues);
buildings = outline of the fine run's raised-building mask; roads = District 3 segments, closed ones (P >= 0.5 at the storm peak, as
scored) in the map's closed colour.  Nothing is scored or tuned here.
"""
import os, sys, json, argparse, datetime as dt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra'))
CLASSES_CM = [5, 15, 30, 100]
BLUES = ['#9ecae1', '#6baed6', '#2171b5', '#08306b']   # live map 'light' palette (docs/site/viewer-next.js PAL.light.d), opaque here
CLOSED = '#E8590C'; ROAD = '#6b6b66'


def load_frames(od):
    p = os.path.join(od, 'frames_cm.npz')
    if not os.path.exists(p): raise SystemExit(f'no frames_cm.npz in {od}')
    F = np.load(p); return F['depth_cm'], np.asarray(F['hours'], float)


def meta(od): return json.load(open(os.path.join(od, 'meta.json')))


def t0(m):
    s = m.get('t0') or m.get('start')
    return dt.datetime.fromisoformat(s.replace('Z', '+00:00')) if s else None


def cell_window(m, shape, win):
    bx0, by0, bx1, by1 = m['box']; r = m['res_m']; ny, nx = shape; x0, y0, x1, y1 = win
    c0 = max(0, int(np.floor((x0 - bx0) / r))); c1 = min(nx, int(np.ceil((x1 - bx0) / r)))
    r0 = max(0, int(np.floor((by1 - y1) / r))); r1 = min(ny, int(np.ceil((by1 - y0) / r)))
    ext = (bx0 + c0 * r, bx0 + c1 * r, by1 - r1 * r, by1 - r0 * r)
    return slice(r0, r1), slice(c0, c1), ext


def label(name, m):
    r = f"{m['res_m']:g} m grid"
    if name.startswith('dm_') or name.endswith('_20m'): return f'Deployed model, {r}'
    if name.endswith(('_bi', '_bi2', '_bi3')): return f'{r} with buildings + street inlets'
    if '_bld' in name: return f'{r} with buildings (no inlets)'
    return f'{r}, bare ground (no buildings, no inlets)'


def closed_segments(sj):
    if not os.path.exists(sj): return set(), {}
    D = json.load(open(sj)); pd_ = dict(zip(D['inbox'], D['p_depth']))
    return {s for s, p in pd_.items() if p >= 0.5}, pd_


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--box', required=True); ap.add_argument('--storm', required=True)
    ap.add_argument('--coarse', required=True); ap.add_argument('--fine', required=True); ap.add_argument('--out', required=True)
    ap.add_argument('--seg', type=int); ap.add_argument('--half', type=float, default=250.0); ap.add_argument('--results', default='results')
    a = ap.parse_args()
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap, BoundaryNorm
    from pyproj import Transformer
    import impacts as IM
    from finegrid_dem import BOXES
    work = os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood'))
    od = {k: os.path.join(work, f'run_{a.storm}_proto_{n}', 'out') for k, n in (('c', a.coarse), ('f', a.fine))}
    M = {k: meta(v) for k, v in od.items()}; FR = {k: load_frames(v) for k, v in od.items()}
    x0, y0, x1, y1 = BOXES[a.box]
    # moment: fine-run snapshot with the largest wetted area (>= 5 cm) in the PREREG box
    DCf, hf = FR['f']; rs, cs, _ = cell_window(M['f'], DCf.shape[1:], (x0, y0, x1, y1))
    wet = (DCf[:, rs, cs] >= 5).sum(axis=(1, 2)); kf = int(np.argmax(wet))
    tf0, tc0 = t0(M['f']), t0(M['c']); DCc, hc = FR['c']
    off = (tf0 - tc0).total_seconds() / 3600 if (tf0 and tc0) else 0.0
    kc = int(np.argmin(np.abs(hc - (hf[kf] + off)))); when = (tf0 + dt.timedelta(hours=float(hf[kf]))) if tf0 else None
    # street
    S = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json')))
    clf, pdf = closed_segments(os.path.join(a.results, a.fine, 'seg.json')); clc, pdc = closed_segments(os.path.join(a.results, a.coarse, 'seg.json'))
    tr = Transformer.from_crs(4326, 26986, always_xy=True); geo = {}
    for sg, lon, lat in IM.decode_segments(S):
        X, Y = tr.transform(lon, lat)
        if (X.max() >= x0 - a.half) and (X.min() <= x1 + a.half) and (Y.max() >= y0 - a.half) and (Y.min() <= y1 + a.half): geo[sg] = (np.asarray(X), np.asarray(Y))
    seg = a.seg
    if seg is None:
        Hf = DCf.max(axis=0); best = (-1, None)
        for sg in clf:
            if sg not in geo: continue
            X, Y = geo[sg]; inb = (X >= x0) & (X <= x1) & (Y >= y0) & (Y <= y1)
            if not inb.any(): continue
            bx0, by0, bx1, by1 = M['f']['box']; r = M['f']['res_m']
            rr = np.clip(((by1 - Y[inb]) / r).astype(int), 0, Hf.shape[0] - 1); cc = np.clip(((X[inb] - bx0) / r).astype(int), 0, Hf.shape[1] - 1)
            d = float(Hf[rr, cc].max())
            if d > best[0]: best = (d, sg)
        seg = best[1]
    if seg is None: raise SystemExit('no closed segment in the box in the fine run; pass --seg')
    X, Y = geo[seg]; mx, my = float(np.median(X)), float(np.median(Y)); win = (mx - a.half, my - a.half * 0.75, mx + a.half, my + a.half * 0.75)
    cmap = ListedColormap(BLUES); norm = BoundaryNorm(CLASSES_CM + [10000], cmap.N)
    fig, ax = plt.subplots(1, 2, figsize=(14, 6.4), dpi=200, constrained_layout=True)
    Bm = None; bpath = os.path.join(od['f'], 'buildings.npy')
    if os.path.exists(bpath): Bm = np.load(bpath).astype(bool)
    Zf = IM.load_run(os.path.basename(od['f']), local=od['f'])['Z']
    for i, (k, DC, kk, title) in enumerate((('c', DCc, kc, label(a.coarse, M['c'])), ('f', DCf, kf, label(a.fine, M['f'])))):
        A = ax[i]; m = M[k]; rs, cs, ext = cell_window(m, DC.shape[1:], win)
        if Zf is not None:   # hillshade from the fine run's ground, same under both panels
            rz, cz, extz = cell_window(M['f'], Zf.shape, win); Z = Zf[rz, cz]
            gy, gx = np.gradient(Z, M['f']['res_m']); hs = 0.5 + 0.5 * (-gx * 0.7 + gy * 0.7) / np.sqrt(1 + gx ** 2 + gy ** 2)
            A.imshow(hs, extent=extz, cmap='gray', vmin=0, vmax=1.2, interpolation='bilinear')
        D = DC[kk][rs, cs].astype(float); D = np.ma.masked_less(D, CLASSES_CM[0])
        A.imshow(D, extent=ext, cmap=cmap, norm=norm, interpolation='nearest', alpha=0.88)
        if Bm is not None:
            rb, cb, extb = cell_window(M['f'], Bm.shape, win)
            A.contour(Bm[rb, cb].astype(float), levels=[0.5], colors='#3a3a3a', linewidths=0.5, extent=extb, origin='upper')
        cl = clc if k == 'c' else clf
        for sg, (sx, sy) in geo.items():
            if sx.max() < win[0] or sx.min() > win[2] or sy.max() < win[1] or sy.min() > win[3]: continue
            if sg in cl: A.plot(sx, sy, color='white', lw=4.2, solid_capstyle='round', zorder=4); A.plot(sx, sy, color=CLOSED, lw=2.6, solid_capstyle='round', zorder=5)
            else: A.plot(sx, sy, color=ROAD, lw=0.9, zorder=3)
        A.set_xlim(win[0], win[2]); A.set_ylim(win[1], win[3]); A.set_aspect('equal'); A.set_xticks([]); A.set_yticks([])
        A.set_title(title, fontsize=12, loc='left')
        sb = 100; A.plot([win[0] + 20, win[0] + 20 + sb], [win[1] + 20] * 2, color='k', lw=2.5); A.text(win[0] + 20 + sb / 2, win[1] + 30, '100 m', ha='center', fontsize=8)
    from matplotlib.patches import Patch
    from matplotlib.lines import Line2D
    h = [Patch(color=c, label=l) for c, l in zip(BLUES, ['5–15 cm', '15–30 cm', '30–100 cm', '≥ 100 cm'])]
    h += [Line2D([], [], color=CLOSED, lw=2.6, label='road closed (≥ 30 cm, model rule)'), Line2D([], [], color='#3a3a3a', lw=0.8, label='building outline')]
    fig.legend(handles=h, loc='lower center', ncol=6, frameon=False, fontsize=9, bbox_to_anchor=(0.5, -0.06))
    ws = when.strftime('%d %b %Y, %H:%M UTC') if when else f'{hf[kf]:.1f} h into the run'
    fig.suptitle(f'Worcester, the same street at the same moment ({ws})', fontsize=13, x=0.01, ha='left')
    os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True); fig.savefig(a.out, bbox_inches='tight', facecolor='white')
    info = dict(box=a.box, storm=a.storm, coarse=a.coarse, fine=a.fine, seg=int(seg), window=[round(v, 1) for v in win], fine_hour=float(hf[kf]),
                coarse_hour=float(hc[kc]), time_utc=when.isoformat() if when else None, closed_in_window=dict(
                    coarse=sorted(int(s) for s in clc if s in geo), fine=sorted(int(s) for s in clf if s in geo)))
    json.dump(info, open(os.path.splitext(a.out)[0] + '.json', 'w'), indent=1); print(json.dumps(info))


if __name__ == '__main__':
    main()
