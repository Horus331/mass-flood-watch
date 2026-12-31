"""when_test.py on the key that was read again (truth/RULE_OPEN.md). rules/when.md: the same road, storm against storm. Does a road hold more water in the storm that flooded it than in the others?
python -m flood.checks.when_test [folder with points_*.npz of the ordinary rain, once more without that water]"""
import collections, json, sys
from pathlib import Path
import numpy as np
from flood import core, rank as R, score as F
from flood.checks.second_look import water

RAIN = ('heaviest hour', 'heaviest 24 hours', 'whole storm')


def rain(storm):
    """[road] the three rain lists, mm"""
    z = np.load(core.HERE / f'data/storms/{storm}.npz'); m = R.middles(); i, j = (np.abs(z[k][None] - w[:, None]).argmin(1) for k, w in (('lat', m[:, 1]), ('lon', m[:, 0]))); q = z['rain'].astype(float) / 100; c = np.cumsum(np.concatenate([np.zeros((1, *q.shape[1:])), q]), 0); n = min(24, len(q)); return dict(zip(RAIN, (a[i, j] for a in (q.max(0), (c[n:] - c[:-n]).max(0), c[-1]))))


def without(folders, U, least=15):
    """{storm: {road: deepest cm of the points that stay under `least` in ordinary rain}}"""
    out = collections.defaultdict(dict)
    for d in folders:
        for f in sorted(Path(d).glob('points_*.npz')):
            z = np.load(f); b = f.stem.split('_')[1]
            if not len(z['road']): continue
            u = np.zeros(len(z['road']), int); u[U[b][0] if b in U else []] = U[b][1] if b in U else 0; road = z['road']; cut = np.flatnonzero(np.r_[True, np.diff(road) != 0])
            for s in z.files:
                if s == 'road' or s.endswith('_brooks'): continue
                v = np.maximum.reduceat(np.where(u >= least, 0, z[s].astype(int)), cut)
                for r, x in zip(road[cut].tolist(), v.tolist()): out[s][r] = max(out[s].get(r, 0), x)
    return out


def places(sites, W, storms, known):
    """[report] share of the other storms with less water on that road; a place with several roads takes its wettest. known: {storm: roads computed in it}; a storm in which the road was not computed is no comparison, for any list"""
    got = []
    for s, roads in sites:
        roads = [r for r in roads if r in known[s]]; near = [q for q in storms if any(r in known[q] for r in roads)]; v = {q: max(W[q].get(r, 0.) if isinstance(W[q], dict) else W[q][r] for r in roads if r in known[q]) for q in near}; o = np.array([v[q] for q in near if q != s]); got.append((float(np.mean((o < v[s]) + .5 * (o == v[s]))) if len(o) >= 5 else np.nan, len(o)))
    return np.array(got)


def main(usual=None):
    t, u = F.truth('open_clean'), F.truth('tuning'); folders = [str(core.HERE / 'results' / d) for d in ('open_stored', 'tuning_stored')]; W = water(folders); K = {**t['storms'], **u['storms']}; storms = [s for s in K if s in W]; sites = [(s, x['roads']) for s in storms for x in K[s]['sites'] if x.get('kind') != 'road']; q = {s: rain(s) for s in storms}
    L = {'model water': W, **{n: {s: q[s][n] for s in storms} for n in RAIN}}
    if usual:
        from flood.checks.closed_check import small
        U = small(usual); L['model water, points as in ordinary rain'] = without(folders, {}); L['model water without ordinary water'] = without(folders, U)
    print('looks at the open spots so far:', F.look('WHEN: storm against storm, key read again' + (', without ordinary water' if usual else ''), dict(t, name='open'))); own = np.array([storms.index(s) for s, _ in sites]); known = {s: set(W[s]) for s in storms}; P = {n: places(sites, w, storms, known) for n, w in L.items()}; there = ~np.isnan(P['model water'][:, 0]); against = P['model water'][:, 1]; P = {n: p[:, 0] for n, p in P.items()}; print('places with five other storms or more:', int(there.sum()), 'of', len(there)); is_open = np.array([s in t['storms'] for s, _ in sites]); out = {}
    for name, on in (('open storms', is_open & there), ('two building storms', ~is_open & there), ('all', there)):
        S = np.unique(own[on]); g = np.random.default_rng(0).integers(0, len(S), (10000, len(S))); n = np.array([(own[on] == s).sum() for s in S]); T = {k: np.array([p[on][own[on] == s].sum() for s in S]) for k, p in P.items()}; best = max(RAIN, key=lambda k: T[k].sum()); rows = {}
        for k in T: d = T[k] - T[best]; lo, hi = np.percentile(100 * d[g].sum(1) / n[g].sum(1), [2.5, 97.5]); rows[k] = dict(score=round(100 * T[k].sum() / n.sum(), 1), minus_best_rain=round(100 * d.sum() / n.sum(), 1), low=round(lo, 1), high=round(hi, 1))
        out[name] = dict(places=int(on.sum()), storms=len(S), against=float(np.median(against[on])), best_rain=best, lists=rows); print(f'\n{name}: {on.sum()} places in {len(S)} storms, each against {np.median(against[on]):.0f} others in the middle; best rain list: {best}'); [print(f'  {k:42s}{v["score"]:6.1f}   {v["minus_best_rain"]:+6.1f} ({v["low"]:+.1f} to {v["high"]:+.1f})') for k, v in rows.items()]
    (core.HERE / 'results/when_test_clean.json').write_text(json.dumps(out, indent=0)); return out


if __name__ == '__main__': main(*sys.argv[1:])
