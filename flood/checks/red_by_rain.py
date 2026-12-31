"""rules/closed.md, rule 4: the ranking picks the road, the rain says how many. python -m flood.checks.red_by_rain [power]"""
import json, sys
import numpy as np
from flood import core, rank as R, score as F
from flood.checks import closed_check as C
from flood.checks.when_test import rain
from flood.site import base, tend


def two_year():
    """[road] mm in 24 hours that fall once in two years, NOAA Atlas 14"""
    sys.path.insert(0, str(core.HERE.parent / 'sim/colab')); import lf_design as D
    z = np.load(core.HERE / 'data/storms/ev20261224.npz'); lat, lon = z['lat'], z['lon']; d = np.stack(D.design_rain(2, lat, lon, 36)).reshape(36, len(lat), len(lon)).sum(0); m = R.middles(); return d[np.abs(lat[None] - m[:, 1:]).argmin(1), np.abs(lon[None] - m[:, :1]).argmin(1)]


def shares(storm, W, every, A):
    """[road of A] place in the frozen ranking, as a share"""
    v = R.second(storm, W, every); v = np.array([v[r] for r in A]); p = np.empty(len(A)); p[np.argsort(-v)] = np.arange(1, len(A) + 1) / len(A); return p


def main(power=4.):
    q = np.load(C.KEY); U = {k: q[k] for k in q.files}; W, every, A = tend._all(); A = np.array(A); at = {r: i for i, r in enumerate(A.tolist())}; two = two_year()[A]; rows = []
    print('two-year day', np.percentile(two, [0, 50, 100]).round(0), 'mm; looks at the open spots:', F.look(f'RED: by ranking and rain, power {power:g}', F.truth('open')))
    for part, key in (('tuning_stored', 'tuning'), ('open_stored', 'open')):
        t = F.truth(key); X = C.closures(core.HERE / 'results' / part, U)
        for s, x in t['storms'].items(): p = shares(s, W, every, A); wet = (rain(s)['heaviest 24 hours'][A] / two) ** power; on = np.isin(A, list(X[s][1])) & (p <= tend.SHARE); rows.append((s if key == 'tuning' else 'open', [y['roads'] for y in x['sites']], on, p / np.maximum(wet, 1e-9)))
    n = sum(r[2].sum() for r in rows); every_p = np.concatenate([r[3] for r in rows]); c = np.partition(every_p, n)[n]; hit = lambda S, on: sum(any(on[at[r]] for r in q if r in at) for q in S); out = {}
    for g in ('sep2023', 'aug2021', 'open'): K = [r for r in rows if r[0] == g]; out[g] = dict(reported=sum(len(r[1]) for r in K), rule3=sum(hit(r[1], r[2]) for r in K), rule4=sum(hit(r[1], r[3] < c) for r in K), roads3=int(sum(r[2].sum() for r in K)), roads4=int(sum((r[3] < c).sum() for r in K)), empty4=sum(not (r[3] < c).any() for r in K)); print(g, out[g])
    for s in ('ev20261228w', 'fc2026122706w', 'ev20261228', 'ev20261224'):
        if (core.HERE / f'data/storms/{s}.npz').exists(): z = rain(s)['heaviest 24 hours'][A] / two; d = int((shares(s, W, every, A) / z ** power < c).sum()); print(s, 'rain over the two-year day', round(float(np.median(z)), 2), 'red roads', d); out[s] = d
    out['c'] = float(c); (core.HERE / f'results/red_by_rain_{power:g}.json').write_text(json.dumps(out, indent=0)); return out


if __name__ == '__main__': main(*map(float, sys.argv[1:]))
