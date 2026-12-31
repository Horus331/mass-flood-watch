"""The roads that tend to flood: the first 3 % of the frozen ranking with the water of a ten-year storm (list D of rules/sealed.md: 48 of 100 reported places on 31 Dec 2026, as many as with the storm's own water). It says which roads tend to flood, not which storm floods them.
python -m flood.site.tend <out.json> <storm> ...: {storm: [[name, town, place, [[x0, y0, dx, dy, ...], ...]], ...]}, metres. The page shows the layer once the file lies in page/data/tend.json."""
import json, sys
from pathlib import Path
import numpy as np
from flood import core, places, rank as R
from flood.checks.second_look import water
from flood.site import base

SHARE = .03


def main(out, *storms):
    import shapely
    W = water(['flood/results/design_stored'])['design10']; paths = set(json.loads((core.HERE / 'data/footpaths.json').read_text())['roads']); own, line, B = base.roads(); part = {}; [part.setdefault(r, []).append(q) for r, q in zip(own, line)]; D = {t['n'] for t in base.towns()[0] if t['d3']}; every = list(range(len(places._roads()))); A = [r for r in every if r not in paths and (B['town'][r] or '').title() in D]; n = round(len(A) * SHARE); got = {}
    for s in storms:
        v = R.second(s, {r: W.get(r, 0.) for r in every}, every); top = sorted(A, key=lambda r: -v[r])[:n]; got[s] = []
        for k, r in enumerate(top): Q = [np.round(shapely.get_coordinates(shapely.LineString(q).simplify(4))).astype(int) for q in part[r]]; got[s].append([B['name'][r], (B['town'][r] or '').title(), k + 1, [[*q[0].tolist(), *np.diff(q, axis=0).ravel().tolist()] for q in Q]])
        print(s, len(A), 'roads,', n, 'on the list;', [g[:2] for g in got[s][:6]])
    Path(out).write_text(json.dumps(got, separators=(',', ':'))); print(round(Path(out).stat().st_size / 1e3), 'kB'); return got


if __name__ == '__main__': main(*sys.argv[1:])
