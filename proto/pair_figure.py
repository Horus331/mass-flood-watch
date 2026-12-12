"""Dec 15 pair figure (work board replay-1m-preview, Mo 11 Dec 17:51 ET): one window, one moment, one renderer, two runs.
(A) deployed 20 m run, closed road drawn as the WHOLE segment (the live rule today); (B) 1 m run with buildings, closed road drawn only
on the FLOODED STRETCH (contiguous road points every 0.5 m with storm-added depth >= 30 cm; gaps shorter than 20 m joined).
Reporting only; real model output; nothing live.

    python proto/pair_figure.py --a docs/proto/turing/winexport_L1_pair/leominster_sep2023_t2.npz \
        --b docs/proto/turing/winexport_L1_pair/fg_L1_1m_bld3.npz --a-roads docs/site/data/leominster_sep2023/roads.json --a-frame 82 \
        --aerial docs/proto/figs/aerial_L1_pair --out docs/proto/figs/pair_L1_1850
"""
import os, json, argparse, datetime as dt
import numpy as np
from zoneinfo import ZoneInfo
from pyproj import Transformer

CLASSES_CM = [5, 15, 30, 100]; BLUES = ['#9ecae1', '#6baed6', '#2171b5', '#08306b']; CLOSED = '#E8590C'; ROAD = '#f2f2ee'
TR = Transformer.from_crs(4326, 26986, always_xy=True)


def lines_xy(g):
    c = g.get('coordinates') or []; parts = c if g.get('type') == 'MultiLineString' else [c]; out = []
    for pt in parts:
        if len(pt) >= 2:
            a = np.asarray(pt, float); X, Y = TR.transform(a[:, 0], a[:, 1]); out.append((np.asarray(X), np.asarray(Y)))
    return out


def densify(X, Y, step):
    """Points every `step` m along a polyline, with their distance along it."""
    seg = np.hypot(np.diff(X), np.diff(Y)); s = np.concatenate([[0], np.cumsum(seg)])
    t = np.arange(0, s[-1] + 1e-9, step); return np.interp(t, s, X), np.interp(t, s, Y), t


def sample(A, x0, y1, r, X, Y):
    c = ((X - x0) / r).astype(int); rr = ((y1 - Y) / r).astype(int)
    ok = (c >= 0) & (c < A.shape[1]) & (rr >= 0) & (rr < A.shape[0]); v = np.full(len(X), np.nan)
    v[ok] = A[rr[ok], c[ok]]; return v


def stretches(dep, t, thr=0.30, gap=20.0, half=0.25):
    """[(t_start, t_end)] of contiguous points >= thr, runs closer than `gap` joined, each padded by half a point spacing."""
    on = np.nan_to_num(dep) >= thr
    if not on.any(): return []
    idx = np.nonzero(on)[0]; runs = [[t[idx[0]], t[idx[0]]]]
    for i in idx[1:]:
        if t[i] - runs[-1][1] < gap: runs[-1][1] = t[i]
        else: runs.append([t[i], t[i]])
    return [(max(a - half, 0), min(b + half, t[-1])) for a, b in runs]


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--a', required=True); ap.add_argument('--b', required=True)
    ap.add_argument('--a-roads', required=True); ap.add_argument('--a-frame', type=int, required=True); ap.add_argument('--a-frame-min', type=float, default=5.0)
    ap.add_argument('--aerial'); ap.add_argument('--out', required=True); ap.add_argument('--place', default='Leominster, Depot Square / Water Street')
    ap.add_argument('--tz', default='America/New_York'); ap.add_argument('--note', default=''); a = ap.parse_args()
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap, BoundaryNorm
    from matplotlib.patches import Patch
    from matplotlib.lines import Line2D
    A = dict(np.load(a.a)); B = dict(np.load(a.b)); ia = json.load(open(os.path.splitext(a.a)[0] + '.json')); ib = json.load(open(os.path.splitext(a.b)[0] + '.json'))
    win = ib['window']; tz = ZoneInfo(a.tz)
    when = lambda info: (dt.datetime.fromisoformat(info['t0']) + dt.timedelta(hours=float(info['hour']))).astimezone(tz)
    aer = None
    if a.aerial and os.path.exists(a.aerial + '.png'):
        from PIL import Image
        aer = np.asarray(Image.open(a.aerial + '.png').convert('RGB')).astype(float) / 255; aj = json.load(open(a.aerial + '.json')); aw = aj['window']
    cmap = ListedColormap(BLUES); norm = BoundaryNorm(CLASSES_CM + [100000], cmap.N)
    fig, axs = plt.subplots(1, 2, figsize=(15, 6.3), dpi=300); fig.subplots_adjust(0.005, 0.11, 0.995, 0.88, wspace=0.03)
    # roads in the window from the 1 m export (same network in both panels)
    segsB = json.load(open(os.path.splitext(a.b)[0] + '_segments.json'))['features']
    closedA = []
    for f in json.load(open(a.a_roads))['features']:
        iv = json.loads(f['properties'].get('iv') or '[]') if isinstance(f['properties'].get('iv'), str) else (f['properties'].get('iv') or [])
        if any(s <= a.a_frame <= e for s, e in iv): closedA.append(lines_xy(f['geometry']))
    report = dict(window=win, a=dict(run=ia['run'], time=when(ia).isoformat(), closed_segments_drawn=len(closedA)), b=dict(run=ib['run'], time=when(ib).isoformat(), stretches=[]))
    for k, (D, info, ttl) in enumerate(((A, ia, 'Deployed model, 20 m grid: the whole segment closes'),
                                        (B, ib, '1 m grid with buildings: only the flooded stretch closes'))):
        ax = axs[k]; r = float(D['res']); x0 = float(D['x0']); y1 = float(D['y1']); ny, nx = D['depth_m'].shape
        ext = (x0, x0 + nx * r, y1 - ny * r, y1)
        if aer is not None: ax.imshow(aer, extent=(aw[0], aw[2], aw[1], aw[3]), interpolation='bilinear')
        elif 'z' in B:
            Z = np.nan_to_num(B['z'].astype(float)); gy, gx = np.gradient(Z, float(B['res'])); hs = 0.55 + 0.45 * (-gx * 0.7 + gy * 0.7) / np.sqrt(1 + gx ** 2 + gy ** 2)
            rb = float(B['res']); ax.imshow(hs, extent=(float(B['x0']), float(B['x0']) + Z.shape[1] * rb, float(B['y1']) - Z.shape[0] * rb, float(B['y1'])), cmap='gray', vmin=0, vmax=1.15)
        Dcm = np.ma.masked_less(D['depth_m'] * 100.0, CLASSES_CM[0])
        ax.imshow(Dcm, extent=ext, cmap=cmap, norm=norm, interpolation='nearest', alpha=0.8 if aer is not None else 0.9)
        if k == 1 and 'buildings' in B and B['buildings'].any():
            ax.contour(B['buildings'].astype(float), levels=[0.5], colors='#2e2e2e', linewidths=0.5, extent=ext, origin='upper')
        for f in segsB:
            for X, Y in lines_xy(f['geometry']): ax.plot(X, Y, color='#333', lw=2.6, zorder=3, solid_capstyle='round'); ax.plot(X, Y, color=ROAD, lw=1.4, zorder=3.1, solid_capstyle='round')
        if k == 0:
            for parts in closedA:
                for X, Y in parts: ax.plot(X, Y, color='white', lw=5.2, zorder=4, solid_capstyle='round'); ax.plot(X, Y, color=CLOSED, lw=3.4, zorder=5, solid_capstyle='round')
        else:
            add = np.maximum(B['depth_m'] - B['base_m'], 0)
            for f in segsB:
                for X, Y in lines_xy(f['geometry']):
                    Xd, Yd, t = densify(X, Y, 0.5); dep = sample(add, x0, y1, r, Xd, Yd)
                    for s0, s1 in stretches(dep, t):
                        m = (t >= s0) & (t <= s1)
                        ax.plot(Xd[m], Yd[m], color='white', lw=5.2, zorder=4, solid_capstyle='round'); ax.plot(Xd[m], Yd[m], color=CLOSED, lw=3.4, zorder=5, solid_capstyle='round')
                        report['b']['stretches'].append(dict(segment=f['properties'].get('segment'), road=f['properties'].get('road'), length_m=round(s1 - s0, 1)))
        ax.set_xlim(win[0], win[2]); ax.set_ylim(win[1], win[3]); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
        ax.plot([win[0] + 15, win[0] + 115], [win[1] + 15] * 2, color='k', lw=3, zorder=6, solid_capstyle='butt')
        ax.text(win[0] + 65, win[1] + 24, '100 m', ha='center', fontsize=9, zorder=6, bbox=dict(fc='white', ec='none', alpha=0.8, pad=1))
        tw = when(info).strftime('%I:%M %p').lstrip('0')
        ax.set_title(f"{'AB'[k]}  {ttl}\n{when(info).strftime('%a %d %b %Y')}, {tw} EDT", fontsize=11.5, loc='left')
    hd = [Patch(color=c, label=l) for c, l in zip(BLUES, ['5–15 cm', '15–30 cm', '30–100 cm', '≥ 1 m'])]
    hd += [Line2D([], [], color=CLOSED, lw=3.4, label='closed (≥ 30 cm)'), Line2D([], [], color='#2e2e2e', lw=0.8, label='building (B)')]
    fig.legend(handles=hd, loc='lower center', ncol=6, frameon=False, fontsize=10, bbox_to_anchor=(0.5, 0.025))
    src = 'Base: MassGIS 2023 orthophoto' if aer is not None else 'Base: hillshade of the 1 m lidar'
    fig.text(0.5, 0.005, f"Model output; water depth at the snapshot shown (B saves every 30 min, nearest to 6:50 PM is 7:00 PM). {src}. {a.note}".strip(), ha='center', fontsize=8.5, color='#555')
    fig.suptitle(f'{a.place}: the same street at the same moment', fontsize=14, x=0.005, ha='left', y=0.985)
    os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True); fig.savefig(a.out + '.png', facecolor='white')
    for k, ttl in enumerate(('A', 'B')):     # each panel alone too, for the slide layout
        ex = axs[k].get_window_extent().transformed(fig.dpi_scale_trans.inverted()).expanded(1.01, 1.14)
        fig.savefig(f'{a.out}_{ttl}.png', bbox_inches=ex, facecolor='white')
    json.dump(report, open(a.out + '.json', 'w'), indent=1); print(json.dumps(report)[:1500])


if __name__ == '__main__':
    main()
