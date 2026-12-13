"""Leave-one-storm-out calibration (docs/proto/recal/PREREG_LOSO1.md): fold choices, LOSO pooled scores and the adoption checks A1-A3.
Frozen with the pre-registration, before any loso_v1 run existed.

    python proto/loso_eval.py            -> docs/proto/recal/loso_eval.json and loso_eval.md
    python proto/loso_eval.py --selftest

Inputs: deployed combination cn88_i20 = docs/proto/inflow/inflow_v1/inf1_<cat>_base/score_v2.json (pin c062fd6); the other 8 combinations =
docs/proto/recal/loso_v1/loso1_<cat>_<combo>/score_v2.json (same pin).  Per run, box domain: h3 = site hits at 3 % flagged
(shares['0.03'].site_hits), flags = rule-flagged segments (rule.k), rh = site hits at the rule, ch = chance site hits at the rule
(rule.chance_recall x n_sites), n = sites.
"""
import argparse, json, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing')); import inlets_plan as IP; import loso_plan as LP
DEP = LP.cid(*LP.DEPLOYED); COMBOS = [DEP] + [LP.cid(c, i) for c, i in LP.COMBOS]
DEV = ('sep2023', 'aug2021'); HELD = IP.DECISION
FLAG_CAP = 1.2       # a fold may choose a combination only if its rule-flagged segments on the training storms are <= 1.2 x deployed's


def params(c): return float('0.' + c[2:4]), float(c.split('_i')[1]) / 10


def metrics(p):
    b = json.load(open(p))['domains']['box']; n = b['n_sites']
    return dict(h3=float(b['shares']['0.03']['site_hits']), flags=int(b['rule']['k']), rh=float(b['rule']['site_hits']),
                ch=float(b['rule']['chance_recall']) * n, n=n)


def load():
    B = json.load(open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'inflow_v1.json')))
    cats = {t['storm']: t['name'][len('inf1_'):-len('_base')] for t in B['tasks'] if t['arm'] == 'base'}
    M, miss = {}, []
    for s, cat in cats.items():
        for c in COMBOS:
            p = (os.path.join(ROOT, 'docs/proto/inflow/inflow_v1', f'inf1_{cat}_base', 'score_v2.json') if c == DEP else
                 os.path.join(ROOT, 'docs/proto/recal/loso_v1', f'loso1_{cat}_{c}', 'score_v2.json'))
            if os.path.exists(p): M[(s, c)] = metrics(p)
            else: miss.append((s, c))
    return M, sorted(cats), miss


def choose(M, train):
    """Best combination on the training storms: most pooled site hits at 3 %, among those flagging <= FLAG_CAP x deployed; ties: deployed,
    then smallest |CN - 0.88|, then smallest |soak-in - 2.0|, then fewest flags."""
    F = lambda c, k: sum(M[(s, c)][k] for s in train)
    ok = [c for c in COMBOS if F(c, 'flags') <= FLAG_CAP * F(DEP, 'flags')]
    return max(ok, key=lambda c: (F(c, 'h3'), c == DEP, -abs(params(c)[0] - 0.88), -abs(params(c)[1] - 2.0), -F(c, 'flags')))


def evaluate(M, storms):
    folds = {t: choose(M, [s for s in storms if s != t]) for t in storms}
    held = [s for s in storms if s in HELD]
    loso = {t: M[(t, folds[t])] for t in storms}
    dep = {t: M[(t, DEP)] for t in storms}
    all25 = choose(M, storms)
    S = lambda D, ss, k: sum(D[s][k] for s in ss)
    A = lambda c, ss, k: sum(M[(s, c)][k] for s in ss)
    lift = lambda c, ss: A(c, ss, 'rh') / max(A(c, ss, 'ch'), 1e-9)
    losses = {t: dep[t]['h3'] - loso[t]['h3'] for t in held if loso[t]['h3'] < dep[t]['h3']}
    E = dict(folds=folds, all25=all25, sites_held=S(dep, held, 'n'),
             loso_h3_held=S(loso, held, 'h3'), dep_h3_held=S(dep, held, 'h3'),
             loso_h3_dev={t: loso[t]['h3'] for t in DEV if t in storms}, dep_h3_dev={t: dep[t]['h3'] for t in DEV if t in storms},
             held_storms_losing=losses,
             all25_flags_held=A(all25, held, 'flags'), dep_flags_held=A(DEP, held, 'flags'),
             all25_lift_held=lift(all25, held), dep_lift_held=lift(DEP, held),
             per_combo_h3_held={c: A(c, held, 'h3') for c in COMBOS}, per_combo_flags_held={c: A(c, held, 'flags') for c in COMBOS},
             single_storm_pick={d: choose(M, [d]) for d in DEV if d in storms})
    E['single_storm_pick_h3_held'] = {d: A(c, held, 'h3') for d, c in E['single_storm_pick'].items()}
    E['A1'] = E['loso_h3_held'] >= E['dep_h3_held'] + 1
    E['A2'] = not losses
    E['A3'] = E['all25_flags_held'] <= 1.05 * E['dep_flags_held'] and E['all25_lift_held'] >= E['dep_lift_held']
    E['all25_is_deployed'] = all25 == DEP
    E['verdict'] = ('no change: the all-25 choice is the deployed setting' if all25 == DEP else
                    'A1-A3 pass: go to the one-time H3 check (A4)' if E['A1'] and E['A2'] and E['A3'] else 'not adopted')
    return E


def md(E):
    L = ['# LOSO calibration: evaluation (proto/loso_eval.py)', '', f"Verdict: **{E['verdict']}**", '',
         f"- A1 LOSO site hits at 3 % on the held-out 23: {E['loso_h3_held']:.0f} vs deployed {E['dep_h3_held']:.0f} of {E['sites_held']} (need +1): {E['A1']}",
         f"- A2 held-out storms losing a site under LOSO: {E['held_storms_losing'] or 'none'}: {E['A2']}",
         f"- A3 all-25 choice {E['all25']}: rule-flagged {E['all25_flags_held']} vs {E['dep_flags_held']} (cap 1.05 x), lift {E['all25_lift_held']:.2f} vs {E['dep_lift_held']:.2f}: {E['A3']}",
         f"- Single-storm picks (Mo's question): {E['single_storm_pick']}, held-out 23 hits at 3 %: {E['single_storm_pick_h3_held']}",
         '', '| held-out storm (left out) | fold choice |', '|---|---|'] + [f'| {t} | {c} |' for t, c in E['folds'].items()]
    L += ['', '| combination | held-out 23 hits at 3 % | rule-flagged |', '|---|---|---|'] + [
        f"| {c} | {E['per_combo_h3_held'][c]:.0f} | {E['per_combo_flags_held'][c]} |" for c in COMBOS]
    return '\n'.join(L) + '\n'


def selftest():
    import random; random.seed(1); storms = list(DEV) + list(HELD); M = {}
    for s in storms:
        for c in COMBOS: M[(s, c)] = dict(h3=float(random.randint(0, 3)), flags=100, rh=2.0, ch=0.2, n=4)
    E = evaluate(M, storms); assert set(E['folds']) == set(storms) and E['all25'] in COMBOS
    for s in storms: M[(s, DEP)]['h3'] = 9.0          # deployed best everywhere -> every fold picks it, no change
    E = evaluate(M, storms); assert E['all25'] == DEP and all(c == DEP for c in E['folds'].values()) and E['verdict'].startswith('no change')
    for s in storms: M[(s, 'cn96_i38')].update(h3=10.0, flags=1000)   # better but flags 10 x -> never eligible
    assert evaluate(M, storms)['all25'] == DEP
    print('loso_eval selftest ok')


if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('--selftest', action='store_true'); o = a.parse_args()
    if o.selftest: selftest(); raise SystemExit
    M, storms, miss = load()
    if miss: print('missing runs:', len(miss), miss[:10]); raise SystemExit(1)
    E = evaluate(M, storms); out = os.path.join(ROOT, 'docs/proto/recal')
    json.dump(E, open(os.path.join(out, 'loso_eval.json'), 'w'), indent=1); open(os.path.join(out, 'loso_eval.md'), 'w').write(md(E)); print(md(E))
