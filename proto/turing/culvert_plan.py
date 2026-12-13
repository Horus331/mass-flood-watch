"""Run plan for the sized-culvert test (docs/proto/culverts/PREREG_SIZED.md), run by proto/turing/run_inlets.slurm (CPU) at the same pin as
the base runs of the river-inflow test (inflow_v1, pin c062fd6), and pushed by collect_scores.slurm to docs/proto/culverts/culvert_v1.
Joined with those base runs by proto/culvert_join.py; scored by proto/inlets_eval.py --dir docs/proto/culverts/scored
(run prefix cv1 -> candidate arm 'sized').

    python proto/turing/culvert_plan.py make     -> proto/turing/plans/culvert_v1.json (25 tasks: sep2023, aug2021, held-out 23)
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE); import inlets_plan as IP

BASE_PLAN = os.path.join(HERE, 'plans', 'inflow_v1.json')
ARM = dict(LF_BREACH_SIZED='1')


def make(out=os.path.join(HERE, 'plans', 'culvert_v1.json')):
    B = json.load(open(BASE_PLAN)); T = []
    for t in B['tasks']:
        if t['arm'] != 'base': continue
        cat = t['name'][len('inf1_'):-len('_base')]
        T.append(dict(name=f'cv1_{cat}_sized', storm=t['storm'], arm='sized', role=t['role'], env=dict(t['env'], **ARM)))
    P = dict(id='culvert_v1', about='Culvert notches sized to the surveyed barrel (LF_BREACH_SIZED), docs/proto/culverts/PREREG_SIZED.md',
             results_root='culvert_v1', dest='docs/proto/culverts/culvert_v1', common=dict(B['common']), tasks=T)
    IP.check(P); json.dump(P, open(out, 'w'), indent=1); print(out, len(T), 'tasks'); return P


if __name__ == '__main__':
    if sys.argv[1:] != ['make']: raise SystemExit(__doc__)
    P = make(); B = json.load(open(BASE_PLAN))
    base = [t for t in B['tasks'] if t['arm'] == 'base']
    assert len(P['tasks']) == 25 == len(base) and P['common'] == B['common']
    for a, b in zip(P['tasks'], base):      # one factor only: same storm, box, hours and settings as the base run, plus LF_BREACH_SIZED=1
        assert a['storm'] == b['storm'] and {k: v for k, v in a['env'].items() if k != 'LF_BREACH_SIZED'} == b['env'] and a['env']['LF_BREACH_SIZED'] == '1'
    assert [t['storm'] for t in P['tasks'][:2]] == ['sep2023', 'aug2021'] and set(t['storm'] for t in P['tasks'][2:]) == set(IP.DECISION)
    print('checks ok')
