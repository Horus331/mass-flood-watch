"""Worcester in August 2021 with one piece more at a time: which takes real places away (rules/when.md, 1 January 2027). python -m flood.checks.piece_by_piece"""
import json
import numpy as np
from flood import core, places, score as F
from flood.checks.closed_check import closed
from flood.checks.next_storms import ordinary
from flood.site import base

B = ('010900030101', '010900030102'); R = core.HERE / 'results'


def deepest(road, cm):      # deepest water that three points in a row have, per road
    m = np.minimum(np.minimum(cm[:-2], cm[1:-1]), cm[2:]); ok = (road[:-2] == road[2:]); out = {}
    for r, c in zip(road[:-2][ok].tolist(), m[ok].tolist()): out[r] = max(out.get(r, 0), c)
    return out


def main():
    X = F.truth('tuning')['storms']['aug2021']; N = places.road_names(); foot = base.paths(); told = {r for x in X['sites'] for r in x['roads']}; V = {}
    for v, f, job in (('page', 'tuning_stored', True), ('open beds', 'aug_beds', False), ('+ tunnels', 'aug_tunnels', False), ('+ hollow drains', 'aug_hollows', False), ('+ larger pipe (next)', 'tuning_next', True), ('covered', 'cov_worcester', False)):
        if not (R / f).is_dir(): continue
        C, D, dry, O = set(), {}, set(), 0
        for b in B:
            fs = [q for q in sorted((R / f).glob(f'points_{b}*.npz')) if 'aug2021' in np.load(q).files]; z = np.load(fs[0]); road = z['road']; u = np.zeros(len(road), int)
            if job: i, c = ordinary({'tuning_stored': 'dec28_stored', 'tuning_next': 'dec28_next'}[f])[b]; u[i] = c
            else: u = z['ordinary25'].astype(int)
            cm = np.where(u >= 15, 0, z['aug2021'].astype(int)); C |= closed(road, cm); dry |= closed(road, u)
            for r, c in deepest(road, cm).items(): D[r] = max(D.get(r, 0), c)
        C -= foot; dry -= foot; V[v] = (C, D, dry); hit = sum(any(r in C for r in x['roads']) for x in X['sites']); print(f'{v:22s} reported places closed {hit:3d}, closed roads without a report {len(C - told):4d}, roads with 30 cm in ordinary rain {len(dry):4d}')
    lost = [x for x in X['sites'] if any(r in V['page'][0] for r in x['roads']) and not any(r in V['+ larger pipe (next)'][0] for r in x['roads'])]; out = {}
    for x in lost: n = ' / '.join(sorted({N[r] or '?' for r in x['roads']})); out[n] = {v: max(V[v][1].get(r, 0) for r in x['roads']) for v in V}; print(f'  {n[:60]:60s}', out[n])
    (R / 'piece_by_piece.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main()
