"""Run plan for HWM2010 (docs/proto/depth/PREREG_HWM2010.md): the deployed model replays the March 2010 storms (Stage IV rain) on
20 km tiles chosen so each of the 67 District 3 high-water marks (docs/proto/depth/ofr2010_d3.csv) sits at least 3 km inside one tile.
Writes docs/proto/obs/catalog_hist.json (storm windows) and proto/turing/plans/hwm2010_v1.json.

    python proto/hwm2010_plan.py
"""
import csv, json, os
from pyproj import Transformer
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, MARGIN = 20000, 3000
STORMS = [dict(id='mar2010a', t0='2010-03-12T12:00Z', hours=132, title='March 13-15, 2010 storm (Stage IV rain; USGS OFR 2010-1315 flood)'),
          dict(id='mar2010b', t0='2010-03-28T12:00Z', hours=132, title='March 29-31, 2010 storm (Stage IV rain; USGS OFR 2010-1315 flood)')]


def tiles():
    tr = Transformer.from_crs(4326, 26986, always_xy=True)
    R = list(csv.DictReader(open(os.path.join(ROOT, 'docs', 'proto', 'depth', 'ofr2010_d3.csv'))))
    P = [tr.transform(float(r['lon']), float(r['lat'])) for r in R]
    cand = [(x * 1000, y * 1000) for x in range(140, 214, 2) for y in range(850, 920, 2)]
    m = lambda p, t: min(p[0] - t[0], t[0] + W - p[0], p[1] - t[1], t[1] + W - p[1])
    need, out = set(range(len(P))), []
    while need:
        best = max(cand, key=lambda t: (sum(1 for i in need if m(P[i], t) >= MARGIN), -t[0], -t[1]))
        cov = {i for i in need if m(P[i], best) >= MARGIN}
        if not cov: raise SystemExit(f'{len(need)} marks cannot be covered')
        out.append(best); need -= cov
    return out


def main():
    T = tiles(); bb = [min(t[0] for t in T), min(t[1] for t in T), max(t[0] for t in T) + W, max(t[1] for t in T) + W]
    cat = dict(about='Storms before the MRMS record, run with NCEP Stage IV rain (sim/colab/lf_stage4.py; docs/proto/depth/PREREG_HWM2010.md).',
               events=[dict(s, rain_src='stage4', box_26986=bb) for s in STORMS])
    json.dump(cat, open(os.path.join(ROOT, 'docs', 'proto', 'obs', 'catalog_hist.json'), 'w'), indent=1)
    base = json.load(open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'open_base_v1.json')))
    common = dict(base['common'], LF_PHASE='0')
    tasks = [dict(name=f"hwm1_{s['id']}_{x // 1000}_{y // 1000}", storm=s['id'], arm='base', role='HWM2010 primary (deployed model, no inflow)',
                  env=dict(BOX=f'{x},{y},{x + W},{y + W}', HOURS=str(s['hours']), STORM=s['id'])) for s in STORMS for x, y in T]
    plan = dict(id='hwm2010_v1', about='HWM2010: deployed model vs the USGS 2010 high-water marks in District 3 (docs/proto/depth/PREREG_HWM2010.md)',
                results_root='hwm2010_v1', dest='docs/proto/depth/hwm2010_v1', common=common, tasks=tasks)
    json.dump(plan, open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'hwm2010_v1.json'), 'w'), indent=1)
    print(len(T), 'tiles', T, len(tasks), 'tasks; catalogue box', bb)
    # 21 Dec 2026: inflow arm (PREREG_HWM2010.md, amendment 1): the same tiles with gauged river inflow at the tile edge (13 Dec inflow code),
    # inputs prepared on GitHub Actions (inflow_prep.yml, one file per task in docs/proto/depth/inflow_prep), so the runs need no web calls
    IE = dict(LF_INFLOW='usgs', LF_INFLOW_SCOPE='edge', LF_INFLOW_DONOR='external', LF_INFLOW_MIN_KM2='10')
    tasks2 = [dict(t, name=t['name'].replace('hwm1_', 'hwm2_'), arm='inflow', role='HWM2010 inflow arm (gauged inflow at the tile edge)',
                   env=dict(t['env'], **IE, LF_INFLOW_PREP=f"docs/proto/depth/inflow_prep/{t['name'].replace('hwm1_', 'hwm2_')}.json")) for t in tasks]
    plan2 = dict(plan, id='hwm2010_inflow_v1', about='HWM2010 inflow arm (docs/proto/depth/PREREG_HWM2010.md, amendment 1)', results_root='hwm2010_inflow_v1',
                 dest='docs/proto/depth/hwm2010_inflow_v1', prep_key='task', tasks=tasks2)
    json.dump(plan2, open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'hwm2010_inflow_v1.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
