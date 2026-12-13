"""Run plan for the leave-one-storm-out calibration (docs/proto/recal/PREREG_LOSO1.md), run by proto/turing/run_inlets.slurm (CPU) at the
same pin as the base runs of the river-inflow test (inflow_v1, pin c062fd6), pushed by collect_scores.slurm to docs/proto/recal/loso_v1.
The deployed combination (cn88_i20) is not rerun: its 25 runs are the inflow_v1 base runs.  Scored by proto/loso_eval.py.

    python proto/turing/loso_plan.py make     -> proto/turing/plans/loso_v1.json (8 combinations x 25 storms = 200 tasks)
Order: combination-major (task i = combo i // 25, storm i % 25, storms in inflow_v1 order), so a queue array can take one combination at a time.
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); import inlets_plan as IP

BASE_PLAN = os.path.join(HERE, 'plans', 'inflow_v1.json')
CN = ('0.80', '0.88', '0.96'); INF = ('1.3', '2.0', '3.8'); DEPLOYED = ('0.88', '2.0')


def cid(cn, inf): return f"cn{cn[2:]}_i{inf.replace('.', '')}"


COMBOS = [(c, i) for c in CN for i in INF if (c, i) != DEPLOYED]


def make(out=os.path.join(HERE, 'plans', 'loso_v1.json')):
    B = json.load(open(BASE_PLAN)); base = [t for t in B['tasks'] if t['arm'] == 'base']; T = []
    for c, i in COMBOS:
        for t in base:
            cat = t['name'][len('inf1_'):-len('_base')]
            T.append(dict(name=f'loso1_{cat}_{cid(c, i)}', storm=t['storm'], arm=cid(c, i), role='LOSO (all 25 non-locked storms)',
                          env=dict(t['env'], LF_CN_SCALE=c, LF_INFIL_MMH=i)))
    P = dict(id='loso_v1', about='Leave-one-storm-out calibration of CN factor and soak-in, docs/proto/recal/PREREG_LOSO1.md',
             results_root='loso_v1', dest='docs/proto/recal/loso_v1', common=dict(B['common']), tasks=T)
    IP.check(P); json.dump(P, open(out, 'w'), indent=1); print(out, len(T), 'tasks'); return P


if __name__ == '__main__':
    if sys.argv[1:] != ['make']: raise SystemExit(__doc__)
    P = make(); B = json.load(open(BASE_PLAN))
    assert len(P['tasks']) == 200 and B['common']['LF_CN_SCALE'] == '0.88' and B['common']['LF_INFIL_MMH'] == '2'
    base = [t for t in B['tasks'] if t['arm'] == 'base']
    for k, t in enumerate(P['tasks']):
        b = base[k % 25]; assert t['storm'] == b['storm'] and {x: y for x, y in t['env'].items() if x not in ('LF_CN_SCALE', 'LF_INFIL_MMH')} == b['env']
    print('checks ok')
