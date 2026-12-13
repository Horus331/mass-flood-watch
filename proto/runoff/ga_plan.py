"""Run plan for the Green-Ampt soak-in test GA1 (docs/proto/runoff/PREREG_GA1.md), run by proto/turing/run_inlets.slurm (CPU), pushed by
collect_scores.slurm to docs/proto/runoff/ga_v1.  Scored by proto/runoff/ga_eval.py against the deployed runs of the river-inflow test
(docs/proto/inflow/inflow_v1/inf1_<cat>_base, pin c062fd6).

    python proto/runoff/ga_plan.py make   -> proto/turing/plans/ga_v1.json
Tasks: 25 x arm 'ga' (LF_LOSS=ga, LF_INFIL_MMH=0, curve-number settings dropped) + 3 x arm 'base' (deployed settings rerun at the GA pin, the
parity check of PREREG_GA1 section 5).  Order: the 3 parity reruns first, then the 25 GA runs in inflow_v1 order.
"""
import json, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing')); import inlets_plan as IP
BASE_PLAN = os.path.join(ROOT, 'proto', 'turing', 'plans', 'inflow_v1.json')
PARITY = ('sep2023', 'jul2021', 'sep2018')
GA_ENV = dict(LF_LOSS='ga', LF_INFIL_MMH='0', LF_GA_KFACTOR='0.5', LF_GA_SE0='0.5', LF_GA_IA='2')


def cat(t): return t['name'][len('inf1_'):-len('_base')]


def make(out=os.path.join(ROOT, 'proto', 'turing', 'plans', 'ga_v1.json')):
    B = json.load(open(BASE_PLAN)); base = [t for t in B['tasks'] if t['arm'] == 'base']; T = []
    for t in base:
        if t['storm'] in PARITY: T.append(dict(name=f'ga1_{cat(t)}_base', storm=t['storm'], arm='base', role='parity rerun of the deployed settings', env=dict(t['env'])))
    T.sort(key=lambda x: PARITY.index(x['storm']))
    for t in base:
        T.append(dict(name=f'ga1_{cat(t)}_ga', storm=t['storm'], arm='ga', role=t['role'], env=dict(t['env'], **GA_ENV)))
    P = dict(id='ga_v1', about='Green-Ampt soak-in on the unpaved share (LF_LOSS=ga), docs/proto/runoff/PREREG_GA1.md',
             results_root='ga_v1', dest='docs/proto/runoff/ga_v1', common=dict(B['common']), tasks=T)
    IP.check(P); json.dump(P, open(out, 'w'), indent=1); print(out, len(T), 'tasks'); return P


if __name__ == '__main__':
    if sys.argv[1:] != ['make']: raise SystemExit(__doc__)
    P = make(); B = json.load(open(BASE_PLAN)); base = [t for t in B['tasks'] if t['arm'] == 'base']
    assert len(P['tasks']) == 28 and [t['storm'] for t in P['tasks'][:3]] == list(PARITY)
    for t, b in zip(P['tasks'][3:], base):
        assert t['storm'] == b['storm'] and {k: v for k, v in t['env'].items() if k not in GA_ENV} == b['env']
    print('ga_v1 plan ok')
