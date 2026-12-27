"""Writes the one file the website reads (web/data/run.json) from a finished run.
python -m web.make <results folder> <storm> --name "11 September 2023 storm" [--trial "text shown on top"]"""
import argparse, collections, datetime as dt, glob, json
from pathlib import Path
import numpy as np
from shapely.geometry import MultiPolygon, Polygon, mapping, shape
from shapely.ops import unary_union
from flood import places, rank, score
from flood.checks.flow_score import by_road

A = argparse.ArgumentParser(); A.add_argument('folder'); A.add_argument('storm'); A.add_argument('--name', required=True); A.add_argument('--trial', default=''); A.add_argument('--list', help='write the whole order of the roads to this csv, to be scored after the storm'); a = A.parse_args(); W = Path(__file__).parent
g = json.loads((places.ROOT / 'docs/graph_segments.json').read_text()); name, town, geo = places.road_names(), g['props']['town'], g['geo']; z = np.load(places.ROOT / f'flood/data/storms/{a.storm}.npz'); S, cm, brook, done = {}, {}, {}, []
C = json.loads((places.ROOT / 'docs/network/crossings_d1.json').read_text()); stream = [r[C['columns'].index('stream')] for r in C['rows']]
for f in glob.glob(a.folder + '/0*.npz'):
    q = np.load(f)
    if f'{a.storm}_road' in q: done.append(Path(f).stem.split('_')[0])
S = by_road(a.folder)[a.storm]
for f in glob.glob(a.folder + '/points_*.npz'):      # how deep the water is, and where a brook runs over the road
    q = np.load(f)
    if a.storm not in q: continue
    m = np.zeros(q['road'].max(initial=0) + 1); np.maximum.at(m, q['road'], q[a.storm].astype(float)); [cm.__setitem__(int(r), max(cm.get(int(r), 0), m[r])) for r in np.unique(q['road'])]
    for c in q[f'{a.storm}_brooks'] if f'{a.storm}_brooks' in q else []:
        if c[5] > .15: n = stream[int(c[0])]; brook[int(c[6])] = n if isinstance(n, str) and n.lower() not in ('', 'unknown', 'unnamed', 'none') and not n.lower().startswith(('trib', 'first-order')) else 'The brook'
N = collections.Counter(town); T = sorted(t for t, n in N.items() if n >= 100 and t); K = collections.Counter(town[r] for r in S); no = [t for t in T if K[t] < .5 * N[t]]; R = rank.second(a.storm, S, sorted(S)); order = sorted(S, key=lambda r: -R[r]); flagged = [r for r in order[:round(score.SHARE * len(S))] if cm.get(r, 0) >= 15]      # the same 3 % that the tests count
if a.list: Path(a.list).write_text('road,rank_score,water,deepest_cm\n' + ''.join(f'{r},{R[r]:.4f},{S[r]:.1f},{cm.get(r, 0):.0f}\n' for r in order))
gap = unary_union([shape(places.place(p)[0]).buffer(0) for p in done]) if done else MultiPolygon(); every = unary_union([shape(b[0]).buffer(0) for b in places._basins().values()]).simplify(.001); gap = every.difference(gap).simplify(.001).buffer(0)
pieces = lambda r: geo[r] if isinstance(geo[r][0], list) else [geo[r]]; by = {}
for r in flagged:      # pieces of one street in one town are one line in the list, with the deepest water
    k = (town[r], name[r]) if name[r] else r
    if k in by: by[k]['geo'] += pieces(r); by[k]['cm'] = max(by[k]['cm'], round(cm[r]))
    else: by[k] = dict(id=r, name=name[r], town=town[r], cm=round(cm[r]), why=f'{brook[r]} is more than its culvert can carry' if r in brook else 'Water gathers on the road', geo=list(pieces(r)))
rows = list(by.values()); b = every.bounds
out = dict(made=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), trial=a.trial, storm=dict(name=a.name, start=str(np.datetime64(str(z['t0'])) + np.timedelta64(int(z['lead']), 'h')) + 'Z', hours=int(z['rain'].shape[0] - z['lead']), rain_mm=round(float(z['rain'].sum(0).mean() / 100))), towns=T, not_computed=no, bounds=[[b[0], b[1]], [b[2], b[3]]], gap=json.loads(json.dumps(mapping(gap), default=float)), roads=rows)
def short(o): return round(o, 4) if isinstance(o, float) else [short(x) for x in o] if isinstance(o, (list, tuple)) else {k: short(v) for k, v in o.items()} if isinstance(o, dict) else o
(W / 'data').mkdir(exist_ok=True); (W / 'data/run.json').write_text(json.dumps(short(out), separators=(',', ':'))); print(len(rows), 'streets,', len(flagged), 'road pieces flagged of', len(S), 'worked out;', len(no), 'towns not worked out;', round((W / 'data/run.json').stat().st_size / 1e3), 'kB')
