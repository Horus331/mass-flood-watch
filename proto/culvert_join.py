"""Sized-culvert test (docs/proto/culverts/PREREG_SIZED.md): put the 25 base runs of the river-inflow test (docs/proto/inflow/inflow_v1,
inf1_<cat>_base, pin c062fd6) as cv1_<cat>_base and the 25 sized runs (docs/proto/culverts/culvert_v1, cv1_<cat>_sized, same pin) side by
side in docs/proto/culverts/scored, the folder the decision command reads.  Copies only; refuses if a run is missing either way.

    python proto/culvert_join.py
"""
import json, os, shutil, sys
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
D = os.path.join(ROOT, 'docs', 'proto', 'culverts')


def main():
    P = json.load(open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'culvert_v1.json')))
    want = []
    for t in P['tasks']:
        cat = t['name'][len('cv1_'):-len('_sized')]
        want += [(os.path.join(ROOT, 'docs', 'proto', 'inflow', 'inflow_v1', f'inf1_{cat}_base'), f'cv1_{cat}_base'),
                 (os.path.join(D, 'culvert_v1', t['name']), t['name'])]
    out = os.path.join(D, 'scored'); os.makedirs(out, exist_ok=True); miss = []
    for src, name in want:
        if not os.path.exists(os.path.join(src, 'score_v2.json')): miss.append(name); continue
        if os.path.exists(os.path.join(out, name)): shutil.rmtree(os.path.join(out, name))
        shutil.copytree(src, os.path.join(out, name))
    json.dump(dict(base='docs/proto/inflow/inflow_v1 (pin c062fd6)', sized='docs/proto/culverts/culvert_v1 (pin c062fd6)', runs=len(want) - len(miss),
                   missing=miss), open(os.path.join(out, 'joined.json'), 'w'), indent=1)
    print(len(want) - len(miss), 'runs joined;', 'missing:', miss or 'none')
    return 1 if miss else 0


if __name__ == '__main__':
    sys.exit(main())
