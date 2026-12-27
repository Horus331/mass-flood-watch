"""Roads with no mapped, sized pipe near them carry what the design standards of their time ask, by how much is paved around (rules/drains.md): 213, 148 or 88 mm/h below 10, up to 30 and above 30 per cent within 250 m.
Writes these again in flood/data/road_drains.csv from flood/data/land20.npz, so that both stop at the same line. Mapped roads are not touched. python -m flood.prep.drains_standard"""
import csv, json, numpy as np
from pyproj import Transformer
from scipy.ndimage import uniform_filter
from shapely.geometry import LineString

L = np.load('flood/data/land20.npz'); B = L['box']; near = uniform_filter(L['paved'].astype('f4') / 100, 25); to = Transformer.from_crs(4326, 26986, always_xy=True); R = list(csv.DictReader(open('flood/data/road_drains.csv'))); G = json.load(open('docs/graph_segments.json'))['geo']; n = [0, 0, 0]
for r in R:
    s = G[int(r['road'])]; q = []
    for p in (s if isinstance(s[0], list) else [s]):
        a = np.array(p); X, Y = to.transform(np.cumsum(a[0::2]) / 1e5, np.cumsum(a[1::2]) / 1e5)
        if len(X) < 2: q.append((X[0], Y[0])); continue
        l = LineString(np.c_[X, Y]); q += [l.interpolate(t).coords[0] for t in np.arange(0, l.length + 1, 10)]
    x, y = np.array(q).mean(0); c, w = int((x - B[0]) // 20), int((y - B[1]) // 20); n[0] += 1
    if not (0 <= w < near.shape[0] and 0 <= c < near.shape[1]): n[2] += 1; continue      # one road of our file lies far outside
    v = float(near[w, c]); was = r['pipe_mm_h'], r['source']; r['paved'] = round(v, 3)
    if r['source'] == 'standard': r['pipe_mm_h'] = [213, 148, 88][int(np.digitize(v, [.1, .3]))]; n[1] += str(r['pipe_mm_h']) != was[0]
print('roads', n[0], 'changed', n[1], 'outside the map', n[2])
with open('flood/data/road_drains.csv', 'w', newline='') as f: w = csv.DictWriter(f, ['road', 'pipe_mm_h', 'source', 'paved'], lineterminator='\n'); w.writeheader(); w.writerows(R)
