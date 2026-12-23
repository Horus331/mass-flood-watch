"""3-week MFW plan figure (21 Dec 2026 - 10 Jan 2027): docs/agent/PLAN_3WEEKS.png."""
import datetime as dt, os
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.dates as md
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
D = lambda m, d: dt.date(2027 if m == 1 else 2026, m, d)
rows = [  # label, start, end, colour, kind  (revised 23 Dec 2026: ranking fix after the storm; decision 7 Jan with a fallback)
 ('Why does the model miss? (done 21 Dec)', D(12, 21), D(12, 21), '#d62728', 'core'),
 ('First fix, more water (VOL1): not adopted 22 Dec', D(12, 21), D(12, 22), '#d62728', 'side'),
 ('Low-ground map v2 (HAND2): built 23 Dec', D(12, 23), D(12, 23), '#ff7f0e', 'side'),
 ('24 Dec storm: live test, then score', D(12, 22), D(12, 27), '#1f77b4', 'test'),
 ('28 Dec storm: live test if it comes, then score', D(12, 27), D(12, 31), '#1f77b4', 'test'),
 ('Ranking fix: rules first (model water + H×V×C + low ground)', D(12, 26), D(12, 27), '#d62728', 'core'),
 ('Build + tune the ranking fix on the open storms', D(12, 28), D(1, 4), '#d62728', 'core'),
 ('One test on the 23 held-out storms (aim 32 %)', D(1, 5), D(1, 7), '#2ca02c', 'core'),
 ('Pass: live + changelog; then joint settings tune', D(1, 7), D(1, 10), '#2ca02c', 'core'),
 ('Miss: change approach (static H×V×C 29.3 % on same sites; test it)', D(1, 7), D(1, 10), '#9467bd', 'core'),
 ('10/100-year road list for Prof. Tao (dike check)', D(12, 28), D(1, 2), '#8c564b', 'side'),
 ('Figures for the January advisor meeting', D(1, 7), D(1, 10), '#7f7f7f', 'side'),
]
dec = [(D(12, 21), 'Biggest cause named'), (D(1, 7), 'Decision 7 Jan: adopt, or change approach')]
fig, ax = plt.subplots(figsize=(13, 6.5))
for i, (lab, a, b, c, k) in enumerate(rows[::-1]):
    ax.barh(i, (b - a).days + 1, left=md.date2num(a), color=c, alpha=0.85 if k != 'side' else 0.55, height=0.6)
ax.set_yticks(range(len(rows))); ax.set_yticklabels([r[0] for r in rows[::-1]], fontsize=10.5)
for d, t in dec:
    ax.axvline(md.date2num(d) + 1, color='k', ls='--', lw=1); ax.text(md.date2num(d) + (0.9 if d.month == 1 else 1.1), len(rows) - 0.4, t, fontsize=10, va='bottom', ha='right' if d.month == 1 else 'left')
for d in (D(12, 24), D(12, 25), D(12, 31), D(1, 1)):
    ax.axvspan(md.date2num(d), md.date2num(d) + 1, color='#eeeeee', zorder=0)
ax.text(md.date2num(D(12, 24)) + 1, -1.15, 'holidays: Turing may be slow', ha='center', fontsize=9, color='#555')
ax.xaxis_date(); ax.xaxis.set_major_locator(md.DayLocator(interval=2)); ax.xaxis.set_major_formatter(md.DateFormatter('%b %d'))
ax.set_xlim(md.date2num(D(12, 21)), md.date2num(D(1, 11))); ax.set_ylim(-1.5, len(rows) + 0.6)
for w, d in (('Week 1', D(12, 21)), ('Week 2', D(12, 28)), ('Week 3', D(1, 4))):
    ax.text(md.date2num(d) + 0.1, -1.45, w, fontsize=10, weight='bold')
ax.spines[['top', 'right']].set_visible(False); plt.xticks(rotation=0, fontsize=9)
ax.set_title('Mass Flood Watch to 10 Jan (revised 23 Dec): one ranking fix, one held-out test, decision 7 Jan', fontsize=12)
fig.tight_layout(); out = os.path.join(ROOT, 'docs/agent/PLAN_3WEEKS.png'); fig.savefig(out, dpi=110); print(out)
