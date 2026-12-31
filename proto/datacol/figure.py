"""One picture of what the open sources gave: storm days by town (shade) and the few named streets (points)."""
import csv, gzip, os, sys, collections, numpy as np, datetime as dt
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT); sys.path[:0] = ['proto', 'proto/datacol']
from flood_sources_log import towns
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as P, Patch
from matplotlib.lines import Line2D
R = list(csv.DictReader(gzip.open('docs/proto/datacol/placed/new_records.csv.gz', 'rt'))); T = towns(); INK, MUT = '#191919', '#666666'
new = collections.defaultdict(set)
for r in R:
    if r['storm_known'] == 'False' and float(r['rain_event_in']) >= 1 and r['date'] >= '2002' and not r['source'].startswith(('rain obs', 'river')): new[r['town']].add(r['date'])
C = ['#efefef', '#cce3fd', '#9dc8f7', '#519ced', '#1b64be']; B = [(0, 0), (1, 2), (3, 5), (6, 10), (11, 99)]; col = lambda n: C[next(i for i, (a, b) in enumerate(B) if a <= n <= b)]
plt.rcParams['font.family'] = 'DejaVu Sans'; f, ax = plt.subplots(figsize=(11, 9), dpi=150)
for n, rs in T.items():
    for q in rs: ax.add_patch(P(np.asarray(q), closed=True, fc=col(len(new[n])), ec='white', lw=1))
SHUT = __import__('json').load(open('docs/proto/datacol/placed/summary.json'))['TOTAL']['street_leads_in_test_storms']; road = {}; riv = {}; shut = {}      # shut: storms kept for testing, counted but not drawn
for r in R:
    if not r['lon']: continue
    k = (r['town'], r['road'])
    if r['source'].startswith(('news', 'NWS', 'weather app')) and r['accuracy'] in ('street point', 'named road') and float(r['rain_event_in']) >= 1 and r['place_known'] == 'False': (road if r['storm_role'] in ('open', 'development') else shut)[k] = (float(r['lon']), float(r['lat']))
    if r['source'].startswith('river'): riv[k] = (float(r['lon']), float(r['lat']))
for d, c, m, s in ((road, '#f47230', 'o', 52), (riv, '#00b894', 'D', 56)):
    if d: ax.scatter(*zip(*d.values()), s=s, c=c, marker=m, ec='white', lw=1.2, zorder=5)
OFF = {'WAYLAND': (.005, .022), 'MEDFIELD': (0, -.018), 'LEOMINSTER': (-.02, .012), 'FITCHBURG': (0, .02), 'WORCESTER': (0, .003), 'FRAMINGHAM': (-.005, .02), 'WESTFORD': (.012, -.01), 'WEBSTER': (0, .012), 'MARLBOROUGH': (0, .014)}
for n in ('WORCESTER', 'LEOMINSTER', 'FITCHBURG', 'FRAMINGHAM', 'WAYLAND', 'PEPPERELL', 'TOWNSEND', 'WEBSTER', 'STURBRIDGE', 'GARDNER', 'HOLLISTON', 'FRANKLIN', 'MARLBOROUGH', 'MILFORD', 'WESTFORD', 'MEDFIELD', 'NORTHBRIDGE', 'BARRE', 'SPENCER'):
    if n in T: q = np.asarray(max(T[n], key=len)); x, y = (q.min(0) + q.max(0)) / 2; dx, dy = OFF.get(n, (0, 0)); ax.text(x + dx, y + dy, n.title(), ha='center', va='center', fontsize=8.5, color='white' if col(len(new[n])) == C[4] else INK, zorder=6, path_effects=[__import__('matplotlib.patheffects', fromlist=['x']).withStroke(linewidth=2, foreground=col(len(new[n])), alpha=.8)])
ax.autoscale_view(); ax.set_aspect(1 / np.cos(np.radians(42.3))); ax.axis('off')
H = [Patch(fc=c, ec='#cccccc', label=l) for c, l in zip(C, ('none', '1 to 2', '3 to 5', '6 to 10', '11 or more'))]
l1 = ax.legend(handles=H, title='Flood days we did not have, since 2002', loc='upper left', bbox_to_anchor=(0, 0), ncol=5, frameon=False, fontsize=9.5, title_fontsize=10, alignment='left'); ax.add_artist(l1)
K = [Line2D([], [], marker='o', ls='', ms=8, mfc='#f47230', mec='white', label=f'Street named in the news, by the weather service or by an app user, new to us ({len(road)}).\n{SHUT} more fall in storms kept for testing and are not drawn')]
if riv: K.append(Line2D([], [], marker='D', ls='', ms=8, mfc='#00b894', mec='white', label=f'Road known to flood at a set river height ({len(riv)}), dates worked out from the gauge'))
ax.legend(handles=K, loc='upper left', bbox_to_anchor=(0, -.075), frameon=False, fontsize=9.5, alignment='left')
f.suptitle('Many new flood days, still few proven streets', x=.125, y=.955, ha='left', fontsize=17, color=INK, weight='bold')
f.text(.125, .905, 'MassDOT District 3. Shade: days with at least 1 inch of rain and a flood claim, news story, rail alert, app report or weather statement.\nNews streets were read by a machine and still need checking.', ha='left', va='center', fontsize=10, color=MUT)
o = sys.argv[1]; f.savefig(o, bbox_inches='tight', facecolor='white'); print(o, len(road), len(riv), sorted(((len(v), k) for k, v in new.items()), reverse=True)[:8], sum(1 for n in T if new[n]))
