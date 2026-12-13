"""Green-Ampt soak-in test GA1 (docs/proto/runoff/PREREG_GA1.md): parity check and the decision G1-G4 on the held-out 23.
Frozen with the pre-registration, before any ga_v1 run existed.

    python proto/runoff/ga_eval.py            -> docs/proto/runoff/ga_eval.json and ga_eval.md
    python proto/runoff/ga_eval.py --selftest

Deployed arm: docs/proto/inflow/inflow_v1/inf1_<cat>_base/{score_v2,score}.json (pin c062fd6). GA arm: docs/proto/runoff/ga_v1/ga1_<cat>_ga/.
Parity reruns: docs/proto/runoff/ga_v1/ga1_<cat>_base/.  Per run, box domain: h3 = site hits at 3 % flagged, flags = rule-flagged segments,
rh / ch = site hits / chance site hits at the rule; gauges = score.json mean_abs_rise_error_m (None when the box has no gauge).
"""
import argparse, json, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing')); import inlets_plan as IP
sys.path.insert(0, os.path.join(ROOT, 'proto', 'runoff')); import ga_plan as GP
HELD = IP.DECISION; DEV = ('sep2023', 'aug2021')
DEP_DIR = os.path.join(ROOT, 'docs/proto/inflow/inflow_v1'); GA_DIR = os.path.join(ROOT, 'docs/proto/runoff/ga_v1')


def metrics(d):
    b = json.load(open(os.path.join(d, 'score_v2.json')))['domains']['box']; n = b['n_sites']
    g = None
    if os.path.exists(os.path.join(d, 'score.json')):
        s = json.load(open(os.path.join(d, 'score.json'))); g = s.get('mean_abs_rise_error_m') if s.get('gauges') else None
    return dict(h3=float(b['shares']['0.03']['site_hits']), flags=int(b['rule']['k']), rh=float(b['rule']['site_hits']),
                ch=float(b['rule']['chance_recall']) * n, n=n, gauge=g)


def load():
    B = json.load(open(GP.BASE_PLAN)); cats = {t['storm']: GP.cat(t) for t in B['tasks'] if t['arm'] == 'base'}
    M, miss = {}, []
    for s, c in cats.items():
        for arm, d in (('dep', os.path.join(DEP_DIR, f'inf1_{c}_base')), ('ga', os.path.join(GA_DIR, f'ga1_{c}_ga')),
                       ('par', os.path.join(GA_DIR, f'ga1_{c}_base'))):
            if os.path.exists(os.path.join(d, 'score_v2.json')): M[(s, arm)] = metrics(d)
            elif arm != 'par' or s in GP.PARITY: miss.append((s, arm))
    return M, sorted(cats), miss


def evaluate(M, storms):
    par = {s: (M[(s, 'par')]['h3'], M[(s, 'dep')]['h3'], M[(s, 'par')]['flags'], M[(s, 'dep')]['flags']) for s in GP.PARITY}
    parity_ok = all(a == b and abs(c - d) <= max(2, 0.02 * d) for a, b, c, d in par.values())
    held = [s for s in storms if s in HELD]
    A = lambda arm, k: sum(M[(s, arm)][k] for s in held)
    lift = lambda arm: A(arm, 'rh') / max(A(arm, 'ch'), 1e-9)
    losing = {s: M[(s, 'dep')]['h3'] - M[(s, 'ga')]['h3'] for s in held if M[(s, 'ga')]['h3'] < M[(s, 'dep')]['h3']}
    gaining = {s: M[(s, 'ga')]['h3'] - M[(s, 'dep')]['h3'] for s in held if M[(s, 'ga')]['h3'] > M[(s, 'dep')]['h3']}
    gs = [s for s in held if M[(s, 'dep')]['gauge'] is not None and M[(s, 'ga')]['gauge'] is not None]
    gm = lambda arm: sum(M[(s, arm)]['gauge'] for s in gs) / max(len(gs), 1)
    E = dict(parity=par, parity_ok=parity_ok, sites_held=A('dep', 'n'), dep_h3=A('dep', 'h3'), ga_h3=A('ga', 'h3'),
             held_losing=losing, held_gaining=gaining, dep_flags=A('dep', 'flags'), ga_flags=A('ga', 'flags'),
             dep_lift=lift('dep'), ga_lift=lift('ga'), gauge_storms=len(gs), dep_gauge_mae=gm('dep'), ga_gauge_mae=gm('ga'),
             dev={s: dict(dep=M[(s, 'dep')]['h3'], ga=M[(s, 'ga')]['h3']) for s in DEV if (s, 'ga') in M})
    E['G1'] = E['ga_h3'] >= E['dep_h3'] + 1
    E['G2'] = not losing
    E['G3'] = E['ga_flags'] <= 1.05 * E['dep_flags'] and E['ga_lift'] >= E['dep_lift']
    E['G4'] = E['ga_gauge_mae'] <= E['dep_gauge_mae'] + 0.05
    E['verdict'] = ('parity failed: rerun all 25 deployed runs at the GA pin before any verdict (section 5)' if not parity_ok else
                    'G1-G4 pass: confirm on the open storms (section 4, G5)' if E['G1'] and E['G2'] and E['G3'] and E['G4'] else 'not adopted')
    return E


def md(E):
    L = ['# Green-Ampt soak-in (GA1): evaluation (proto/runoff/ga_eval.py)', '', f"Verdict: **{E['verdict']}**", '',
         f"- Parity (deployed settings rerun at the GA pin, hits at 3 % / flags vs inflow_v1): {E['parity']} -> {E['parity_ok']}",
         f"- G1 held-out 23 site hits at 3 %: Green-Ampt {E['ga_h3']:.0f} vs deployed {E['dep_h3']:.0f} of {E['sites_held']} (need +1): {E['G1']}",
         f"- G2 held-out storms losing a site: {E['held_losing'] or 'none'} (gaining: {E['held_gaining'] or 'none'}): {E['G2']}",
         f"- G3 rule-flagged segments {E['ga_flags']} vs {E['dep_flags']} (cap 1.05x), rule lift {E['ga_lift']:.2f} vs {E['dep_lift']:.2f}: {E['G3']}",
         f"- G4 gauge storm-mean |rise error| {E['ga_gauge_mae']:.3f} vs {E['dep_gauge_mae']:.3f} m on {E['gauge_storms']} storms (allow +0.05): {E['G4']}",
         f"- Development storms (report only): {E['dev']}"]
    return '\n'.join(L) + '\n'


def selftest():
    storms = sorted(set(HELD) | set(DEV)); M = {}
    for s in storms:
        M[(s, 'dep')] = dict(h3=2.0, flags=100, rh=2.0, ch=1.0, n=5, gauge=0.5)
        M[(s, 'ga')] = dict(h3=2.0, flags=100, rh=2.0, ch=1.0, n=5, gauge=0.5)
    for s in GP.PARITY: M[(s, 'par')] = dict(M[(s, 'dep')])
    E = evaluate(M, storms); assert E['parity_ok'] and not E['G1'] and E['G2'] and E['verdict'] == 'not adopted'
    M[(HELD[0], 'ga')] = dict(h3=3.0, flags=101, rh=3.0, ch=1.0, n=5, gauge=0.52)
    E = evaluate(M, storms); assert E['G1'] and E['G2'] and E['G3'] and E['G4'] and E['verdict'].startswith('G1-G4 pass')
    M[(HELD[1], 'ga')] = dict(h3=1.0, flags=100, rh=1.0, ch=1.0, n=5, gauge=0.5)
    E = evaluate(M, storms); assert not E['G2'] and E['verdict'] == 'not adopted'      # +1 and -1: net 0, and a loss
    M[(HELD[1], 'ga')] = dict(M[(HELD[1], 'dep')]); M[(HELD[2], 'ga')] = dict(h3=2.0, flags=300, rh=2.0, ch=1.0, n=5, gauge=0.5)
    E = evaluate(M, storms); assert not E['G3']                                         # extra false alarms fail
    M[(HELD[2], 'ga')] = dict(M[(HELD[2], 'dep')]); M[(GP.PARITY[0], 'par')] = dict(h3=9.0, flags=100, rh=2.0, ch=1.0, n=5, gauge=0.5)
    E = evaluate(M, storms); assert not E['parity_ok'] and E['verdict'].startswith('parity failed')
    print('ga_eval selftest ok'); return True


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); a = ap.parse_args()
    if a.selftest: selftest(); sys.exit()
    M, storms, miss = load()
    if miss: print('incomplete: missing', miss); sys.exit(1)
    E = evaluate(M, storms)
    json.dump(E, open(os.path.join(ROOT, 'docs/proto/runoff/ga_eval.json'), 'w'), indent=1, default=str)
    open(os.path.join(ROOT, 'docs/proto/runoff/ga_eval.md'), 'w').write(md(E)); print(md(E))
