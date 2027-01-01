"""The versions of Worcester in August 2021 at the same number of roads: how many of the 49 reported places are on the deepest 50, 100, 150 roads, all without the roads that stand in water in ordinary rain. Looked at after the marks failed: it explains, it decides nothing (rules/when.md, 1 January 2027). python -m flood.checks.same_count"""
import numpy as np
from flood import score as F
from flood.checks.next_storms import ordinary
from flood.checks.piece_by_piece import B, R, deepest
from flood.site import base


def main(counts=(50, 100, 150, 200)):
    X = F.truth('tuning')['storms']['aug2021']; foot = base.paths(); print('deepest roads', counts)
    for v, f, job in (('page', 'tuning_stored', 'dec28_stored'), ('open beds', 'aug_beds', 0), ('tunnels', 'aug_tunnels', 0), ('next', 'tuning_next', 'dec28_next'), ('covered', 'cov_worcester', 0)):
        D, n = {}, {}
        for b in B:
            z = np.load([q for q in sorted((R / f).glob(f'points_{b}*.npz')) if 'aug2021' in np.load(q).files][0]); road = z['road']; u = np.zeros(len(road), int)
            if job: i, c = ordinary(job)[b]; u[i] = c
            else: u = z['ordinary25'].astype(int)
            for r, c in deepest(road, np.where(u >= 15, 0, z['aug2021'].astype(int))).items(): D[r] = max(D.get(r, 0), c)
        order = [r for r in sorted(D, key=lambda r: -D[r]) if r not in foot]; S = [set(x['roads']) for x in X['sites'] if set(x['roads']) & set(order)]
        print(f'{v:10s}', len(S), 'places;', *[f'{sum(bool(s & set(order[:k])) for s in S):3d} (to {D[order[k - 1]]} cm)' for k in counts])


if __name__ == '__main__': main()
