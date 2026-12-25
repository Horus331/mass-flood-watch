"""Second build of the soil piece: every basin split into its 20 m squares, three ways to say how much a soil holds, model water measured the way river water is.
Rules: flood/rules/ground.md, "Second build". Runs in the folder with fitdata.pkl, soil20.npz, deep20.npz.  python ground_squares.py prep | run aws|group|depth | read"""
import json, pickle, sys, warnings, numpy as np, pandas as pd
from scipy.signal import lfilter
from flood.pieces import ground as G
warnings.filterwarnings('ignore', category=DeprecationWarning); DAMMED = ['01172500', '01173000', '01173180', '01095375']; ROOT = '/home/user/mass-flood-watch/'
CN = {1: 30, 2: 55, 3: 70, 4: 77, 5: 55, 6: 66, 7: 74, 0: 70}
W, E, b, g = pickle.load(open('fitdata.pkl', 'rb')); rain, temp, sun, wet = W[:4]; H, N = rain.shape; E = E.reset_index(drop=True); J = E.site.map({s: i for i, s in enumerate(g)}).to_numpy(); km2 = b.km2.to_numpy()
first, last = E.i0.to_numpy() - 1, np.minimum(np.maximum(E.i1.to_numpy(), E.e.to_numpy() + 25), H - 1)      # same hours for river and model


def classes():
    """Share of each basin that is connected paving, and share in each soil class, for the three ways."""
    from pyproj import Transformer; from rasterio.features import rasterize; from rasterio.transform import from_origin; from scipy.ndimage import uniform_filter; from shapely.geometry import shape; from shapely.ops import transform
    z = np.load('soil20.npz'); d = np.load('deep20.npz')['depth'].astype(float); B = z['box']; to = Transformer.from_crs(4326, 26986, always_xy=True).transform; geo = json.load(open(ROOT + 'flood/data/usgs_basins.json')); imp = np.maximum(z['imp'], 0) / 100.
    c = imp * np.minimum(1, .1 * np.sqrt(np.maximum(uniform_filter(imp, 25), 0) * 100)); grp = z['group']; unknown = grp <= 0; d[unknown] = 66
    way = dict(aws=(np.array([60, 90, 110, 130, 150, 175, 210, 260.]), np.maximum(z['aws'] * 10, 0)), group=(np.array([25400 / CN[i] - 254 for i in range(8)]), None), depth=(np.array([10, 60, 120, 165, 250, 500.]), np.maximum(d, 0) * 10 * .25)); out = {k: (v[0], np.zeros((N, len(v[0])))) for k, v in way.items()}; pav = np.zeros(N)
    for i, s in enumerate(g):
        m = (rasterize([(transform(to, shape(geo[s]['geometry'])).buffer(0), 1)], grp.shape, transform=from_origin(B[0], B[3], 20, 20), dtype='uint8') > 0) & (grp >= 0) & np.isfinite(imp); pav[i] = c[m].mean()
        for k, (r, v) in way.items(): cl = np.maximum(grp[m], 0) if v is None else np.abs(v[m][:, None] - r).argmin(1); out[k][1][i] = np.bincount(cl, 1 - c[m], len(r)) / m.sum()
    return pav, out


def river():
    """River water by the rising line, over the same hours; and each river's own drain-down share an hour."""
    sys.path.insert(0, '.'); import fit as X; T, S, M, Q, B = X.load(); Q = Q[:, [S.index(s) for s in g]].astype(float); quick = []; keep = [[] for _ in g]
    for a, z, j in zip(first, last, J):
        f = pd.Series(Q[a:z + 1, j]).interpolate(limit_direction='both').to_numpy(); q = np.maximum(f - f[0] - .000546 * km2[j] * np.arange(len(f)), 0); quick.append(q.sum() * 3.6 / km2[j]); p = q.argmax(); t = q[p:]; k = (t[:-1] > .2 * q.max()) & (t[1:] > 0) & (t[1:] < t[:-1])
        if q.max() > .02 * km2[j]: keep[j] += list(t[1:][k] / t[:-1][k])
    return np.array(quick), np.array([np.median(k) if len(k) > 20 else np.nan for k in keep])


def like(run, keep):
    """Model water through one store with the river's drain-down, then cut by the same line. mm"""
    out = np.zeros(len(E)); q = np.stack([lfilter([1 - k], [1, -k], run[:, j]) for j, k in enumerate(keep)], 1); line = .000546 * 3.6
    for i, (a, z, j) in enumerate(zip(first, last, J)): f = q[a:z + 1, j]; out[i] = np.maximum(f - f[0] - line * np.arange(len(f)), 0).sum()
    return out


def total(run): c = np.vstack([np.zeros(N), np.cumsum(run, 0)]); return c[last + 1, J] - c[first + 1, J]


def soil(way, mult, shape, drain):
    r, F = P['way'][way]; j, k = np.nonzero(F > 1e-4); s, _ = G.store(wet[:, j], temp[:, j], sun[:, j], r[k] * mult, shape=shape, drain=drain); o = np.zeros((H, N))
    for a, (x, y) in enumerate(zip(j, k)): o[:, x] += s[:, a] * F[x, y]
    return o


def read(m, k, name, river):
    q = np.log((m + 1) / (river + 1)); t = f'  {name:14s} n {k.sum():4d} error {np.abs(q[k]).mean():.3f} middle {np.exp(np.median(q[k])):.2f} total {m[k].sum() / river[k].sum():.2f} |'
    for c in (False, True):
        for h in (False, True): x = k & (E.cold == c).to_numpy() & (E.big == h).to_numpy(); t += f" {'cold' if c else 'warm'}{' 40+' if h else ' <40'} {np.exp(np.median(q[x])):.2f} (total {m[x].sum() / river[x].sum():.2f}, n {x.sum()})"
    return t


GRID = [(m, s, d) for m in (.5, 1, 2, 4) for s in (.03, .1, .3) for d in (.1, .3, .6, 1.2)]
ok = ~E.site.isin(DAMMED).to_numpy(); FIT = ok & E.fit.to_numpy(); LATE = ok & (E.year >= 2022).to_numpy(); NEW = ok & E.new_gauge.to_numpy()
if __name__ == '__main__':
    if sys.argv[1] == 'prep':
        pav, way = classes(); q, keep = river(); keep = np.where(np.isfinite(keep), keep, np.nanmedian(keep)); pickle.dump(dict(pav=pav, way=way, river=q, keep=keep), open('squares.pkl', 'wb')); print(pd.DataFrame(dict(site=g, km2=km2, paved=pav, was=b.eia.to_numpy(), keep=keep)).round(3).to_string()); print({k: v[1].mean(0).round(2) for k, v in way.items()}); print('river mean mm, old window', E.quick.mean().round(2), 'new', q.mean().round(2), 'zero', (q == 0).mean().round(2))
    P = pickle.load(open('squares.pkl', 'rb')); err = lambda m, k: np.abs(np.log((m[k] + 1) / (P['river'][k] + 1))).mean()
    if sys.argv[1] == 'run':
        pv = G.paved_runoff(wet) * P['pav']; R = []
        for p in GRID: r = pv + soil(sys.argv[2], *p); R.append((p, total(r).astype('f4'), like(r, P['keep']).astype('f4')))
        pickle.dump(R, open(f'sq_{sys.argv[2]}.pkl', 'wb')); print('done', sys.argv[2])
    if sys.argv[1] == 'read':
        for w in ('aws', 'group', 'depth'):
            R = sorted(pickle.load(open(f'sq_{w}.pkl', 'rb')), key=lambda x: err(x[2], FIT)); print(w, 'best', R[0][0], 'next', [(x[0], round(float(err(x[2], FIT)), 3)) for x in R[1:4]])
            for m, n in ((R[0][2], 'like for like'), (R[0][1], 'strict')):
                print(n); [print(read(m, k, t, P['river'])) for k, t in ((FIT, 'fitted'), (LATE, 'later years'), (NEW, 'never fitted'))]
