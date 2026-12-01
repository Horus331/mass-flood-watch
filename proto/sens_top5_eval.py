"""Readout of docs/proto/phase1/SENS_TOP5_PREREG.md: same readout as parametric_clean_eval.py (unchanged), new run ids, own output files,
then the swing ranking and the tornado chart fixed in the pre-registration.
    python proto/sens_top5_eval.py   -> docs/proto/phase1/sens_top5.json, sens_top5.csv, fig/sens_top5_tornado.png"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import parametric_clean_eval as P
PH = P.PH
PARAMS = [('Rain amount (radar error, ±20 %)', 'RAIN_LO', 'RAIN_HI'), ('Channel roughness (n 0.025–0.040)', 'NCH_LO', 'NCH_HI'),
          ('Ground roughness (n 0.04–0.12)', 'NFP_LO', 'NFP_HI'), ('Soak-in rate (1.3–3.8 mm/h)', 'INF_LO', 'INF_HI'),
          ('Grid cell size (20 → 40 m)', None, 'RES40'), ('Soil wetness before the storm (dry–wet)', 'ARC1', 'ARC3'),
          ('Frozen ground', None, 'FZ'), ('Culvert blockage (100 %)', None, 'C100')]
P.ORDER = ['B'] + [x for _, a, b in PARAMS for x in (a, b) if x]
P.LABEL.update({'RAIN_LO': 'Rain −20 %', 'RAIN_HI': 'Rain +20 %', 'NCH_LO': 'Channel n 0.025', 'NCH_HI': 'Channel n 0.040',
                'NFP_LO': 'Ground n 0.04', 'NFP_HI': 'Ground n 0.12', 'INF_LO': 'Soak-in 1.3 mm/h', 'INF_HI': 'Soak-in 3.8 mm/h', 'RES40': 'Grid 40 m'})
P.BLOCKED = {'C100': 'all'}  # needed by the parent's inspection/crest step (C100 is in ORDER)
P.OUTJ = f'{PH}/sens_top5.json'; P.OUTC = f'{PH}/sens_top5.csv'


def main():
    out = P.main(); R = {r['id']: r for r in out['rows']}; b = R['B']
    pct = lambda r, k: None if (r.get(k) is None or not b.get(k)) else 100 * (r[k] - b[k]) / b[k]
    rank = []
    for name, lo, hi in PARAMS:
        ids = [i for i in (lo, hi) if i and i in R]
        if not ids: continue
        L = {i: pct(R[i], 'closed_any_km') for i in ids}; A = {i: pct(R[i], 'pop_lost_any') for i in ids}
        rank.append(dict(parameter=name, low=lo, high=hi, closed_km_pct={i: round(v, 1) for i, v in L.items()},
                         residents_pct={i: round(v, 1) for i, v in A.items() if v is not None},
                         swing_km=round(max(abs(v) for v in L.values()), 1), swing_res=round(max(abs(v or 0) for v in A.values()), 1)))
    rank.sort(key=lambda d: (-d['swing_km'], -d['swing_res']))
    for i, d in enumerate(rank): d['rank'] = i + 1; d['little_effect'] = d['swing_km'] < 10 and d['swing_res'] < 10
    out['ranking'] = rank; out['top5'] = [d['parameter'] for d in rank[:5]]; out['prereg'] = 'docs/proto/phase1/SENS_TOP5_PREREG.md'
    json.dump(out, open(P.OUTJ, 'w'), indent=1)
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8, 0.55 * len(rank) + 1.2)); y = list(range(len(rank)))[::-1]
    for yy, d in zip(y, rank):
        lo = d['closed_km_pct'].get(d['low']) if d['low'] else None; hi = d['closed_km_pct'].get(d['high'])
        if lo is not None: ax.barh(yy, lo, color='#5a8fbf', height=0.6)
        if hi is not None: ax.barh(yy, hi, color='#c0623c', height=0.6)
    ax.set_yticks(y); ax.set_yticklabels([d['parameter'] for d in rank]); ax.axvline(0, color='k', lw=0.8)
    ax.set_xlabel('Change in closed road length from the base run (%)')
    ax.set_title('Leominster, 11 Sep 2023: one change at a time', fontsize=11)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color='#5a8fbf', label='low end of range'), Patch(color='#c0623c', label='high end of range')], loc='lower right', fontsize=8, frameon=False)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
    os.makedirs(f'{PH}/fig', exist_ok=True); fig.tight_layout(); fig.savefig(f'{PH}/fig/sens_top5_tornado.png', dpi=300)
    for d in rank: print(d['rank'], d['parameter'], d['swing_km'], d['swing_res'], d['closed_km_pct'])
    return out


if __name__ == '__main__':
    main()
