"""The second road test, by flood/rules/flow.md: one table of every list on every score, and the differences that decide.
python -m flood.checks.road_test flood/results/whole_open open        (counts looks; on `tuning` it does not)"""
import json, sys, numpy as np
from pathlib import Path
from flood import core, places, score as F
from flood.checks.flow_score import load

KINDS = {'all roads': {}, 'similar traffic': dict(groups=F.traffic_groups()), 'by length': dict(length=F.lengths())}
FAIR = ('similar traffic', 'by length'); NO_LIDAR = ('011000010101', '011000010102', '010900030203'); LONGER = ('ev20150531', 'ev20240625', 'ev20250314')


def cars(M):
    t = F.load_model('traffic', {'storms': {}}, whole=True); return {s: {r: v * 10 ** t.get(r, 2.8) if v > 0 else v for r, v in m.items()} for s, m in M.items()}      # traffic is kept as log10 of cars a day


def chance(t, seed=1):
    g = np.random.default_rng(seed); return {s: {r: float(v) for r, v in zip(X['roads'], g.random(len(X['roads'])))} for s, X in t['storms'].items()}


def whole(folder):
    """Every part of the list must be there, or a part that failed would count as dry roads without a word."""
    f = core.HERE / 'experiments' / (Path(folder).name + '.json'); n = len(json.loads(f.read_text())['jobs']) if f.exists() else 0; gone = [i for i in range(n) if not Path(folder, f'chain_{i}.npz').exists()]
    if gone: raise SystemExit(f'{folder}: parts {gone} of {n} are missing, nothing is scored')
    for i, (want, storms) in enumerate(json.loads(f.read_text())['jobs'] if f.exists() else []):      # a basin that failed inside a finished part
        z = np.load(Path(folder, f'chain_{i}.npz')).files; gone += [f'{p}_{s}' for p in places.order(want) for s in storms if f'{p}_{s}' not in z and p not in NO_LIDAR]
    read = {f'{q.name[:12]}_{k[:-5]}' for q in Path(folder).glob('0*.npz') for k in np.load(q).files if k.endswith('_road')} if f.exists() else set()      # the water may be there and the file of its roads lost
    gone += sorted({f'roads of {p}_{s}' for want, storms in (json.loads(f.read_text())['jobs'] if f.exists() else []) for p in places.order(want) for s in storms if p not in NO_LIDAR and len(places.touching(p)) and f'{p}_{s}' not in read})
    if gone: raise SystemExit(f'{folder}: {len(gone)} basin-storms are missing, nothing is scored: {gone[:9]}')


def judge(D):
    """rules/flow.md: better than the old model, and above both lists of long roads, on the two fair scores. Look 18 (the model as it is) decides."""
    d = [D[f'new model - old model, {k}'] for k in FAIR]; up = [v[2] > 0 for v in d]; low = [v[3] < 0 for v in d]
    old = 'BETTER than the old model' if any(up) and all(v[1] >= 0 for v in d) else 'WORSE than the old model' if any(low) and all(v[1] <= 0 for v in d) else "CAN'T TELL from the old model"
    under = [f'{b} ({k})' for b in ('length', 'length_traffic') for k in FAIR if D[f'new model - {b}, {k}'][1] <= 0]; return f'By the rule: {old}; ' + ('above both lists of long roads' if not under else 'NOT above ' + ', '.join(under) + ', so a gain may be road length')


def main(folder, name, out=None):
    if name == 'open': whole(folder)
    t = F.truth(name); M = load(folder, t); L = {'new model': M, 'new model x cars': cars(M), 'old model': None, 'simple_map': None, 'traffic': None, 'length': None, 'length_traffic': None}; L['old model'] = F.load_model('old_model', t)
    for n in L: L[n] = L[n] or F.load_model(n, t)
    if name == 'open': print('looks at these spots so far:', [F.look(n, t) for n in ('whole version, second test', 'whole version x cars')][-1])
    H = {n: {k: F.score(m, t, **o) for k, o in KINDS.items()} for n, m in L.items()}; C = {k: np.mean([100 * np.divide(*F.total(F.score(chance(t) if not i else {s: dict(zip(m, np.random.default_rng(i).permutation(list(m.values())))) for s, m in chance(t).items()}, t, **o))) for i in range(12)]) for k, o in KINDS.items()}; T = {}
    print(f'{"":20s}' + ''.join(f'{k:>24s}' for k in KINDS))
    for n in H: T[n] = {k: [round(100 * float(np.divide(*F.total(h))), 1), *(round(float(v), 1) for v in F.interval(h))] for k, h in H[n].items()}; print(f'{n:20s}' + ''.join(f'{v[0]:10.1f} % ({v[1]:3.0f} to {v[2]:3.0f})' for v in T[n].values()))
    print(f'{"chance":20s}' + ''.join(f'{v:10.1f} %            ' for v in C.values())); D = {}
    for a in ('new model', 'new model x cars'):
        for b in ('old model', 'length', 'length_traffic', 'traffic'):
            for k in KINDS: v = F.verdict(H[a][k], H[b][k]); D[f'{a} - {b}, {k}'] = [v[0], *(round(float(x), 1) for x in v[1:])]; print(f'{a} against {b}, {k}: {v[1]:+.1f} points ({v[2]:+.1f} to {v[3]:+.1f}) {v[0]}')
    print(judge(D)); d = np.array([v for m in M.values() for v in m.values()]); print('roads with 2 m or more of water over 15 cm:', round(100 * float((d >= 1).mean()), 1), '%')
    few = lambda M: {s: m for s, m in M.items() if s not in LONGER}; tf = dict(t, storms=few(t['storms']))      # the old model never saw the added hours of these storms, rules/rain.md
    if len(tf['storms']) < len(t['storms']): print('without the storms whose files were made longer:'); [print(f'{n:20s}' + ''.join(f'{100 * float(np.divide(*F.total(F.score(few(L[n]), tf, **o)))):10.1f} %             ' for o in KINDS.values())) for n in L]
    if out: open(out, 'w').write(json.dumps(dict(scores=T, chance=C, differences=D), indent=0))


if __name__ == '__main__': main(*sys.argv[1:])
