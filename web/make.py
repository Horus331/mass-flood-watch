"""Writes the one file the website reads (web/data/run.json) from a finished run.
python -m web.make <results folder> <storm> --name "11 September 2023 storm" [--trial "text shown on top"]"""
import argparse, collections, datetime as dt, glob, json
from pathlib import Path
import numpy as np
from shapely.geometry import MultiPolygon, Polygon, mapping, shape
from shapely.ops import unary_union
from flood import places

A = argparse.ArgumentParser(); A.add_argument('folder'); A.add_argument('storm'); A.add_argument('--name', required=True); A.add_argument('--trial', default=''); A.add_argument('--value', default='value'); a = A.parse_args(); W = Path(__file__).parent
g = json.loads((places.ROOT / 'docs/graph_segments.json').read_text()); name, town, geo = g['props']['road'], g['props']['town'], g['geo']; z = np.load(places.ROOT / f'flood/data/storms/{a.storm}.npz'); cm, done = {}, []
for f in glob.glob(a.folder + '/0*.npz'):
    q = np.load(f)
    if f'{a.storm}_road' in q: done.append(Path(f).stem); [cm.__setitem__(int(r), 100 * float(d)) for r, d in zip(q[f'{a.storm}_road'], q[f'{a.storm}_{a.value}']) if np.isfinite(d)]
N = collections.Counter(town); T = sorted(t for t, n in N.items() if n >= 100 and t); K = collections.Counter(town[r] for r in cm); no = [t for t in T if K[t] < .5 * N[t]]; flagged = sorted((r for r in cm if cm[r] >= 15), key=lambda r: -cm[r])
gap = unary_union([shape(places.place(p)[0]).buffer(0) for p in done]) if done else MultiPolygon(); every = unary_union([shape(b[0]).buffer(0) for b in places._basins().values()]).simplify(.001); gap = every.difference(gap).simplify(.001).buffer(0)
pieces = lambda r: geo[r] if isinstance(geo[r][0], list) else [geo[r]]; by = {}
for r in flagged:      # pieces of one street in one town are one line in the list, with the deepest water
    k = (town[r], name[r]) if name[r] else r
    if k in by: by[k]['geo'] += pieces(r)
    else: by[k] = dict(id=r, name=name[r], town=town[r], cm=round(cm[r]), why='Water gathers on the road', geo=list(pieces(r)))
rows = list(by.values()); b = every.bounds
out = dict(made=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), trial=a.trial, storm=dict(name=a.name, start=str(np.datetime64(str(z['t0'])) + np.timedelta64(int(z['lead']), 'h')) + 'Z', hours=int(z['rain'].shape[0] - z['lead']), rain_mm=round(float(z['rain'].sum(0).mean() / 100))), towns=T, not_computed=no, bounds=[[b[0], b[1]], [b[2], b[3]]], gap=json.loads(json.dumps(mapping(gap), default=float)), roads=rows)
def short(o): return round(o, 4) if isinstance(o, float) else [short(x) for x in o] if isinstance(o, (list, tuple)) else {k: short(v) for k, v in o.items()} if isinstance(o, dict) else o
(W / 'data').mkdir(exist_ok=True); (W / 'data/run.json').write_text(json.dumps(short(out), separators=(',', ':'))); print(len(rows), 'streets,', len(flagged), 'road pieces flagged of', len(cm), 'worked out;', len(no), 'towns not worked out;', round((W / 'data/run.json').stat().st_size / 1e3), 'kB')
