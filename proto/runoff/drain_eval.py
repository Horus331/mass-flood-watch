"""Drain-off test DRAIN1 (docs/proto/runoff/PREREG_DRAIN1.md): parity check and checks D1-D5 per arm on the held-out 23.
Frozen with the pre-registration, before any drain_v1 run existed.

    python proto/runoff/drain_eval.py            -> docs/proto/runoff/drain_eval.json and drain_eval.md
    python proto/runoff/drain_eval.py --selftest
"""
import argparse, json, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing')); import inlets_plan as IP
HELD = tuple(IP.DECISION); PARITY = ('sep2023', 'jul2021', 'sep2018'); ARMS = ('12', '18', '6')
DEP_DIR = os.path.join(ROOT, 'docs/proto/inflow/inflow_v1'); DR_DIR = os.path.join(ROOT, 'docs/proto/runoff/drain_v1')
BASE_PLAN = os.path.join(ROOT, 'proto/turing/plans/inflow_v1.json')


def cat(t): return t['name'][len('inf1_'):-len('_base')]


def metrics(d, f):
    p = os.path.join(d, f)
    if not os.path.exists(p): return None
    b = json.load(open(p))['domains']['box']; n = b['n_sites']
    return dict(h3=float(b['shares']['0.03']['site_hits']), flags=int(b['rule']['k']), rh=float(b['rule']['site_hits']),
                ch=float(b['rule']['chance_recall'] or 0) * n, n=n, segs=int(b['n_segments']))


def load():
    B = json.load(open(BASE_PLAN)); cats = {t['storm']: cat(t) for t in B['tasks'] if t['arm'] == 'base'}; M = {}
    for s, c in cats.items():
        for lab, f in (('pub', 'score_v2.json'), ('aud', 'score_v2_audit1.json')):
            M[(s, 'dep', lab)] = metrics(os.path.join(DEP_DIR, f'inf1_{c}_base'), f)
            M[(s, 'par', lab)] = metrics(os.path.join(DR_DIR, f'drn0_{c}'), f)
            for a in ARMS: M[(s, a, lab)] = metrics(os.path.join(DR_DIR, f'drn{a}_{c}'), f)
    return M


def evaluate(M):
    par = {s: (M[(s, 'par', 'pub')], M[(s, 'dep', 'pub')]) for s in PARITY}
    parity_ok = all(p and d and p['h3'] == d['h3'] and abs(p['flags'] - d['flags']) <= max(2, 0.02 * d['flags']) for p, d in par.values())
    E = dict(parity={s: None if p is None else dict(h3=p['h3'], dep_h3=d['h3'], flags=p['flags'], dep_flags=d['flags']) for s, (p, d) in par.items()},
             parity_ok=parity_ok, arms={})
    tot = lambda arm, lab, k: sum(M[(s, arm, lab)][k] for s in HELD)
    for a in ARMS:
        miss = [s for s in HELD if M[(s, a, 'pub')] is None or M[(s, a, 'aud')] is None]
        if miss: E['arms'][a] = dict(missing=miss); continue
        lift = lambda arm: tot(arm, 'aud', 'rh') / max(tot(arm, 'aud', 'ch'), 1e-9)
        lose = {s: M[(s, 'dep', 'aud')]['h3'] - M[(s, a, 'aud')]['h3'] for s in HELD if M[(s, 'dep', 'aud')]['h3'] - M[(s, a, 'aud')]['h3'] > 0}
        R = dict(h3_aud=tot(a, 'aud', 'h3'), dep_h3_aud=tot('dep', 'aud', 'h3'), sites_aud=tot('dep', 'aud', 'n'),
                 h3_pub=tot(a, 'pub', 'h3'), dep_h3_pub=tot('dep', 'pub', 'h3'), sites_pub=tot('dep', 'pub', 'n'),
                 flags=tot(a, 'aud', 'flags'), dep_flags=tot('dep', 'aud', 'flags'), segs=tot('dep', 'aud', 'segs'),
                 red_hits_aud=tot(a, 'aud', 'rh'), dep_red_hits_aud=tot('dep', 'aud', 'rh'), lift=lift(a), dep_lift=lift('dep'), losing=lose)
        R['D1'] = R['h3_aud'] >= R['dep_h3_aud'] + 0.05 * R['sites_aud'] - 1e-9
        R['D2'] = all(v <= 1 for v in lose.values())
        R['D3'] = R['flags'] <= 1.10 * R['dep_flags'] and R['lift'] >= R['dep_lift']
        R['D4'] = R['h3_pub'] >= R['dep_h3_pub']
        R['D5'] = R['red_hits_aud'] >= R['dep_red_hits_aud'] - 1e-9          # amendment 18 Dec 2026, before any run: red-line floor
        R['pass'] = R['D1'] and R['D2'] and R['D3'] and R['D4'] and R['D5']; E['arms'][a] = R
    ok = [a for a, R in E['arms'].items() if R.get('pass')]
    best = sorted(ok, key=lambda a: (-E['arms'][a]['h3_aud'], float(a)))[0] if ok else None
    E['verdict'] = ('parity failed: rerun the deployed arm at the DRAIN1 pin before any verdict' if not parity_ok else
                    f'arm {best} mm/h passes D1-D5: open storms and a shadow run next' if best else 'not adopted')
    return E


def report(E):
    L = ['# DRAIN1 result: drain-off in built-up cells', '', f'**{E["verdict"]}**', '', f'Parity: {"ok" if E["parity_ok"] else "FAILED"}.', '',
         '| rate | 3 % with written records | published | red-line rate | roads at red line | lift | D1 | D2 | D3 | D4 | D5 |', '|---|---|---|---|---|---|---|---|---|---|---|']
    pc = lambda x, n: f'{x:.1f}/{n} = {100 * x / n:.1f} %'
    for a, R in E['arms'].items():
        if 'missing' in R: L.append(f'| {a} mm/h | missing runs: {", ".join(R["missing"])} | | | | | | | | |'); continue
        L.append(f'| {a} mm/h | {pc(R["h3_aud"], R["sites_aud"])} | {pc(R["h3_pub"], R["sites_pub"])} | {100 * R["red_hits_aud"] / R["sites_aud"]:.1f} % | '
                 f'{100 * R["flags"] / R["segs"]:.2f} % | {R["lift"]:.1f} | {"pass" if R["D1"] else "fail"} | {"pass" if R["D2"] else "fail"} | '
                 f'{"pass" if R["D3"] else "fail"} | {"pass" if R["D4"] else "fail"} | {"pass" if R["D5"] else "fail"} |')
    R0 = next((R for R in E['arms'].values() if 'missing' not in R), None)
    if R0: L += ['', f'Deployed: {pc(R0["dep_h3_aud"], R0["sites_aud"])} with written records, {pc(R0["dep_h3_pub"], R0["sites_pub"])} published, '
                 f'red-line rate {100 * R0["dep_red_hits_aud"] / R0["sites_aud"]:.1f} %, {100 * R0["dep_flags"] / R0["segs"]:.2f} % of roads, lift {R0["dep_lift"]:.1f}.']
    return '\n'.join(L) + '\n'


def selftest():
    M = {}
    for s in HELD + ('sep2023', 'aug2021'):
        for lab in ('pub', 'aud'):
            d = dict(h3=1.0, flags=100, rh=1.0, ch=0.2, n=5, segs=5000)
            M[(s, 'dep', lab)] = d; M[(s, 'par', lab)] = dict(d)
            M[(s, '12', lab)] = dict(d, h3=1.5 if lab == 'aud' else 1.0); M[(s, '18', lab)] = dict(d, h3=0.0); M[(s, '6', lab)] = None
    E = evaluate(M); assert E['parity_ok'] and E['arms']['12']['pass'] and not E['arms']['18']['pass'] and 'missing' in E['arms']['6'], E
    assert E['verdict'].startswith('arm 12'), E['verdict']; report(E); print('drain_eval selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); a = ap.parse_args()
    if a.selftest: selftest()
    else:
        E = evaluate(load()); json.dump(E, open(os.path.join(ROOT, 'docs/proto/runoff/drain_eval.json'), 'w'), indent=1)
        open(os.path.join(ROOT, 'docs/proto/runoff/drain_eval.md'), 'w').write(report(E)); print(report(E))
