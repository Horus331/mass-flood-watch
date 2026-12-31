"""Marks 1 and 2 of rules/closed.md: what the rule of ordinary rain does to the closures of September 2023 and of the open storms, on roads with and without a report.
python -m flood.checks.closed_check <folder with points_*.npz of the ordinary rain> [its storm name]: writes flood/site/usual_points.npz (small) and flood/results/closed_check.json"""
import collections, json, sys
from pathlib import Path
import numpy as np
from flood import core, score as F

KEY = core.HERE / 'site/usual_points.npz'


def small(folder, name='ordinary25'):
    """The ordinary rain at every road point, only the wet ones: {basin: [index, cm]}"""
    got = {}
    for f in sorted(Path(folder).glob('points_*.npz')):
        z = np.load(f)
        if name in z.files: v = z[name]; i = np.flatnonzero(v >= 5); got[f.stem.split('_')[1]] = np.array([i, v[i]], 'i4')
    np.savez_compressed(KEY, **got); return got


def closed(road, cm):
    """roads with 30 cm or more on three points in a row"""
    on = cm >= 30; ok = on[2:] & on[1:-1] & on[:-2] & (road[2:] == road[:-2]); return set(road[2:][ok].tolist())


def joined(road, deep, u, least=15):
    """[point] True where the water can't be believed: `least` cm or more in ordinary rain, or in one unbroken stretch of `deep` points with such a point (rule 1b)"""
    if not len(road): return np.zeros(0, bool)
    no = u >= least; on = deep | no; new = np.r_[True, (np.diff(road) != 0) | (on[1:] != on[:-1])]; part = np.cumsum(new) - 1; return on & (np.bincount(part, no & on)[part] > 0) | no


def closures(folder, U, together=False):
    """-> {storm: (closed roads, closed roads that the rule still believes)}; basins without an ordinary run are left out"""
    out = collections.defaultdict(lambda: (set(), set()))
    for f in sorted(Path(folder).glob('points_*.npz')):
        b = f.stem.split('_')[1]; z = np.load(f)
        if b not in U: continue
        u = np.zeros(len(z['road']), int); u[U[b][0]] = U[b][1]
        for s in z.files:
            if s == 'road' or s.endswith('_brooks'): continue
            d = z[s].astype(int); out[s][0].update(closed(z['road'], d)); out[s][1].update(closed(z['road'], np.where(joined(z['road'], d >= 30, u) if together else u >= 15, 0, d)))
    return out


def main(folder=None, name='ordinary25'):
    """folder None: from the small file"""
    if folder: U = small(folder, name)
    else: q = np.load(KEY); U = {k: q[k] for k in q.files}
    R = core.HERE / 'results'; rows, say = {}, []
    for part, key in (('tuning_stored', 'tuning'), ('open_stored', 'open')):
        t = F.truth(key); C = closures(R / part, U); S = [s for s in t['storms'] if s in C]; T = {'sep2023': [s for s in S if s == 'sep2023'], 'other storms': [s for s in S if s != 'sep2023']}
        for n, S in T.items():
            if not S: continue
            sites = [(s, x['roads']) for s in S for x in t['storms'][s]['sites']]; hit = [any(r in C[s][0] for r in q) for s, q in sites]; left = [any(r in C[s][1] for r in q) for s, q in sites]; told = {s: {r for x in t['storms'][s]['sites'] for r in x['roads']} for s in S}; a = sum(len(C[s][0] - told[s]) for s in S); b = sum(len(C[s][1] - told[s]) for s in S)
            rows[f'{key}, {n}'] = dict(storms=len(S), reported=len(sites), closed=sum(hit), believed=sum(left), other_closed=a, other_believed=b)
    for g, K in (('September 2023', ['tuning, sep2023']), ('open storms', ['open, other storms']), ('all three', list(rows))):
        q = {k: sum(rows[n][k] for n in K) for k in ('reported', 'closed', 'believed', 'other_closed', 'other_believed')}; gone = 1 - q['believed'] / max(q['closed'], 1); other = 1 - q['other_believed'] / max(q['other_closed'], 1); rows['* ' + g] = dict(q, gone=round(gone, 3), other_gone=round(other, 3), mark1=gone <= .2, mark2=other >= 2 * gone); say.append(f'{g}: of {q["closed"]} reported places the model closes, {100 * gone:.0f} % turn not sure; of {q["other_closed"]} closures without a report {100 * other:.0f} %; mark 1 {"yes" if gone <= .2 else "NO"}, mark 2 {"yes" if other >= 2 * gone else "NO"}')
    (R / 'closed_check.json').write_text(json.dumps(rows, indent=0)); print('\n'.join(say)); return rows


if __name__ == '__main__': main(*sys.argv[1:])
