"""Plan for the Atlas 14 design-storm runs (docs/proto/design/PREREG_DESIGN1.md): District 3 cut into 20 km tiles that overlap by at least
4 km (box EPSG:26986 128000,856000 - 206000,946000), tiles touching no District 3 town dropped, each run for the 10-year and 100-year
24-hour storm at the deployed settings (the open-storm common block) with LF_PHASE off (a design storm has no temperatures).

    python proto/design_plan.py            -> proto/turing/plans/design_v1.json   (10 and 100 years)
    python proto/design_plan.py --ladder   -> proto/turing/plans/design_v2.json   (2, 25, 50, 200, 500 years; docs/proto/design/PREREG_LADDER1.md)
    python proto/design_plan.py --v3       -> proto/turing/plans/design_v3.json   (2, 10, 100 years, LF_BASEFLOW_WATER=0; docs/proto/design/PREREG_DESIGN3.md)
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XS = [128000, 144000, 160000, 176000, 186000]; YS = [856000, 872000, 888000, 904000, 920000, 926000]; W = 20000
TS = [10, 100]
TS_LADDER = [2, 25, 50, 200, 500]
TS_V3 = [2, 10, 100]


def tiles():
    sys.path.insert(0, os.path.join(ROOT, 'proto')); import live_feeds as LF
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); keep = []
    rings = [tr.transform(r[:, 0], r[:, 1]) for _, _, rr in LF.towns() for r in rr]
    from matplotlib.path import Path
    import numpy as np
    P = [Path(np.c_[x, y]) for x, y in rings]
    for x in XS:
        for y in YS:
            gx, gy = np.meshgrid(np.arange(x + 500, x + W, 1000), np.arange(y + 500, y + W, 1000)); pts = np.c_[gx.ravel(), gy.ravel()]
            if any(p.contains_points(pts).any() for p in P): keep.append((x, y))
    return keep


def main():
    base = json.load(open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'open_base_v1.json')))
    common = dict(base['common']); common['LF_PHASE'] = '0'
    ladder = '--ladder' in sys.argv; v3 = '--v3' in sys.argv; pid = 'design_v3' if v3 else ('design_v2' if ladder else 'design_v1')
    if v3: common['LF_BASEFLOW_WATER'] = '0'   # DESIGN3: the live setting (DEM_CREST3); everything else as DESIGN1
    T = tiles(); tasks = []
    for t in (TS_V3 if v3 else (TS_LADDER if ladder else TS)):
        for x, y in T:
            tasks.append(dict(name=f'des{3 if v3 else 1}_{t}yr_{x // 1000}_{y // 1000}', storm=f'design{t}yr24h', arm='design', role=f'Atlas 14 {t}-yr 24-h, tile {x},{y}',
                              env=dict(BOX=f'{x},{y},{x + W},{y + W}', HOURS='36', STORM=f'design{t}yr24h')))
    about = ('Atlas 14 2/10/100-year 24-hour design storms over District 3 tiles with no start water on lake cells (docs/proto/design/PREREG_DESIGN3.md)' if v3 else
             'Atlas 14 2/25/50/200/500-year 24-hour design storms over District 3 tiles (docs/proto/design/PREREG_LADDER1.md)' if ladder else
             'Atlas 14 10-year and 100-year 24-hour design storms over District 3 tiles (docs/proto/design/PREREG_DESIGN1.md)')
    plan = dict(id=pid, about=about, results_root=pid, dest=f'docs/proto/design/{pid}', common=common, tasks=tasks)
    json.dump(plan, open(os.path.join(ROOT, 'proto', 'turing', 'plans', f'{pid}.json'), 'w'), indent=1)
    print(len(T), 'tiles,', len(tasks), 'tasks')


if __name__ == '__main__':
    main()
