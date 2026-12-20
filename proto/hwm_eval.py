"""HWM2010 evaluation (docs/proto/depth/PREREG_HWM2010.md): the collected hwm_score.json of every task of hwm2010_v1 ->
docs/proto/depth/HWM2010.json and HWM2010.md.

Each mark: the tile where it sits farthest from the edge; the higher model water surface of mar2010a and mar2010b (a mark records the
season's highest water). Primary: water-surface error (model - mark). Secondary: rise above the lidar surface (R2, NSE, KGE).

    python proto/hwm_eval.py [selftest]
"""
import glob, json, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from depth_eval import metrics
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEST = os.path.join(ROOT, 'docs', 'proto', 'depth', 'hwm2010_v1')
GOOD = {'E', 'G', 'Good', 'Excellent'}


def combine(scores):
    """scores: list of (storm, hwm_score dict) -> one row per mark."""
    best = {}
    for storm, S in scores:
        for m in S['marks']:
            key = (m['source'], m['hwm_id'])
            cur = best.setdefault(key, {}).get(storm)
            if cur is None or m['edge_m'] > cur['edge_m']: best[key][storm] = m
    rows = []
    for key, by in best.items():
        st, m = max(by.items(), key=lambda kv: kv[1]['model_wse_m'])
        rows.append(dict(m, storm_used=st, storms=sorted(by)))
    return rows


def summary(rows):
    if not rows: return dict(n=0)
    e = np.array([r['wse_error_m'] for r in rows]); o = [r['obs_rise_m'] for r in rows]; mm = [r['model_rise_m'] for r in rows]
    return dict(n=len(rows), bias_m=round(float(e.mean()), 2), mae_m=round(float(np.abs(e).mean()), 2), rmse_m=round(float(np.sqrt((e ** 2).mean())), 2),
                within_0_5m=round(float((np.abs(e) <= 0.5).mean()), 2), model_low=int((e < 0).sum()), dry=sum(r['dry'] for r in rows),
                rise=metrics(o, mm) if len(rows) > 2 else None)


def main():
    sc = []
    for f in sorted(glob.glob(os.path.join(DEST, '*', 'hwm_score.json'))):
        S = json.load(open(f)); st = S.get('storm') or os.path.basename(os.path.dirname(f)).split('_')[1]; sc.append((st, S))
    rows = combine(sc)
    nodata = sorted(r['hwm_id'] or '(no id)' for r in rows if r['obs_wse_m'] < -100)   # 20 Dec: USGS writes -999 ft where a site has no surveyed mark
    rows = [r for r in rows if r['obs_wse_m'] >= -100]
    out = dict(no_elevation=nodata, prereg='docs/proto/depth/PREREG_HWM2010.md', tasks_scored=len(sc), all=summary(rows),
               by_river={r: summary([x for x in rows if x['river'] == r]) for r in sorted({x['river'] for x in rows})},
               good_marks=summary([x for x in rows if x['quality'] in GOOD]), other_marks=summary([x for x in rows if x['quality'] not in GOOD]),
               marks=sorted(rows, key=lambda r: (r['river'], r['town'])))
    json.dump(out, open(os.path.join(ROOT, 'docs', 'proto', 'depth', 'HWM2010.json'), 'w'), indent=1)
    A = out['all']
    L = ['# HWM2010: model vs the USGS 2010 high-water marks in District 3', '',
         f"Plan: docs/proto/depth/PREREG_HWM2010.md. Tasks scored: {len(sc)} of 18. Marks scored: {A.get('n', 0)} of 67 "
         f"({len(nodata)} rows carry no surveyed elevation in the USGS file, -999 ft: {', '.join(nodata)}).", '']
    if A.get('n'):
        L += [f"- Water-surface error (model - mark): bias {A['bias_m']} m, MAE {A['mae_m']} m, RMSE {A['rmse_m']} m; within 0.5 m: {A['within_0_5m']:.0%}; model low at {A['model_low']} of {A['n']}; dry within 60 m: {A['dry']}.",
              f"- Rise above the lidar surface: {A['rise']}", '', '| river | n | bias m | MAE m | within 0.5 m | dry |', '|---|---|---|---|---|---|']
        L += [f"| {r} | {s['n']} | {s['bias_m']} | {s['mae_m']} | {s['within_0_5m']:.0%} | {s['dry']} |" for r, s in out['by_river'].items()]
        g, o = out['good_marks'], out['other_marks']
        L += ['', f"- Marks rated good or excellent: {g}", f"- Other marks: {o}"]
    open(os.path.join(ROOT, 'docs', 'proto', 'depth', 'HWM2010.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


def selftest():
    mk = lambda i, e, w: dict(hwm_id=str(i), source='USGS', river='R', town='T', quality='G', edge_m=e, model_wse_m=w, obs_wse_m=10.0,
                              wse_error_m=w - 10.0, obs_rise_m=2.0, model_rise_m=w - 8.0, dry=False)
    sc = [('a', dict(marks=[mk(1, 3000, 9.0), mk(2, 5000, 9.5)])), ('a', dict(marks=[mk(1, 6000, 9.2)])), ('b', dict(marks=[mk(1, 6000, 9.8), mk(2, 5000, 9.1)]))]
    R = {r['hwm_id']: r for r in combine(sc)}
    assert R['1']['model_wse_m'] == 9.8 and R['1']['storm_used'] == 'b', R['1']          # best tile per storm (6000 m), then the higher storm
    assert R['2']['model_wse_m'] == 9.5 and R['2']['storm_used'] == 'a', R['2']
    s = summary(list(R.values())); assert s['n'] == 2 and s['bias_m'] == round(((9.8 - 10) + (9.5 - 10)) / 2, 2), s
    print('hwm_eval selftest OK: farthest-from-edge tile per storm, higher storm per mark, summary')


if __name__ == '__main__':
    selftest() if 'selftest' in sys.argv else main()
