"""Slide figures for the Dec 15 advisor meeting (T4 of claude/model_colab/2026-12-02_Prompt_Next_Steps_Mo_Delegated.md).

    python proto/dec15_figs.py      # -> docs/proto/dec15/fig/*.png (300 dpi)

(a) road_grid.png      one real road over the 20 m grid: dots every 10 m, depth per dot, second-deepest marked, segment closed between junctions
(b) model_picture.png  inputs -> LISFLOOD-FP -> road check -> network and access -> outputs
(c) validation.png     development storms vs held-out tiers vs locked storms vs forward test
(d) culverts_v2.png    top-10 culvert inspection list, re-issued 30 Nov (INSPECTION_V2.md), on the MassGIS 2023 photo
"""
import json, os, sys
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import parametric_clean_figs as PF
OUT = f'{ROOT}/docs/proto/dec15/fig'
INK, INK2, GRID, SURF = PF.INK, PF.INK2, PF.GRID, PF.SURF
BLUE, ORANGE, GREEN, GREY, PALE = '#2a6fb0', '#c0602e', '#3d8b5a', '#9a9993', '#eef3f8'


def box(ax, x, y, w, h, title, lines=(), fc=PALE, ec=BLUE, tsize=11, lsize=8.6):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.008,rounding_size=0.012', fc=fc, ec=ec, lw=1.4))
    ax.text(x + w / 2, y + h - 0.03, title, ha='center', va='top', fontsize=tsize, color=INK, fontweight='bold')
    for i, t in enumerate(lines):
        ax.text(x + 0.012, y + h - 0.075 - i * 0.042, t, ha='left', va='top', fontsize=lsize, color=INK2)


def arrow(ax, x0, y0, x1, y1):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>', mutation_scale=16, color=INK, lw=1.4))


def model_picture():
    fig = plt.figure(figsize=(13, 6.2)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.965, 'Mass Flood Watch in one picture', ha='center', fontsize=15, color=INK)
    inputs = [('Rain', 'radar 1 km; forecast HRRR 3 km, 8 runs'), ('Terrain', 'USGS 3DEP lidar, 10 m → 20 m cells'),
              ('Land cover', 'NLCD 2021, 30 m'), ('Soils', 'SSURGO soil groups'), ('Roads', '52,698 MassDOT inventory segments'),
              ('Culverts', 'NAACC, MA stream crossings, NBI'), ('Services', 'hospitals, fire, police (OSM)'), ('People', '2020 Census blocks')]
    ax.text(0.115, 0.89, 'Inputs (all public)', ha='center', fontsize=11, color=INK, fontweight='bold')
    for i, (t, s) in enumerate(inputs):
        y = 0.82 - i * 0.098
        ax.add_patch(FancyBboxPatch((0.012, y - 0.035), 0.205, 0.07, boxstyle='round,pad=0.004,rounding_size=0.01', fc='white', ec=GRID, lw=1))
        ax.text(0.022, y + 0.012, t, fontsize=9.5, color=INK, fontweight='bold', va='center'); ax.text(0.022, y - 0.017, s, fontsize=7.6, color=INK2, va='center')
    box(ax, 0.27, 0.36, 0.2, 0.42, 'Flood engine', ['LISFLOOD-FP 8.2 (open source)', '2D local-inertial shallow-water', '(Bates et al. 2010)', '20 m cells, adaptive time step',
                                                 'rain on every cell; losses by', 'NRCS curve number + 2 mm/h', 'culverts as notches in embankments', 'output: water depth every 30 min'])
    box(ax, 0.51, 0.36, 0.2, 0.42, 'Road check', ['dots every 10 m along each', 'segment, on the road crest', 'storm-added depth only', 'second-deepest dot per segment',
                                               'P(closed) = Φ((d − 0.30 m) / 0.10 m)', '≥ 30 cm: a car stalls', '(Pregnolato et al. 2017)', 'closed = flooded stretch removed'], ec=ORANGE, fc='#fbf1eb')
    box(ax, 0.75, 0.36, 0.235, 0.42, 'Network and access', ['node = road segment', 'every 30 min: closed removed,', '5–30 cm slowed (Pregnolato)',
                                                        'shortest times to nearest open', 'hospital 30 / fire 8 / police 4 min', '(Carr 2009; NFPA 1710; Chung 2024)',
                                                        'detour delay, vehicle-hours', 'residents losing timely access'], ec=GREEN, fc='#edf6f0')
    for x0, x1 in ((0.217, 0.27), (0.47, 0.51), (0.71, 0.75)): arrow(ax, x0, 0.57, x1, 0.57)
    ax.text(0.5, 0.29, 'Outputs', ha='center', fontsize=11, color=INK, fontweight='bold')
    outs = [('Which road segments close', 'and when (every 30 min)'), ('Chance of closure', 'per segment (k of 8 forecasts)'),
            ('Who loses timely access', 'to hospital, fire, police'), ('Culverts to inspect first', 'what-if blockage, frozen, wet ground')]
    for i, (a, b) in enumerate(outs):
        x = 0.27 + i * 0.18
        ax.add_patch(FancyBboxPatch((x, 0.12), 0.165, 0.13, boxstyle='round,pad=0.006,rounding_size=0.012', fc='white', ec=INK2, lw=1.1))
        ax.text(x + 0.0825, 0.205, a, ha='center', fontsize=9.3, color=INK, fontweight='bold'); ax.text(x + 0.0825, 0.165, b, ha='center', fontsize=8, color=INK2)
    arrow(ax, 0.61, 0.36, 0.61, 0.255)
    ax.text(0.012, 0.03, 'Forecast gate checked on every 6-hourly HRRR cycle; when it fires, the model runs on 20 × 20 km boxes (free GitHub runners) and on the WPI Turing GPU cluster for all of District 3.',
            fontsize=8, color=INK2)
    fig.savefig(f'{OUT}/model_picture.png', dpi=300); plt.close(fig)


def validation():
    fig = plt.figure(figsize=(13, 5.6)); ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')
    ax.text(0.5, 0.95, 'How the model is checked: set on two storms, tested on storms it never saw', ha='center', fontsize=14, color=INK)
    box(ax, 0.02, 0.38, 0.2, 0.45, 'Set (calibration)', ['Leominster, 11 Sep 2023', 'Worcester, Aug 2021', '', 'curve-number factor and', 'closure settings chosen', 'here only'], ec=ORANGE, fc='#fbf1eb')
    tiers = [('Held-out, District 3', ['23 storms, 2018–2026', 'NWS, NOAA, MassDOT reports'], BLUE),
             ('Other districts (4–6)', ['81 storms, model frozen', 'same report sources'], BLUE),
             ('Town records', ['Marlborough, Aug 2023 (city engineer)', 'Worcester, Sep 2021 (records due ~14 Dec)'], BLUE),
             ('Locked', ['5 storms, never run or read', 'opened once, after the final freeze'], GREY)]
    for i, (t, ls, c) in enumerate(tiers):
        x = 0.27 + (i % 2) * 0.255; y = 0.6 - (i // 2) * 0.26
        box(ax, x, y, 0.235, 0.22, t, ls, ec=c, fc='#f4f4f2' if c == GREY else PALE, tsize=10.5, lsize=8.6)
    box(ax, 0.79, 0.38, 0.19, 0.45, 'Live (forward)', ['every forecast issued', 'Nov 2026 – Oct 2027', 'scored after each storm', 'against reports and', 'MassDOT closures'], ec=GREEN, fc='#edf6f0')
    arrow(ax, 0.22, 0.6, 0.27, 0.6); arrow(ax, 0.765, 0.6, 0.79, 0.6)
    ax.text(0.02, 0.24, 'Rules for every test', fontsize=11, color=INK, fontweight='bold')
    for i, t in enumerate(['written down and committed before the run (pre-registration)', 'never tuned on a test storm; a test that fails is reported and not repeated with new settings',
                           'compared with named baselines (static flood maps, traffic-weighted score, random)', 'if a run fails 3 times, work stops and the problem is reported']):
        ax.text(0.03, 0.19 - i * 0.045, '•  ' + t, fontsize=9.2, color=INK2)
    fig.savefig(f'{OUT}/validation.png', dpi=300); plt.close(fig)


# N7 (2 Dec): colour from NAACC's Culvert Condition Assessment score where it exists (streamcontinuity.org scoring system: 0 = most
# critical, 1 = good; score = lowest of three sub-scores; 0.0-0.2 only when critical items are recorded, 0.3-0.9 = poor items deducted
# 0.1 each, 1.0 = no poor item). Without a score, the surveyor's overall "Crossing Condition" rating. Aquatic-passage "evaluation" not used.
CONDV2 = {'critical': '#d03b3b', 'poor': PF.COND['Poor'], 'ok': PF.COND['OK'], 'nocond': '#7c9cc0', 'bridge': '#6b6b6b', 'none': PF.NA}
LAB = {'critical': 'critical item recorded (score 0–0.2)', 'poor': 'poor items recorded (score 0.3–0.9, or rated Poor)',
       'ok': 'no poor item (score 1.0, or rated OK)', 'nocond': 'surveyed, no condition recorded',
       'bridge': 'bridge: not surveyed by NAACC (DOT bridge inspection)', 'none': 'never surveyed'}
# 4 Dec 2026: crossings on the list that are bridges, not culverts (bridges are exempt from NAACC surveys and inspected under the DOT
# bridge programme).  u56970 Commercial St, Fitchburg: Nashua River Watershed Assoc. (U. Adkhamov, 3 Dec 2026); NBI bridge 54 m away
# (built 1939; docs/proto/audit/NBI_INSPECTION.md).
BRIDGES = {'u56970'}


def cond_class(d):
    if d.get('id') in BRIDGES: return 'bridge'
    s = d.get('condition_score'); c = str(d.get('naacc_condition'))
    if s is not None: return 'critical' if s <= 0.2 else 'poor' if s < 1.0 else 'ok'
    return {'Poor': 'poor', 'OK': 'ok', 'no NAACC record': 'none'}.get(c, 'nocond')


def cond_text(d):
    if d.get('id') in BRIDGES: return 'bridge (DOT inspection, not NAACC)'
    s = d.get('condition_score'); c = str(d.get('naacc_condition'))
    if c == 'no NAACC record': return 'never surveyed'
    r = f"rated {c}" if c in ('OK', 'Poor') else 'no overall rating'
    return f"{r}, score {s:.1f}" if s is not None else r


def culverts_v2():
    import inspection_relink as IR
    V = json.load(open(f'{ROOT}/docs/proto/phase1/inspection_v2.json'))['top']
    old = {d['id']: d for d in json.load(open(f'{ROOT}/docs/proto/phase1/parametric_clean.json'))['inspection']['C100']['top']}
    C = json.load(open(f'{ROOT}/docs/network/crossings_all.json')); cix = {r[2]: r for r in C['rows']}
    T = []
    for d in V:
        if d['id'] in old: lon, lat = old[d['id']]['lon'], old[d['id']]['lat']
        elif d['id'] in cix: lon, lat = cix[d['id']][0], cix[d['id']][1]
        else: lon, lat = IR.code_ll(d['id'].split(':')[-1])
        T.append(dict(d, lon=lon, lat=lat, naacc_condition=d['crossing_condition']))
    _culverts_map(dict(inspection={'C100': {'top': T}}), f'{OUT}/culverts_v2.png')


def _culverts_map(J, out, key='C100'):
    from pyproj import Transformer
    T = J['inspection'][key]['top']; tr = Transformer.from_crs(4326, 26986, always_xy=True)
    xy = np.array([tr.transform(d['lon'], d['lat']) for d in T])
    from PIL import Image; img = Image.open(f'{PF.FIG}/aerial_leominster_box_5m.jpg'); X0, Y1, PX = 162000, 928000, 5.0
    med = np.median(xy, 0); far = np.hypot(*(xy - med).T) > 10000          # a culvert far from the rest is listed, with an arrow at the edge
    core = xy[~far] if (~far).sum() >= 2 else xy
    pad = 700; x0, x1 = core[:, 0].min() - pad, core[:, 0].max() + pad; y0, y1 = core[:, 1].min() - pad, core[:, 1].max() + pad
    side = max(x1 - x0, y1 - y0); cx, cy = (x0 + x1) / 2, (y0 + y1) / 2   # square crop: the map panel is square
    x0, x1, y0, y1 = cx - side / 2, cx + side / 2, cy - side / 2, cy + side / 2
    XE, YB = X0 + img.width * PX, Y1 - img.height * PX           # keep the square inside the photo (shift, do not shrink)
    sx = max(0, X0 - x0) - max(0, x1 - XE); sy = max(0, YB - y0) - max(0, y1 - Y1)
    x0, x1, y0, y1 = x0 + sx, x1 + sx, y0 + sy, y1 + sy; cx, cy = cx + sx, cy + sy
    crop = img.crop((int((x0 - X0) / PX), int((Y1 - y1) / PX), int((x1 - X0) / PX), int((Y1 - y0) / PX)))
    a = np.asarray(crop).astype(float) / 255; a = 0.55 + 0.45 * a    # lighten so markers read
    fig = plt.figure(figsize=(12, 7.5)); ax = fig.add_axes([0.01, 0.02, 0.6, 0.96])
    ax.imshow(a, extent=(x0, x1, y0, y1), aspect='auto'); ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_color(GRID)
    # markers closer than ~250 m are fanned out on short leader lines so every number stays readable
    pos = xy.copy(); R = 0.035 * side
    for i in range(len(pos)):
        for j in range(i):
            if not far[i] and not far[j] and np.hypot(*(pos[i] - pos[j])) < R:
                ang = np.pi / 4 + j * 0.9; pos[i] = xy[i] + 1.1 * R * np.array([np.cos(ang), np.sin(ang)])
    for i, (d, (x, y), (px, py)) in enumerate(zip(T, xy, pos), 1):
        col = CONDV2[cond_class(d)]
        if far[i - 1]:   # off the map: arrow on the edge pointing to it, with its distance
            dx, dy = x - cx, y - cy; k = 0.46 * side / max(abs(dx), abs(dy)); ex, ey = cx + dx * k, cy + dy * k
            ax.annotate('', xy=(cx + dx * k * 1.06, cy + dy * k * 1.06), xytext=(ex, ey), arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.5))
            ax.scatter([ex], [ey], s=330, color=col, edgecolor='white', linewidth=2, zorder=3)
            ax.text(ex, ey, str(i), ha='center', va='center', fontsize=9, color='white', fontweight='bold', zorder=4)
            ax.text(ex, ey + 0.035 * side, f"{np.hypot(dx, dy) / 1000:.0f} km", ha='center', fontsize=8.5, color=INK, zorder=4)
            continue
        if (px, py) != (x, y): ax.plot([x, px], [y, py], color='white', lw=1.6, zorder=2); ax.scatter([x], [y], s=18, color=INK, zorder=2)
        ax.scatter([px], [py], s=330, color=col, edgecolor='white', linewidth=2, zorder=3)
        ax.text(px, py, str(i), ha='center', va='center', fontsize=9, color='white', fontweight='bold', zorder=4)
    sb = 1000; bx, by = x1 - sb - 0.04 * (x1 - x0), y0 + 0.04 * (y1 - y0)
    ax.plot([bx, bx + sb], [by, by], color=INK, lw=3, solid_capstyle='butt'); ax.text(bx + sb / 2, by + 0.015 * (y1 - y0), '1 km', ha='center', fontsize=9)
    ax.text(x1 - 0.03 * (x1 - x0), y1 - 0.05 * (y1 - y0), 'N ↑', ha='right', fontsize=10, color=INK)
    tx = fig.add_axes([0.64, 0.0, 0.36, 1.0]); tx.axis('off')
    fig.text(0.64, 0.965, 'Stream crossings to inspect first', fontsize=13, color=INK, va='top')
    fig.text(0.64, 0.925, 'Ranked by added water above the road when the crossing\nopening is fully blocked (Leominster, 11 September 2023 storm).\nList re-issued 30 Nov 2026 with the NAACC records linked;\n#3 Commercial St is a bridge, inspected by the DOT, not NAACC.', fontsize=9, color=INK2, va='top')
    yy = 0.82
    for i, d in enumerate(T, 1):
        col = CONDV2[cond_class(d)]
        tx.scatter([0.03], [yy], s=170, color=col, edgecolor='white', linewidth=1.5, transform=tx.transAxes, clip_on=False)
        tx.text(0.03, yy, str(i), ha='center', va='center', fontsize=8, color='white', fontweight='bold', transform=tx.transAxes)
        road = d['road'] if d['road'] and d['road'].lower() != 'unknown' else 'unnamed road'
        tx.text(0.09, yy + 0.012, f"{road}, {d['town']}", fontsize=9.5, color=INK, va='center', transform=tx.transAxes)
        tx.text(0.09, yy - 0.022, f"+{d['added_over_crest_m']:.2f} m over the road · " + (cond_text(d) if cond_class(d) == 'bridge' else f"NAACC: {cond_text(d)}"), fontsize=8.5, color=INK2,
                va='center', transform=tx.transAxes)
        yy -= 0.065
    used = {cond_class(d) for d in T}   # legend only for classes on the list (4 Dec: 'never surveyed' no longer occurs)
    for j, (k, c) in enumerate([(k, c) for k, c in CONDV2.items() if k in used]):
        tx.scatter([0.03], [0.175 - 0.02 * j], s=50, color=c, transform=tx.transAxes, clip_on=False)
        tx.text(0.06, 0.175 - 0.02 * j, LAB[k], fontsize=7.8, va='center', color=INK2, transform=tx.transAxes)
    tx.text(0, 0.077, 'Score: NAACC Culvert Condition Assessment (structural condition;\n0 = most critical, 1 = good; lowest of the inlet, barrel and outlet\n'
            'items). Without a score: the surveyor\'s overall rating. Not the\naquatic-passage score. Surveys 2017–2025. Photo: MassGIS 2023.', fontsize=7, color=INK2, transform=tx.transAxes, va='top')
    fig.savefig(out, bbox_inches=matplotlib.transforms.Bbox([[0, 0], [12, 7.5]])); plt.close(fig)



def road_grid():
    """Exchange Street, Leominster, 11 Sep 2023 6:50 PM EDT (the How it works close-up): 20 m cells, 10 m dots, second-deepest rule."""
    from matplotlib.colors import LinearSegmentedColormap
    from matplotlib.patches import Rectangle
    SK = f'{ROOT}/docs/how-it-works/sketch'; J = json.load(open(f'{SK}/sketch.json')); dep = np.load(f'{SK}/depth.npy').astype(float)
    ex = next(r for r in J['roads'] if r['name'] == 'Exchange Street' and r['st'] == 'closed')
    P = np.vstack([np.array(p) for p in ex['parts']]); pad = 110
    x0, x1, y0, y1 = P[:, 0].min() - pad, P[:, 0].max() + pad, P[:, 1].min() - pad, P[:, 1].max() + pad
    cmap = LinearSegmentedColormap.from_list('d', ['#d6e9f8', '#6fa8dc', '#1f4e8c', '#0b2552'])
    fig = plt.figure(figsize=(13, 6.6)); ax = fig.add_axes([0.01, 0.04, 0.64, 0.9])
    for rr in range(int(y0 // 20), int(y1 // 20) + 1):
        for cc in range(int(x0 // 20), int(x1 // 20) + 1):
            if not (0 <= rr < dep.shape[0] and 0 <= cc < dep.shape[1]): continue
            v = dep[rr, cc]
            ax.add_patch(Rectangle((cc * 20, rr * 20), 20, 20, fc=cmap(min(v / 1.0, 1)) if v >= 0.01 else 'white', ec='#c9c9c9', lw=0.4))
    for q in J['roads']:
        if q['id'] == ex['id']: continue
        for part in q['parts']:
            a = np.array(part)
            if ((a[:, 0] > x0) & (a[:, 0] < x1) & (a[:, 1] > y0) & (a[:, 1] < y1)).any(): ax.plot(a[:, 0], a[:, 1], color='#8a8a8a', lw=3, zorder=3, solid_capstyle='round')
    for part in ex['parts']:
        a = np.array(part); ax.plot(a[:, 0], a[:, 1], color='#d03b3b', lw=7, alpha=0.55, zorder=4, solid_capstyle='round')
    dots = []
    for part in ex['parts']:
        Pp = np.array(part)
        for a_, b_ in zip(Pp[:-1], Pp[1:]):
            L = np.hypot(*(b_ - a_))
            for t in np.arange(0, L, 10.0):
                qq = a_ + (b_ - a_) * t / max(L, 1e-6); cc, rr = int(qq[0] // 20), int(qq[1] // 20)
                dots.append((qq, float(dep[rr, cc]) if 0 <= rr < dep.shape[0] and 0 <= cc < dep.shape[1] else 0.0))
    for qq, v in dots:
        ax.scatter([qq[0]], [qq[1]], s=34, color=cmap(min(v, 1)) if v >= 0.01 else 'white', edgecolor='#333' if v < 0.01 else 'white', lw=1, zorder=5)
    srt = sorted(dots, key=lambda q: -q[1]); (q1, v1), (q2, v2) = srt[0], srt[1]
    mid = P[len(P) // 2]
    ax.annotate(f"model reading for this segment: {ex['d']} cm ≥ 30 cm\n(second-deepest dot, read on the road crest,\nwater present before the rain removed)\n→ segment closed",
                mid, xytext=(x0 + 15, y1 - 60), fontsize=9.5, color='#a02525', fontweight='bold', va='bottom',
                bbox=dict(boxstyle='round,pad=0.3', fc='white', ec='#a02525', lw=0.8), arrowprops=dict(arrowstyle='-', color='#a02525', lw=1))
    for e in (P[0], P[-1]): ax.scatter([e[0]], [e[1]], marker='s', s=70, color=INK, zorder=7)
    ax.set_xlim(x0, x1); ax.set_ylim(y1, y0); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([])
    for s_ in ax.spines.values(): s_.set_color(GRID)
    ax.plot([x1 - 130, x1 - 30], [y1 - 25, y1 - 25], color=INK, lw=3); ax.text(x1 - 80, y1 - 35, '100 m', ha='center', fontsize=9)
    n = len(dots); wet = sum(v >= 0.30 for _, v in dots)
    tx = fig.add_axes([0.67, 0.04, 0.32, 0.9]); tx.axis('off')
    tx.text(0, 0.98, 'From flood cells to a closed road', fontsize=13, color=INK, va='top')
    tx.text(0, 0.92, f'Exchange Street, Leominster, 11 Sep 2023, 6:50 PM\n(model replay; reported by the NWS at 5:10 PM)', fontsize=9, color=INK2, va='top')
    steps = ['The flood model gives water depth on 20 m cells\n(blue squares, darker = deeper; white = dry).',
             f'Dots every 10 m along the road segment read the\ncell under them ({n} dots), moved to the road crest\nwhen a neighbouring cell is higher.',
             'The segment uses its second-deepest dot, so one\nwet pixel cannot close a road.',
             'At 30 cm or more a car stalls (Pregnolato et al.\n2017): the segment is closed; for access, its\nflooded stretch is taken out of the network and\nthe dry ends stay joined to their junctions.',
             'Detours and lost access are then computed on the\nnetwork without the flooded stretch. A side street\nthat joins the segment stays connected through the\ndry end on its side; one that joins inside the flooded\nstretch is cut off (28 % of District 3 segments have\na side street joining mid-segment).']
    for i, s_ in enumerate(steps):
        tx.text(0, 0.82 - i * 0.13, f'{i + 1}', fontsize=12, color='#d03b3b', fontweight='bold', va='top'); tx.text(0.06, 0.82 - i * 0.13, s_, fontsize=9.4, color=INK, va='top')
    tx.text(0, 0.06, 'Red band: the closed segment. Grey: other roads.\nSources: Mass Flood Watch replay of the 11 Sep 2023 storm (LISFLOOD-FP, 20 m);\nMassDOT Road Inventory; closure depth Pregnolato et al. (2017).',
            fontsize=7.8, color=INK2, va='bottom')
    fig.savefig(f'{OUT}/road_grid.png', dpi=300); plt.close(fig)
    return dict(dots=n, wet=wet, deepest_cm=round(v1 * 100), second_cm=round(v2 * 100), seg_d=ex['d'])


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    model_picture(); validation(); culverts_v2(); print(road_grid())
