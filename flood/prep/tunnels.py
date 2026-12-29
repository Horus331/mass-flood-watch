"""Brooks in tunnels and pipes as large as a brook, from the towns' own drainage maps (kept outside the repo) -> data/tunnels.npz: points every 5 m along them with the height of the floor and the width (rules/sealed.md, "Tunnels").
python -m flood.prep.tunnels <folder with one folder of map layers per town>. Needs the lidar tiles (FLOOD_TILES)."""
import glob, json, re, sys
from pathlib import Path
import numpy as np
from pyproj import Transformer
from scipy.spatial import cKDTree
from shapely.geometry import LineString
from shapely.ops import linemerge
from flood.pieces import terrain as T

SIZE = {'ashland': ('7_drainline', 'PipeSize'), 'fitchburg': ('120_*', 'diameterh'), 'gardner': ('0_drain_line', 'Diameter'), 'leominster': ('37_*', 'PipeSize'), 'littleton': ('6_*', 'Diameter'), 'marlborough': ('8_*', 'Diameter'), 'mendon': ('4_drain_line', 'PipeSize'), 'millbury': ('46_*', 'PIPESIZE_V'), 'northborough': ('4_*', 'PipeSize'), 'pepperell': ('6_*', 'Diameter'),
        'southborough': ('2_*', 'Size'), 'webster': ('5_*', 'PipeSize'), 'westford': ('6_*', 'Diameter'), 'worcester': ('8_*', 'Size_W'), 'hudson': ('5_*', 'SIZE_TYPE'), 'framingham': ('1_*', 'DIAMETER'), 'sturbridge': ('3_*', 'p_diameter'), 'grafton': ('4_*', 'diameter'), 'maynard': ('2_*', 'DIAMETER'), 'devens': ('17_*', 'DIAMETER')}
BROOK = {'worcester': '13_drainage_culverts'}      # layers that show brooks in tunnels as lines of their own
LEAST, COVER, STEP = 60, .6, 5.      # inches; m of ground over the tunnel; m
to = Transformer.from_crs(4326, T.CRS, always_xy=True)


def number(v): m = re.search(r'\d+(\.\d+)?', str(v or '')); x = float(m.group()) if m else 0.; return x if x <= 240 else 0.


def lines(f):
    for q in json.loads(Path(f).read_text())['features']:
        g = q['geometry']
        if not g: continue
        for l in [g['coordinates']] if g['type'] == 'LineString' else g['coordinates']:
            if len(l) > 1: yield np.stack(to.transform(*np.array(l, float)[:, :2].T), 1), q['properties']


def every(L): l = LineString(L); n = max(int(l.length / STEP), 1); return np.array([l.interpolate(i / n, normalized=True).coords[0] for i in range(n + 1)])


def ground(P, around=0):
    """Lidar height at the points; around: the lowest within so many metres."""
    x0, y0 = (P.min(0) - around - 20) // 2 * 2; w, h = ((P.max(0) - [x0, y0] + around + 20) // 2 + 1).astype(int); Z = T.mosaic(x0, y0, w, h); r, c = ((P - [x0, y0])[:, ::-1] // 2).astype(int).T
    if not around: return Z[r, c]
    k = int(around / 2); return np.array([np.nanmin(Z[max(a - k, 0):a + k + 1, max(b - k, 0):b + k + 1]) if np.isfinite(Z[max(a - k, 0):a + k + 1, max(b - k, 0):b + k + 1]).any() else np.nan for a, b in zip(r, c)])


def floor(P, H, ends):
    """Floor of the tunnel, never rising on its way down. ends: it starts and ends in the open, at the height the lidar sees there."""
    g = ground(P); g = np.where(np.isfinite(g), g, np.nanmedian(g)); f = g - COVER - H; e = ground(P[[0, -1]], 20); a, b = e if ends and np.isfinite(e).all() else (f[0], f[-1])
    turn = b > a; order = slice(None, None, -1) if turn else slice(None); f = f[order]; hi, lo = max(a, b), min(a, b)
    if ends: f = np.maximum(np.minimum(f, np.linspace(hi, lo, len(f)) - .3), lo - 1.)
    return np.minimum.accumulate(f)[order]


def main(folder):
    out = []; tell = {}
    for town, (layer, col) in SIZE.items():
        F = sorted(glob.glob(f'{folder}/{town}/{layer}.geojson'))
        if not F: continue
        big = [(L, number(p.get(col)), number(p.get('Size_H')) or number(p.get(col))) for L, p in lines(F[0]) if number(p.get(col)) >= LEAST]; km = 0.; done = None; near = []; B = [(every(L), w, h) for L, w, h in big]
        if town in BROOK and B:
            K = cKDTree(np.concatenate([b[0] for b in B])); W = np.concatenate([np.full(len(b[0]), b[1]) for b in B]); H = np.concatenate([np.full(len(b[0]), b[2]) for b in B])
            merged = linemerge([LineString(L) for L, _ in lines(f'{folder}/{town}/{BROOK[town]}.geojson')])
            for l in getattr(merged, 'geoms', [merged]):
                P = every(np.array(l.coords)); d, i = K.query(P); ok = d <= 40
                if ok.mean() < .2: continue      # no size known along it
                s = np.arange(len(P)); w, h = (np.interp(s, s[ok], v[i[ok]]) * .0254 for v in (W, H)); out.append((P, floor(P, h, True), w)); near.append(P); km += l.length / 1000
            done = cKDTree(np.concatenate(near)) if near else None
        rest = [b for b in B if done is None or np.median(done.query(b[0])[0]) > 40]
        if rest:
            K = cKDTree(np.concatenate([b[0] for b in rest])); W, H = (np.concatenate([np.full(len(b[0]), b[k]) for b in rest]) for k in (1, 2)); m = linemerge([LineString(b[0]) for b in rest]) if len(rest) > 1 else LineString(rest[0][0]); todo = []
            for l in getattr(m, 'geoms', [m]): P = every(np.array(l.coords)); k = K.query(P)[1]; todo.append((P, W[k] * .0254, H[k] * .0254)); km += l.length / 1000
            net, low = (np.concatenate(near), np.concatenate([o[1] for o in out[-len(near):]])) if near else (np.zeros((0, 2)), np.zeros(0))
            while todo:      # from the main tunnel outwards: a side tunnel falls towards the one it joins
                d = [min(np.hypot(*(net - t[0][e]).T).min(initial=9e9) for e in (0, -1)) for t in todo]; k = int(np.argmin(d)); P, w, h = todo.pop(k); f = floor(P, h, False)
                if d[k] <= 20:
                    e = 0 if np.hypot(*(net - P[0]).T).min() <= np.hypot(*(net - P[-1]).T).min() else -1; join = low[np.hypot(*(net - P[e]).T).argmin()]; g = ground(P); g = np.where(np.isfinite(g), g, np.nanmedian(g)); f = g - COVER - h; q = slice(None, None, -1) if e == 0 else slice(None); f = np.maximum(np.minimum.accumulate(f[q]), join)[q]
                out.append((P, f, w)); net, low = np.concatenate([net, P]), np.concatenate([low, f])
        tell[town] = round(km, 1)
    n = np.array([len(o[0]) for o in out]); np.savez_compressed(Path(__file__).parents[1] / 'data/tunnels.npz', n=n, xy=np.concatenate([o[0] for o in out]).astype('f8').round(1), floor=np.concatenate([o[1] for o in out]).astype('f4').round(2), width=np.concatenate([o[2] for o in out]).astype('f4').round(2)); print('km by town', tell, len(n), 'lines', n.sum(), 'points')


if __name__ == '__main__': main(sys.argv[1])
