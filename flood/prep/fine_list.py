"""Which roads get fine squares: the first `share` of the big run's list in each building storm. -> experiments/fine_streets.json. python -m flood.prep.fine_list [share] [tiles of 300 m per job]"""
import json, sys, numpy as np
from flood import core, places, score as F
from flood.checks.second_look import BASE, water


def main(share=.10, size=60):
    W = water(BASE); t = F.truth('tuning'); jobs = []; at = {}; all_ = 0
    for b in places.names():
        for r in places.touching(b): at.setdefault(int(r), []).append(b)
    for s, X in t['storms'].items():
        top = sorted(X['roads'], key=lambda r: -W[s].get(r, -1))[:round(share * len(X['roads']))]; by = {}
        for r in top:
            for b in at.get(r, []): by.setdefault(b, []).append(int(r))
        for b, L in sorted(by.items()): P = places.road_points(L)[1]; n = -(-len(np.unique(P // 300, axis=0)) // size); all_ += len(np.unique(P // 300, axis=0)); jobs += [[b, s, sorted(L), [i, n]] for i in range(n)]
        print(s, len(X['roads']), 'roads,', len(top), 'first ones in', len(by), 'basins')
    (core.HERE / 'experiments/fine_streets.json').write_text(json.dumps(dict(experiment='experiments/edges.yaml', res=1, jobs=jobs))); print(len(jobs), 'jobs,', all_, 'tiles')


if __name__ == '__main__': main(*(f(v) for f, v in zip((float, int), sys.argv[1:])))
