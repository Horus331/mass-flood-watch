"""Marlborough DPW flood sites (City Engineer's reply, 30 Nov 2026) vs the deployed model: docs/proto/marlborough/PREREG.md.

    python proto/marlborough_sites.py rules                      # -> docs/proto/marlborough/sites.json (locations + matched segments; no model values)
    python proto/marlborough_sites.py turing <NAME> [<NAME> ...] # on Turing: results/<NAME>/marl_sites.json (segment readout + crest readout)
    python proto/marlborough_sites.py score                      # -> docs/proto/marlborough/baseline.json + BASELINE.md
    python proto/marlborough_sites.py figure                     # -> docs/proto/marlborough/fig/marlborough_aug2023.png
    python proto/marlborough_sites.py selftest

Segments are the District 3 road graph (docs/graph_segments.json, the ids every district run uses).  Distances in metres on a local
equirectangular projection (error < 0.1 % over a town); the Turing step uses EPSG:26986 like the solver grid.
"""
import json, math, os, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
D = os.path.join(ROOT, 'docs', 'proto', 'marlborough')
TOWN = 'Marlborough'
MATCH_M = 30.0        # segment within 30 m of the site point (score_v2 strict, MASSDOT_EVENTS_PREREG.md)
JUNCTION_MAX_M = 150.0 # site point = the point on the first-named road nearest the second road ("near" allowed), accepted up to 150 m
STRETCH_M = 400.0     # "Maple Street south of Framingham Road": Route 85 segments within 400 m south of the junction
CLOSE_P = 0.5         # deployed rule: closed = P >= 0.5
LAT0 = 42.34
KX, KY = 111320.0 * math.cos(math.radians(LAT0)), 110574.0

# The seven sites as the City Engineer listed them (30 Nov 2026), and how each is located (frozen before any model value was looked at).
SITES = [
    dict(id='M1', label='Phelps Road culvert over Mowry Brook', kind='culvert', crossing='u63499',
         note='graph and crossing record name it Phelps Street (TIGER "Phelps St"); the only Mowry Brook crossing on that road'),
    dict(id='M2', label='Royce Road culvert over Mowry Brook', kind='culvert', crossing='u62560'),
    dict(id='M3', label='Farm Road culvert over Mowry Brook', kind='culvert', crossing='u55932',
         note='MassDOT inventory: short-span concrete bridge, condition 6'),
    dict(id='M4', label='Ripley Road at McGee Avenue (Millham Brook drain surcharged)', kind='surcharge', junction=['Ripley Avenue', 'Mcgee Avenue'],
         note='graph name Ripley Avenue; used because it meets McGee Avenue (no Ripley Road in the Marlborough graph)'),
    dict(id='M5', label='Hildreth Street near Cook Lane (two drainage systems meet, surcharged)', kind='surcharge', junction=['Hildreth Street', 'Cook Lane']),
    dict(id='M6', label='Farm Road at Country Lane (undersized drain, surcharged)', kind='surcharge', junction=['Farm Road', 'Country Lane']),
    dict(id='M7', label='Maple Street south of Framingham Road (undersized drain, surcharged)', kind='surcharge',
         junction=['Route 85', 'Framingham Road'], stretch='Route 85',
         note='Maple Street is Route 85; the graph names that road "Route 85" where Framingham Road meets it'),
    # amendment 1 (PREREG_AMEND1.md, 3 Dec 2026): City Engineer's reply of 1 Dec 2026
    dict(id='M8', label='Glen Street near Ripley Road (drainage surcharge; city reply 1 Dec)', kind='surcharge', junction=['Glen Street', 'Ripley Avenue'],
         note='Ripley Road is Ripley Avenue in the graph (as M4)'),
]
UNSCORED = [dict(id='H1', label='Lot behind 38 Hosmer Street (drainage surcharge; city reply 1 Dec)', why='parking lot, not a road: listed, not scored')]


def xy(lon, lat):
    return ((lon + 71.55) * KX, (lat - LAT0) * KY)


def seg_d(p, a, b):
    (ax, ay), (bx, by), (px, py) = a, b, p
    dx, dy = bx - ax, by - ay; L = dx * dx + dy * dy
    t = 0.0 if L == 0 else max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / L))
    return math.hypot(px - ax - t * dx, py - ay - t * dy)


def line_d(p, L):
    return min(seg_d(p, L[k], L[k + 1]) for k in range(len(L) - 1)) if len(L) > 1 else math.hypot(p[0] - L[0][0], p[1] - L[0][1])


def load_graph():
    G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json')))
    lines = [[xy(p[0] / 1e5, p[1] / 1e5) for p in g] for g in G['geo']]
    return G['props'], lines


def near_pt(p, L):
    """Nearest point to p on polyline L."""
    best = (1e18, None)
    for k in range(max(1, len(L) - 1)):
        a = L[k]; b = L[k + 1] if len(L) > 1 else L[k]
        dx, dy = b[0] - a[0], b[1] - a[1]; LL = dx * dx + dy * dy
        t = 0.0 if LL == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / LL))
        q = (a[0] + t * dx, a[1] + t * dy); d = math.hypot(p[0] - q[0], p[1] - q[1])
        if d < best[0]: best = (d, q)
    return best


def closest_pair(LA, LB):
    """Closest approach of two polylines -> (distance, the point on A)."""
    best = (1e18, None)
    for p in LA:
        d = line_d(p, LB)
        if d < best[0]: best = (d, p)
    for q in LB:
        d, a = near_pt(q, LA)
        if d < best[0]: best = (d, a)
    return best


def locate(props, lines):
    X = json.load(open(os.path.join(ROOT, 'docs', 'network', 'crossings_all.json'))); C = X['columns']
    xr = {r[C.index('id')]: dict(zip(C, r)) for r in X['rows']}
    town = [i for i, t in enumerate(props['town']) if t == TOWN]
    out = []
    for s in SITES:
        s = dict(s)
        if s['kind'] == 'culvert':
            r = xr[s['crossing']]; s.update(lon=r['lon'], lat=r['lat'], crossing_road=r['road'], stream=r['stream'],
                                           crossing_type=r.get('mdot_cat') or 'culvert (stream crossings layer)')
            p = xy(r['lon'], r['lat'])
        else:
            A, B = s['junction']; ia = [i for i in town if props['road'][i] == A]; ib = [i for i in town if props['road'][i] == B]
            best = (1e18, None)
            for i in ia:
                for j in ib:
                    d, q = closest_pair(lines[i], lines[j])
                    if d < best[0]: best = (d, q)
            s['junction_gap_m'] = round(best[0], 1); p = best[1]
            s['located'] = best[0] <= JUNCTION_MAX_M
            s['lon'] = round(p[0] / KX - 71.55, 6); s['lat'] = round(p[1] / KY + LAT0, 6)
        segs = sorted(i for i in town if line_d(p, lines[i]) <= MATCH_M)
        if s.get('stretch'):
            extra = [i for i in town if props['road'][i] == s['stretch'] and min(math.hypot(q[0] - p[0], q[1] - p[1]) for q in lines[i]) <= STRETCH_M
                     and min(q[1] for q in lines[i]) < p[1] - 1.0]
            segs = sorted(set(segs) | set(extra))
        s['segments'] = segs; s['segment_roads'] = sorted({props['road'][i] or '(unnamed)' for i in segs})
        out.append(s)
    return out


def cmd_rules():
    props, lines = load_graph(); S = locate(props, lines)
    os.makedirs(D, exist_ok=True)
    json.dump(dict(about='Marlborough DPW flood sites, located and matched before any model value was read (PREREG.md).',
                   match_m=MATCH_M, junction_max_m=JUNCTION_MAX_M, stretch_m=STRETCH_M, sites=S), open(os.path.join(D, 'sites.json'), 'w'), indent=1)
    for s in S: print(s['id'], s['kind'], s.get('junction_gap_m'), len(s['segments']), s['segment_roads'])


# ---------------------------------------------------------------- Turing step (reads the run's own outputs; no model value is changed)
def cmd_turing(names):
    import numpy as np
    from pyproj import Transformer
    tr = Transformer.from_crs('EPSG:4326', 'EPSG:26986', always_xy=True)
    S = json.load(open(os.path.join(D, 'sites.json')))['sites']; want = {i for s in S for i in s['segments']}
    work = os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood'))
    for name in names:
        res = os.path.join(ROOT, 'results', name); meta = json.load(open(os.path.join(res, 'flood_meta.json')))
        segp = {}
        sg = os.path.join(res, 'segments.geojson')
        if os.path.exists(sg):
            for f in json.load(open(sg))['features']:
                pp = f['properties']
                if pp.get('segment') in want: segp[pp['segment']] = {k: pp.get(k) for k in (
                    'segment', 'road', 'town', 'p_close', 'p_depth', 'peak_depth_m', 'hours_over_30cm', 'arrival_h', 'p_may_close', 'p_overtop',
                    'freeboard_m', 'culvert_overtopped_nearby', 'culvert_why', 'p_sag', 'sag_why', 'd', 'why')}
        out = dict(run=meta.get('run'), t0=meta.get('t0'), frame_min=meta.get('frame_min'), segments=segp, sites={},
                   note='segments.geojson holds only segments that got wet; a matched segment missing here stayed dry in the model.')
        o = os.path.join(work, 'run_' + meta['run'], 'out')
        if os.path.exists(os.path.join(o, 'hmax.npy')):
            H = np.nan_to_num(np.load(os.path.join(o, 'hmax.npy'), mmap_mode='r'))
            Z = np.nan_to_num(np.load(os.path.join(o, 'z.npy'), mmap_mode='r'))
            zf = os.path.join(o, 'z_raw.npz'); ZC = None
            if os.path.exists(zf):
                zz = np.load(zf); ZC = zz['z_raw_max10'] if 'z_raw_max10' in zz else zz['z_raw']
            x0, y0, x1, y1 = meta['box']; res_m = meta['res_m']
            kp, kc = int(40.0 // res_m), max(1, int(20.0 // res_m))
            for s in S:
                x, y = tr.transform(s['lon'], s['lat']); r0, c0 = int((y1 - y) // res_m), int((x - x0) // res_m)
                if not (x0 <= x < x1 and y0 <= y < y1): out['sites'][s['id']] = dict(outside_run_box=True); continue   # nested fine boxes
                sl = (slice(max(0, r0 - kp), r0 + kp + 1), slice(max(0, c0 - kp), c0 + kp + 1))
                h = np.asarray(H[sl], np.float32); z = np.asarray(Z[sl], np.float32)
                zc = np.asarray(ZC[sl], np.float32) if ZC is not None else z
                yy, xx = np.mgrid[sl[0], sl[1]]; disk = (yy - r0) ** 2 + (xx - c0) ** 2 <= kp * kp
                cs = (slice(max(0, r0 - kc) - sl[0].start, r0 + kc + 1 - sl[0].start), slice(max(0, c0 - kc) - sl[1].start, c0 + kc + 1 - sl[1].start))
                crest = float(zc[cs].max())
                m = disk & (h >= 0.05) & (z < crest)
                pool = float((z + h)[m].max()) if m.any() else None
                over = np.maximum(z + h - zc, 0.0)[disk]
                out['sites'][s['id']] = dict(crest_m=round(crest, 2), pool_level_m=None if pool is None else round(pool, 2),
                                             pool_above_crest_m=None if pool is None else round(pool - crest, 2),
                                             max_depth_40m=round(float(h[disk].max()), 2), max_over_crest_40m=round(float(over.max()), 2))
        else:
            out['grid_note'] = f'no solver output at {o}'
        json.dump(out, open(os.path.join(res, 'marl_sites.json'), 'w'), indent=1)
        print(name, len(segp), 'wet matched segments;', len(out['sites']), 'site grid readouts')


# ---------------------------------------------------------------- scoring (reporting only)
RUNS = [('dm_aug2023b_ref', 'Aug 18, 2023 (Millbury storm; primary since amendment 1)'), ('dm_aug2023_ref', 'Aug 8, 2023 (MetroWest storm; reported)')]


def implied_depth(p):
    """Inverse of P = Phi((d - 0.30) / 0.10); only between P 0.001 and 0.999."""
    from statistics import NormalDist
    if p is None or p <= 0.001 or p >= 0.999: return None
    return round(0.30 + 0.10 * NormalDist().inv_cdf(p), 2)


def score_run(name, S):
    tdir = os.path.join(ROOT, 'docs', 'proto', 'turing', name)
    seg = json.load(open(os.path.join(tdir, 'seg.json'))); P = dict(zip(seg['inbox'], seg['p_depth']))
    h30 = json.load(open(os.path.join(tdir, 'h30.json'))) if os.path.exists(os.path.join(tdir, 'h30.json')) else {}
    ms = os.path.join(tdir, 'marl_sites.json'); M = json.load(open(ms)) if os.path.exists(ms) else None
    rows = []
    for s in S:
        segs = s['segments']; ps = {i: P.get(i) for i in segs}
        known = [v for v in ps.values() if v is not None]
        pmax = max(known) if known else None; imax = max(ps, key=lambda i: ps[i] if ps[i] is not None else -1) if known else None
        r = dict(id=s['id'], kind=s['kind'], label=s['label'], segments=len(segs), in_domain=len(known),
                 caught=bool(pmax is not None and pmax >= CLOSE_P), p_max=None if pmax is None else round(pmax, 3),
                 p_max_segment=imax, h30_max=max((h30.get(str(i), 0) or 0) for i in segs) if segs else None)
        if M:
            wet = [M['segments'][str(i)] for i in segs if str(i) in M['segments']]
            if wet:
                w = max(wet, key=lambda q: q.get('peak_depth_m') or 0)
                r.update(peak_depth_m=w.get('peak_depth_m'), arrival_h=w.get('arrival_h'), peak_h=None if not w.get('d') else
                         round(max(range(len(w['d'])), key=lambda k: w['d'][k]) * (M.get('frame_min') or 30) / 60, 1),
                         may_close=max((q.get('p_may_close') or 0) for q in wet) >= 0.5, freeboard_m=w.get('freeboard_m'),
                         culvert_overtopped_nearby=any(q.get('culvert_overtopped_nearby') for q in wet), why=w.get('why'))
            else:
                r.update(peak_depth_m=0.0, note_wet='no matched segment got wet in the model')
            g = M.get('sites', {}).get(s['id'])
            if g: r['grid'] = g
        else:
            r['implied_peak_depth_m'] = implied_depth(pmax)
        rows.append(r)
    return rows


def cmd_score():
    S = json.load(open(os.path.join(D, 'sites.json')))['sites']; res = {}
    for name, title in RUNS:
        if os.path.exists(os.path.join(ROOT, 'docs', 'proto', 'turing', name, 'seg.json')):
            rows = score_run(name, S)
            res[name] = dict(title=title, rows=rows, caught=sum(r['caught'] for r in rows),
                             caught_culvert=sum(r['caught'] for r in rows if r['kind'] == 'culvert'),
                             caught_surcharge=sum(r['caught'] for r in rows if r['kind'] == 'surcharge'))
    json.dump(res, open(os.path.join(D, 'baseline.json'), 'w'), indent=1)
    L = ['# Marlborough DPW sites: deployed-model baseline (reporting only)', '',
         'Rules: `PREREG.md` (frozen before scoring). Caught = a matched segment at P >= 0.5 in the District 3 radar run with live settings.', '']
    for name, v in res.items():
        L += [f'## {v["title"]} · run `{name}`', '', f'Caught {v["caught"]} of {len(v["rows"])} (culvert crossings {v["caught_culvert"]} of 3, drain surcharge {v["caught_surcharge"]} of {len(v["rows"]) - 3}).', '',
              '| Site | Kind | Segments | Caught | Max P | Hours over 30 cm | Peak depth (m) | Peak at (h) | Pool vs crest (m) |', '|---|---|---|---|---|---|---|---|---|']
        for r in v['rows']:
            g = r.get('grid') or {}
            L.append(f"| {r['id']} {r['label']} | {r['kind']} | {r['segments']} | {'yes' if r['caught'] else 'no'} | {r['p_max']} | {r['h30_max']} | "
                     f"{r.get('peak_depth_m', r.get('implied_peak_depth_m'))} | {r.get('peak_h', '')} | {g.get('pool_above_crest_m', '') if r['kind'] == 'culvert' else ''} |")
        L.append('')
    L += ['Listed, not scored (amendment 1): ' + '; '.join(f"{u['id']} {u['label']} ({u['why']})" for u in UNSCORED), '']
    open(os.path.join(D, 'BASELINE.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


def cmd_figure():
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D
    props, lines = load_graph(); S = json.load(open(os.path.join(D, 'sites.json')))['sites']
    B = json.load(open(os.path.join(D, 'baseline.json')))['dm_aug2023_ref']; rows = {r['id']: r for r in B['rows']}
    seg = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'turing', 'dm_aug2023_ref', 'seg.json'))); P = dict(zip(seg['inbox'], seg['p_depth']))
    town = [i for i, t in enumerate(props['town']) if t == TOWN]
    xs = [q[0] for i in town for q in lines[i]]; ys = [q[1] for i in town for q in lines[i]]

    def draw(ax, lab_off, ms=110, fs=9):
        for i in town:
            L = lines[i]; p = P.get(i) or 0
            col, lw, z = ('#c8c8c8', 0.7, 1) if p < 0.1 else ('#f2a93b', 1.8, 3) if p < CLOSE_P else ('#c0392b', 2.6, 4)
            ax.plot([q[0] for q in L], [q[1] for q in L], color=col, lw=lw, zorder=z, solid_capstyle='round')
        for s in S:
            x, y = xy(s['lon'], s['lat']); r = rows[s['id']]
            ax.scatter([x], [y], marker='^' if s['kind'] == 'culvert' else 'o', s=ms, facecolor='#c0392b' if r['caught'] else 'white',
                       edgecolor='#1a1a1a', lw=1.4, zorder=6)
            if s['id'] in lab_off:
                ax.annotate(s['id'], (x, y), xytext=lab_off[s['id']], textcoords='offset points', fontsize=fs, fontweight='bold', zorder=7,
                            ha='center', va='center')
        ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])

    fig = plt.figure(figsize=(11, 8.6), dpi=200)
    ax = fig.add_axes([0.01, 0.17, 0.66, 0.76]); draw(ax, {'M4': (0, 13), 'M5': (0, 13), 'M7': (0, -14)})
    ax.set_xlim(min(xs) - 300, max(xs) + 300); ax.set_ylim(min(ys) - 300, max(ys) + 300)
    for sp in ax.spines.values(): sp.set_visible(False)
    E = [xy(s['lon'], s['lat']) for s in S if s['id'] in ('M1', 'M2', 'M3', 'M6')]
    ex0, ex1 = min(q[0] for q in E) - 350, max(q[0] for q in E) + 350; ey0, ey1 = min(q[1] for q in E) - 300, max(q[1] for q in E) + 300
    ax.plot([ex0, ex1, ex1, ex0, ex0], [ey0, ey0, ey1, ey1, ey0], color='#444', lw=0.8, ls='--', zorder=8)
    ax.annotate('inset', ((ex0 + ex1) / 2, ey1), xytext=(0, 6), textcoords='offset points', ha='center', fontsize=7.5, color='#444')
    ai = fig.add_axes([0.69, 0.42, 0.30, 0.48]); draw(ai, {'M1': (-12, 9), 'M2': (12, 9), 'M3': (-13, -9), 'M6': (13, -9)}, ms=150, fs=10)
    ai.set_xlim(ex0, ex1); ai.set_ylim(ey0, ey1)
    for sp in ai.spines.values(): sp.set_color('#444'); sp.set_linestyle('--'); sp.set_linewidth(0.8)
    ai.set_title('Mowry Brook crossings and Farm Road', fontsize=8.5)
    sb = 1000; x0, y0 = max(xs) - sb, min(ys) - 150
    ax.plot([x0, x0 + sb], [y0, y0], color='k', lw=2); ax.text(x0 + sb / 2, y0 + 90, '1 km', ha='center', fontsize=8)
    h = [Line2D([], [], color='#c0392b', lw=2.6, label='Road closed in the model (P ≥ 0.5): none in Marlborough'),
         Line2D([], [], color='#f2a93b', lw=1.8, label='Water on the road below the closure level (0.1 ≤ P < 0.5)'),
         Line2D([], [], color='#c8c8c8', lw=0.8, label='Other roads'),
         Line2D([], [], marker='^', ls='', mfc='white', mec='#1a1a1a', ms=9, label='Reported: culvert crossing over Mowry Brook'),
         Line2D([], [], marker='o', ls='', mfc='white', mec='#1a1a1a', ms=9, label='Reported: storm-drain surcharge')]
    fig.legend(handles=h, loc='lower left', bbox_to_anchor=(0.02, 0.03), fontsize=8.5, frameon=False, ncol=2)
    key = ['M1 Phelps Rd culvert', 'M2 Royce Rd culvert', 'M3 Farm Rd culvert', 'M4 Ripley Rd at McGee Ave',
           'M5 Hildreth St near Cook Ln', 'M6 Farm Rd at Country Ln', 'M7 Maple St south of Framingham Rd']
    fig.text(0.70, 0.36, '\n'.join(key), fontsize=8.5, va='top', linespacing=1.6)
    fig.suptitle('Marlborough, storm of 8 August 2023: model result on observed radar rain and the seven reported flood sites',
                 fontsize=11, x=0.02, ha='left', y=0.975)
    fig.text(0.02, 0.005, 'Model: Mass Flood Watch (LISFLOOD-FP, 20 m grid, NOAA MRMS radar rain; storm-drain network not represented). '
             'Sites: City of Marlborough Engineering, 30 Nov 2026. Roads: OpenStreetMap.', fontsize=7, color='#555')
    os.makedirs(os.path.join(D, 'fig'), exist_ok=True); fig.savefig(os.path.join(D, 'fig', 'marlborough_aug2023.png')); print('figure written')


def cmd_selftest():
    a, b = (0, 0), (100, 0)
    assert abs(seg_d((50, 30), a, b) - 30) < 1e-9 and abs(seg_d((150, 0), a, b) - 50) < 1e-9
    assert implied_depth(0.5) == 0.3 and implied_depth(1.0) is None
    assert abs(implied_depth(0.8413) - 0.40) < 0.01
    print('selftest ok')


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'selftest'
    {'rules': cmd_rules, 'score': cmd_score, 'figure': cmd_figure, 'selftest': cmd_selftest}.get(c, lambda: cmd_turing(sys.argv[2:]))()
