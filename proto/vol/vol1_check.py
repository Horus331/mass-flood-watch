"""VOL1 post-hoc check beds (PREREG_VOL1, descriptive only): docs/proto/vol/vol1_check_v1 -> docs/proto/vol/VOL1_CHECK.{md,png}."""
import json, os
import numpy as np
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
B = os.path.join(ROOT, 'docs/proto/vol/vol1_check_v1'); OUT = os.path.join(ROOT, 'docs/proto/vol')
BEDS = ['ev20180814w3', 'ev20230706w3', 'ev20250510w3']; ARMS = 'abcd'
NAME = dict(a='A control', b='B connected pavement', c='C smaller first soak-in', d='D both')
R = {}
for b in BEDS:
    for a in ARMS:
        d = os.path.join(B, f'vol1c_{b}_{a}'); s = json.load(open(os.path.join(d, 'score_v2.json')))['domains']['box']; m = json.load(open(os.path.join(d, 'flood_meta.json')))
        R[b, a] = dict(flagged=s['rule']['k'], hits3=s['shares']['0.03']['site_hits'], hits10=s['shares']['0.1']['site_hits'], sites=s['n_sites'],
                       wet_km2=m.get('peak_wet_km2'), rain_max=m['rain_total_max_mm'])
L = ['# VOL1 post-hoc check beds (descriptive; not used for step 1 or the step 2 pick)', '',
     'Three Amendment 3 reruns with ample rain that stayed dry in MISS1. Published + written records (open storms have no audit file).', '',
     '| storm | rain max mm | sites | ' + ' | '.join(f'{NAME[a]}: wet km2 / flagged / 3 % hits / 10 % hits' for a in ARMS) + ' |', '|---' * 7 + '|']
for b in BEDS:
    L.append(f"| {b} | {R[b, 'a']['rain_max']} | {R[b, 'a']['sites']} | " + ' | '.join(f"{R[b, a]['wet_km2']} / {R[b, a]['flagged']} / {R[b, a]['hits3']:g} / {R[b, a]['hits10']:g}" for a in ARMS) + ' |')
tot = {a: sum(R[b, a]['hits3'] for b in BEDS) for a in ARMS}
L += ['', f"At 3 %: A {tot['a']:g} of 9, B {tot['b']:g}, C {tot['c']:g}, D {tot['d']:g} (all hits in ev20180814w3). The new settings raise the flooded area "
      'about 4-8 times, but the report sites stay dry: more water alone does not reach them here. See SITEDIST1 (PREREG_SITEDIST1.md).']
open(os.path.join(OUT, 'VOL1_CHECK.md'), 'w').write('\n'.join(L) + '\n')
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, (a1, a2) = plt.subplots(1, 2, figsize=(14, 5)); x = np.arange(len(BEDS)); col = dict(a='#9e9e9e', b='#1f77b4', c='#2ca02c', d='#d62728')
for i, a in enumerate(ARMS):
    a1.bar(x + (i - 1.5) * 0.2, [R[b, a]['wet_km2'] for b in BEDS], 0.2, color=col[a], label=NAME[a])
    a2.bar(x + (i - 1.5) * 0.2, [R[b, a]['hits3'] for b in BEDS], 0.2, color=col[a], label=NAME[a])
lab = ['14 Aug 2018', '6 Jul 2023', '10 May 2025']
for ax, t, yl in ((a1, 'Flooded area grows a lot', 'peak flooded area (km2)'), (a2, 'Reported sites caught (of 3 each) barely move', 'sites caught at the 3 % budget')):
    ax.set_xticks(x); ax.set_xticklabels(lab); ax.set_title(t, fontsize=12); ax.set_ylabel(yl); ax.spines[['top', 'right']].set_visible(False)
a2.set_ylim(0, 3); a1.legend(frameon=False, fontsize=9)
fig.suptitle('Check storms: more water, but not where people reported flooding', fontsize=13); fig.tight_layout(rect=(0, 0, 1, 0.94))
fig.savefig(os.path.join(OUT, 'VOL1_CHECK.png'), dpi=110); print(tot)
