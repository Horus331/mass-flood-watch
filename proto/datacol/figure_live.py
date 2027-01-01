"""One picture: the live feeds worth plugging in (map), and the which-storm test (bars). python figure_live.py out.png"""
import csv, gzip, json, os, re, sys, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(ROOT); sys.path[:0] = ['proto', 'proto/datacol']
from flood_sources_log import towns, town_at
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon as P, Patch
from matplotlib.lines import Line2D
L = 'docs/proto/datacol/_logs/'; T = towns(); INK, MUT, BLUE, ORA, AQUA = '#191919', '#666666', '#257de0', '#f47230', '#00b894'; C = set(eval(re.search(r'towns with a rain value (\[.*\])', open(L + 'live_rainy.log').read())[1]))
D = dict(HVDM3='d', CHLM3='d', FSKM3='d', STBM3='d', BRRM3='d', RYLM3='d', ATLM3='d', UXBM3='d'); pos = {m[1]: (float(m[3]), float(m[2])) for m in re.finditer(r'(?m)^(\w{5}) .*? (4\d\.\d+) (-7\d\.\d+) 20', open(L + 'live_iem.log').read())}; dam = [pos[k] for k in D if k in pos]
u = open(L + 'live_usgs.log').read(); W = [(-(int(m[3]) + int(m[4]) / 60 + int(m[5]) / 3600), int(m[1][:2]) + int(m[1][2:4]) / 60 + int(m[1][4:6]) / 3600) for m in re.finditer(r"USGS-(4\d{5})(0)(7\d)(\d\d)(\d\d)\d\d', '[^']+', 'ft', '2027-01-01", u)]
wc = [(float(r['lon']), float(r['lat'])) for r in csv.DictReader(gzip.open('docs/proto/datacol/worcester/calls.csv.gz', 'rt')) if r['type'] == 'Flooding Condition on Street' and r['lat']]; print(len(C), len(dam), len(W), len(wc))
plt.rcParams['font.family'] = 'DejaVu Sans'; f = plt.figure(figsize=(15, 8.6), dpi=140); ax = f.add_axes([.02, .17, .50, .68]); bx = f.add_axes([.765, .25, .22, .52])
for n, rs in T.items():
    for q in rs: ax.add_patch(P(np.asarray(q), closed=True, fc='#cce3fd' if n in C else '#efefef', ec='white', lw=1))
ax.scatter(*zip(*wc), s=5, c=ORA, lw=0, zorder=4); ax.scatter(*zip(*W), s=52, c=AQUA, marker='^', ec='white', lw=1.1, zorder=5); ax.scatter(*zip(*dam), s=70, c=BLUE, marker='s', ec='white', lw=1.3, zorder=6)
for n in ('WORCESTER', 'FITCHBURG', 'FRAMINGHAM', 'WEBSTER', 'GARDNER', 'MILFORD', 'GROTON'):
    q = np.asarray(max(T[n], key=len)); x, y = (q.min(0) + q.max(0)) / 2; ax.text(x, y + {'WORCESTER': .066, 'FRAMINGHAM': -.022}.get(n, 0), n.title(), ha='center', va='center', fontsize=9.5, color=INK)
ax.set_xlim(-72.32, -71.2); ax.set_ylim(41.99, 42.76); ax.set_aspect(1 / np.cos(np.radians(42.3))); ax.axis('off')
ax.legend(handles=[Patch(fc='#cce3fd', label=f'Town with a citizen station sending rain now ({len(C)} of {len(T)})'), Patch(fc='#efefef', ec='#cccccc', label='Town without one'), Line2D([], [], marker='s', ls='', ms=8, mfc=BLUE, mec='white', label=f'Army Corps flood dam, every 15 minutes ({len(dam)})'), Line2D([], [], marker='^', ls='', ms=8.5, mfc=AQUA, mec='white', label=f'Ground water well, live today ({len(W)})'), Line2D([], [], marker='o', ls='', ms=4, mfc=ORA, mec=ORA, label=f'Street-flooding call to Worcester, 2015 to now ({len(wc):,})')], loc='upper left', bbox_to_anchor=(-.09, .02), ncol=2, frameon=False, fontsize=9.5, columnspacing=1.2, handletextpad=.5)
ax.set_title('Free live feeds with no key', loc='left', fontsize=13, color=INK, weight='bold')
r = json.load(open('docs/proto/datacol/when/result.json')); N = [('formula, rain only', 'Formula, rain measures only'), ('most rain in 3 hours', 'Most rain in 3 hours'), ('formula, all feeds', 'Formula, all feeds'), ('most rain in 1 hour', 'Most rain in 1 hour'), ('most rain in 15 minutes', 'Most rain in 15 minutes'), ('rain in 24 hours', 'Rain in 24 hours (today\'s yardstick)'), ('ground water before', 'Ground water the day before'), ('river flow before', 'River flow the day before'), ('pond level before', 'Dam pool the day before')]
for i, (k, l) in enumerate(N):
    s = r['lists'][k]['score']; y = len(N) - i; c = ORA if k == 'rain in 24 hours' else BLUE; bx.plot([50, s], [y, y], color=c, lw=9, solid_capstyle='butt'); bx.text(s + (1 if s >= 50 else -1), y, f'{s:.0f}', va='center', ha='left' if s >= 50 else 'right', fontsize=10.5, color=INK); bx.text(36, y, l, va='center', ha='right', fontsize=10.5, color=INK)
bx.axvline(50, color=MUT, lw=1); bx.set_xlim(38, 100); bx.set_ylim(.3, len(N) + .7); bx.set_yticks([]); bx.set_xticks([50, 75, 100]); bx.tick_params(length=0, labelsize=9.5, colors=MUT); [s.set_visible(False) for s in bx.spines.values()]
f.text(.60, .855, 'Which storm floods Worcester streets?', fontsize=13, color=INK, weight='bold'); f.text(.60, .812, f"Share of pairs (a day with flood calls, a wet day without) put in the right order.\n50 is a coin toss. {r['flood']} flood days, {r['days'] - r['flood']} quiet wet days, 2015 to 2026.", fontsize=10, color=MUT, va='center')
g = r['lists']['formula, all feeds']; f.text(.60, .155, f"Formula with all feeds against 24 hour rain: {g['gain']:+.1f} points (likely range {g['low']:+.1f} to {g['high']:+.1f}).\nPass mark set before the test: +3 and a range above 0. " + ('Passed.' if r['passed'] else 'Not passed.') + "\nThe gain comes from short bursts of rain. Wells, river and dam pool added nothing.\nOne city. Storms kept for testing were left out.", fontsize=10, color=MUT, va='center')
f.suptitle(sys.argv[2] if len(sys.argv) > 2 else 'Live feeds', x=.02, y=.965, ha='left', fontsize=18, color=INK, weight='bold'); f.text(.02, .905, 'MassDOT District 3, read January 1, 2027. Flood calls: City of Worcester, MA. Stations: NOAA, US Army Corps of Engineers, USGS, Iowa Environmental Mesonet.', fontsize=10, color=MUT)
f.savefig(sys.argv[1], facecolor='white'); print(sys.argv[1])
