"""Do wetlands and open water as their own soil class help? Rule: flood/rules/ground.md, "Wetlands shed first". Runs beside ground_squares.py, with wet20.npz."""
import json, pickle, numpy as np
import ground_squares as S
from flood.pieces import ground as G
from pyproj import Transformer; from rasterio.features import rasterize; from rasterio.transform import from_origin; from scipy.ndimage import uniform_filter; from shapely.geometry import shape; from shapely.ops import transform
P = pickle.load(open('squares.pkl', 'rb')); E = S.E; river = P['river']; z = np.load('soil20.npz'); wet = np.load('wet20.npz')['wet'] > 0; B = z['box']; to = Transformer.from_crs(4326, 26986, always_xy=True).transform; geo = json.load(open(S.ROOT + 'flood/data/usgs_basins.json')); imp = np.maximum(z['imp'], 0) / 100.
c = imp * np.minimum(1, .1 * np.sqrt(np.maximum(uniform_filter(imp, 25), 0) * 100)); F = np.zeros((S.N, 9))
for i, s in enumerate(S.g):
    m = (rasterize([(transform(to, shape(geo[s]['geometry'])).buffer(0), 1)], imp.shape, transform=from_origin(B[0], B[3], 20, 20), dtype='uint8') > 0) & (z['group'] >= 0) & np.isfinite(imp); F[i] = np.bincount(np.where(wet[m], 8, np.maximum(z['group'][m], 0)), 1 - c[m], 9) / m.sum()
print('wet share by river', dict(zip(S.g, F[:, 8].round(2)))); pv = G.paved_runoff(S.wet) * P['pav']; err = lambda m, k: np.abs(np.log((m[k] + 1) / (river[k] + 1))).mean(); hid = S.LATE | S.NEW; r0 = P['way']['group'][0]; M = {}
base = [x for x in pickle.load(open('sq_group.pkl', 'rb')) if x[0] == (1, .03, .1)][0][2]; M[None] = base; parts = []
for k in range(8): j = np.nonzero(F[:, k] > 1e-4)[0]; o = G.store(S.wet[:, j], S.temp[:, j], S.sun[:, j], np.full(len(j), r0[k]), shape=.03, drain=.1)[0]; pv[:, j] += o * F[j, k]
aug = [(s, ((E.site == s) & (E.day == '2021-08-19')).to_numpy()) for s in ('01175670', '01095220')]
for room in (None, 5, 15, 30, 60):
    if room: M[room] = S.like(pv + G.store(S.wet, S.temp, S.sun, np.full(S.N, float(room)), shape=.03, drain=.1)[0] * F[:, 8], P['keep'])
    m = M[room]; print(room, 'fitted %.4f' % err(m, S.FIT), 'later and never fitted %.4f' % err(m, hid), 'Aug 2021', [(s, round(float(m[q][0]), 1), 'of', round(float(river[q][0]), 1)) for s, q in aug], flush=True)
a = min(M, key=lambda a: err(M[a], S.FIT)); print('best', a); [print(S.read(M[a], q, n, river)) for q, n in ((S.FIT, 'fitted'), (S.LATE, 'later years'), (S.NEW, 'never fitted'))]
