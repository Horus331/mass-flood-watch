"""LEVEL_OLD1 (28 Dec PREREG Op note 66): does the District run (D10 settings, LISFLOOD-FP 8.2 at its default theta 1.0) raise river levels
more than its own flow explains?  Diagnosis only: no live change, no 3 % claim.

    python proto/level_old1.py build      -> docs/proto/obs/gauges_dec2026_28.json from the saved gauge copies (hourly maxima)
    python proto/level_old1.py read RES   -> RES/level_old1.json and .md, RES = results of the D10_28 re-run with gauge output
                                             (docs/proto/turing/d10_dec2026_28_radar_gq: score.json for model rise, xings_gauges.json for model flow)
    python proto/level_old1.py selftest

Rating: each gauge's own (flow, height) pairs = hourly_max q_cfs and stage_ft at the same hour in the saved copies
(docs/proto/archive/dec2026_28_freeze/river/), height fitted as a quadratic in ln(flow) by least squares.
Primary: rating rise = H(Qb + Qm) - H(Qb); Qb = observed flow at the storm start (27 Dec 18Z, nearest hour), Qm = model peak flow past the
gauge (the model has no gauge inflow, so its flow is storm flow on top of nothing).  A total flow above the largest observed pair is
flagged 'beyond_pairs' and kept.  Difference = model rise (score.py) - rating rise.
Marks (fixed before reading): at least 5 gauges with both values; |median difference| <= 0.5 m; no |difference| > 1.0 m.
Reported beside, not marked: H(Qm) - H(Qm_start) where both flows lie inside the observed pairs.
"""
import glob, json, math, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITES = ['01094400', '01094500', '01096000', '01097000', '01097480', '01109730', '01110500']
COPIES = os.path.join(ROOT, 'docs', 'proto', 'archive', 'dec2026_28_freeze', 'river', 'gauges_*.json')
OBS = os.path.join(ROOT, 'docs', 'proto', 'obs', 'gauges_dec2026_28.json')
T0 = '2026-12-27T18:00Z'; CFS = 0.0283168; FT = 0.3048


def merged():
    Q, H, M = {s: {} for s in SITES}, {s: {} for s in SITES}, {}
    for f in sorted(glob.glob(COPIES)):
        for g in json.load(open(f))['gauges']:
            s = g['site']
            if s not in Q: continue
            M[s] = g
            for t, v in (g.get('q_cfs') or {}).get('hourly_max', []): Q[s][t] = max(v, Q[s].get(t, -1e9))
            for t, v in (g.get('stage_ft') or {}).get('hourly_max', []): H[s][t] = max(v, H[s].get(t, -1e9))
    return Q, H, M


def build():
    Q, H, M = merged(); G = []
    for s in SITES:
        if s not in M: continue
        g = M[s]; tq = sorted(Q[s]); th = sorted(H[s])
        e = dict(site=s, name=g['name'], lon=g['lon'], lat=g['lat'], drain_mi2=g.get('drain_mi2'),
                 q_cfs=[[t, Q[s][t]] for t in tq], stage_ft=[[t, H[s][t]] for t in th])
        if tq: e['peak_q_cfs'] = max(e['q_cfs'], key=lambda a: a[1])
        if th: e['peak_stage_ft'] = max(e['stage_ft'], key=lambda a: a[1])
        G.append(e)
    json.dump(dict(about='LEVEL_OLD1 (28 Dec PREREG Op note 66): hourly maxima merged from the saved USGS gauge copies in '
                         'docs/proto/archive/dec2026_28_freeze/river/; hourly, not 15-min', start='2026-12-26T21:00Z', gauges=G),
              open(OBS, 'w'), indent=1)
    print(OBS, len(G), 'gauges', [(e['site'], len(e['q_cfs'])) for e in G])


def fit(pairs):
    """least squares h = a + b x + c x^2, x = ln q; returns a function"""
    X = [math.log(q) for q, h in pairs]; Y = [h for q, h in pairs]; n = len(X)
    S = [[sum(x ** (i + j) for x in X) for j in range(3)] for i in range(3)]; B = [sum(y * x ** i for x, y in zip(X, Y)) for i in range(3)]
    for i in range(3):                                            # Gauss-Jordan, 3 x 3
        p = max(range(i, 3), key=lambda r: abs(S[r][i])); S[i], S[p] = S[p], S[i]; B[i], B[p] = B[p], B[i]
        for r in range(3):
            if r != i and S[i][i]:
                k = S[r][i] / S[i][i]; S[r] = [a - k * b for a, b in zip(S[r], S[i])]; B[r] -= k * B[i]
    a, b, c = (B[i] / S[i][i] for i in range(3))
    return lambda q: a + b * math.log(q) + c * math.log(q) ** 2


def nearest(series, t):
    return min(series, key=lambda a: abs(_h(a[0]) - _h(t)))[1]


def _h(t):
    import datetime as dt
    return dt.datetime.strptime(t[:16], '%Y-%m-%dT%H:%M').timestamp() / 3600.0


def read(res):
    Q, H, M = merged(); sc = {r['site']: r for r in json.load(open(os.path.join(res, 'score.json'))).get('gauges', [])}
    xg = json.load(open(os.path.join(res, 'xings_gauges.json'))); gq = {g['site']: g for g in xg.get('gauges', [])}
    rows = []
    for s in SITES:
        ts = sorted(set(Q[s]) & set(H[s])); pairs = [(Q[s][t] * CFS, H[s][t] * FT) for t in ts if Q[s][t] > 0]
        r = dict(site=s, name=M.get(s, {}).get('name'), n_pairs=len(pairs))
        if len(pairs) < 6 or s not in sc or s not in gq or not gq[s].get('q_peak_m3s'): r['skip'] = 'missing pairs, model rise or model flow'; rows.append(r); continue
        f = fit(pairs); qb = nearest([(t, Q[s][t] * CFS) for t in ts], T0); qm = gq[s]['q_peak_m3s']; qmax = max(q for q, h in pairs)
        rr = f(qb + qm) - f(qb); mr = sc[s]['model_rise_m']
        r.update(obs_base_q_m3s=round(qb, 1), model_peak_q_m3s=round(qm, 1), obs_max_q_m3s=round(qmax, 1), beyond_pairs=qb + qm > qmax,
                 model_rise_m=mr, rating_rise_m=round(rr, 2), difference_m=round(mr - rr, 2), obs_rise_m=sc[s].get('obs_rise_m'))
        qs = [q for q in gq[s].get('q_series', [])[1:] if q > 0]; qmin = min(q for q, h in pairs)
        if qs and qmin <= qs[0] and qm <= qmax: r['rating_rise_own_start_m'] = round(f(qm) - f(qs[0]), 2)
        rows.append(r)
    d = [r['difference_m'] for r in rows if 'difference_m' in r]; d_s = sorted(d)
    med = (d_s[len(d) // 2] if len(d) % 2 else 0.5 * (d_s[len(d) // 2 - 1] + d_s[len(d) // 2])) if d else None
    ok = dict(n=len(d) >= 5, median=med is not None and abs(med) <= 0.5, none_over=all(abs(x) <= 1.0 for x in d))
    out = dict(rule='28 Dec PREREG Op note 66', n=len(d), median_difference_m=None if med is None else round(med, 2), marks=ok,
               verdict='PASS: levels match own flow' if all(ok.values()) else 'FAIL', rows=rows)
    json.dump(out, open(os.path.join(res, 'level_old1.json'), 'w'), indent=1)
    L = [f"# LEVEL_OLD1: District run levels against its own flow (28 Dec storm, D10 settings)\n\nVerdict: **{out['verdict']}** "
         f"(gauges {len(d)}, median difference {out['median_difference_m']} m; marks {ok})\n",
         '| gauge | model peak flow m3/s | base flow m3/s | model rise m | rating rise m | difference m | beyond pairs |', '|---|---|---|---|---|---|---|']
    for r in rows:
        if 'difference_m' in r: L.append(f"| {r['name']} | {r['model_peak_q_m3s']} | {r['obs_base_q_m3s']} | {r['model_rise_m']} | {r['rating_rise_m']} | {r['difference_m']} | {r['beyond_pairs']} |")
        else: L.append(f"| {r['name']} | {r.get('skip')} | | | | | |")
    open(os.path.join(res, 'level_old1.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


def selftest():
    f = fit([(q, 0.5 + 0.3 * math.log(q)) for q in (5, 10, 20, 40, 80, 160)])
    assert abs(f(30) - (0.5 + 0.3 * math.log(30))) < 1e-6
    assert abs(nearest([('2026-12-27T17:00Z', 1), ('2026-12-27T19:00Z', 2), ('2026-12-28T00:00Z', 3)], '2026-12-27T18:10Z') - 2) < 1e-9
    print('selftest ok')


if __name__ == '__main__':
    a = sys.argv[1:] or ['selftest']
    {'build': lambda: build(), 'selftest': selftest}.get(a[0], lambda: read(a[1]))()
