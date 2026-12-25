"""PAST1 site-level test (checks: docs/proto/rank/PAST1_PREREG.md, committed before this run). Open storms only. Read-only.

    python proto/rank/past1.py   -> docs/proto/rank/PAST1.json and PAST1.md
"""
import csv, datetime as dt, json, os, sys, zlib
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)
import open_rank_check as O
import rank1_table as RT
NB, NP = 2000, 200

def sdate(s): return dt.date(int(s[2:6]), int(s[6:8]), int(s[8:10]))

def main():
    ST = RT.static_fields()
    town = {int(r['segment']): r['town'] for r in csv.DictReader(open(RT.FEAT))}
    Rs = {s: O.load(s) for s in O.storms()}
    ctrl = sum(O.hits(R, R['S'].rank_key(R['p'], R['depth'])) for R in Rs.values()); nsites = sum(len(R['sites']) for R in Rs.values())
    # labels -> segments per storm
    labsegs = {}
    for s, R in Rs.items():
        sp = json.load(open(os.path.join(R['dir'], 'segpd.json'))); labsegs[s] = [set(int(x) for x in v) for v in sp['matches'].values()]
    rows = {}
    for s, R in Rs.items():
        seg = R['seg']; n = R['n']
        if np.mean([int(x) in ST for x in seg]) < RT.COVER: continue
        d0 = sdate(s); past = np.zeros(n); pasty = np.zeros(n); pos = {int(x): i for i, x in enumerate(seg)}; years = [set() for _ in range(n)]
        for s2, L in labsegs.items():
            if s2 == s or (d0 - sdate(s2)).days <= 14: continue
            for ss in L:
                for x in ss:
                    i = pos.get(x)
                    if i is not None: past[i] += 1; years[i].add(sdate(s2).year)
        pasty = np.array([len(y) for y in years], float)
        key_m = R['S'].rank_key(R['p'], R['depth']); aadt = np.array([ST.get(int(x), (0, 0, 0))[1] for x in seg]); stat = np.array([ST.get(int(x), (0, 0, 0))[0] for x in seg])
        rm, ra, rs = RT.rank(key_m), RT.rank(aadt), RT.rank(stat); mt = rm + ra; BIG = 10 * n
        arms = dict(model_traffic=mt, static_traffic=rs + ra, past=past, past_mt=past * BIG + mt, past_traffic=past * BIG + ra, pasty_mt=pasty * BIG + mt)
        k = max(1, int(round(0.03 * n)))
        tw = [town.get(int(seg[g[0]]), '') for g in R['sites']]
        cls = RT.site_class(R); sp = json.load(open(os.path.join(R['dir'], 'segpd.json')))
        off = [any(cls.get(kk) == 'official' for kk, v in sp['matches'].items() if any(pos.get(int(x)) in g for x in v)) for g in R['sites']]
        def h(key, sel=None):
            G = [g for j, g in enumerate(R['sites']) if sel is None or sel[j]]
            return float(np.mean([sum(bool(m[g].any()) for g in G) for m in R['S'].topk_masks(np.asarray(key, float), k)]))
        notfw = [t not in ('Fitchburg', 'Worcester') for t in tw]
        r = dict(sites=len(R['sites']), sites_notfw=int(sum(notfw)), official=int(sum(off)), segs_with_past=int((past > 0).sum()))
        for a, key in arms.items():
            r[a] = h(key); r[a + '_notfw'] = h(key, notfw); r[a + '_off'] = h(key, off); r[a + '_crowd'] = h(key, [not o for o in off])
        # placebo: shuffle PAST within town x traffic tenth
        dec = np.minimum(9, (ra / max(1, n) * 10).astype(int)); grp = np.array([f'{town.get(int(x), "")}|{d}' for x, d in zip(seg, dec)])
        rng = np.random.default_rng(zlib.crc32(s.encode())); pl = []
        idx = {g: np.nonzero(grp == g)[0] for g in np.unique(grp)}
        for _ in range(NP):
            ps = past.copy()
            for ii in idx.values(): ps[ii] = past[rng.permutation(ii)]
            pl.append(h(ps * BIG + mt))
        r['placebo'] = pl; rows[s] = r
    S = list(rows); tot = lambda a: sum(rows[s][a] for s in S)
    rng = np.random.default_rng(1)
    def boot(a, b, suf='', den=None):
        v = []
        for _ in range(NB):
            pick = rng.choice(S, len(S)); dn = sum(rows[s]['sites' + ('_notfw' if suf == '_notfw' else '')] for s in pick)
            v.append(100 * (sum(rows[s][a + suf] for s in pick) - sum(rows[s][b + suf] for s in pick)) / max(1, dn))
        return [round(float(np.percentile(v, 2.5)), 1), round(float(np.percentile(v, 97.5)), 1)]
    N = tot('sites'); Nf = tot('sites_notfw'); No = tot('official'); Nc = N - No
    pct = lambda x, d: round(100 * x / d, 1)
    pl_tot = np.sum([rows[s]['placebo'] for s in S], axis=0)
    out = dict(check1_control_hits=round(ctrl, 2), check1_sites=nsites, check1_pass=abs(ctrl - 24.8) < 0.05 and nsites == 219,
               storms=len(S), sites=N, sites_without_fitchburg_worcester=Nf, official=No, crowd=Nc,
               rate={a: pct(tot(a), N) for a in ['model_traffic', 'static_traffic', 'past', 'past_mt', 'past_traffic', 'pasty_mt']},
               rate_notfw={a: pct(tot(a + '_notfw'), Nf) for a in ['model_traffic', 'static_traffic', 'past_mt', 'past_traffic']},
               rate_official={a: pct(tot(a + '_off'), No) for a in ['model_traffic', 'past_mt']},
               rate_crowd={a: pct(tot(a + '_crowd'), Nc) for a in ['model_traffic', 'past_mt']},
               check2_ci=boot('past_mt', 'model_traffic'), check3_ci=boot('past_mt', 'model_traffic', '_notfw'),
               check4_real=round(tot('past_mt'), 2), check4_placebo_p95=round(float(np.percentile(pl_tot, 95)), 2), check4_placebo_mean=round(float(pl_tot.mean()), 2),
               check5_pasty_minus_mt=round(tot('pasty_mt') - tot('model_traffic'), 2),
               past_traffic_minus_past_mt_ci=boot('past_traffic', 'past_mt'))
    out['check2_pass'] = out['check2_ci'][0] > 0; out['check3_pass'] = out['check3_ci'][0] > 0
    out['check4_pass'] = out['check4_real'] > out['check4_placebo_p95']; out['check5_pass'] = out['check5_pasty_minus_mt'] > 0
    out['all_pass'] = all(out[f'check{i}_pass'] for i in (1, 2, 3, 4, 5))
    json.dump(dict(summary=out, storms={s: {k: v for k, v in r.items() if k != 'placebo'} for s, r in rows.items()}), open(os.path.join(ROOT, 'docs/proto/rank/PAST1.json'), 'w'), indent=1)
    print(json.dumps(out, indent=1))

if __name__ == '__main__': main()
