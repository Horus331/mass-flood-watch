"""Run plan for the drain-off test DRAIN1 (docs/proto/runoff/PREREG_DRAIN1.md), run by proto/turing/run_inlets.slurm, pushed by
collect_scores.slurm to docs/proto/runoff/drain_v1.  Scored by proto/runoff/drain_eval.py against the deployed runs of the river-inflow
test (docs/proto/inflow/inflow_v1/inf1_<cat>_base).

    python proto/runoff/drain_plan.py make   -> proto/turing/plans/drain_v1.json
Tasks: 3 parity reruns of the deployed settings first (sep2023, jul2021, sep2018; arm 'base'), then 3 arms (LF_URBAN_DRAIN_MMH 12, 18, 6; in that order) x the 25 deployed base boxes (23 held-out + 2 development storms).
Every other setting is the deployed one (the inflow_v1 common block).
"""
import json, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing')); import inlets_plan as IP
BASE_PLAN = os.path.join(ROOT, 'proto', 'turing', 'plans', 'inflow_v1.json')
ARMS = ('12', '18', '6')


def cat(t): return t['name'][len('inf1_'):-len('_base')]


def make(out=os.path.join(ROOT, 'proto', 'turing', 'plans', 'drain_v1.json')):
    B = json.load(open(BASE_PLAN)); base = [t for t in B['tasks'] if t['arm'] == 'base']; T = []
    PARITY = ('sep2023', 'jul2021', 'sep2018')
    for s in PARITY:
        t = next(x for x in base if x['storm'] == s)
        T.append(dict(name=f'drn0_{cat(t)}', storm=s, arm='base', role='parity rerun of the deployed settings at the DRAIN1 pin', env=dict(t['env'])))
    for a in ARMS:
        for t in base:
            T.append(dict(name=f'drn{a}_{cat(t)}', storm=t['storm'], arm=f'drn{a}', role=t.get('role', ''), env=dict(t['env'], LF_URBAN_DRAIN_MMH=a)))
    P = dict(id='drain_v1', about='Drain-off in built-up cells (LF_URBAN_DRAIN_MMH 12/18/6), docs/proto/runoff/PREREG_DRAIN1.md',
             results_root='drain_v1', dest='docs/proto/runoff/drain_v1', common=dict(B['common']), tasks=T)
    IP.check(P); json.dump(P, open(out, 'w'), indent=1); open(out, 'a').write('\n'); print(out, len(T), 'tasks'); return P


if __name__ == '__main__':
    if sys.argv[1:] == ['make']: make()
    else: print(__doc__)
