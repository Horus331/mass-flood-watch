"""The street name of every road piece as the MassDOT Road Inventory has it: our road file keeps only 'Route 12' where the street is also called Main Street, and nothing for a quarter of the pieces.
Joined at the middle of the piece, 15 m. Runs on GitHub (rebuild_street_names.yml), because the MassDOT server is not reachable from everywhere. -> flood/data/street_names.json: {"names": [...], "of": [index per road, 0 = none]}"""
import json, sys
from pathlib import Path
import numpy as np
from pyproj import Transformer
from shapely.geometry import LineString, Point
from shapely.strtree import STRtree
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT / 'tools')); import road_attrs as A

u, F, page = A.find_layer(); assert F['name'], 'no street name field'; F = {'name': F['name']}; R = A.fetch(u, F, min(page, 2000)); to = Transformer.from_crs(4326, 26986, always_xy=True).transform; L, N = [], []
for a, parts in R:
    for p in parts:
        if len(p) > 1: q = np.array(p)[:, :2]; L.append(LineString(np.stack(to(q[:, 0], q[:, 1]), 1))); N.append(' '.join(str(a.get(F['name']) or '').split()).title())
tree = STRtree(L); G = json.loads((ROOT / 'docs/graph_segments.json').read_text()); of, names = [], ['']; at = {'': 0}
for g in G['geo']:
    a = max(([np.array(x, float).reshape(-1, 2).cumsum(0) / 1e5 for x in (g if isinstance(g[0], list) else [g])]), key=len); q = np.stack(to(a[:, 0], a[:, 1]), 1); m = LineString(q).interpolate(.5, normalized=True) if len(q) > 1 else Point(q[0])
    k = [(L[i].distance(m), i) for i in tree.query(m.buffer(15))]; k = [x for x in k if x[0] <= 15 and N[x[1]]]; n = N[min(k)[1]] if k else ''
    if n not in at: at[n] = len(names); names.append(n)
    of.append(at[n])
(ROOT / 'flood/data/street_names.json').write_text(json.dumps(dict(source=u, names=names, of=of), separators=(',', ':'))); print(len(of), 'roads', sum(x > 0 for x in of), 'with a name', len(names), 'names')
