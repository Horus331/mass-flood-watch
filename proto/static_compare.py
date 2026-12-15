"""Measure context (BACKLOG, autopilot 15 Dec 07:45Z): the deployed model's 3 % prediction rate beside the static H x V x C score and chance,
on exactly the MEASURE.md site sets of the 23 held-out District 3 storms. Read-only; no model run.

    python proto/static_compare.py      -> docs/proto/scoring/STATIC_COMPARE.json and STATIC_COMPARE.md

Model: the deployed inflow_v1 base runs (pin c062fd6), read from their score_v2.json (published labels, SCORE_AUDIT=0) and
score_v2_audit1.json (published + written records, SCORE_AUDIT=1). These hold hits, not per-segment p.
Static H x V x C (bench_v3 B6, frozen 11 Nov): (FEMA SFHA share + [HAND <= H*]) x road-class weight x log10(1 + AADT), H* = 0 m from the
Leominster sep2023 tuning in benchmark_v3.json. Inputs are static, read per segment from the parity catalogue runs, whose segment
universe equals the deployed runs' (checked per storm). Site sets are built by score_v2.load_run with the same label setting.
Checks fixed before running (adapted from the hand-off; the deployed runs keep no per-segment p, so check (a) uses the catalogue model):
  (a) per storm, the site count here equals the deployed score_v2 site count for that label setting (98 and 123 in total), and the
      catalogue model rescored here equals score_v2's own catalogue result (20 of 98). Otherwise stop.
  (b) report model, static and chance as the 3 % rate, the red-line rate (static and chance at the model's own rule count per storm) and
      the share of roads flagged, each with a 95 % interval from 2000 paired bootstrap draws over storms.
"""
import json, os, sys
import numpy as np
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto')); sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing'))
import inlets_plan as IP
CAT = os.path.join(ROOT, 'docs/proto/parity/catalog'); DEP = os.path.join(ROOT, 'docs/proto/inflow/inflow_v1')
SHARE = 0.03; SEEDS = 5; NBOOT = 2000; LINK = 150.0


def hits(score, k, sites, n):
    h = 0.0
    for s in range(SEEDS):
        o = np.lexsort((np.random.default_rng(s).random(n), -score)); f = np.zeros(n, bool); f[o[:k]] = True
        h += sum(bool(f[g].any()) for g in sites)
    return h / SEEDS


def storm_rows(audit):
    os.environ['SCORE_AUDIT'] = str(audit)
    import importlib, score_v2 as S, bench_v3 as B
    importlib.reload(S)
    H = json.load(open(os.path.join(ROOT, 'docs/proto/scoring/benchmark_v3.json')))['tuning']['thresholds']['Hstar']
    SF = json.load(open(os.path.join(ROOT, 'docs/proto/static/static_flags.json')))['categories'].get('fema_sfha', {})
    runs = {d.split('_')[0]: d for d in os.listdir(CAT)}; out = {}
    for s in IP.DECISION:
        d = runs[s]; R = S.load_run(os.path.join(CAT, d), s); n = len(R['seg'])
        labs = {l['key']: l for l in R['labels']}; mk = [k for k, v in R['matches'].items() if k in labs]
        cl = S.link_clusters(np.array([[labs[k]['x'], labs[k]['y']] for k in mk]).reshape(-1, 2), LINK)
        sites = [sorted({x for i in np.nonzero(cl == c)[0] for x in R['matches'][mk[i]]}) for c in (np.unique(cl) if len(cl) else [])]
        fx = B.features(os.path.join(CAT, d), s, R['seg']); sf = np.array([float(SF.get(str(int(x)), 0.0)) for x in R['seg']])
        b6 = (sf / 100.0 + (fx['hand'] <= H)) * fx['vuln'] * np.log10(1 + fx['aadt'])
        dj = json.load(open(os.path.join(DEP, f'inf1_{d}_base', 'score_v2.json' if audit == 0 else f'score_v2_audit{audit}.json')))['domains']['box']
        k3 = max(1, int(round(SHARE * n))); kr = int(dj['rule']['k']); m = [len(g) for g in sites]
        out[s] = dict(n=n, sites=len(sites), dep_sites=int(dj['n_sites']), dep_n=dj.get('n_segments'),
                      model3=float(dj['shares']['0.03']['site_hits']), modelr=float(dj['rule']['site_hits']), kr=kr, k3=k3,
                      static3=hits(b6, k3, sites, n), staticr=hits(b6, kr, sites, n) if kr else 0.0,
                      chance3=float(S.chance_hit(n, k3, m).sum()) if m else 0.0, chancer=float(S.chance_hit(n, kr, m).sum()) if m and kr else 0.0,
                      catm3=hits(R['p'].astype(float), k3, sites, n) if audit == 0 else None)
    return out


def ci(rows, key, den='sites', nb=NBOOT):
    st = list(rows); rng = np.random.default_rng(0); v = []
    a = np.array([rows[s][key] for s in st]); b = np.array([rows[s][den] for s in st], float)
    for _ in range(nb):
        i = rng.integers(0, len(st), len(st)); v.append(a[i].sum() / max(1, b[i].sum()))
    return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]


def diff_ci(rows, k1, k2, nb=NBOOT):
    st = list(rows); rng = np.random.default_rng(1); v = []
    a = np.array([rows[s][k1] - rows[s][k2] for s in st]); b = np.array([rows[s]['sites'] for s in st], float)
    for _ in range(nb):
        i = rng.integers(0, len(st), len(st)); v.append(a[i].sum() / max(1, b[i].sum()))
    return [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]


def main():
    res = {}
    for audit, name in ((0, 'published'), (1, 'published + written records')):
        rows = storm_rows(audit)
        ok_sites = all(r['sites'] == r['dep_sites'] for r in rows.values())
        S_ = sum(r['sites'] for r in rows.values()); N = sum(r['n'] for r in rows.values())
        blk = dict(label_set=name, storms=len(rows), sites=S_, site_counts_match_deployed=ok_sites, per_storm=rows)
        for key in ('model3', 'static3', 'chance3', 'modelr', 'staticr', 'chancer'):
            blk[key] = dict(hits=round(sum(r[key] for r in rows.values()), 2), rate=sum(r[key] for r in rows.values()) / S_, ci95=ci(rows, key))
        blk['static_minus_model_3pct_ci95'] = diff_ci(rows, 'static3', 'model3')
        blk['roads_flagged_share_3pct'] = sum(r['k3'] for r in rows.values()) / N
        blk['roads_flagged_share_rule'] = sum(r['kr'] for r in rows.values()) / N
        if audit == 0: blk['catalogue_model3'] = sum(r['catm3'] for r in rows.values())
        res[audit] = blk
    a0, a1 = res[0], res[1]
    check_a = (a0['site_counts_match_deployed'] and a1['site_counts_match_deployed'] and a0['sites'] == 98 and a1['sites'] == 123
               and a0['model3']['hits'] == 23 and a1['model3']['hits'] == 33 and round(a0['catalogue_model3']) == 20)
    J = dict(made_by='proto/static_compare.py', check_a=check_a, results={'published': a0, 'published_plus_written': a1})
    json.dump(J, open(os.path.join(ROOT, 'docs/proto/scoring/STATIC_COMPARE.json'), 'w'), indent=1)
    p = lambda b, k: f"{100 * b[k]['rate']:.1f} % ({b[k]['hits']:g}/{b['sites']}) [{100 * b[k]['ci95'][0]:.0f}-{100 * b[k]['ci95'][1]:.0f}]"
    L = ['# Model vs static H x V x C vs chance on the MEASURE.md sites (proto/static_compare.py)', '',
         f"Check (a) site sets and scorer: {'pass' if check_a else 'FAIL, comparison not valid'}. 23 held-out District 3 storms, box domain, "
         "95 % intervals from 2000 paired bootstrap draws over storms.", '',
         '| label set | measure | model | static H x V x C | chance |', '|---|---|---|---|---|']
    for b in (a0, a1):
        L.append(f"| {b['label_set']} | 3 % prediction rate | {p(b, 'model3')} | {p(b, 'static3')} | {p(b, 'chance3')} |")
        L.append(f"| {b['label_set']} | red-line rate (model's own rule count) | {p(b, 'modelr')} | {p(b, 'staticr')} | {p(b, 'chancer')} |")
    L += ['', f"Roads flagged: 3 % budget = {100 * a0['roads_flagged_share_3pct']:.2f} % of segments for every method; red line = "
          f"{100 * a0['roads_flagged_share_rule']:.2f} % (the model's rule count, used for all three).",
          f"Static minus model at 3 %, 95 % interval: published [{100 * a0['static_minus_model_3pct_ci95'][0]:+.1f}, "
          f"{100 * a0['static_minus_model_3pct_ci95'][1]:+.1f}] points; with written records [{100 * a1['static_minus_model_3pct_ci95'][0]:+.1f}, "
          f"{100 * a1['static_minus_model_3pct_ci95'][1]:+.1f}] points.", '']
    open(os.path.join(ROOT, 'docs/proto/scoring/STATIC_COMPARE.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    main()
