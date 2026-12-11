"""Close-up replay of one fine-grid run: frames, a short video (MP4 and GIF) and a few high-resolution stills of water collecting between
buildings and streets closing.  Reporting only, nothing scored or tuned (work board card replay-1m-preview, Mo 11 Dec 2026).  Runs on
Turing, where the run folders are.

    python proto/replay_fine.py --box L1 --storm sep2023 --run fg_L1_1m_bld3 --out results/replay_L1

Drawn from the run's own output only: ground = hillshade of the run's DEM (z.npy); water = the 30-min snapshot depths (frames_cm.npz) in
the live map's classes (5 / 15 / 30 / 100 cm, light palette); buildings = outline of the raised-building mask (buildings.npy); roads =
District 3 segments from the run's segments.geojson, drawn in the closed colour in every snapshot where the segment's own series
(property d, cm, the closure rule's second-deepest road point above the start-up snapshot) is >= 30 cm; clock in local time; 100 m bar.
Spot: the window (--w x --h metres) holding the most segments that close at some time, centred on one of them, unless --center x,y
(EPSG:26986) is given.  Stills: first snapshot with water on a road, first closure, most closures, halfway down, last snapshot shown.
"""
import os, sys, json, argparse, datetime as dt, subprocess, shutil
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'sim', 'infra'))
CLASSES_CM = [5, 15, 30, 100]
BLUES = ['#9ecae1', '#6baed6', '#2171b5', '#08306b']   # live map light palette (docs/site/viewer-next.js PAL.light.d)
CLOSED = '#E8590C'; ROAD = '#5f5f5a'; PLACE = dict(L1='Leominster, downtown', L2='Leominster, Wachusett Street', W1='Worcester', M1='Marlborough')


def window_cells(m, shape, win):
    bx0, by0, bx1, by1 = m['box']; r = m['res_m']; ny, nx = shape; x0, y0, x1, y1 = win
    c0 = max(0, int(np.floor((x0 - bx0) / r))); c1 = min(nx, int(np.ceil((x1 - bx0) / r)))
    r0 = max(0, int(np.floor((by1 - y1) / r))); r1 = min(ny, int(np.ceil((by1 - y0) / r)))
    return slice(r0, r1), slice(c0, c1), (bx0 + c0 * r, bx0 + c1 * r, by1 - r1 * r, by1 - r0 * r)


def load_segments(path):
    """{segment: (list of (X, Y) arrays in EPSG:26986, depth series cm, road name)} from a prototype segments.geojson."""
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); out = {}
    for f in json.load(open(path))['features']:
        p = f['properties']; g = f.get('geometry') or {}; c = g.get('coordinates') or []
        parts = c if g.get('type') == 'MultiLineString' else [c]
        xy = []
        for pt in parts:
            if len(pt) < 2: continue
            a = np.asarray(pt, float); X, Y = tr.transform(a[:, 0], a[:, 1]); xy.append((np.asarray(X), np.asarray(Y)))
        if xy: out[int(p['segment'])] = (xy, list(p.get('d') or []), p.get('road') or '')
    return out


def pick_window(segs, nf, box, w, h, center=None):
    if center: cx, cy = center
    else:
        ever = {s: v for s, v in segs.items() if v[1] and max(v[1]) >= 30}
        mids = {s: (float(np.median(np.concatenate([x for x, _ in v[0]]))), float(np.median(np.concatenate([y for _, y in v[0]])))) for s, v in ever.items()}
        x0, y0, x1, y1 = box; best = (-1, None)
        for s, (mx, my) in mids.items():
            if not (x0 + w / 2 <= mx <= x1 - w / 2 and y0 + h / 2 <= my <= y1 - h / 2):     # keep the whole window inside the run box
                mx = min(max(mx, x0 + w / 2), x1 - w / 2); my = min(max(my, y0 + h / 2), y1 - h / 2)
            n = sum(1 for (ax, ay) in mids.values() if abs(ax - mx) <= w / 2 and abs(ay - my) <= h / 2)
            if n > best[0]: best = (n, (mx, my))
        if best[1] is None: raise SystemExit('no segment closes in this run; pass --center')
        cx, cy = best[1]
    return (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--box', required=True); ap.add_argument('--storm', required=True); ap.add_argument('--run', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--w', type=float, default=480.0); ap.add_argument('--h', type=float, default=340.0)
    ap.add_argument('--center'); ap.add_argument('--fps', type=float, default=1.5); ap.add_argument('--results', default='results')
    ap.add_argument('--tz', default='America/New_York')
    a = ap.parse_args()
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap, BoundaryNorm
    from matplotlib.patches import Patch
    from matplotlib.lines import Line2D
    from zoneinfo import ZoneInfo
    work = os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood'))
    od = os.path.join(work, f'run_{a.storm}_proto_{a.run}', 'out')
    m = json.load(open(os.path.join(od, 'meta.json'))); F = np.load(os.path.join(od, 'frames_cm.npz'))
    DC, hours = F['depth_cm'], np.asarray(F['hours'], float)
    t0s = m.get('t0') or m.get('start'); t0 = dt.datetime.fromisoformat(t0s.replace('Z', '+00:00')) if t0s else None
    sp = os.path.join(a.results, a.run, 'segments.geojson')
    if not os.path.exists(sp): raise SystemExit(f'no {sp} (prototype output of the run)')
    segs = load_segments(sp); nf = len(DC)
    box = m['box']; center = tuple(float(v) for v in a.center.split(',')) if a.center else None
    win = pick_window(segs, nf, box, a.w, a.h, center)
    rs, cs, ext = window_cells(m, DC.shape[1:], win)
    Z = np.load(os.path.join(od, 'z.npy')) if os.path.exists(os.path.join(od, 'z.npy')) else None
    hs = None
    if Z is not None:
        Zw = np.nan_to_num(Z[rs, cs].astype(float)); gy, gx = np.gradient(Zw, m['res_m'])
        hs = 0.55 + 0.45 * (-gx * 0.7 + gy * 0.7) / np.sqrt(1 + gx ** 2 + gy ** 2)
    Bm = np.load(os.path.join(od, 'buildings.npy')).astype(bool)[rs, cs] if os.path.exists(os.path.join(od, 'buildings.npy')) else None
    inwin = {s: v for s, v in segs.items() if any((x.max() >= win[0]) & (x.min() <= win[2]) & (y.max() >= win[1]) & (y.min() <= win[3]) for x, y in v[0])}
    closed_k = [sorted(s for s, v in inwin.items() if len(v[1]) > k and v[1][k] >= 30) for k in range(nf)]
    ncl = np.array([len(c) for c in closed_k])
    wet_road = np.array([sum(1 for v in inwin.values() if len(v[1]) > k and v[1][k] >= 5) for k in range(nf)])
    # frames shown: from 2 snapshots before the first road water to 2 after the last closure in the window (whole run if nothing closes)
    k_first = int(np.argmax(wet_road > 0)) if wet_road.any() else 0
    k_last = int(np.max(np.nonzero(ncl)[0])) if ncl.any() else nf - 1
    ks = list(range(max(0, k_first - 2), min(nf, k_last + 3)))
    kpk = int(np.argmax(ncl)); k_close = int(np.argmax(ncl > 0)) if ncl.any() else kpk
    k_half = next((k for k in range(kpk, nf) if ncl[k] <= ncl[kpk] / 2), ks[-1])
    stills = sorted(set([max(ks[0], k_first), k_close, kpk, k_half, ks[-1]]))
    cmap = ListedColormap(BLUES); norm = BoundaryNorm(CLASSES_CM + [100000], cmap.N)
    fdir = os.path.join(a.out, 'frames'); os.makedirs(fdir, exist_ok=True)
    tz = ZoneInfo(a.tz)

    def draw(k, path, dpi):
        fig, ax = plt.subplots(figsize=(9.6, 9.6 * a.h / a.w + 0.9), dpi=dpi)
        fig.subplots_adjust(0.01, 0.09, 0.99, 0.93)
        if hs is not None: ax.imshow(hs, extent=ext, cmap='gray', vmin=0, vmax=1.15, interpolation='bilinear')
        D = np.ma.masked_less(DC[k][rs, cs].astype(float), CLASSES_CM[0])
        ax.imshow(D, extent=ext, cmap=cmap, norm=norm, interpolation='nearest', alpha=0.9)
        if Bm is not None and Bm.any():
            ax.imshow(np.ma.masked_where(~Bm, Bm.astype(float)), extent=ext, cmap=ListedColormap(['#d8d2c8']), interpolation='nearest', zorder=2)
            ax.contour(Bm.astype(float), levels=[0.5], colors='#2e2e2e', linewidths=0.55, extent=ext, origin='upper')
        cl = set(closed_k[k])
        for s, (xy, d, _) in inwin.items():
            for x, y in xy:
                if s in cl: ax.plot(x, y, color='white', lw=5, solid_capstyle='round', zorder=4); ax.plot(x, y, color=CLOSED, lw=3.2, solid_capstyle='round', zorder=5)
                else: ax.plot(x, y, color=ROAD, lw=1.1, zorder=3)
        ax.set_xlim(win[0], win[2]); ax.set_ylim(win[1], win[3]); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
        x0_, y0_ = win[0] + 15, win[1] + 15
        ax.plot([x0_, x0_ + 100], [y0_, y0_], color='k', lw=3, zorder=6, solid_capstyle='butt')
        ax.text(x0_ + 50, y0_ + 9, '100 m', ha='center', fontsize=9, zorder=6, bbox=dict(fc='white', ec='none', alpha=0.7, pad=1))
        when = (t0 + dt.timedelta(hours=float(hours[k]))).astimezone(tz) if t0 else None
        clock = when.strftime('%a %d %b %Y, %I:%M %p').replace(' 0', ' ') if when else f'{hours[k]:.1f} h'
        fig.text(0.01, 0.955, f"{PLACE.get(a.box, a.box)} · {clock}", fontsize=14, weight='bold')
        fig.text(0.99, 0.955, f"{len(cl)} road segment{'s' if len(cl) != 1 else ''} closed", fontsize=12, ha='right', color=CLOSED if cl else '#444')
        hd = [Patch(color=c, label=l) for c, l in zip(BLUES, ['5–15 cm', '15–30 cm', '30–100 cm', '≥ 1 m'])]
        hd += [Line2D([], [], color=CLOSED, lw=3.2, label='road closed (≥ 30 cm)'), Line2D([], [], color='#2e2e2e', lw=0.8, label='building')]
        fig.legend(handles=hd, loc='lower center', ncol=6, frameon=False, fontsize=9, bbox_to_anchor=(0.5, 0.005))
        fig.text(0.5, 0.055, f"Model output, {m['res_m']:g} m grid with buildings · water depth every 30 min", ha='center', fontsize=8.5, color='#555')
        fig.savefig(path, facecolor='white'); plt.close(fig)

    names = []
    for i, k in enumerate(ks):
        p = os.path.join(fdir, f'f{i:03d}.png'); draw(k, p, 110); names.append(p)
    sdir = os.path.join(a.out, 'stills'); os.makedirs(sdir, exist_ok=True); still_files = []
    for k in stills:
        p = os.path.join(sdir, f'still_{hours[k]:05.1f}h.png'); draw(k, p, 300); still_files.append(os.path.basename(p))
    from PIL import Image
    ims = [Image.open(p).convert('RGB') for p in names]
    gif = os.path.join(a.out, 'replay.gif')
    small = [im.resize((im.width * 2 // 3, im.height * 2 // 3), Image.LANCZOS).quantize(colors=128) for im in ims]
    small[0].save(gif, save_all=True, append_images=small[1:], duration=int(1000 / a.fps), loop=0)
    mp4 = os.path.join(a.out, 'replay.mp4'); ff = shutil.which('ffmpeg')
    if not ff:
        try:
            import imageio_ffmpeg; ff = imageio_ffmpeg.get_ffmpeg_exe()
        except Exception: ff = None
    if ff:
        subprocess.run([ff, '-y', '-loglevel', 'error', '-framerate', str(a.fps), '-i', os.path.join(fdir, 'f%03d.png'), '-vf', 'pad=ceil(iw/2)*2:ceil(ih/2)*2',
                        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-r', '30', mp4], check=False)
    info = dict(box=a.box, storm=a.storm, run=a.run, res_m=m['res_m'], window_epsg26986=[round(v, 1) for v in win], frames_hours=[float(hours[k]) for k in ks],
                closed_per_frame=[int(ncl[k]) for k in ks], stills=still_files, still_hours=[float(hours[k]) for k in stills], fps=a.fps,
                mp4=os.path.exists(mp4), segments_closed_ever=sorted({s for c in closed_k for s in c}),
                roads_closed_ever=sorted({inwin[s][2] for c in closed_k for s in c if inwin[s][2]}),
                note='reporting only; real model output; not on the live site')
    json.dump(info, open(os.path.join(a.out, 'replay.json'), 'w'), indent=1); print(json.dumps({k: v for k, v in info.items() if k != 'frames_hours'}))


if __name__ == '__main__':
    main()
