"""VOL1 step 2 (docs/proto/vol/PREREG_VOL1.md step 2, Amendments 1-4) on docs/proto/vol/vol1s2_v1/ -> docs/proto/vol/VOL1_STEP2.{json,md,png}.
Arms A (control) and C (Ia 0.05, no 2 mm/h) on the 58 open storms of MISS1 view (c).
    python proto/vol/vol1_step2.py
"""
import glob, json, os, re
import numpy as np
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
B = os.path.join(ROOT, 'docs/proto/vol/vol1s2_v1'); OUT = os.path.join(ROOT, 'docs/proto/vol')
SMALL_KM2, OBS_MIN, BIAS_MAX = 100.0, 0.10, 0.05


def J(p):
    return json.load(open(p)) if os.path.exists(p) else None


def load(d):
    a1 = J(os.path.join(d, 'score_v2_audit1.json')); sc = a1 or J(os.path.join(d, 'score_v2.json'))
    b = sc['domains']['box']; m = J(os.path.join(d, 'flood_meta.json')); sp = J(os.path.join(d, 'segpd.json')); g = J(os.path.join(d, 'score.json')) or {}
    wet = float(np.sum(np.asarray(sp['depth']) >= 0.10)) / max(1, sp['n_segments']) if sp else None
    return dict(hits=float(b['shares']['0.03']['site_hits']), sites=int(b['n_sites']), flagged=int(b['rule']['k']), rain_mean=m['rain_total_mean_mm'],
                rain_max=m['rain_total_max_mm'], cellsum=(m.get('inputs') or {}).get('phase', {}).get('precip_total_mm_cellsum'),
                rain_src=(m.get('inputs') or {}).get('rain'), wet_share=wet, box_wet=None if wet is None else wet >= 0.01,
                score_file='audit1' if a1 else 'score_v2', gauges=g.get('gauges') or [])


def logistic(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float); X = np.c_[np.ones_like(x), x]; w = np.zeros(2)
    for _ in range(100):
        p = 1 / (1 + np.exp(-X @ w)); W = p * (1 - p) + 1e-9
        try: step = np.linalg.solve(X.T @ (X * W[:, None]) + 1e-6 * np.eye(2), X.T @ (y - p))
        except np.linalg.LinAlgError: break
        w += step
        if np.abs(step).max() < 1e-8: break
    return w, (-w[0] / w[1] if w[1] > 0 else None)


def main():
    runs = sorted({re.sub(r'_[ac]$', '', os.path.basename(p)) for p in glob.glob(os.path.join(B, 'vol2_*_[ac]'))})
    R = {}
    for r in runs:
        A, C = os.path.join(B, r + '_a'), os.path.join(B, r + '_c')
        if os.path.isdir(A) and os.path.isdir(C): R[r[5:]] = dict(a=load(A), c=load(C))
    S = sorted(R)
    h = {k: np.array([R[s][k]['hits'] for s in S]) for k in 'ac'}; n = np.array([R[s]['a']['sites'] for s in S])
    fl = {k: np.array([R[s][k]['flagged'] for s in S]) for k in 'ac'}
    rate = {k: float(h[k].sum() / n.sum()) for k in 'ac'}
    rng = np.random.default_rng(20261222); D = []
    for _ in range(10000):
        i = rng.integers(0, len(S), len(S)); N = n[i].sum()
        if N: D.append((h['c'][i].sum() - h['a'][i].sum()) / N)
    lo, hi = np.percentile(D, [2.5, 97.5])
    # wet threshold
    thr = {}
    for k in 'ac':
        x = [R[s][k]['rain_mean'] for s in S if R[s][k]['box_wet'] is not None]; y = [R[s][k]['box_wet'] for s in S if R[s][k]['box_wet'] is not None]
        w, t = logistic(x, y); x2 = [R[s][k]['rain_max'] for s in S if R[s][k]['box_wet'] is not None]; _, t2 = logistic(x2, y)
        thr[k] = dict(box_mean_rain_mm_at_50pct=None if t is None else round(float(t), 1), box_max_rain_mm_at_50pct=None if t2 is None else round(float(t2), 1),
                      wet_boxes=int(sum(y)), boxes=len(y))
    # extra hits per extra flagged road (Amendment 2)
    dh, df = float(h['c'].sum() - h['a'].sum()), int(fl['c'].sum() - fl['a'].sum())
    # gauge guard (Amendment 4)
    G = []
    for s in S:
        ga = {g['site']: g for g in R[s]['a']['gauges']}; gc = {g['site']: g for g in R[s]['c']['gauges']}
        for site in ga:
            a_, c_ = ga[site], gc.get(site)
            if c_ is None or a_.get('obs_rise_m') is None: continue
            G.append(dict(storm=s, site=site, name=a_.get('name'), km2=a_.get('drain_km2'), obs=a_['obs_rise_m'], a=a_['model_rise_m'], c=c_['model_rise_m'],
                          err_a=a_['rise_error_m'], err_c=c_['rise_error_m']))
    small = [g for g in G if (g['km2'] or 1e9) < SMALL_KM2 and g['obs'] >= OBS_MIN]
    mae = {k: round(float(np.mean([abs(g['err_' + k]) for g in small])), 3) if small else None for k in 'ac'}
    bias = {k: round(float(np.mean([g['err_' + k] for g in small])), 3) if small else None for k in 'ac'}
    over = sum(1 for g in small if g['err_c'] > 0 and g['err_a'] < 0)
    guard = None if not small else bool(mae['c'] < mae['a'] and bias['c'] <= BIAS_MAX)
    allg = {k: round(float(np.mean([abs(g['err_' + k]) for g in G])), 3) if G else None for k in 'ac'}
    pick = 'C' if (rate['c'] > rate['a'] and guard) else 'none'
    # MRMS_SRC1 check 2: arm-A rain of pre-Oct-2020 storms vs the earlier IEM run
    chk = []
    for s in S:
        if 'dynamical' not in str(R[s]['a']['rain_src']): continue
        base = s.split('w')[0] if re.match(r'ev\d{8}w\d$', s) else s
        cands = sorted(glob.glob(os.path.join(ROOT, 'docs/proto/events_open/*', f'*_{s}_*', 'flood_meta.json')) + glob.glob(os.path.join(ROOT, 'docs/proto/events_open/*', f'*_{s}', 'flood_meta.json')))
        best = None
        for p in cands:
            m = J(p);
            if 'IEM' not in str((m.get('inputs') or {}).get('rain')): continue
            cs = (m.get('inputs') or {}).get('phase', {}).get('precip_total_mm_cellsum')
            if cs and R[s]['a']['cellsum']:
                d_ = abs(R[s]['a']['cellsum'] - cs) / cs
                if best is None or d_ < best[0]: best = (d_, os.path.relpath(p, ROOT), m['rain_total_max_mm'], m['rain_total_mean_mm'])
        chk.append(dict(storm=s, iem_run=best[1] if best else None, rel_diff_cellsum=round(best[0], 5) if best else None,
                        max_mm=(R[s]['a']['rain_max'], best[2] if best else None), mean_mm=(R[s]['a']['rain_mean'], best[3] if best else None),
                        within_2pct=None if best is None else best[0] <= 0.02))
    res = dict(made_by='proto/vol/vol1_step2.py', storms=len(S), sites=int(n.sum()), hits=dict(a=round(float(h['a'].sum()), 2), c=round(float(h['c'].sum()), 2)),
               rate=dict(a=round(100 * rate['a'], 2), c=round(100 * rate['c'], 2)), c_minus_a_points=round(100 * (rate['c'] - rate['a']), 2),
               bootstrap95_points=[round(100 * lo, 2), round(100 * hi, 2)], flagged=dict(a=int(fl['a'].sum()), c=int(fl['c'].sum())),
               extra_hits=round(dh, 2), extra_flagged=df, extra_hits_per_100_extra_flagged=round(100 * dh / df, 2) if df else None,
               wet_threshold=thr, gauge_guard=dict(small_pairs=len(small), mae=mae, bias=bias, c_overshoots_where_a_was_under=over, passes=guard,
                                                   all_pairs=len(G), mae_all=allg),
               pick=pick, mrms_src1_check2=chk, per_storm={s: dict(a={k: R[s]['a'][k] for k in ('hits', 'sites', 'flagged', 'rain_mean', 'wet_share', 'score_file')},
                                                              c={k: R[s]['c'][k] for k in ('hits', 'flagged', 'wet_share')}) for s in S}, gauges=G)
    json.dump(res, open(os.path.join(OUT, 'VOL1_STEP2.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k not in ('per_storm', 'gauges', 'mrms_src1_check2')}, indent=1))
    print('MRMS_SRC1 check 2:', [(c['storm'], c['rel_diff_cellsum'], c['within_2pct']) for c in chk])
    return res


if __name__ == '__main__':
    main()
