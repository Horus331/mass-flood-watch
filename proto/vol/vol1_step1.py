"""VOL1 step 1 checks (docs/proto/vol/PREREG_VOL1.md, Amendment 1) on docs/proto/vol/vol1_v1/ -> docs/proto/vol/VOL1_STEP1.{json,md,png}.
Check 1 flagged roads pooled <= 3 x control; check 2 sep2023 written-record 3 % hits >= 33 of 86 (score_v2_audit1.json); check 3 at
least 2 of the 4 dry beds with >= 1 % of segments at 0.10 m or more (segpd.json).  Rain: same in every arm, and >= 0.5 x District median.
    python proto/vol/vol1_step1.py
"""
import csv, json, os
import numpy as np
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
B = os.path.join(ROOT, 'docs/proto/vol/vol1_v1'); OUT = os.path.join(ROOT, 'docs/proto/vol')
BEDS = ['sep2023', 'ev20170712', 'ev20221222', 'ev20230702', 'ev20231218']; DRY = BEDS[1:]; ARMS = 'abcd'
NAME = dict(a='A control (CN + 2 mm/h)', b='B connected pavement', c='C smaller first soak-in (Ia 0.05)', d='D both')
S = {r['id']: r for r in csv.DictReader(open(os.path.join(ROOT, 'docs/proto/events/storms.csv')))}


def load(bed, a):
    d = os.path.join(B, f'vol1_{bed}_{a}'); J = lambda f: json.load(open(os.path.join(d, f))) if os.path.exists(os.path.join(d, f)) else None
    sc, a1, sp, m = J('score_v2.json'), J('score_v2_audit1.json'), J('segpd.json'), J('flood_meta.json')
    b = sc['domains']['box']; r = dict(flagged=b['rule']['k'], hits3=b['shares']['0.03']['site_hits'], sites=b['n_sites'],
                                      rain_mean=m['rain_total_mean_mm'], rain_max=m['rain_total_max_mm'], wet_km2=m.get('peak_wet_km2'))
    if a1: ab = a1['domains']['box']; r.update(hits3_audit1=ab['shares']['0.03']['site_hits'], sites_audit1=ab['n_sites'])
    if sp: r['road_wet_share'] = round(float(np.sum(np.asarray(sp['depth']) >= 0.10)) / sp['n_segments'], 4)
    return r


def main():
    R = {bed: {a: load(bed, a) for a in ARMS} for bed in BEDS}
    rain_same = all(len({(R[b][a]['rain_mean'], R[b][a]['rain_max']) for a in ARMS}) == 1 for b in BEDS)
    rain_ok = {b: R[b]['a']['rain_max'] >= 0.5 * float(S[b]['rain_total_p50_in']) * 25.4 for b in BEDS if b in S}
    f0 = sum(R[b]['a']['flagged'] for b in BEDS); res = dict(made_by='proto/vol/vol1_step1.py', rain_same_all_arms=rain_same, rain_ok=rain_ok,
                                                           control_flagged=f0, beds=R, arms={})
    for a in 'bcd':
        fl = sum(R[b][a]['flagged'] for b in BEDS); c1 = fl <= 3 * f0
        h = R['sep2023'][a].get('hits3_audit1'); c2 = None if h is None else h >= 33
        w = [R[b][a].get('road_wet_share') for b in DRY]; c3 = None if any(x is None for x in w) else sum(x >= 0.01 for x in w) >= 2
        res['arms'][a] = dict(flagged=fl, ratio=round(fl / max(f0, 1), 2), check1=c1, sep2023_audit1_hits=h, check2=c2, dry_bed_wet_share=w, check3=c3,
                              passes=None if None in (c2, c3) else bool(c1 and c2 and c3))
    res['complete'] = all(v['passes'] is not None for v in res['arms'].values())
    json.dump(res, open(os.path.join(OUT, 'VOL1_STEP1.json'), 'w'), indent=1)
    L = ['# VOL1 step 1: five test beds, arms A-D (checks as pre-registered)', '', f"Complete: {res['complete']}. Rain the same in every arm: {rain_same}. "
         f"Rain check per bed (box max >= half the District median): {rain_ok}.", '',
         '| arm | flagged roads (5 beds) | x control | check 1 | sep2023 3 % (written records) | check 2 | dry beds: share of roads with 0.10 m+ | check 3 | passes |',
         '|---|---|---|---|---|---|---|---|---|', f"| {NAME['a']} | {f0} | 1 | - | {R['sep2023']['a'].get('hits3_audit1')} | - | "
         f"{[R[b]['a'].get('road_wet_share') for b in DRY]} | - | - |"]
    for a, v in res['arms'].items():
        L.append(f"| {NAME[a]} | {v['flagged']} | {v['ratio']} | {v['check1']} | {v['sep2023_audit1_hits']} | {v['check2']} | {v['dry_bed_wet_share']} | {v['check3']} | {v['passes']} |")
    L += ['', '| bed | ' + ' | '.join(f'{a.upper()} flagged / 3 % hits / wet km2' for a in ARMS) + ' |', '|---' * 5 + '|']
    L += [f"| {b} | " + ' | '.join(f"{R[b][a]['flagged']} / {R[b][a]['hits3']:g} of {R[b][a]['sites']} / {R[b][a]['wet_km2']}" for a in ARMS) + ' |' for b in BEDS]
    open(os.path.join(OUT, 'VOL1_STEP1.md'), 'w').write('\n'.join(L) + '\n')
    chart(res)
    print(json.dumps({k: res[k] for k in ('complete', 'rain_same_all_arms', 'rain_ok', 'control_flagged', 'arms')}, indent=1))


def chart(res):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    key = 'road_wet_share' if all(res['beds'][b][a].get('road_wet_share') is not None for b in BEDS for a in ARMS) else 'wet_km2'
    fig, ax = plt.subplots(figsize=(12, 5.5)); x = np.arange(len(BEDS)); col = dict(a='#9e9e9e', b='#1f77b4', c='#2ca02c', d='#d62728')
    for i, a in enumerate(ARMS):
        v = [res['beds'][b][a].get(key) or 0 for b in BEDS]; v = [100 * t for t in v] if key == 'road_wet_share' else v
        ax.bar(x + (i - 1.5) * 0.2, v, 0.2, color=col[a], label=NAME[a])
    if key == 'road_wet_share': ax.axhline(1, color='k', ls='--', lw=1); ax.text(4.45, 1.1, '1 % of roads (dry line)', fontsize=9, ha='right')
    ax.set_xticks(x); ax.set_xticklabels(['Sep 2023\n(Leominster)', '12 Jul 2017', '22 Dec 2022', '2 Jul 2023', '18 Dec 2023'])
    ax.set_ylabel('% of roads with 10 cm of water or more' if key == 'road_wet_share' else 'peak flooded area (km2)')
    ax.legend(frameon=False, fontsize=10); ax.spines[['top', 'right']].set_visible(False)
    ax.set_title('Water-volume test: how much more of the area floods with each loss setting', fontsize=13)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'VOL1_STEP1.png'), dpi=110); plt.close(fig)


if __name__ == '__main__':
    main()
