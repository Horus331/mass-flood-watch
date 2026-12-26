"""The storm water of a fresh storm at the river gauges, with the present soil piece and with the wet share. Rule: rules/ground.md, "The same thing for the cold half only".
Runs in the folder with squares.pkl, soil20.npz.  python ground_fresh.py classes | <storm>"""
import json, os, pickle, sys, numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
from pathlib import Path
from scipy.signal import lfilter
from pyproj import Transformer; from rasterio.features import rasterize; from rasterio.transform import from_origin; from scipy.ndimage import uniform_filter; from shapely.geometry import shape; from shapely.ops import transform
from flood.pieces import ground as G
import flood
D = Path(flood.__path__[0]) / 'data'; W = os.environ.get('RAIN', '/home/user/work/rain'); SKIP = ('01172500 01173000 01173180 01095375 01111200 01123600 01123360 01125000 01125100 01165000 01098500 01110000 01095503').split(); OWN = '01094400 01094500 01095220 01095434 01097000 01097480 01109730 01163200 01174500 01175670'.split(); line = .000546 * 3.6
B = {k: v for k, v in json.loads((D / 'usgs_basins.json').read_text()).items() if k not in SKIP}
if sys.argv[1] == 'classes':
    z = np.load('soil20.npz'); X = z['box']; to = Transformer.from_crs(4326, 26986, always_xy=True).transform; imp = np.maximum(z['imp'], 0) / 100.; c = imp * np.minimum(1, .1 * np.sqrt(np.maximum(uniform_filter(imp, 25), 0) * 100)); grp = z['group']; out = {}
    for k, v in B.items():
        g = transform(to, shape(v['geometry'])).buffer(0); m = rasterize([(g, 1)], grp.shape, transform=from_origin(X[0], X[3], 20, 20), dtype='uint8') > 0; known = m & (grp >= 0) & np.isfinite(imp); share = known.sum() * 400 / g.area
        if share < .9: print('left out', k, v['name'][:30], round(share, 2)); continue
        cl = np.maximum(grp[known], 0); out[k] = dict(pav=float(c[known].mean()), F=(np.bincount(cl, 1 - c[known], 8) / known.sum()).tolist(), unknown=float((grp[m] <= 0).mean()))
    json.dump(out, open('gauge_classes.json', 'w')); P = pickle.load(open('squares.pkl', 'rb')); own = pickle.load(open('fitdata.pkl', 'rb'))[3]; [print(k, B[k]['name'][:32], round(v['pav'], 3), round(P['pav'][own.index(k)], 3) if k in own else 'new', 'soil unknown', round(v['unknown'], 2)) for k, v in out.items()]; sys.exit()
name = sys.argv[1]; C = json.load(open('gauge_classes.json')); P = pickle.load(open('squares.pkl', 'rb')); own = pickle.load(open('fitdata.pkl', 'rb'))[3]; f = np.load(D / f'usgs_{name}.npz'); n = int(f['n']); b = np.load(f'{W}/before/{name}.npz'); s = np.load(f'{W}/storms/{name}.npz'); lead = int(b['lead'])
use = [k for k in C if k in f.files and np.isfinite(f[k]).mean() >= .9 and np.isfinite(f[k][0])]; assert np.datetime64(str(s['t0']), 'h') - 1 == np.datetime64(str(f['t0']), 'h')
lat, lon = s['lat'], s['lon']; T = from_origin(lon[0] - .005, lat[-1] + .005, .01, .01); mean = {}
for v in ('rain', 'temp', 'sun'):
    a = b[v].astype(float); H = lead - 1 + n; a = np.concatenate([a, np.zeros((max(H - len(a), 0),) + a.shape[1:]) if v == 'rain' else np.repeat(a[-24:], 2, 0)])[:H]; mean[v] = np.stack([a[:, rasterize([(shape(B[k]['geometry']), 1)], (85, 115), transform=T, all_touched=True, dtype='uint8')[::-1] > 0].mean(1) for k in use], 1)
w, _ = G.snow(mean['rain'], mean['temp']); a, z = lead - 1, len(w); keep = np.array([P['keep'][own.index(k)] if k in OWN else np.median([P['keep'][own.index(o)] for o in OWN]) for k in use]); F_ = np.array([C[k]['F'] for k in use]); pav = G.paved_runoff(w) * np.array([C[k]['pav'] for k in use]); r = 25400 / np.array([{1: 30, 2: 55, 3: 70, 4: 77, 5: 55, 6: 66, 7: 74, 0: 70}[i] for i in range(8)]) - 254; km2 = np.array([B[k]['km2'] for k in use]); q = np.stack([f[k] for k in use], 1) / km2; r0 = float(np.nanmedian(q[0])) / .0085; cut = lambda x: np.maximum(x - x[0] - line * np.arange(len(x))[:, None], 0).sum(0)
riv = cut(pd.DataFrame(q).interpolate(limit_direction='both').to_numpy() * 3.6)


def model(m, sh, d, c):
    j, i = np.nonzero(F_ > 1e-4); o, _ = G.store(w[:, j], mean['temp'][:, j], mean['sun'][:, j], r[i] * m, shape=sh, drain=d); so = np.zeros(w.shape); v = min(c * r0, .5)
    for x, (u, y) in enumerate(zip(j, i)): so[:, u] += o[:, x] * F_[u, y]
    run = so + pav; run[a:] = (1 - v) * so[a:] + v * w[a:] * F_.sum(1) + pav[a:]; return cut(np.stack([lfilter([1 - k], [1, -k], run[:, u]) for u, k in enumerate(keep)], 1)[a:])


print('flow before the storm', round(r0, 2), 'times usual;', len(use), 'gauges'); M = {'now': model(1, .03, .1, 0), 'wet share': model(2, .01, .03, .04)}; t = pd.DataFrame(dict(name=[B[k]['name'][:34] for k in use], seen=[k in OWN for k in use], rain=mean['rain'][a:].sum(0), river=riv, **M), index=use); print(t.round(1).to_string())
for lab, k in (('all', np.ones(len(use), bool)), ('never used for the soil piece', ~t.seen.to_numpy())):
    for nme, m in M.items(): e = np.log((m + 1) / (riv + 1))[k]; print(lab, k.sum(), '|', nme, 'error', round(float(np.abs(e).mean()), 3), 'middle', round(float(np.exp(np.median(e))), 2), 'total', round(float((m * km2)[k].sum() / (riv * km2)[k].sum()), 2))
