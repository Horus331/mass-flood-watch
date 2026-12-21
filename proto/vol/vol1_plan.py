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


# Post-hoc check beds (written 21 Dec ~08:55Z, after MISS1 closed and before any VOL1 result): three Amendment 3 reruns with plenty of
# rain that stayed dry.  Reported beside step 1, not used for its pass/fail (PREREG_VOL1.md, "Post-hoc check beds").
A3 = json.load(open(os.path.join(ROOT, 'proto/turing/plans/open_a3_v1.json')))
CHK = [t for t in A3['tasks'] if t['storm'] in ('ev20230706w3', 'ev20250510w3', 'ev20180814w3')]
assert len(CHK) == 3 and A3['common'] == OPEN['common']
tasks2 = [dict(name=f"vol1c_{t['storm']}_{a.lower()}", storm=t['storm'], arm=a, role='VOL1 post-hoc check bed', env=dict(t['env'], **e))
          for t in CHK for a, e in ARMS.items()]
P2 = dict(id='vol1_check_v1', about='VOL1 post-hoc check beds (docs/proto/vol/PREREG_VOL1.md): 3 dry Amendment 3 reruns x arms A-D',
          results_root='vol1_check_v1', dest='docs/proto/vol/vol1_check_v1', common=dict(OPEN['common']), tasks=tasks2)
IP.check(P2); json.dump(P2, open(os.path.join(ROOT, 'proto/turing/plans/vol1_check_v1.json'), 'w'), indent=1); print(len(tasks2), 'check tasks')


# Step 2 (21 Dec, after step 1: only C passes): control A and arm C on MISS1 view (c) open runs -> proto/turing/plans/vol1s2_v1.json
M = json.load(open(os.path.join(ROOT, 'docs/proto/case/MISS1.json')))
SRC = {}
for pf in ('open_base_v1', 'open_a2_v1', 'open_a3_v1'):
    Pp = json.load(open(os.path.join(ROOT, f'proto/turing/plans/{pf}.json'))); assert Pp['common'] == OPEN['common'], pf
    SRC.update({t['name']: t for t in Pp['tasks']})
VC = sorted(r['run'] for r in M['runs'] if not r['rain_fault'] and not r['run'].startswith('inf1_'))
tasks3 = [dict(name=f"vol2_{SRC[n]['storm']}_{a}", storm=SRC[n]['storm'], arm=a.upper(), role='VOL1 step 2 (open storm)',
               env=dict(SRC[n]['env'], **ARMS[a.upper()])) for n in VC for a in ('a', 'c')]
P3 = dict(id='vol1s2_v1', about='VOL1 step 2 (docs/proto/vol/PREREG_VOL1.md): control A and arm C on the MISS1 view (c) open runs',
          results_root='vol1s2_v1', dest='docs/proto/vol/vol1s2_v1', common=dict(OPEN['common']), tasks=tasks3)
IP.check(P3); json.dump(P3, open(os.path.join(ROOT, 'proto/turing/plans/vol1s2_v1.json'), 'w'), indent=1); print(len(tasks3), 'step 2 tasks')
