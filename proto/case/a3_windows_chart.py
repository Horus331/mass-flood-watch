"""Figure: rain in the re-set windows of the 19 Amendment 3 storms (docs/proto/events_open/A3_WINDOWS.png)."""
import csv, json, os
import numpy as np
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
A = json.load(open(os.path.join(ROOT, 'docs/proto/events_open/a3_windows_actions.json')))['storms']
S = {r['id']: r for r in csv.DictReader(open(os.path.join(ROOT, 'docs/proto/events/storms.csv')))}
B = {}
for d in os.listdir(os.path.join(ROOT, 'docs/proto/events_open/base_v1')):
    f = os.path.join(ROOT, 'docs/proto/events_open/base_v1', d, 'flood_meta.json')
    if os.path.exists(f): B[d.split('_')[1]] = json.load(open(f)).get('rain_total_max_mm')
ids = sorted(A); x = np.arange(len(ids))
old = [B.get(k) or 0 for k in ids]; new = [A[k].get('block_d3_max_mm') or 0 for k in ids]; half = [0.5 * float(S[k]['rain_total_p50_in']) * 25.4 for k in ids]
col = ['#9e9e9e' if A[k]['status'] == 'dropped' else '#ff7f0e' if A[k].get('short_block') else '#2ca02c' for k in ids]
fig, ax = plt.subplots(figsize=(13, 5.5))
ax.bar(x - 0.2, old, 0.4, color='#d62728', label='First run: rain the model got (mm)')
ax.bar(x + 0.2, new, 0.4, color=col, label='New window: most rain in the area (mm)')
ax.scatter(x, half, marker='_', s=400, color='k', zorder=3, label='Half of the storm\'s middle station total (the check line)')
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
h = [Patch(color='#d62728', label='First run: rain the model got (mm)'), Patch(color='#2ca02c', label='New window, full 48 h: most rain in the area (mm)'),
     Patch(color='#ff7f0e', label='New window, short (under 48 h)'), Patch(color='#9e9e9e', label='Dropped (no rain in its window)'),
     Line2D([], [], color='k', lw=2, label="Check line: half of the storm's middle station total")]
ax.legend(handles=h, fontsize=9, frameon=False, loc='upper left'); ax.set_xticks(x); ax.set_xticklabels([k[2:] for k in ids], rotation=60, fontsize=8)
ax.set_ylabel('mm'); ax.spines[['top', 'right']].set_visible(False)
ax.set_title(f"19 open storms whose first run missed the rain: {sum(A[k]['status'] == 'rerun' for k in ids)} rerun with a new window, "
             f"{sum(A[k]['status'] == 'dropped' for k in ids)} dropped", fontsize=12)
fig.tight_layout(); fig.savefig(os.path.join(ROOT, 'docs/proto/events_open/A3_WINDOWS.png'), dpi=105)
