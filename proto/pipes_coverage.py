#!/usr/bin/env python3
"""How much of District 3's road network has a mapped storm drain next to it (14 Dec 2026; Mo asked whether the whole
District 3 pipe network is held). Reads every town layer in data/drainage (downloaded by pipes_public.yml and earlier fetches)
and docs/graph_segments.json (the 52,698 road segments the model scores).

A road segment counts as "near a pipe" when any of its vertices (densified to 10 m) lies within 30 m of a mapped drain line
(pipes, drain lines, gravity mains; culverts and open ditches are not counted as pipes), and "near an inlet" when within 30 m of
a mapped catch basin or inlet. Shares are by road length. The same is given for each held-out storm box of inflow_v1.json.

Writes docs/proto/drains/PIPE_COVERAGE.json and PIPE_COVERAGE.md. No model change; this only answers how complete the data is.
Proposed bar for wiring pipes into the model (stated before any pipe test): at least 50 % of District 3 road length near a pipe,
and at least 50 % in every held-out box, so a pipe test is not decided by which towns happen to publish their maps."""
import gzip, json, math, os, sys, collections
from pyproj import Transformer
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = Transformer.from_crs(4326, 26986, always_xy=True)
CELL = 30.0
HELD = ['aug2023', 'aug2023b', 'aug2026', 'jul2021', 'jul2023', 'sep2021', 'sep2022', 'may2018', 'aug2018b', 'sep2018', 'sep2018w',
        'sep2018m', 'sep2018b', 'jul2019', 'aug2019', 'sep2019', 'jun2020', 'jun2020b', 'aug2020b', 'jul2021b', 'jul2023b',
        'jul2023c', 'jul2023d']

def load(fn):
    op = gzip.open if fn.endswith('.gz') else open
    with op(fn, 'rt') as f: return json.load(f)

def lines_of(geom):
    t = (geom or {}).get('type')
    if t == 'LineString': return [geom['coordinates']]
    if t == 'MultiLineString': return geom['coordinates']
    return []

def points_of(geom):
    t = (geom or {}).get('type')
    if t == 'Point': return [geom['coordinates'][:2]]
    if t == 'MultiPoint': return [c[:2] for c in geom['coordinates']]
    return []

def densify(xy, step=10.0):
    out = []
    for (x0, y0), (x1, y1) in zip(xy, xy[1:]):
        n = max(1, int(math.hypot(x1 - x0, y1 - y0) // step))
        out += [(x0 + (x1 - x0) * k / n, y0 + (y1 - y0) * k / n) for k in range(n)]
    return out + xy[-1:]

class Grid:
    def __init__(self): self.c = collections.defaultdict(list)
    def add(self, x, y): self.c[(int(x // CELL), int(y // CELL))].append((x, y))
    def near(self, x, y):
        i, j = int(x // CELL), int(y // CELL)
        for a in (i - 1, i, i + 1):
            for b in (j - 1, j, j + 1):
                for px, py in self.c.get((a, b), ()):
                    if (px - x) ** 2 + (py - y) ** 2 <= CELL * CELL: return True
        return False

pipes, inlets, held_towns = Grid(), Grid(), collections.defaultdict(lambda: {'pipe_km': 0.0, 'inlets': 0})
SKIP = ('culvert', 'crossing', 'open_drain', 'open_drainage', 'outfall', 'basin_', 'detention', 'vulnerab', 'naacc', 'headwall', 'swale')
# PIPES_PRIVATE = a folder of town layers that may be used but not republished (Townsend, Clinton). Its towns replace the public ones; only the shares below are written out
PRIV = os.environ.get('PIPES_PRIVATE', ''); PT = set(os.listdir(PRIV)) if PRIV else set()
if not PT: print('PIPES_PRIVATE is not set: Townsend and Clinton are counted without their private layers')
for town in sorted(set(os.listdir(os.path.join(R, 'data/drainage'))) | PT):
    d = os.path.join(PRIV if town in PT else os.path.join(R, 'data/drainage'), town)
    if not os.path.isdir(d): continue
    for fn in sorted(os.listdir(d)):
        if not (fn.endswith('.geojson') or fn.endswith('.geojson.gz')): continue
        low = fn.lower()
        try: fc = load(os.path.join(d, fn))
        except Exception as e: print('skip', town, fn, e); continue
        for f in fc.get('features', []):
            g = f.get('geometry')
            pr = f.get('properties') or {}
            if pr.get('Type') in ('Stream', 'Swale', 'Culvert') or pr.get('LINETYPE') in ('Swale/Ditch', 'Underdrain', 'Other') or pr.get('CULVERT') in ('Yes', 'Y') or str(pr.get('STATUS') or pr.get('status')).upper() in ('ABANDONED', 'REMOVED', 'PROPOSED') or pr.get('TYPE') == 'CULVERT' or pr.get('EQ_Pipe_Type') in ('Estimated Stormwater Flowline', 'Stormwater Ditch'): continue      # Southborough and MassDOT keep these in the pipe layer
            ls = lines_of(g)
            if ls and not any(s in low for s in SKIP):
                for l in ls:
                    xy = [T.transform(c[0], c[1]) for c in l if len(c) >= 2]
                    if len(xy) < 2: continue
                    held_towns[town]['pipe_km'] += sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(xy, xy[1:])) / 1000
                    for x, y in densify(xy): pipes.add(x, y)
            if ('catch' in low or 'cb_inlet' in low or low.split('_', 1)[-1].startswith('cb') or low == '2_inlet.geojson' or 'catch' in str((f.get('properties') or {}).get('Type')).lower() or pr.get('STRUCTURE_') in ('CB', 'DCB', 'LCB')) and points_of(g):
                for lon, lat in points_of(g):
                    x, y = T.transform(lon, lat); inlets.add(x, y); held_towns[town]['inlets'] += 1

G = json.load(open(os.path.join(R, 'docs/graph_segments.json')))
P = G['props']
plan = json.load(open(os.path.join(R, 'proto/turing/plans/inflow_v1.json')))
boxes = {}
for t in plan['tasks']:
    if t.get('arm') == 'base' and t['storm'] in HELD:
        boxes[t['name'].replace('inf1_', '').replace('_20m_base', '')] = [float(v) for v in t['env']['BOX'].split(',')]

# lines read live from a public map that states no licence: only which roads have one near is kept (proto/pipes_nashua.py)
nash = os.path.join(R, 'docs/proto/drains/PIPE_NASHUA.json'); NEAR = {i for v in json.load(open(nash))['near_segments'].values() for i in v} if os.path.exists(nash) else set()
tot = collections.Counter(); town_c = collections.defaultdict(collections.Counter); box_c = collections.defaultdict(collections.Counter)
for i, parts in enumerate(G['geo']):
    xy = []
    for p in parts:
        x, y = p[0], p[1]; pts = [(x, y)]
        for k in range(2, len(p) - 1, 2): x += p[k]; y += p[k + 1]; pts.append((x, y))
        xy.append([T.transform(a / 1e5, b / 1e5) for a, b in pts])
    L = float(P['len'][i] or 0)
    dense = [q for l in xy for q in densify(l)]
    hc = any(pipes.near(*q) for q in dense); hp = hc or i in NEAR; hi = any(inlets.near(*q) for q in dense)
    on = sum(pipes.near(*q) for q in dense) / len(dense) if hc else 0.0      # the part of the road itself that lies within 30 m, not the whole road once touched
    mid = dense[len(dense) // 2]
    for c in (tot, town_c[P['town'][i]]):
        c['km'] += L / 1000; c['pipe_km'] += hp * L / 1000; c['inlet_km'] += hi * L / 1000; c['copied_km'] += hc * L / 1000; c['along_km'] += on * L / 1000
    for name, (x0, y0, x1, y1) in boxes.items():
        if x0 <= mid[0] <= x1 and y0 <= mid[1] <= y1:
            box_c[name]['km'] += L / 1000; box_c[name]['pipe_km'] += hp * L / 1000; box_c[name]['inlet_km'] += hi * L / 1000

share = lambda c, k: round(c[k] / c['km'], 3) if c['km'] else 0.0
out = {'district3': {'road_km': round(tot['km']), 'near_pipe': share(tot, 'pipe_km'), 'near_inlet': share(tot, 'inlet_km'), 'near_pipe_held_as_lines': share(tot, 'copied_km'), 'along_pipe': share(tot, 'along_km'),
                     'towns_in_graph': len(town_c), 'towns_half_mapped': sum(1 for c in town_c.values() if c['km'] and c['pipe_km'] / c['km'] >= 0.5)},
       'bar': {'district_near_pipe': 0.5, 'every_heldout_box_near_pipe': 0.5},
       'towns': {t: {'road_km': round(c['km']), 'near_pipe': share(c, 'pipe_km'), 'along_pipe': share(c, 'along_km'), 'near_inlet': share(c, 'inlet_km')}
                 for t, c in sorted(town_c.items()) if t and c['km'] >= 5 and (c['pipe_km'] + c['inlet_km']) / c['km'] >= 0.05},
       'boxes': {b: {'road_km': round(c['km']), 'near_pipe': share(c, 'pipe_km'), 'near_inlet': share(c, 'inlet_km')}
                 for b, c in sorted(box_c.items())},
       'layers': {t: {'pipe_km': round(v['pipe_km']), 'inlets': v['inlets']} for t, v in sorted(held_towns.items())}}
out['bar_met'] = out['district3']['near_pipe'] >= 0.5 and all(v['near_pipe'] >= 0.5 for v in out['boxes'].values())
os.makedirs(os.path.join(R, 'docs/proto/drains'), exist_ok=True)
json.dump(out, open(os.path.join(R, 'docs/proto/drains/PIPE_COVERAGE.json'), 'w'), indent=1)
d3 = out['district3']
notes = open(os.path.join(R, 'docs/proto/drains/PIPE_COVERAGE_NOTES.md')).read().strip()
md = ['# How much of District 3 has mapped storm drains (first count 14 Dec 2026, updated 25 Dec 2026)', '', notes, '', '## Now', '',
      f"Roads in the model: {d3['road_km']} km in {d3['towns_in_graph']} towns (District 3 and the edges of its boxes). Towns with "
      f"at least half their road length near a mapped pipe: {d3['towns_half_mapped']}.", '',
      f"- Road length within 30 m of a mapped pipe: **{d3['near_pipe']:.1%}**",
      f"- Road length within 30 m of a mapped catch basin: **{d3['near_inlet']:.1%}**", '',
      'Bar for wiring pipes into the model (set before any pipe test): 50 % of District 3 road length near a pipe, and 50 % in '
      f"every held-out storm box. Met: **{'yes' if out['bar_met'] else 'no'}**.", '',
      '## Held-out storm boxes', '', '| box | road km | near pipe | near catch basin |', '| --- | --- | --- | --- |']
md += [f"| {b} | {v['road_km']} | {v['near_pipe']:.0%} | {v['near_inlet']:.0%} |" for b, v in out['boxes'].items()]
md += ['', '## Towns with drain data', '', '| town | road km | near pipe | near catch basin |', '| --- | --- | --- | --- |']
md += [f"| {t} | {v['road_km']} | {v['near_pipe']:.0%} | {v['near_inlet']:.0%} |" for t, v in out['towns'].items()]
md += ['', 'Made by `proto/pipes_coverage.py` from `data/drainage/*` (public town layers, provenance.json in each folder).', '']
open(os.path.join(R, 'docs/proto/drains/PIPE_COVERAGE.md'), 'w').write('\n'.join(md))
print(json.dumps(out['district3']), 'bar met:', out['bar_met'])
