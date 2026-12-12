"""River-inflow test (docs/proto/inflow/PREREG.md, execution note of 12 Dec 2026): put the 25 base runs (docs/proto/inflow/inflow_v1,
names inf1_*_base) and the 25 inflow runs made at the fixed code (docs/proto/inflow/inflow_v2, names inf1_*_inflow) side by side in
docs/proto/inflow/scored, the folder the decision command reads.  Copies only; refuses if a run is missing either way.

    python proto/inflow_join.py
"""
import json, os, shutil, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
D = os.path.join(ROOT, 'docs', 'proto', 'inflow')


def main():
    v1 = json.load(open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'inflow_v1.json')))
    v2 = json.load(open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'inflow_v2.json')))
    want = [(t['name'], 'inflow_v1') for t in v1['tasks'] if t['arm'] == 'base'] + [(t['name'], 'inflow_v2') for t in v2['tasks']]
    out = os.path.join(D, 'scored'); os.makedirs(out, exist_ok=True); miss = []
    for name, src in want:
        s = os.path.join(D, src, name)
        if not os.path.exists(os.path.join(s, 'score_v2.json')): miss.append(f'{src}/{name}'); continue
        if os.path.exists(os.path.join(out, name)): shutil.rmtree(os.path.join(out, name))
        shutil.copytree(s, os.path.join(out, name))
    json.dump(dict(base='inflow_v1', inflow='inflow_v2', runs=len(want) - len(miss), missing=miss), open(os.path.join(out, 'joined.json'), 'w'), indent=1)
    print(len(want) - len(miss), 'runs joined;', 'missing:', miss or 'none')
    return 1 if miss else 0


if __name__ == '__main__':
    sys.exit(main())
