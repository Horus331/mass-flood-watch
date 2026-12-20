"""G5 open-storm confirmation for a Green-Ampt step (docs/proto/runoff/PREREG_GA3.md; rule from docs/proto/events_open/PREREG_OPEN1.md section 2).

    GA_STEP=ga3 python proto/runoff/g5_eval.py            -> docs/proto/runoff/ga3_g5.json and ga3_g5.md
    python proto/runoff/g5_eval.py selftest

Each task of the step's open plan (proto/turing/plans/open_<step>_v1.json) is compared with its own 'base' run
(open_base_v1 -> docs/proto/events_open/base_v1, open_a2_v1 -> docs/proto/events_open/a2_v1), both deployed scoring code.
Decision, official labels only (src_class == 'official'), pooled: red-line hits gained - lost >= 0 and red-line flags rise <= 10 %,
and held-out checks 2-4 hold ({step}_eval.json).  Crowd labels and the 3 % rate are reported beside, never used to decide.
Amendment 2 storms (ids ending 'w2') are also reported apart.  Storms missing either arm are listed and left out of both arms.
"""
import csv, json, os, sys
STEP = os.environ.get('GA_STEP', 'ga3')
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PLAN = os.path.join(ROOT, 'proto', 'turing', 'plans', f'open_{STEP}_v1.json')
BASE_DEST = {'open1': 'docs/proto/events_open/base_v1', 'open2': 'docs/proto/events_open/a2_v1'}
LABELS = os.path.join(ROOT, 'proto', 'data')


def classes(storm):
    p = os.path.join(LABELS, f'labels_{storm}_events.csv')
    return {r['id']: ('official' if r.get('src_class') == 'official' else 'crowd') for r in csv.DictReader(open(p))} if os.path.exists(p) else {}


def per_site(path, storm):
    """[(class, red-line hit, 3 % hit)] per matched site, plus red-line flags."""
    d = json.load(open(path)); b = d['domains']['box']; C = classes(storm)
    rh = b['rule']['_hits']; h3 = b['shares']['0.03']['_hits']
    S = [(C.get(s['id'], 'crowd'), float(rh[i]), float(h3[i])) for i, s in enumerate(b['sites'])]
    return S, int(b['rule']['k']), d.get('rule_p', 0.5)


def pool(rows):
    out = {}
    for cl in ('official', 'crowd'):
        R = [r for r in rows if r['cls'] == cl]
        g = sum(max(0.0, r['g_rh'] - r['b_rh']) for r in R); l = sum(max(0.0, r['b_rh'] - r['g_rh']) for r in R)
        out[cl] = dict(sites=len(R), base_rule_hits=sum(r['b_rh'] for r in R), ga_rule_hits=sum(r['g_rh'] for r in R), gained=g, lost=l,
                       base_h3=sum(r['b_h3'] for r in R), ga_h3=sum(r['g_h3'] for r in R))
    return out


def evaluate(tasks, load):
    rows, flags, miss, cuts = [], {'base': 0, 'ga': 0}, [], set()
    evaluate.max_gain = 0   # 20 Dec: official red-line sites the base missed in storms whose GA arm is missing (the most GA could still gain)
    for t in tasks:
        try:
            B, fb, _ = load('base', t); G, fg, rp = load('ga', t)
        except FileNotFoundError as e:
            miss.append(t['storm'])
            try: evaluate.max_gain += sum(1 for b in load('base', t)[0] if b[0] == 'official' and not b[1])
            except FileNotFoundError: pass   # no base either: the storm is left out of both arms whatever happens
            continue
        if len(B) != len(G): miss.append(t['storm'] + ' (site lists differ)'); continue
        cuts.add(rp); flags['base'] += fb; flags['ga'] += fg
        rows += [dict(storm=t['storm'], cls=b[0], b_rh=b[1], g_rh=g[1], b_h3=b[2], g_h3=g[2]) for b, g in zip(B, G)]
    return rows, flags, miss, sorted(cuts)


def main():
    P = json.load(open(PLAN))
    def load(arm, t):
        if arm == 'base':
            return per_site(os.path.join(ROOT, BASE_DEST[t['base'].split('_')[0]], t['base'], 'score_v2.json'), t['storm'])
        return per_site(os.path.join(ROOT, P['dest'], t['name'], 'score_v2.json'), t['storm'])
    rows, flags, miss, cuts = evaluate(P['tasks'], load)
    storms = sorted({r['storm'] for r in rows})
    A = pool(rows); W = pool([r for r in rows if r['storm'].endswith('w2')])
    held = os.path.join(ROOT, 'docs', 'proto', 'runoff', f'{STEP}_eval.json')
    H = json.load(open(held)) if os.path.exists(held) else {}
    O = A['official']
    g5_hits = O['gained'] - O['lost'] >= 0; g5_flags = flags['ga'] <= 1.10 * flags['base']
    held_ok = bool(H) and all(H.get(k) for k in ('check2', 'check3', 'check4'))
    E = dict(step=STEP, rule_p=cuts, storms=len(storms), missing=miss, flags=flags, pooled=A, amendment2=W,
             g5_hits=g5_hits, g5_flags=g5_flags, held_checks_2_4=held_ok if H else None)
    can_flip = O['gained'] + evaluate.max_gain - O['lost'] >= 0
    E['max_gain_missing'] = evaluate.max_gain
    E['verdict'] = ('adopted for a shadow run on the live forecast' if g5_hits and g5_flags and held_ok
                    else 'incomplete' if (miss and can_flip) or not H else 'not adopted')
    r3 = lambda X, k: X[k] / max(X['sites'], 1)
    C = A['crowd']
    L = [f'# {STEP.upper()} open-storm confirmation G5 (proto/runoff/g5_eval.py)', '', f"Verdict: **{E['verdict']}**", '',
         f"- {len(storms)} open storms with both arms; missing: {miss or 'none'}. Red-line cut-off {cuts} vs deployed 0.5.",
         f"- Official labels, red-line hits {O['ga_rule_hits']:.0f} vs {O['base_rule_hits']:.0f} of {O['sites']} sites: gained {O['gained']:.0f}, lost {O['lost']:.0f}: {g5_hits}",
         f"- Red-line flags {flags['ga']} vs {flags['base']} (cap {1.10 * flags['base']:.0f}): {g5_flags}",
         f"- Held-out checks 2-4 ({STEP}_eval.json): {E['held_checks_2_4']}",
         f"- Beside, not deciding: 3 % rate official {O['ga_h3']:.0f}/{O['sites']} = {r3(O, 'ga_h3'):.1%} (base {r3(O, 'base_h3'):.1%}); "
         f"crowd {C['ga_h3']:.0f}/{C['sites']} = {r3(C, 'ga_h3'):.1%} (base {r3(C, 'base_h3'):.1%}); crowd red-line hits {C['ga_rule_hits']:.0f} vs {C['base_rule_hits']:.0f}.",
         f"- Amendment 2 storms apart: official red-line {W['official']['ga_rule_hits']:.0f} vs {W['official']['base_rule_hits']:.0f} of {W['official']['sites']}; "
         f"crowd {W['crowd']['ga_rule_hits']:.0f} vs {W['crowd']['base_rule_hits']:.0f} of {W['crowd']['sites']}.",
         '- Changes under 5 points are reported as possible noise.']
    json.dump(E, open(os.path.join(ROOT, 'docs', 'proto', 'runoff', f'{STEP}_g5.json'), 'w'), indent=1)
    open(os.path.join(ROOT, 'docs', 'proto', 'runoff', f'{STEP}_g5.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


def selftest():
    T = [dict(storm='a', name='x', base='open1_a_base'), dict(storm='bw2', name='y', base='open2_bw2_base'), dict(storm='c', name='z', base='open1_c_base')]
    D = {('base', 'a'): ([('official', 1, 1), ('crowd', 0, 1)], 10, .5), ('ga', 'a'): ([('official', 0, 1), ('crowd', 1, 1)], 4, .997),
         ('base', 'bw2'): ([('official', 0, 0)], 3, .5), ('ga', 'bw2'): ([('official', 1, 1)], 5, .997), ('base', 'c'): ([], 1, .5)}
    def load(arm, t):
        if (arm, t['storm']) not in D: raise FileNotFoundError(t['storm'])
        return D[(arm, t['storm'])]
    rows, flags, miss, cuts = evaluate(T, load)
    A = pool(rows)
    assert miss == ['c'] and flags == {'base': 13, 'ga': 9} and cuts == [0.997], (miss, flags, cuts)
    assert A['official']['gained'] == 1 and A['official']['lost'] == 1 and A['crowd']['gained'] == 1 and A['official']['ga_h3'] == 2
    W = pool([r for r in rows if r['storm'].endswith('w2')]); assert W['official']['sites'] == 1
    print('selftest ok')


if __name__ == '__main__':
    selftest() if sys.argv[1:] == ['selftest'] else main()
