"""Made once: everything of version 1 that does not change with the storm, so that no later work on the model can move it. python -m flood.version1.freeze -> flood/version1/frozen.npz
fixed: the part of the frozen ranking that is the same in every storm (length, cars, drains, place by the water of one ten-year storm; data/rank_weights.json, 28 December 2026)."""
import json
import numpy as np
from flood import core, rank as R, score as F
from flood.checks.red_by_rain import two_year
from flood.site import base, tend


def main():
    W, every, A = tend._all(); X = dict(roads=every, sites=[]); w = json.loads((core.HERE / 'data/rank_weights.json').read_text()); f = R.features(dict(storms=dict(design10=X)), [dict(design10=W)])['design10']
    fixed = f @ [w[n] for n in ('log length', 'log cars', 'place by water')] + w['drains'] * R.column(R.drains(), X, False); B = base.roads()[2]; m = R.middles(); c = json.loads((core.HERE / 'results/red_by_rain_4.json').read_text())['c']
    np.savez_compressed(core.HERE / 'version1/frozen.npz', fixed=fixed, hour_weight=w['heaviest hour'], c=c, road=np.array(A), lon=m[:, 0], lat=m[:, 1], two_year_mm=two_year().astype('f4'), water_cm=np.array([W.get(r, 0.) for r in every], 'f4') * 1, name=np.array(B['name'], 'U80'), town=np.array([(t or '').title() for t in B['town']], 'U24'), metres=np.array([F.lengths().get(r, 0.) for r in every], 'f4'), cars=np.array(B['cars'], float))
    print(len(A), 'roads on the list,', len(set(np.array([(t or '').title() for t in B['town']])[A])), 'towns, water from', np.percentile(list(W.values()), [0, 50, 99]).round(2))


if __name__ == '__main__': main()
