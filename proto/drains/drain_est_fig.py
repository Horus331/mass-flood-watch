#!/usr/bin/env python3
"""Figure for DRAIN_EST1/2 (25 Dec 2026): where pipes are mapped, the estimate elsewhere, and the town-by-town test."""
import json, os, numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); D = os.path.join(R, 'docs/proto/drains')
A, B = (json.load(open(os.path.join(D, f))) for f in ('DRAIN_EST1.json', 'DRAIN_EST2.json'))
m = np.load('/tmp/drain_half_mids.npy'); p = np.load('/tmp/drain_half_p.npy'); tr = np.load('/tmp/drain_half_tr.npy'); y = np.load('/tmp/drain_half_y.npy')
fig = plt.figure(figsize=(15, 6.2)); g = fig.add_gridspec(1, 3, width_ratios=[1.15, 1, 1])
ax = fig.add_subplot(g[0]); o = ~tr
ax.scatter(m[o, 0] / 1000, m[o, 1] / 1000, c=p[o], s=1.2, cmap='viridis', vmin=0, vmax=1, rasterized=True)
ax.scatter(m[tr & (y == 0), 0] / 1000, m[tr & (y == 0), 1] / 1000, s=1.2, c='#bbbbbb', rasterized=True, label='mapped town, no pipe')
ax.scatter(m[tr & (y == 1), 0] / 1000, m[tr & (y == 1), 1] / 1000, s=1.2, c='#d62728', rasterized=True, label='mapped pipe along half the road (13 towns)')
lo, hi = np.percentile(m, 0.2, axis=0) / 1000, np.percentile(m, 99.8, axis=0) / 1000; ax.set_xlim(lo[0], hi[0]); ax.set_ylim(lo[1] - 12, hi[1]); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([]); ax.legend(loc='lower left', fontsize=8, markerscale=6)
ax.set_title('District 3 roads: red/grey = mapped towns,\ncolour = estimated chance of pipes elsewhere', fontsize=10)
ax = fig.add_subplot(g[1]); towns = list(A['models'][A['chosen']]['towns']); k = np.arange(len(towns))
a1 = [A['models'][A['chosen']]['towns'][t]['auc'] for t in towns]; a2 = [B['models'][B['chosen']]['towns'][t]['auc'] for t in towns]
ax.barh(k + 0.2, a1, 0.4, color='#1f77b4', label=f"try 1 (mean {A['models'][A['chosen']]['mean_auc']:.2f})")
ax.barh(k - 0.2, a2, 0.4, color='#ff7f0e', label=f"try 2 (mean {B['models'][B['chosen']]['mean_auc']:.2f})")
ax.axvline(0.65, color='k', ls='--', lw=1); ax.text(0.652, len(towns) - 0.4, 'bar: every town 0.65', fontsize=8)
ax.set_yticks(k); ax.set_yticklabels(towns, fontsize=8); ax.set_xlim(0.5, 1); ax.invert_yaxis()
ax.set_xlabel('how well it finds the piped roads in a town it never saw (AUC)'); ax.legend(fontsize=8, loc='lower right')
ax.set_title('Test: each town hidden in turn', fontsize=10)
ax = fig.add_subplot(g[2])
for M, c, lab in ((A, '#1f77b4', 'try 1'), (B, '#ff7f0e', 'try 2')):
    T = M['models'][M['chosen']]['towns']; ax.scatter([T[t]['mapped_share'] * 100 for t in towns], [T[t]['predicted_share'] * 100 for t in towns], c=c, label=lab)
ax.plot([0, 100], [0, 100], 'k-', lw=0.8); ax.fill_between([0, 100], [-15, 85], [15, 115], color='0.9', zorder=0)
ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.set_xlabel('% of road piped, from the town map'); ax.set_ylabel('% estimated, town hidden')
ax.set_title('Town totals (grey band = within 15 points)', fontsize=10); ax.legend(fontsize=8)
fig.suptitle('Drainage estimate from the pipes we hold: does not pass its test (both tries), so it stays out of the ranking', fontsize=12)
fig.tight_layout(); fig.savefig(os.path.join(D, 'DRAIN_EST_MAP.png'), dpi=130)
