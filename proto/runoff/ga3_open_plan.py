"""GA3 G5 (docs/proto/runoff/PREREG_GA3.md): Green-Ampt runs of the open storms that have a finished baseline.

    python proto/runoff/ga3_open_plan.py          -> proto/turing/plans/open_ga3_v1.json
Tasks: every open_base_v1 task collected as done (docs/proto/events_open/base_v1/manifest.json) plus every Amendment 2 rerun
(open_a2_v1; storms whose base run fails are reported, not compared).  Same box, window and storm id; Green-Ampt as GA1; red-line
cut-off SCORE_RULE_P from the practice storms (PREREG_GA3: 0.997, 107 practice flags for a target of 108)."""
import json, os, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
RULE_P = '0.997'
GA = dict(LF_LOSS='ga', LF_INFIL_MMH='0', LF_GA_KFACTOR='0.5', LF_GA_SE0='0.5', LF_GA_IA='2', SCORE_RULE_P=RULE_P)


def main():
    pl = lambda n: json.load(open(os.path.join(ROOT, 'proto', 'turing', 'plans', n)))
    B, A = pl('open_base_v1.json'), pl('open_a2_v1.json')
    man = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'events_open', 'base_v1', 'manifest.json')))['tasks']
    tasks = []
    for t, src in [(t, 'open_base_v1') for t in B['tasks'] if man.get(t['name'], {}).get('status') == 'done'] + [(t, 'open_a2_v1') for t in A['tasks']]:
        tasks.append(dict(name=f"open3_{t['storm']}_ga", storm=t['storm'], arm='ga', role=f"GA3 G5 vs {src}/{t['name']}", base=t['name'],
                          env=dict(t['env'], **GA)))
    sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing')); import inlets_plan as IP
    P = dict(id='open_ga3_v1', about='GA3 open-storm confirmation (docs/proto/runoff/PREREG_GA3.md): Green-Ampt arm of the open storms',
             results_root='open_ga3_v1', dest='docs/proto/runoff/open_ga3_v1', common=dict(B['common']), tasks=tasks)
    IP.check(P); json.dump(P, open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'open_ga3_v1.json'), 'w'), indent=1)
    print(len(tasks), 'tasks')


if __name__ == '__main__':
    main()
