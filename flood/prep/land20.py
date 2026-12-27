"""Paved share and soil group of every 20 m square of all our river basins. -> flood/data/land20.npz
python -m flood.prep.land20 <folder of the MassGIS soils shapefile>
Paving: C-CAP 2016, 1 m (data/imp/ccap2016_h2_20m.npz, and flood/data/paving_east.npz and paving_north.npz beyond it). Soil: MassGIS SOILS_MUPOLYGON_TOP20. Outside Massachusetts both are unknown: paving 0, soil 0."""
import sys, numpy as np, pyogrio
from rasterio.features import rasterize
from rasterio.transform import from_origin

X0, Y0, X1, Y1 = 128000, 844000, 232000, 956000; ny, nx = (Y1 - Y0) // 20, (X1 - X0) // 20; paved = np.zeros((ny, nx), 'u1')      # row 0 = north here
for f in ('flood/data/paving_north.npz', 'flood/data/paving_east.npz', 'data/imp/ccap2016_h2_20m.npz'):
    z = np.load(f, allow_pickle=True); b = z['box']; r, c = int((Y1 - b[3]) // 20), int((b[0] - X0) // 20); q = z['imp']; paved[r:r + q.shape[0], c:c + q.shape[1]] = q; print(f, b, 'tiles that failed', len(__import__('json').loads(str(z['tiles_failed']))))
G = {'A': 1, 'B': 2, 'C': 3, 'D': 4, 'A/D': 5, 'B/D': 6, 'C/D': 7}; d = pyogrio.read_dataframe(sys.argv[1] + '/SOILS_MUPOLYGON_TOP20.shp', columns=['HYDROLGRP'], bbox=(X0, Y0, X1, Y1))
group = rasterize(((g, int(v)) for g, v in zip(d.geometry, d.HYDROLGRP.map(G).fillna(0)) if g is not None), (ny, nx), fill=0, transform=from_origin(X0, Y1, 20, 20), dtype='uint8')
new = dict(paved=np.clip(paved, 0, 100)[::-1], group=group[::-1], box=np.array([X0, Y0, X1, Y1], float))
try:
    o = np.load('flood/data/land20.npz'); b = o['box']; r, c = int((b[1] - Y0) // 20), int((b[0] - X0) // 20); w = slice(r, r + o['paved'].shape[0]), slice(c, c + o['paved'].shape[1]); print('against the map before, where both reach: paving differs in', int((new['paved'][w] != o['paved']).sum()), 'squares, soil in', int((new['group'][w] != o['group']).sum()))
except FileNotFoundError: pass
np.savez_compressed('flood/data/land20.npz', **new)
