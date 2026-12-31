"""rules/when.md, 'People near the water': does the model's water near a rain observer tell the storms with flooding from those without?
python -m flood.checks.observers <new_records.csv.gz>   -> flood/results/observers.json. The file with the test storms is never opened."""
import collections, csv, gzip, json, sys
import numpy as np
from flood import core, rank as R, score as F
from flood.checks import closed_check as C
from flood.checks.when_test import RAIN, rain, without

NEAR, DEEP = 1000, 15


def answers(path, storms):
    """{(lon, lat): {storm: yes?}}; a day belongs to a storm when it lies between the storm's first day and the day after its last (an observer reads the gauge in the morning)"""
    span = {}
    for s in storms: z = np.load(core.HERE / f'data/storms/{s}.npz'); a = np.datetime64(str(z['t0'])[:13]); span[s] = (a.astype('M8[D]'), (a + np.timedelta64(len(z['rain']), 'h')).astype('M8[D]') + np.timedelta64(1, 'D'))
    out = collections.defaultdict(dict)
    for x in csv.DictReader(gzip.open(path, 'rt')):
        if not x['evidence'].startswith('observer: flooding'): continue
        d = np.datetime64(x['date']); yes = not x['evidence'].endswith('none')
        for s, (a, b) in span.items():
            if a <= d <= b: q = out[(float(x['lon']), float(x['lat']))]; q[s] = q.get(s, False) or yes
    return {k: v for k, v in out.items() if any(v.values()) and not all(v.values())}


def pairs(v, yes):
    """share of the pairs (a storm with flooding, a storm without) that the list puts right"""
    a, b = np.array(v)[np.array(yes)], np.array(v)[~np.array(yes)]; return float(((a[:, None] > b) + .5 * (a[:, None] == b)).mean())


def main(path):
    t, u = F.truth('open'), F.truth('tuning'); q = np.load(C.KEY); U = {k: q[k] for k in q.files}; folders = [str(core.HERE / 'results' / d) for d in ('open_stored', 'tuning_stored')]; W = without(folders, {}); D = without(folders, U); S = [s for s in [*t['storms'], *u['storms']] if s in W]; P = answers(path, S); print('looks at the open spots: none is read; storms', len(S), 'persons with both answers', len(P)); rn = {s: rain(s) for s in S}; m = R.middles(); rows = []
    for (lon, lat), A in P.items():
        near = np.flatnonzero(np.hypot((m[:, 0] - lon) * 111320 * np.cos(np.radians(lat)), (m[:, 1] - lat) * 111320) <= NEAR); at = np.hypot((m[:, 0] - lon) * np.cos(np.radians(lat)), m[:, 1] - lat).argmin(); got = [(s, y) for s, y in A.items() if sum(r in W[s] for r in near.tolist()) >= 5]
        if len({y for _, y in got}) < 2: continue
        V = {n: [np.mean([w[s][r] >= DEEP for r in near.tolist() if r in w[s]]) for s, _ in got] for n, w in (('model water', W), ('without ordinary water', D))}; V.update({n: [rn[s][n][at] for s, _ in got] for n in RAIN}); yes = [y for _, y in got]; rows.append((sum(yes), len(yes) - sum(yes), {n: pairs(v, yes) for n, v in V.items()}))
    n = np.array([r[0] for r in rows]); g = np.random.default_rng(0).integers(0, len(rows), (10000, len(rows))); base = 'heaviest 24 hours'; out = dict(persons=len(rows), yes=int(n.sum()), none=int(sum(r[1] for r in rows)), lists={}); print({k: v for k, v in out.items() if k != 'lists'})
    for k in rows[0][2]: v = np.array([r[2][k] for r in rows]); d = v - [r[2][base] for r in rows]; lo, hi = np.percentile(100 * (d * n)[g].sum(1) / n[g].sum(1), [2.5, 97.5]); out['lists'][k] = dict(score=round(100 * float((v * n).sum() / n.sum()), 1), minus_24h=round(100 * float((d * n).sum() / n.sum()), 1), low=round(lo, 1), high=round(hi, 1)); print(f'{k:26s}', out['lists'][k])
    (core.HERE / 'results/observers.json').write_text(json.dumps(out, indent=0)); return out


if __name__ == '__main__': main(sys.argv[1])
