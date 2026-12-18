"""Green-Ampt soak-in GA2 (docs/proto/runoff/PREREG_GA2.md): checks 1-4 on the held-out 23, after proto/runoff/ga2_cutoff.py ran on Turing.

    python proto/runoff/ga2_eval.py      -> docs/proto/runoff/ga2_eval.json and ga2_eval.md

Deployed arm: docs/proto/inflow/inflow_v1/inf1_<cat>_base/score_v2.json (published labels) and docs/proto/audit/RESULT.json arm 1 (published +
written records).  GA2 arm: docs/proto/runoff/ga_v1/ga1_<cat>_ga/score_v2_ga2.json and score_v2_ga2_audit1.json (cut-off in their 'rule_p').
"""
import json, os, sys
STEP = os.environ.get('GA_STEP', 'ga2')     # ga2 | ga3 (docs/proto/runoff/PREREG_GA3.md)
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto', 'runoff')); import ga_eval as GE
HELD = GE.HELD; GA_DIR = GE.GA_DIR; DEP_DIR = GE.DEP_DIR


def m(path):
    d = json.load(open(path)); b = d['domains']['box']; n = b['n_sites']
    return dict(h3=float(b['shares']['0.03']['site_hits']), flags=int(b['rule']['k']), rh=float(b['rule']['site_hits']),
                ch=float(b['rule']['chance_recall']) * n, n=n, share=float(b['rule']['share']), rule_p=d.get('rule_p', 0.5))


def main():
    B = json.load(open(GE.GP.BASE_PLAN)); cats = {t['storm']: GE.GP.cat(t) for t in B['tasks'] if t['arm'] == 'base'}
    held = sorted(s for s in cats if s in HELD); D, G, G1, miss = {}, {}, {}, []
    for s in held:
        c = cats[s]; D[s] = m(os.path.join(DEP_DIR, f'inf1_{c}_base', 'score_v2.json'))
        for X, f in ((G, f'score_v2_{STEP}.json'), (G1, f'score_v2_{STEP}_audit1.json')):
            p = os.path.join(GA_DIR, f'ga1_{c}_ga', f)
            if os.path.exists(p): X[s] = m(p)
            else: miss.append(p)
    if miss: print('incomplete:', len(miss), 'missing, e.g.', miss[:3]); sys.exit(1)
    A = lambda X, k: sum(X[s][k] for s in held)
    lift = lambda X: A(X, 'rh') / max(A(X, 'ch'), 1e-9)
    AUD = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'audit', 'RESULT.json')))['arms']['1']
    losing = {s: D[s]['h3'] - G[s]['h3'] for s in held if G[s]['h3'] < D[s]['h3']}
    cut = sorted({G[s]['rule_p'] for s in held})
    E = dict(rule_p=cut, storms=len(held),
             published=dict(sites=A(D, 'n'), dep_h3=A(D, 'h3'), ga2_h3=A(G, 'h3'), dep_rule_hits=A(D, 'rh'), ga2_rule_hits=A(G, 'rh'),
                            dep_flags=A(D, 'flags'), ga2_flags=A(G, 'flags'), dep_lift=lift(D), ga2_lift=lift(G),
                            dep_mean_share=A(D, 'share') / len(held), ga2_mean_share=A(G, 'share') / len(held)),
             written=dict(sites=A(G1, 'n'), dep_h3=AUD['hits_3pct'], dep_sites=AUD['sites'], ga2_h3=A(G1, 'h3'),
                          dep_rule_hits=AUD['rule_hits'], ga2_rule_hits=A(G1, 'rh'), ga2_mean_share=A(G1, 'share') / len(held)),
             held_losing=losing)
    P = E['published']
    E['check1_rate_published'] = P['ga2_h3'] / max(P['sites'], 1)
    E['check1_rate_written'] = E['written']['ga2_h3'] / max(E['written']['sites'], 1)
    E['check2'] = P['ga2_flags'] <= 1.05 * P['dep_flags'] and P['ga2_lift'] >= P['dep_lift']
    E['check3'] = P['ga2_rule_hits'] >= 6
    E['check4'] = all(v <= 1 for v in losing.values())
    E['verdict'] = ('checks 1-4 pass: shadow run on the live forecast, then the open-storm confirmation G5' if E['check2'] and E['check3'] and E['check4']
                    else 'not adopted')
    W = E['written']
    L = [f'# Green-Ampt soak-in {STEP.upper()}: checks 1-4 on the held-out 23 (proto/runoff/ga2_eval.py, GA_STEP={STEP})', '', f"Verdict: **{E['verdict']}**", '',
         f"- Cut-off set on the development storms only: p_close >= {cut} (deployed 0.5).",
         f"- Check 1, 3 % rate (ranking unchanged): published labels {P['ga2_h3']:.0f}/{P['sites']} = {E['check1_rate_published']:.1%} "
         f"(deployed {P['dep_h3']:.0f}/{P['sites']}); published + written {W['ga2_h3']:.0f}/{W['sites']} = {E['check1_rate_written']:.1%} "
         f"(deployed {W['dep_h3']:.0f}/{W['dep_sites']}).",
         f"- Check 2, rule-flagged {P['ga2_flags']} vs deployed {P['dep_flags']} (cap {1.05 * P['dep_flags']:.0f}), rule lift {P['ga2_lift']:.2f} vs "
         f"{P['dep_lift']:.2f}: {E['check2']}",
         f"- Check 3, red-line hits {P['ga2_rule_hits']:.0f} of {P['sites']} (need 6; deployed {P['dep_rule_hits']:.0f}); with written records "
         f"{W['ga2_rule_hits']:.0f} of {W['sites']} (deployed {W['dep_rule_hits']:.0f}); roads flagged {P['ga2_mean_share']:.2%} vs {P['dep_mean_share']:.2%}: {E['check3']}",
         f"- Check 4, held-out storms losing more than one site at 3 %: {({k: v for k, v in losing.items() if v > 1}) or 'none'} "
         f"(all losses: {losing or 'none'}): {E['check4']}", '- Changes under 5 points are reported as possible noise.']
    json.dump(E, open(os.path.join(ROOT, 'docs', 'proto', 'runoff', f'{STEP}_eval.json'), 'w'), indent=1)
    open(os.path.join(ROOT, 'docs', 'proto', 'runoff', f'{STEP}_eval.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    main()
