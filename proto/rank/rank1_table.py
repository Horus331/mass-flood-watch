"""RANK1 exploratory table on the 58 open storms (open storms only; no held-out storm, no 24 Dec data). Read-only; no model run.

    python proto/rank/rank1_table.py      -> docs/proto/rank/RANK1_TABLE.json and RANK1_TABLE.md

Arms at the 3 % budget, on the OPEN_RANK_CHECK site sets (proto/rank/open_rank_check.py):
  model  = score_v2.rank_key(p, depth) of VOL1 step 2 arm A (control)
  static = (FEMA SFHA share / 100 + [HAND <= H*]) x vulnerability x log10(1 + AADT), the proto/prospective_static_list.py formula, static
           fields from docs/proto/turing/d3_sep2023_t2/features_sep2023.csv
  equal  = rank(model) + rank(static) (average ranks, no weights)
  aadt   = log10(1 + AADT) alone
  model+aadt = rank(model) + rank(aadt)
Scope: storms with at least 90 % of their box segments in the District features file.
Checks fixed before running (autopilot 25 Dec 02:45Z, to reproduce): model on all 58 storms = 24.8 hits; on the subset 20.8 / 19.0 / 28.0 / 28.0
hits (model / static / equal / aadt) within 0.5, else trace before using.
Added: official and crowd sites apart (a site is official if any of its labels has src_class official); red-line rate (each arm at the model's
own rule count, p >= 0.5) and % roads flagged; placebo: static averaged with the model ranks shuffled within each storm, 200 draws. If the
real equal average is not above the placebo's 95th percentile, the model adds nothing shown to the static ranking.
"""
import csv, json, math, os, sys, zlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import open_rank_check as O
FEAT = os.path.join(ROOT, 'docs/proto/turing/d3_sep2023_t2/features_sep2023.csv'); V = dict(arterial=0.7, highway=0.4)
COVER = 0.90; NPLACEBO = 200; NBOOT = 2000


def rank(x):
    x = np.asarray(x, float); o = np.argsort(x, kind='mergesort'); r = np.empty(len(x)); r[o] = np.arange(len(x))
    u, inv, cnt = np.unique(x, return_inverse=True, return_counts=True); s = np.zeros(len(u)); np.add.at(s, inv, r); return (s / cnt)[inv]


def static_fields():
    H = json.load(open(os.path.join(ROOT, 'docs/proto/scoring/benchmark_v3.json')))['tuning']['thresholds']['Hstar']
    SF = json.load(open(os.path.join(ROOT, 'docs/proto/static/static_flags.json')))['categories'].get('fema_sfha', {}); out = {}
    for r in csv.DictReader(open(FEAT)):
        g = lambda k, d=0.0: float(r[k]) if r.get(k) not in (None, '') else d
        s = int(r['segment']); a = g('aadt'); sf = float(SF.get(str(s), 0.0))
        hz = sf / 100.0 + (g('hand_m', 20.0) <= H); out[s] = (hz * V.get(r.get('road_class', ''), 1.0) * math.log10(1 + a), math.log10(1 + a), hz)
    return out


def site_class(R):
    import csv as C
    cls = {}
    for f in R['S'].label_files(R['storm']):
        for r in C.DictReader(open(f)): cls[f'{os.path.basename(f)}:{r["id"]}'] = r.get('src_class', '')
    return cls


def main():
    ST = static_fields(); rows = {}; all58 = 0.0
    for s in O.storms():
        R = O.load(s); key_m = R['S'].rank_key(R['p'], R['depth']); all58 += O.hits(R, key_m)
        inf = np.array([int(x) in ST for x in R['seg']]); cover = float(inf.mean())
        if cover < COVER: rows[s] = dict(cover=round(cover, 3), sites=len(R['sites']), used=False); continue
        stat = np.array([ST.get(int(x), (0.0, 0.0, 0.0))[0] for x in R['seg']]); aadt = np.array([ST.get(int(x), (0.0, 0.0, 0.0))[1] for x in R['seg']]); haz = np.array([ST.get(int(x), (0.0, 0.0, 0.0))[2] for x in R['seg']])
        rm, rs, ra, rh = rank(key_m), rank(stat), rank(aadt), rank(haz)
        arms = dict(model=key_m, static=stat, equal=rm + rs, aadt=aadt, model_aadt=rm + ra, equal3=rm + rs + ra,
                    static_aadt=rs + ra, mod_haz=rm + rh, mod_haz_aadt=rm + rh + ra, haz_aadt=rh + ra, haz=haz)
        FAM = dict(equal=(1, 1, 0), equal3=(1, 1, 1), model_aadt=(1, 0, 1), w11h=(1, 1, 0.5), w112=(1, 1, 2), w211=(2, 1, 1), w121=(1, 2, 1), w1h1=(1, 0.5, 1))
        n = R['n']; kr = int((R['p'] >= 0.5).sum()); k3 = max(1, int(round(0.03 * n)))
        # official / crowd split of the sites
        sp = json.load(open(os.path.join(R['dir'], 'segpd.json'))); cls = site_class(R); pos = {int(x): i for i, x in enumerate(R['seg'])}
        off = []
        for g in R['sites']:
            ks = [k for k, v in sp['matches'].items() if any(pos.get(int(x)) in g for x in v)]
            off.append(any(cls.get(k) == 'official' for k in ks))
        def h(key, k, sub=None):
            Rs = dict(R); Rs['sites'] = [g for g, o in zip(R['sites'], off) if sub is None or o == sub]
            return float(np.mean([sum(bool(m[g].any()) for g in Rs['sites']) for m in R['S'].topk_masks(np.asarray(key, float), k)])) if k else 0.0
        r = dict(cover=round(cover, 3), used=True, n=n, k3=k3, kr=kr, sites=len(R['sites']), official=int(sum(off)), crowd=int(len(off) - sum(off)))
        dec_ = np.minimum(9, (rank(aadt) / max(1, n) * 10).astype(int))
        for a, key in arms.items():
            k10 = max(1, int(round(0.10 * n))); r[a + '_10'] = h(key, k10); r[a + '_top_traffic'] = float(np.mean([np.mean(dec_[m] == 9) for m in R['S'].topk_masks(np.asarray(key, float), k3)])); r[a] = h(key, k3); r[a + '_off'] = h(key, k3, True); r[a + '_crowd'] = h(key, k3, False); r[a + '_red'] = h(key, kr)
        rng = np.random.default_rng(zlib.crc32(s.encode())); r['placebo'] = [h(rng.permutation(rm) + rs, k3) for _ in range(NPLACEBO)]
        # same-traffic placebo: model ranks shuffled only among roads in the same traffic tenth
        dec = np.minimum(9, (rank(aadt) / max(1, n) * 10).astype(int))
        def shuf_in(x, grp, g):
            y = x.copy()
            for b in np.unique(grp):
                i = np.nonzero(grp == b)[0]; y[i] = x[g.permutation(i)]
            return y
        r['placebo_traffic_equal3'] = []; r['placebo_traffic_equal'] = []; r['search_real'] = {f: h(w[0] * rm + w[1] * rs + w[2] * ra, k3) for f, w in FAM.items()}; r['search_placebo'] = []
        g2 = np.random.default_rng(zlib.crc32((s + 't').encode()))
        for _ in range(NPLACEBO):
            pm = shuf_in(rm, dec, g2)
            r['placebo_traffic_equal3'].append(h(pm + rs + ra, k3)); r['placebo_traffic_equal'].append(h(pm + rs, k3))
            r['search_placebo'].append({f: h(w[0] * pm + w[1] * rs + w[2] * ra, k3) for f, w in FAM.items()})
        rows[s] = r
    U = [s for s in rows if rows[s]['used']]
    tot = lambda k: float(sum(rows[s][k] for s in U)); ns = tot('sites')
    def boot(k, den='sites'):
        rng = np.random.default_rng(0); v = []
        a = np.array([rows[s][k] for s in U]); b = np.array([rows[s][den] for s in U], float)
        for _ in range(NBOOT):
            i = rng.integers(0, len(U), len(U)); v.append(a[i].sum() / max(1, b[i].sum()))
        return [round(100 * float(np.percentile(v, q)), 1) for q in (2.5, 97.5)]
    def dboot(k1, k2):
        rng = np.random.default_rng(1); v = []
        a = np.array([rows[s][k1] - rows[s][k2] for s in U]); b = np.array([rows[s]['sites'] for s in U], float)
        for _ in range(NBOOT):
            i = rng.integers(0, len(U), len(U)); v.append(a[i].sum() / max(1, b[i].sum()))
        return [round(100 * float(np.percentile(v, q)), 1) for q in (2.5, 97.5)]
    P = np.array([sum(rows[s]['placebo'][j] for s in U) for j in range(NPLACEBO)])
    arms = ['model', 'static', 'equal', 'aadt', 'model_aadt', 'equal3', 'static_aadt', 'mod_haz', 'mod_haz_aadt', 'haz_aadt', 'haz']
    PT3 = np.array([sum(rows[s]['placebo_traffic_equal3'][j] for s in U) for j in range(NPLACEBO)]); PT2 = np.array([sum(rows[s]['placebo_traffic_equal'][j] for s in U) for j in range(NPLACEBO)])
    fam = list(rows[U[0]]['search_real']); real_best = max(sum(rows[s]['search_real'][f] for s in U) for f in fam)
    PB = np.array([max(sum(rows[s]['search_placebo'][j][f] for s in U) for f in fam) for j in range(NPLACEBO)])
    res = dict(storms_all=len(rows), storms_used=len(U), sites_used=int(ns), sites_left_out=int(sum(rows[s]['sites'] for s in rows if not rows[s]['used'])),
               check_all58_model_hits=round(all58, 2),
               check_subset=dict(model=round(tot('model'), 2), static=round(tot('static'), 2), equal=round(tot('equal'), 2), aadt=round(tot('aadt'), 2)),
               official_sites=int(tot('official')), crowd_sites=int(tot('crowd')),
               roads_flagged_pct_3=round(100 * tot('k3') / tot('n'), 2), roads_flagged_pct_red=round(100 * tot('kr') / tot('n'), 2),
               arms={a: dict(hits=round(tot(a), 2), rate_pct=round(100 * tot(a) / ns, 1), ci95=boot(a),
                             official_pct=round(100 * tot(a + '_off') / max(1, tot('official')), 1), crowd_pct=round(100 * tot(a + '_crowd') / max(1, tot('crowd')), 1),
                             red_line_pct=round(100 * tot(a + '_red') / ns, 1), rate10_pct=round(100 * tot(a + '_10') / ns, 1),
                             listed_in_top_traffic_tenth_pct=round(100 * float(np.mean([rows[s][a + '_top_traffic'] for s in U])), 1)) for a in arms},
               equal_minus_model_pts=round(100 * (tot('equal') - tot('model')) / ns, 1), equal_minus_model_ci95=dboot('equal', 'model'),
               equal_minus_static_pts=round(100 * (tot('equal') - tot('static')) / ns, 1), equal_minus_static_ci95=dboot('equal', 'static'),
               placebo=dict(draws=NPLACEBO, mean_hits=round(float(P.mean()), 2), p95_hits=round(float(np.percentile(P, 95)), 2),
                            real_equal_hits=round(tot('equal'), 2), share_of_draws_at_or_above_real=round(float((P >= tot('equal')).mean()), 3)),
               placebo_same_traffic=dict(draws=NPLACEBO, equal3=dict(real=round(tot('equal3'), 2), mean=round(float(PT3.mean()), 2), p95=round(float(np.percentile(PT3, 95)), 2), max=round(float(PT3.max()), 2)),
                                         equal=dict(real=round(tot('equal'), 2), mean=round(float(PT2.mean()), 2), p95=round(float(np.percentile(PT2, 95)), 2), max=round(float(PT2.max()), 2))),
               search_placebo=dict(family=fam, real_hits_by_arm={f: round(sum(rows[s]['search_real'][f] for s in U), 2) for f in fam}, real_best=round(real_best, 2),
                                   placebo_best_mean=round(float(PB.mean()), 2), placebo_best_p95=round(float(np.percentile(PB, 95)), 2), placebo_best_max=round(float(PB.max()), 2),
                                   share_at_or_above_real=round(float((PB >= real_best).mean()), 3)),
               equal3_minus_model_ci95=dboot('equal3', 'model'), equal3_minus_equal_ci95=dboot('equal3', 'equal'), equal3_minus_aadt_ci95=dboot('equal3', 'aadt'), equal3_minus_static_aadt_ci95=dboot('equal3', 'static_aadt'), mod_haz_aadt_minus_model_ci95=dboot('mod_haz_aadt', 'model'),
               per_storm={s: {k: v for k, v in r.items() if not k.startswith(('placebo', 'search'))} for s, r in rows.items()})
    ok58 = abs(all58 - 24.8) < 0.05; exp = dict(model=20.8, static=19.0, equal=28.0, aadt=28.0)
    res['checks'] = dict(all58_model_24_8=ok58, subset_within_0_5={a: abs(res['check_subset'][a] - v) <= 0.5 for a, v in exp.items()})
    json.dump(res, open(os.path.join(ROOT, 'docs/proto/rank/RANK1_TABLE.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in res.items() if k != 'per_storm'}, indent=1))


if __name__ == '__main__':
    main()
