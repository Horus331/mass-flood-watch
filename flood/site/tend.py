"""The roads that tend to flood: the first 3 % of the frozen ranking with the water of a ten-year storm (list D of rules/sealed.md: 48 of 100 reported places on 31 Dec 2026, as many as with the storm's own water). It says which roads tend to flood, not which storm floods them.
python -m flood.site.tend <out.json> <storm> ...: {storm: [[name, town, place, [[x0, y0, dx, dy, ...], ...]], ...]}, metres. The page shows the layer once the file lies in page/data/tend.json."""
import functools, json, sys
from pathlib import Path
import numpy as np
from flood import core, places, rank as R
from flood.site import base, pack

SHARE = .03


@functools.lru_cache(1)
def _all():
    from flood.checks.second_look import water
    W = water(['flood/results/design_stored'])['design10']; paths = base.paths(); B = base.roads()[2]; D = {t['n'] for t in base.towns()[0] if t['d3']}; every = list(range(len(places._roads()))); return {r: W.get(r, 0.) for r in every}, every, [r for r in every if r not in paths and (B['town'][r] or '').title() in D]


def first(storm):
    """the roads of the list, worst first"""
    W, every, A = _all(); v = R.second(storm, W, every); return sorted(A, key=lambda r: -v[r])[:round(len(A) * SHARE)]


def likely(*storms):
    """rules/closed.md, rule 3: writes into a storm's file which roads both the water and the ranking may close"""
    for s in storms: f = core.HERE / f'site/page/data/s_{s}/storm.bin'; b = pack.read(f); T = set(first(s)); b['about']['likely'] = [r for r in b['road'].tolist() if r in T]; pack.write(f, **b); print(s, 'roads in the file', len(b['road']), 'of them on the list', len(b['about']['likely']))


def main(out, *storms):
    import shapely
    own, line, B = base.roads(); part = {}; [part.setdefault(r, []).append(q) for r, q in zip(own, line)]; got = {}
    for s in storms:
        top = first(s); got[s] = []
        for k, r in enumerate(top): Q = [np.round(shapely.get_coordinates(shapely.LineString(q).simplify(4))).astype(int) for q in part[r]]; got[s].append([B['name'][r], (B['town'][r] or '').title(), k + 1, [[*q[0].tolist(), *np.diff(q, axis=0).ravel().tolist()] for q in Q]])
        print(s, len(top), 'roads on the list;', [g[:2] for g in got[s][:6]])
    Path(out).write_text(json.dumps(got, separators=(',', ':'))); print(round(Path(out).stat().st_size / 1e3), 'kB'); return got


if __name__ == '__main__': likely(*sys.argv[2:]) if sys.argv[1] == 'likely' else main(*sys.argv[1:])
