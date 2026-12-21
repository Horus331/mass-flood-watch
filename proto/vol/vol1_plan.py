"""VOL1 step 1 plan (docs/proto/vol/PREREG_VOL1.md): 5 test beds x 4 arms -> proto/turing/plans/vol1_v1.json."""
import json, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing')); import inlets_plan as IP
INF = json.load(open(os.path.join(ROOT, 'proto/turing/plans/inflow_v1.json'))); OPEN = json.load(open(os.path.join(ROOT, 'proto/turing/plans/open_base_v1.json')))
BEDS = [t for t in INF['tasks'] if t['name'] == 'inf1_sep2023_leominster_20m_base'] + \
       [t for t in OPEN['tasks'] if t['storm'] in ('ev20170712', 'ev20221222', 'ev20230702', 'ev20231218')]
assert len(BEDS) == 5, [t['name'] for t in BEDS]
ARMS = dict(A=dict(), B=dict(LF_LOSS='cn_dcia', LF_INFIL_MMH='0'), C=dict(LF_CN_IA='0.05', LF_INFIL_MMH='0'),
            D=dict(LF_LOSS='cn_dcia', LF_CN_IA='0.05', LF_INFIL_MMH='0'))
tasks = []
for t in BEDS:
    for a, e in ARMS.items():
        tasks.append(dict(name=f"vol1_{t['storm']}_{a.lower()}", storm=t['storm'], arm=a, role='VOL1 step 1 test bed', env=dict(t['env'], **e)))
P = dict(id='vol1_v1', about='VOL1 step 1 (docs/proto/vol/PREREG_VOL1.md): 5 test beds x arms A-D', results_root='vol1_v1', dest='docs/proto/vol/vol1_v1',
         common=dict(OPEN['common']), tasks=tasks)
assert INF['common'] == OPEN['common']
IP.check(P); json.dump(P, open(os.path.join(ROOT, 'proto/turing/plans/vol1_v1.json'), 'w'), indent=1); print(len(tasks), 'tasks')
