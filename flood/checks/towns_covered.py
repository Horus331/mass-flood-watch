"""Which share of each District 3 town's road length the website's runs compute: road points every 2 m against the squares of the basins in the job list.  python -m flood.checks.towns_covered <folder of ground files> <job list> [more job lists]"""
import json, re, sys
from pathlib import Path
import numpy as np
from .. import places
from ..site import base, heights


def main(ground, *jobs):
    J = [json.loads(Path(j).read_text()) for j in jobs]; named = lambda alone: {b for j in J if bool(j.get('alone')) == alone for q, _ in j['jobs'] for b in q}; want = named(False); more = want
    while more: more = {a for b in more for a in places.above(b)} - want; want |= more      # a run takes every basin above the ones named
    want |= named(True); have = {f.stem: f for f in Path(ground).glob('*.npz')}; road, P = heights.load()[:2]; done = np.zeros(len(road), bool)
    print('basins that the job list runs', len(want), '| without a ground file:', sorted(want - set(have)), '| ground files not in the list:', sorted(set(have) - want))
    for b in sorted(want & set(have)):
        z = np.load(have[b]); x, y, w, h = z['box']; on = z['low'] > 0; c, r = ((P[:, 0] - x) // 20).astype(int), ((P[:, 1] - y) // 20).astype(int); k = (c >= 0) & (r >= 0) & (c < on.shape[1]) & (r < on.shape[0]); done[k] |= on[r[k], c[k]]
    T, _ = base.towns(); town = np.array([str(t).title() for t in base.roads()[2]['town']], object)[road]; out = []
    for n in sorted(t['n'] for t in T if t['d3']): k = town == n; out.append((round(float(done[k].mean()) * 100, 1) if k.any() else None, n, round(k.sum() * .002)))
    print(len(out), 'towns |', sum(a == 100 for a, _, _ in out), 'at 100.0 %'); [print(f'{n:<16}{a} % of {km} km') for a, n, km in sorted(out, key=lambda t: (t[0] is not None, t[0])) if a is None or a < 100]
    print('all 77 together', round(100 * float(done[np.isin(town, [n for _, n, _ in out])].mean()), 2), '%'); return out


if __name__ == '__main__': main(*sys.argv[1:])
