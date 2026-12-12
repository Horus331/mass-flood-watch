"""Run plan for the river-inflow test (docs/proto/inflow/PREREG.md), run by proto/turing/run_inlets.slurm (CPU) and pushed by
collect_scores.slurm; scored by proto/inlets_eval.py --dir docs/proto/inflow/inflow_v1 (run prefix inf1 -> candidate arm 'inflow').

    python proto/turing/inflow_plan.py make     -> proto/turing/plans/inflow_v1.json
Order: the 25 base runs first (indices 0-24: sep2023, aug2021, then held-out 23), then the 25 inflow runs (25-49, same order), so a
queue array can take one arm at a time (Turing's array pattern allows ranges only).
"""
import json, os, re, glob, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE); import inlets_plan as IP

DEV = ('sep2023', 'aug2021')
COMMON = dict(RES='20', LF_PARITY='1', LF_LOSS='cn', LF_CN_SCALE='0.88', LF_INFIL_MMH='2', LF_CN_AMC='II', LF_QOUT='1', LF_VOUT='1',
              LF_NOTCH_FIX='1', LF_CHAN_ENFORCE='1', LF_PHASE='1', PROTO_RES_CONSISTENT='1', PROTO_RC_START_H='rain')   # live settings
ARMS = dict(base={}, inflow=dict(LF_INFLOW='usgs', LF_INFLOW_SCOPE='edge', LF_INFLOW_DONOR='external', LF_INFLOW_MIN_KM2='10'))


def make(out=os.path.join(HERE, 'plans', 'inflow_v1.json')):
    cat = {}
    for p in sorted(glob.glob(os.path.join(ROOT, 'docs', 'proto', 'parity', 'catalog', '*_20m', 'config.json'))):
        c = json.load(open(p))
        if re.fullmatch(rf"{c['storm']}_[a-z]+_20m", c['name']): cat[c['storm']] = c
    storms = DEV + IP.DECISION
    missing = [s for s in storms if s not in cat]
    if missing: raise SystemExit(f'not in the catalogue: {missing}')
    T = []
    for arm, e in ARMS.items():
        for s in storms:
            c = cat[s]
            T.append(dict(name=f"inf1_{c['name']}_{arm}", storm=s, arm=arm, role='development (report only)' if s in DEV else 'held-out 23 (decision)',
                          env=dict(BOX=c['box'], HOURS=str(c['hours']), STORM=s, **e)))
    P = dict(id='inflow_v1', about='River inflow at the box edge, docs/proto/inflow/PREREG.md', results_root='inflow_v1',
             dest='docs/proto/inflow/inflow_v1', common=COMMON, tasks=T)
    IP.check(P); json.dump(P, open(out, 'w'), indent=1); print(out, len(T), 'tasks'); return P


def make_v2(out=os.path.join(HERE, 'plans', 'inflow_v2.json'), prep='docs/proto/inflow/prep'):
    """The 25 inflow runs again at the fixed code (PREREG execution note, 12 Dec 2026): same names, storms, boxes and settings, plus
    LF_INFLOW_PREP (inputs made on GitHub Actions); pushed to docs/proto/inflow/inflow_v2 and scored together with the base runs of
    inflow_v1 (proto/inflow_join.py puts both in docs/proto/inflow/scored)."""
    V1 = make(out=os.path.join(HERE, 'plans', 'inflow_v1.json'))
    T = []
    for t in V1['tasks']:
        if t['arm'] != 'inflow': continue
        f = f"{prep}/{t['storm']}.json"
        if not os.path.exists(os.path.join(ROOT, f)): raise SystemExit(f'no prepared inputs {f}: run .github/workflows/inflow_prep.yml first')
        T.append(dict(t, env=dict(t['env'], LF_INFLOW_PREP=f)))
    P = dict(V1, id='inflow_v2', about=V1['about'] + ' (inflow runs at the fixed code, inputs prepared on Actions)', results_root='inflow_v2', dest='docs/proto/inflow/inflow_v2', tasks=T)
    IP.check(P); json.dump(P, open(out, 'w'), indent=1); print(out, len(T), 'tasks'); return P


if __name__ == '__main__':
    if sys.argv[1:] == ['make_v2']:
        P = make_v2(); assert len(P['tasks']) == 25 and [t['storm'] for t in P['tasks'][:2]] == list(DEV); raise SystemExit
    P = make() if sys.argv[1:] == ['make'] else None
    if P is None: raise SystemExit(__doc__)
    assert [t['storm'] for t in P['tasks'][:2]] == list(DEV) and P['tasks'][25]['arm'] == 'inflow' and len(P['tasks']) == 50
    assert all('LF_INFLOW' not in t['env'] for t in P['tasks'][:25]) and all(t['env']['LF_INFLOW'] == 'usgs' for t in P['tasks'][25:])
