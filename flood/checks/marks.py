"""Flood heights of March 2010 against the surveyed marks, by flood/rules/marks2010.md. python -m flood.checks.marks flood/results/marks2010"""
import csv, glob, json, sys
import numpy as np
from flood import places


def table(folder):
    """One row per mark: highest level of the two storms. A mark that lies near two basins takes the nearer reading, the one whose lowest ground is lower."""
    R = {}
    for f in glob.glob(folder + '/marks_*.json'):
        for r in json.loads(open(f).read()):
            if r['mark_m'] > 0: R.setdefault((r['mark'], r['mark_m']), []).append(r)
    out = {}
    for m, L in R.items():
        p = min(L, key=lambda r: r['lowest_m'])['place']; L = [r for r in L if r['place'] == p]; v = [r['level_m'] for r in L if r['level_m'] is not None]; out[m] = dict(L[0], level_m=max(v) if v else None, storms=len(L))
    return out


def say(name, e):
    e = np.array(e, float); print(f'{name:26s} n {len(e):3d}  middle {np.median(e):+.2f}  mean {e.mean():+.2f}  mean absolute {abs(e).mean():.2f} m  within 0.5 m {100 * (abs(e) <= .5).mean():.0f} %')


if __name__ == '__main__':
    T = table(sys.argv[1]); all_ = list(csv.DictReader(open(places.ROOT / 'docs/proto/depth/ofr2010_d3.csv'))); print(len(all_), 'marks (3 of them without a height),', len(T), 'used;', sum(r['level_m'] is None for r in T.values()), 'dry;', sum(r['storms'] < 2 for r in T.values()), 'with one storm only')
    W = [r for r in T.values() if r['level_m'] is not None]; say('new model', [r['level_m'] - r['mark_m'] for r in W]); say('do nothing, same marks', [r['lowest_m'] - r['mark_m'] for r in W]); say('do nothing, all marks', [r['lowest_m'] - r['mark_m'] for r in T.values()])
    for v in sorted({r['river'] for r in W}): say('  ' + v, [r['level_m'] - r['mark_m'] for r in W if r['river'] == v])
    O = {r['hwm_id']: r['wse_error_m'] for r in json.loads((places.ROOT / 'docs/proto/depth/HWM2010.json').read_text())['marks']}; say('old model, all its marks', list(O.values())); both = [r for r in W if r['mark'] in O]
    if both: say('old model, shared marks', [O[r['mark']] for r in both]); say('new model, shared marks', [r['level_m'] - r['mark_m'] for r in both])
