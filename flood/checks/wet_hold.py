"""Does the model send storm water too early where more of the land is wet ground (soil groups A/D, B/D, C/D)? Runs that are there, no new one (rules/when.md, 1 January 2027, WET_HOLD1). python -m flood.checks.wet_hold [folder, gauges_stored]
For every gauge and storm: storm water the model has passed by hour 44 (or the last hour of the run) over what the river has, both above a base that falls by r an hour from the first hour on; then the rank correlation over the gauges with the share of wet ground."""
import json, sys
import numpy as np
from flood import core, places
from flood.checks.gauge_flow import whole
from flood.checks.gauges import measured

OUT = {'01173180', '01097000'}; D = core.HERE / 'data'


def wet_share(g):
    """-> share of the land above the gauge in the dual groups, and with no group known"""
    from rasterio.features import rasterize; from affine import Affine; from shapely.geometry import mapping, shape; from shapely.ops import transform; from pyproj import Transformer
    L = np.load(D / 'land20.npz'); x0, y0 = L['box'][:2]; f = Transformer.from_crs(4326, 26986, always_xy=True).transform; on = rasterize([(mapping(transform(f, shape(places.place(g)[0]))), 1)], L['group'].shape, transform=Affine(20, 0, x0, 0, 20, y0), dtype='uint8') > 0; s = L['group'][on]; return float(np.isin(s, (5, 6, 7)).mean()), float((s == 0).mean())


def rank(x): return np.argsort(np.argsort(x)).astype(float)


def main(folder='gauges_stored', hour=44, r=.01):
    R = {}; W = {}
    for f in sorted((core.HERE / 'results' / folder).glob('*.json')):
        g = f.name[:8]
        if g in OUT: continue
        for s, v in json.loads(f.read_text()).items():
            q = measured(g, s, 24 * (D / f'after/{s}.npz').exists()); m = np.asarray(v['flow'], float); z = np.load(D / f'storms/{s}.npz', allow_pickle=True); L = int(z['lead']); n = min(len(m), len(q)); q = whole(q[L:n]); m = m[L:n]
            if q is None or len(q) < 24: continue
            h = min(hour, len(q) - 1); t = np.arange(h + 1); base = lambda a: a / (1 + r * t); a, b = ((x[:h + 1] - base(x[0])).sum() for x in (m, q))
            if b > 0 and a > 0: R.setdefault(s, {})[g] = a / b
    G = sorted({g for v in R.values() for g in v}); W = {g: wet_share(g) for g in G}; print('wet ground:', {g: round(W[g][0], 2) for g in G}); C = []
    for s, v in sorted(R.items()):
        k = sorted(v)
        if len(k) < 8: print(s, len(k), 'gauges, too few'); continue
        c = [np.corrcoef(rank([v[g] for g in k]), rank([W[g][i] for g in k]))[0, 1] for i in (0, 1)]; C.append(c[0]); print(s, len(k), 'gauges, rank correlation with wet ground', round(c[0], 2), ', with unknown soil', round(c[1], 2), {g: round(v[g], 2) for g in k})
    print(f'{len(C)} storms: middle {np.median(C):.2f} (mark 0.5), positive in {sum(c > 0 for c in C)} (mark three quarters)')


if __name__ == '__main__': main(*sys.argv[1:2])
