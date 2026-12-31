"""Groundsource (Google, CC BY 4.0, doi 10.5281/zenodo.18647054): dated flood places read from news. District 3 rows only are kept."""
import os, sys, json, requests, hashlib; sys.path.insert(0, os.path.dirname(__file__)); import web
OUT = 'docs/proto/datacol/groundsource'; os.makedirs(OUT, exist_ok=True)
V = sys.argv[1] if len(sys.argv) > 1 else 'v1'; u = {'v1': 'https://zenodo.org/records/18647054/files/groundsource_2026.parquet?download=1', 'v2': 'https://zenodo.org/records/24553440/files/groundsource.parquet?download=1'}[V]
r = web.get(u, stream=True, timeout=300)
if isinstance(r, str): raise SystemExit(r)
h = hashlib.md5()
with open('/tmp/gs.parquet', 'wb') as f:
    for b in r.iter_content(1 << 20): f.write(b); h.update(b)
print('md5', h.hexdigest(), 'expected', dict(v1='cd1b5de6508f7aad8e1d1d0dd4cecea6', v2='abd508a8a061b2947a8754c1bde613f4')[V])
import pyarrow.parquet as pq, shapely, numpy as np, pandas as pd
P = pq.ParquetFile('/tmp/gs.parquet'); print(P.schema_arrow, P.metadata.num_rows); keep = []
for g in range(P.metadata.num_row_groups):
    d = P.read_row_group(g).to_pandas(); c = 'geometry' if 'geometry' in d else next(x for x in d if 'geo' in x.lower()); s = d[c]
    G = shapely.from_wkb(s.values) if isinstance(s.iloc[0], (bytes, bytearray)) else shapely.from_wkt(s.astype(str).values)
    b = shapely.bounds(G); m = (b[:, 2] > -72.35) & (b[:, 0] < -71.15) & (b[:, 3] > 41.95) & (b[:, 1] < 42.82) & (b[:, 2] - b[:, 0] < 1.5)
    if m.any(): k = d[m].copy(); k['wkt'] = [shapely.to_wkt(shapely.simplify(x, 0.0005), rounding_precision=5)[:4000] for x in G[m]]; ce = shapely.centroid(G[m]); k['lon'] = shapely.get_x(ce); k['lat'] = shapely.get_y(ce); keep.append(k.drop(columns=[c]))
K = pd.concat(keep); K.to_csv(f'{OUT}/groundsource_d3_{V}.csv.gz', index=False); print(len(K)); print(K.describe(include='all').to_string()[:3000]); print(K.drop(columns='wkt').sort_values('area_km2').head(60).to_string())
print((K.area_km2 < 1).sum(), (K.area_km2 < 5).sum(), 'by year', K.start_date.astype(str).str[:4].value_counts().sort_index().to_dict())
