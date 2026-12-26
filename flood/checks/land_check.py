"""Reads the run with all the land (rules/second.md, "All the land"). python -m flood.checks.land_check <results of the new run> <results of the first version on the building storms>"""
import glob, sys, numpy as np
from flood import places, score as F
from flood.checks.flow_score import by_road, load

KINDS = {'all': {}, 'traffic': dict(groups=F.traffic_groups()), 'length': dict(length=F.lengths())}
show = lambda M, t: ' / '.join(f'{100 * float(np.divide(*F.total(F.score(M, t, **k)))):.1f}' for k in KINDS.values())


def own_basin(folder):
    """The reading of the first version: each road only in the basin that holds its middle."""
    home = {int(r): n for n in places.names() for r in places.place(n)[1]}; B = {}
    for f in glob.glob(folder + '/0*.npz'):
        z = np.load(f); n = f.split('/')[-1][:12]
        for k in z.files:
            if k.endswith('_road'): B.setdefault(k[:-5], {}).update({r: d for r, d in zip(z[k].tolist(), z[k[:-5] + '_value'].tolist()) if home.get(r) == n and np.isfinite(d)})
    return B


def main(new, first):
    t = F.truth('tuning'); S = by_road(new); own = own_basin(new); full = lambda B: {s: {r: B[s].get(r, -1.) for r in X['roads']} for s, X in t['storms'].items()}
    m = np.zeros(52698); done = set()
    for f in sorted(glob.glob(new + '/points_*.npz')):
        n = f.split('points_')[1][:12]
        if n not in done: done.add(n); m += np.bincount(np.load(f)['road'], minlength=len(m)) * 2.
    L = F.lengths(); l = np.array([L.get(r, np.nan) for r in range(len(m))]); q = np.array(sorted(S['aug2021'])); a = np.abs(m[q] / l[q] - 1); print(len(done), 'basins,', len(q), 'roads with a value; metres read within 5 % of the length (or 6 m):', round(100 * float(np.mean((a <= .05) | (np.abs(m[q] - l[q]) <= 6))), 1), '%')
    old = load(first, t); one = lambda M, s: ({s: M[s]}, dict(t, storms={s: t['storms'][s]}))
    for name, M in (('first version', old), ('all land, own basin only', full(own)), ('all land, every basin', full(S))): print(f'{name:26s} {show(M, t):22s}', {s: show(*one(M, s)) for s in t['storms']})


if __name__ == '__main__': main(*sys.argv[1:3])
