"""Hourly AORC rain (NOAA open data, 1 km) per District 3 town, 2015 to 2025: mean over the town's cells and wettest cell. -> docs/proto/datacol/rain3/aorc_<year>.npz"""
import sys, json, numpy as np
sys.path[:0] = ['proto', 'proto/datacol']
import s3fs, zarr
from shapely.geometry import Polygon, Point
from flood_sources_log import towns
y = int(sys.argv[1]); T = {n: [Polygon(r) for r in R if len(r) > 3] for n, R in towns().items()}
z = zarr.open_consolidated(s3fs.S3Map(f'noaa-nws-aorc-v1-1-1km/{y}.zarr', s3=s3fs.S3FileSystem(anon=True, config_kwargs=dict(max_pool_connections=40))), mode='r')
la, lo = z['latitude'][:], z['longitude'][:]; i, j = np.searchsorted(la, [41.95, 42.8]), np.searchsorted(lo, [-72.35, -71.2]); q = z['APCP_surface']; C = []; names = []
LA, LO = la[i[0]:i[1]], lo[j[0]:j[1]]
for n, P in T.items():
    b = [min(p.bounds[0] for p in P), min(p.bounds[1] for p in P), max(p.bounds[2] for p in P), max(p.bounds[3] for p in P)]
    c = [(a, o) for a, x in enumerate(LA) if b[1] - .01 < x < b[3] + .01 for o, w in enumerate(LO) if b[0] - .01 < w < b[2] + .01 and sum(p.contains(Point(w, x)) for p in P) % 2]
    names.append(n); C.append(c)
print(y, len(names), 'towns, cells', min(map(len, C)), max(map(len, C)), q.shape, q.chunks, dict(q.attrs).get('units'))
x = q[:, i[0]:i[1], j[0]:j[1]].astype('f4'); x[x < -3e4] = 0; x = x * float(q.attrs.get('scale_factor', 1)) + float(q.attrs.get('add_offset', 0)); x = np.maximum(x, 0)
m = np.stack([x[:, [a for a, _ in c], [o for _, o in c]].mean(1) for c in C], 1); w = np.stack([x[:, [a for a, _ in c], [o for _, o in c]].max(1) for c in C], 1)
import os; os.makedirs('docs/proto/datacol/rain3', exist_ok=True)
np.savez_compressed(f'docs/proto/datacol/rain3/aorc_{y}.npz', mean=np.round(m * 100).astype('u2'), most=np.round(w * 100).astype('u2'), towns=np.array(names), t0=f'{y}-01-01T00')
print('year total mm', m.sum(0).mean().round(), 'wettest hour', w.max().round(1))
