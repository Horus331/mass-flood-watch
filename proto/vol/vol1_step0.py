"""VOL1 step 0 (descriptive, no new runs): where the rain goes before the flood solver, from each run's flood_meta.json.
rain (box mean, mm) -> excess after the curve number (excess_in_mean_mm) -> excess after the extra 2 mm/h soak-in (excess_out_mean_mm),
against the share of road segments with 0.10 m or more of water (MISS1.json wet_share).  Dev + open runs only (no held-out, no locked).
Writes docs/proto/vol/VOL1_STEP0.{json,md,png}.
"""
import glob, json, os
import numpy as np
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
OUT = os.path.join(ROOT, 'docs/proto/vol'); os.makedirs(OUT, exist_ok=True)
M = json.load(open(os.path.join(ROOT, 'docs/proto/case/MISS1.json'))); R = {r['run']: r for r in M['runs']}
rows = []
for f in sorted(glob.glob(os.path.join(ROOT, 'docs/proto/events_open/*/open*_base/flood_meta.json'))) + \
         sorted(glob.glob(os.path.join(ROOT, 'docs/proto/lit/segpd/inf1_sep2023*/flood_meta.json'))) + sorted(glob.glob(os.path.join(ROOT, 'docs/proto/lit/segpd/inf1_aug2021*/flood_meta.json'))):
    run = os.path.basename(os.path.dirname(f))
    if run not in R or R[run]['rain_fault']: continue                       # rain-OK runs only (MISS1 Amendment 1)
    m = json.load(open(f)); I = m.get('inputs', {}); inf = I.get('infiltration') or {}; ph = I.get('phase') or {}
    if inf.get('excess_in_mean_mm') is None: continue
    rows.append(dict(run=run, rain_mean_mm=m.get('rain_total_mean_mm'), rain_max_mm=m.get('rain_total_max_mm'), after_cn_mm=inf['excess_in_mean_mm'],
                     after_soak_mm=inf['excess_out_mean_mm'], frozen_share=round(ph.get('frozen_share') or 0, 2), wet_share=R[run]['wet_share'],
                     box_dry=R[run]['box_dry'], dev=run.startswith('inf1_')))
for r in rows:
    r['cn_share'] = round(r['after_cn_mm'] / r['rain_mean_mm'], 3) if r['rain_mean_mm'] else None
    r['surface_share'] = round(r['after_soak_mm'] / r['rain_mean_mm'], 3) if r['rain_mean_mm'] else None
ok = [r for r in rows if r['rain_mean_mm'] and r['rain_mean_mm'] >= 10]
med = lambda k, S: float(np.median([r[k] for r in S])) if S else None
dry, wet = [r for r in ok if r['box_dry']], [r for r in ok if not r['box_dry']]
res = dict(made_by='proto/vol/vol1_step0.py', runs=len(rows), runs_rain_10mm_plus=len(ok),
           median_surface_share=dict(dry=med('surface_share', dry), wet=med('surface_share', wet), all=med('surface_share', ok)),
           median_cn_share=dict(dry=med('cn_share', dry), wet=med('cn_share', wet)),
           median_after_soak_mm=dict(dry=med('after_soak_mm', dry), wet=med('after_soak_mm', wet)), rows=rows)
json.dump(res, open(os.path.join(OUT, 'VOL1_STEP0.json'), 'w'), indent=1)
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
fig, (a, b) = plt.subplots(1, 2, figsize=(15, 6))
for S, c, lab in ((dry, '#9e9e9e', 'model left the area almost dry'), (wet, '#d62728', 'model made floods')):
    a.scatter([r['rain_mean_mm'] for r in S], [r['after_soak_mm'] for r in S], s=60, color=c, edgecolor='k', lw=0.4, label=f'{lab} ({len(S)} storms)')
x = np.linspace(0, 110, 10)
for f_, ls in ((0.5, '--'), (0.2, ':'), (0.05, '-.')): a.plot(x, f_ * x, color='k', lw=0.8, ls=ls); a.text(105, f_ * 105, f'{f_:.0%} of the rain', fontsize=9, va='bottom', ha='right')
a.set_xlabel('Rain over the area (average, mm)'); a.set_ylabel('Water left on the surface for the flood model (mm)'); a.legend(frameon=False, fontsize=10)
a.set_title('How much of the rain the model lets run off', fontsize=12); a.spines[['top', 'right']].set_visible(False)
srt = sorted(ok, key=lambda r: r['rain_mean_mm']); y = np.arange(len(srt))
b.barh(y, [r['rain_mean_mm'] for r in srt], color='#cfd8dc', label='rain')
b.barh(y, [r['after_cn_mm'] for r in srt], color='#90caf9', label='left after the curve number')
b.barh(y, [r['after_soak_mm'] for r in srt], color=['#d62728' if not r['box_dry'] else '#424242' for r in srt], label='left after the extra 2 mm/h soak-in')
b.set_yticks(y); b.set_yticklabels([r['run'].split('_')[1][2:] if r['run'].startswith('open') else r['run'].split('_')[1] for r in srt], fontsize=6.5)
b.set_xlabel('mm (area average)'); b.legend(frameon=False, fontsize=9, loc='lower right'); b.spines[['top', 'right']].set_visible(False)
b.set_title('Each storm: rain, then what is left after each loss step', fontsize=12)
fig.suptitle(f"Most rain never reaches the flood model: median {res['median_surface_share']['dry']:.0%} in the dry storms, "
             f"{res['median_surface_share']['wet']:.0%} in the storms where it made floods", fontsize=13)
fig.tight_layout(rect=(0, 0, 1, 0.95)); fig.savefig(os.path.join(OUT, 'VOL1_STEP0.png'), dpi=105)
L = ['# VOL1 step 0: where the rain goes before the flood solver (descriptive; no new runs)', '',
     f"From flood_meta.json of {len(ok)} rain-OK dev + open runs with 10 mm or more of area-average rain (held-out and locked storms not used).", '',
     '| | storms | rain kept after the curve number (median) | rain left after the extra 2 mm/h soak-in (median) | water left, mm (median) |', '|---|---|---|---|---|',
     f"| model left the area almost dry | {len(dry)} | {res['median_cn_share']['dry']:.0%} | {res['median_surface_share']['dry']:.0%} | {res['median_after_soak_mm']['dry']:.1f} |",
     f"| model made floods | {len(wet)} | {res['median_cn_share']['wet']:.0%} | {res['median_surface_share']['wet']:.0%} | {res['median_after_soak_mm']['wet']:.1f} |", '',
     'The deployed loss is the curve number (AMC II, scale 0.88) and then a further 2 mm/h taken off every hour (LF_INFIL_MMH=2, mode rain). '
     'The curve number already holds back infiltration, so the second step may count the same loss twice. In storms with steady rain under '
     '2 mm/h it removes most of what the curve number let through; in short, intense storms (sep2023, aug2021) it removes little.', '',
     'This is a description, not a test. The test (VOL1 proper) is pre-registered on its own before any loss setting changes.', '',
     'Figure: VOL1_STEP0.png.']
open(os.path.join(OUT, 'VOL1_STEP0.md'), 'w').write('\n'.join(L) + '\n')
print(json.dumps({k: res[k] for k in ('runs', 'runs_rain_10mm_plus', 'median_surface_share', 'median_cn_share', 'median_after_soak_mm')}))
