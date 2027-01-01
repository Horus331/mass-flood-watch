"""The two building storms at 3 % of the roads, scored apart on places where the record says water stood on the road and on the rest (rules/water_or_damage.md): all roads / similar traffic / by length. Both storms helped to build the model: no proof.
python -m flood.checks.water_only tuning_stored tuning_next"""
import json, sys
import numpy as np
from flood import core, score as F
from flood.checks.flow_score import by_road
from flood.checks.road_test import KINDS
from flood.checks.same_number import KEY, SAYS


def main(*folders):
    t = F.truth('tuning'); X = t['storms']; out = {}
    def part(keep, storms): return dict(t, storms={s: dict(X[s], sites=[dict(x, roads=KEY.get(x['id'], x['roads'])) for x in X[s]['sites'] if keep(SAYS[s, x['id']])]) for s in storms})
    L = {f: {s: {r: W[s].get(r, -1.) for r in X[s]['roads']} for s in X} for f in folders for W in [by_road(str(core.HERE / 'results' / f))]} | {k: F.load_model(k, t) for k in ('old_model', 'traffic', 'length_traffic')}; P = {'water, both': part(lambda g: g == 'water', X), 'water, Aug 2021': part(lambda g: g == 'water', ['aug2021']), 'water, Sep 2023': part(lambda g: g == 'water', ['sep2023']), 'all else, both': part(lambda g: g != 'water', X)}
    for p, q in P.items():
        print(f'{p}: {sum(len(v["sites"]) for v in q["storms"].values())} places')
        for n, m in L.items(): out[f'{p} | {n}'] = v = [round(100 * float(np.divide(*F.total(F.score({s: m[s] for s in q['storms']}, q, **o)))), 1) for o in KINDS.values()]; print(f'   {n:16s}', *[f'{x:6.1f}' for x in v])
    w = P['water, both']; H = {n: {k: F.score(m, w, **o) for k, o in KINDS.items()} for n, m in L.items()}
    for b in ('old_model', 'traffic', 'length_traffic'): print(f'{folders[0]} against {b}, water:', *[f'{k} {v[1]:+.1f} ({v[2]:+.1f} to {v[3]:+.1f});' for k in KINDS for v in [F.verdict(H[folders[0]][k], H[b][k])]])
    (core.HERE / 'results/water_only.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main(*sys.argv[1:])
