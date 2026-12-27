"""List of runs for the storms of an answer key: for every storm the basins that hold a ranked road and all above them, cut into jobs of one river system each. No score is read, only the list of roads.
Run: python -m flood.prep.job_list <key in truth/> <settings> <out in experiments/> [most basin-hours in one job, 600]"""
import json, sys, numpy as np
from flood import core, places


def systems(basins):
    """river systems: the basins grouped so that no water passes from one group to another"""
    end = {}; own = set(basins)
    def last(b): d = places._down().get(b); return last(d) if d in own else b
    for b in basins: end.setdefault(last(b), []).append(b)
    return list(end.values())


def jobs(storms, limit):
    """storms: {name: (basins wanted, hours)} -> [[basins], [storms]]; storms with the same system share a job until it is full"""
    of = {}
    for s, (want, h) in storms.items():
        for g in systems(places.order(want)): of.setdefault(tuple(sorted(g)), []).append((s, h * len(g)))
    out = []
    for g, S in sorted(of.items()):
        room = 0
        for s, c in S:
            if room < c: out.append([list(g), []]); room = limit
            out[-1][1].append(s); room -= c
    return out


def main(key, settings, out, limit=600):
    at = {r: b for b, (_, R) in places._basins().items() for r in R.tolist()}; hours = lambda s: len(np.load(core.HERE / f'data/storms/{s}.npz')['rain'])
    T = json.loads((core.HERE / f'truth/{key}.json').read_text())['storms']; S = {s: (sorted({at[r] for r in X['roads'] if r in at}), hours(s)) for s, X in T.items()}; J = jobs(S, int(limit))
    (core.HERE / f'experiments/{out}.json').write_text(json.dumps(dict(experiment=settings, apart=True, jobs=J))); cost = [sum(len(b) * S[s][1] for s in q) for b, q in J]; print(len(J), 'jobs,', sum(len(b) * len(q) for b, q in J), 'basin-storms, basin-hours of the longest', max(cost), 'all', sum(cost))


if __name__ == '__main__': main(*sys.argv[1:])
