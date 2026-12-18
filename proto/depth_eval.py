"""DEPTH1 (docs/proto/depth/PREREG_DEPTH1.md): modelled vs observed peak water level at USGS gauges, Texas-State-style metrics.

    python proto/depth_eval.py            -> docs/proto/depth/DEPTH1.json and DEPTH1.md
    python proto/depth_eval.py selftest
Tier A: docs/proto/inflow/inflow_v1/inf1_*_base/score.json (deployed model, catalogue storms).  sep2023 gauges (where the x0.88
soak-in scale was set) and gap-flagged pairs are reported apart, not pooled.  Decides nothing.
"""
import glob, json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TUNING = {'sep2023'}


def metrics(o, m):
    n = len(o)
    if n < 2: return dict(n=n)
    mo, mm = sum(o) / n, sum(m) / n
    so = math.sqrt(sum((x - mo) ** 2 for x in o) / n); sm = math.sqrt(sum((x - mm) ** 2 for x in m) / n)
    cov = sum((a - mo) * (b - mm) for a, b in zip(o, m)) / n
    r = cov / (so * sm) if so > 0 and sm > 0 else float('nan')
    sse = sum((b - a) ** 2 for a, b in zip(o, m)); sst = sum((a - mo) ** 2 for a in o)
    kge = 1 - math.sqrt((r - 1) ** 2 + (sm / so - 1) ** 2 + (mm / mo - 1) ** 2) if so > 0 and mo != 0 and r == r else float('nan')
    R = lambda x, k=2: round(x, k) if x == x else None
    return dict(n=n, bias_m=R(mm - mo), mae_m=R(sum(abs(b - a) for a, b in zip(o, m)) / n), rmse_m=R(math.sqrt(sse / n)),
                r2=R(r * r), nse=R(1 - sse / sst if sst > 0 else float('nan')), kge=R(kge), obs_mean_m=R(mo), model_mean_m=R(mm))


def pairs(files):
    P = []
    for f in files:
        d = json.load(open(f)); storm = (d.get('run') or '').split('_')[0]
        for g in d.get('gauges', []):
            if g.get('obs_rise_m') is None or g.get('model_rise_m') is None: continue
            P.append(dict(storm=storm, site=g['site'], name=g.get('name'), drain_km2=g.get('drain_km2'), gap=bool(g.get('gap_flag')),
                          obs_rise=float(g['obs_rise_m']), model_rise=float(g['model_rise_m']),
                          obs_wse=g.get('obs_peak_wse_m'), model_wse=g.get('model_peak_wse_m')))
    return P


def summarize(P):
    main = [p for p in P if not p['gap'] and p['storm'] not in TUNING]
    W = [p for p in main if p['obs_wse'] is not None and p['model_wse'] is not None]
    per = {}
    for s in sorted({p['storm'] for p in main}):
        Q = [p for p in main if p['storm'] == s]; per[s] = metrics([p['obs_rise'] for p in Q], [p['model_rise'] for p in Q]) | dict(gauges=len(Q))
    return dict(pairs=len(P), pooled_pairs=len(main), storms=len({p['storm'] for p in main}),
                rise=metrics([p['obs_rise'] for p in main], [p['model_rise'] for p in main]),
                wse=metrics([p['obs_wse'] for p in W], [p['model_wse'] for p in W]),
                zero_rise=sum(1 for p in main if p['model_rise'] < 0.05 and p['obs_rise'] >= 0.3),
                gap_pairs=[p for p in P if p['gap']], tuning_pairs=[p for p in P if p['storm'] in TUNING and not p['gap']],
                tuning=metrics([p['obs_rise'] for p in P if p['storm'] in TUNING and not p['gap']], [p['model_rise'] for p in P if p['storm'] in TUNING and not p['gap']]),
                per_storm=per, pairs_list=main)


def main():
    F = sorted(glob.glob(os.path.join(ROOT, 'docs', 'proto', 'inflow', 'inflow_v1', 'inf1_*_base', 'score.json')))
    S = summarize(pairs(F)); S['tier'] = 'A: deployed model, catalogue storms (inflow_v1)'; S['files'] = len(F)
    r, w = S['rise'], S['wse']
    L = ['# DEPTH1: model water level vs USGS gauges (proto/depth_eval.py; rules in PREREG_DEPTH1.md)', '',
         f"Tier A, deployed model, {S['storms']} catalogue storms, {S['pooled_pairs']} gauge-storm pairs (gap-flagged pairs and the sep2023 tuning gauges apart). Decides nothing.", '',
         '| quantity | n | bias (m) | MAE (m) | RMSE (m) | R² | NSE | KGE |', '|---|---|---|---|---|---|---|---|',
         f"| peak stage rise (primary) | {r['n']} | {r['bias_m']} | {r['mae_m']} | {r['rmse_m']} | {r['r2']} | {r['nse']} | {r['kge']} |",
         f"| peak water-surface elevation (inflated, see prereg) | {w['n']} | {w['bias_m']} | {w['mae_m']} | {w['rmse_m']} | {w['r2']} | {w['nse']} | {w['kge']} |",
         '| Texas State poster, Hurricane Ike depths (context only) | | | 0.48 | 0.64 | 0.65 | 0.57 | 0.76 |', '',
         f"- Mean observed rise {r['obs_mean_m']} m, mean modelled rise {r['model_mean_m']} m.",
         f"- Gauges where the river rose at least 0.3 m but the model shows no rise: {S['zero_rise']} of {S['pooled_pairs']}.",
         f"- sep2023 tuning gauges, apart: {S['tuning']}.", f"- Gap-flagged pairs, apart: {len(S['gap_pairs'])}.",
         '- Moriasi et al. (2015) rating words are not used until quoted from the paper itself.', '',
         '| storm | gauges | bias (m) | MAE (m) |', '|---|---|---|---|']
    L += [f"| {s} | {v['gauges']} | {v.get('bias_m')} | {v.get('mae_m')} |" for s, v in S['per_storm'].items()]
    L += ['', '| storm | gauge | observed rise (m) | modelled rise (m) |', '|---|---|---|---|']
    L += [f"| {p['storm']} | {p['site']} {p['name']} | {p['obs_rise']} | {p['model_rise']} |" for p in S['pairs_list']]
    FB = sorted(glob.glob(os.path.join(ROOT, 'docs', 'proto', 'events_open', 'base_v1', 'open1_*', 'score.json')) +
                glob.glob(os.path.join(ROOT, 'docs', 'proto', 'events_open', 'a2_v1', 'open2_*', 'score.json')))
    if FB:      # tier B: the open storms, once proto/depth_gauges_fetch.py and the gauge_rescore job have run
        B = summarize(pairs(FB)); rb = B['rise']; S['tier_b'] = {k: v for k, v in B.items() if k != 'pairs_list'}
        L[L.index('|---|---|---|---|---|---|---|---|') + 2:L.index('|---|---|---|---|---|---|---|---|') + 2] = [f"| open storms, peak stage rise (tier B, {B['storms']} storms) | {rb.get('n')} | {rb.get('bias_m')} | {rb.get('mae_m')} | {rb.get('rmse_m')} | {rb.get('r2')} | {rb.get('nse')} | {rb.get('kge')} |"]
        L += ['', f"Tier B (open storms, written down before any number): mean observed rise {rb.get('obs_mean_m')} m, modelled {rb.get('model_mean_m')} m; "
                  f"river rose at least 0.3 m but the model shows no rise at {B['zero_rise']} of {B['pooled_pairs']} pairs; gap-flagged pairs apart: {len(B['gap_pairs'])}."]
    json.dump(S, open(os.path.join(ROOT, 'docs', 'proto', 'depth', 'DEPTH1.json'), 'w'), indent=1)
    open(os.path.join(ROOT, 'docs', 'proto', 'depth', 'DEPTH1.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:16]))


def selftest():
    m = metrics([1, 2, 3], [1, 2, 3]); assert m['nse'] == 1 and m['kge'] == 1 and m['mae_m'] == 0 and m['r2'] == 1
    m = metrics([1, 2, 3], [2, 2, 2]); assert m['nse'] == 0 and m['bias_m'] == 0
    P = [dict(storm='a', site='1', name='', drain_km2=1, gap=False, obs_rise=1, model_rise=0, obs_wse=1, model_wse=1),
         dict(storm='sep2023', site='2', name='', drain_km2=1, gap=False, obs_rise=1, model_rise=1, obs_wse=1, model_wse=1),
         dict(storm='b', site='3', name='', drain_km2=1, gap=True, obs_rise=1, model_rise=1, obs_wse=1, model_wse=1),
         dict(storm='b', site='4', name='', drain_km2=1, gap=False, obs_rise=2, model_rise=2, obs_wse=1, model_wse=1)]
    S = summarize(P); assert S['pooled_pairs'] == 2 and S['zero_rise'] == 1 and len(S['gap_pairs']) == 1 and S['rise']['mae_m'] == 0.5
    print('selftest ok')


if __name__ == '__main__':
    selftest() if sys.argv[1:] == ['selftest'] else main()
