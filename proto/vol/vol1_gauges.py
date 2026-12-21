"""VOL1 step 1 gauges (descriptive, PREREG_VOL1 Amendment 3): USGS rise error per bed and arm from score.json -> docs/proto/vol/VOL1_GAUGES.{json,md,png}."""
import json, os
import numpy as np
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
B = os.path.join(ROOT, 'docs/proto/vol/vol1_v1'); OUT = os.path.join(ROOT, 'docs/proto/vol')
BEDS = ['sep2023', 'ev20170712', 'ev20221222', 'ev20230702', 'ev20231218']; ARMS = 'abcd'
NAME = dict(a='A control', b='B connected pavement', c='C smaller first soak-in', d='D both')
rows = []
for bed in BEDS:
    for a in ARMS:
        s = json.load(open(os.path.join(B, f'vol1_{bed}_{a}', 'score.json')))
        for g in s['gauges']:
            rows.append(dict(bed=bed, arm=a, site=g['site'], name=g['name'], km2=g['drain_km2'], obs=g['obs_rise_m'], model=g['model_rise_m'], err=g['rise_error_m']))
mean = {a: round(float(np.mean([abs(r['err']) for r in rows if r['arm'] == a])), 3) for a in ARMS}
bias = {a: round(float(np.mean([r['err'] for r in rows if r['arm'] == a])), 3) for a in ARMS}
json.dump(dict(made_by='proto/vol/vol1_gauges.py', mean_abs_rise_error_m=mean, mean_bias_m=bias, rows=rows), open(os.path.join(OUT, 'VOL1_GAUGES.json'), 'w'), indent=1)
L = ['# VOL1 step 1: USGS gauge rise, arms A-D (descriptive; PREREG_VOL1 Amendment 3)', '',
     '| arm | mean abs rise error (m), all gauge-storm pairs | mean bias (m) |', '|---|---|---|'] + [f'| {NAME[a]} | {mean[a]} | {bias[a]} |' for a in ARMS]
L += ['', '| bed | gauge | km2 | observed rise m | ' + ' | '.join(NAME[a] for a in ARMS) + ' |', '|---' * 8 + '|']
keys = sorted({(r['bed'], r['site']) for r in rows}, key=lambda k: (BEDS.index(k[0]), k[1]))
for b, s in keys:
    R = {r['arm']: r for r in rows if r['bed'] == b and r['site'] == s}
    L.append(f"| {b} | {R['a']['name'][:30]} | {R['a']['km2']:.0f} | {R['a']['obs']} | " + ' | '.join(str(R[a]['model']) for a in ARMS) + ' |')
L += ['', 'ev20230702 has no gauge in its box.']
open(os.path.join(OUT, 'VOL1_GAUGES.md'), 'w').write('\n'.join(L) + '\n')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(12, 5.5)); x = np.arange(len(keys)); col = dict(a='#9e9e9e', b='#1f77b4', c='#2ca02c', d='#d62728')
ax.bar(x - 0.4, [next(r['obs'] for r in rows if (r['bed'], r['site']) == k) for k in keys], 0.16, color='k', label='observed rise (USGS)')
for i, a in enumerate(ARMS):
    ax.bar(x - 0.24 + i * 0.16, [next(r['model'] for r in rows if (r['bed'], r['site']) == k and r['arm'] == a) for k in keys], 0.16, color=col[a], label=NAME[a])
lab = {'01094400': 'N. Nashua, Fitchburg', '01094500': 'N. Nashua, Leominster', '01097000': 'Assabet, Maynard', '01097300': 'Nashoba Brook, Acton'}
ax.set_xticks(x); ax.set_xticklabels([f"{b}\n{lab.get(s, s)}" for b, s in keys], fontsize=8.5); ax.set_ylabel('river rise during the storm (m)')
ax.legend(frameon=False, fontsize=9.5); ax.spines[['top', 'right']].set_visible(False)
ax.set_title(f"River gauges: average miss {mean['a']} m now, {mean['c']} m with the smaller first soak-in (C)", fontsize=12)
fig.tight_layout(); fig.savefig(os.path.join(OUT, 'VOL1_GAUGES.png'), dpi=110)
print(mean, bias)
