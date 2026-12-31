"""Flat ground is not always water. A pond that the laser saw stays on the page only if the state's map has a lake there, or if no street runs through it and no house stands in it. A leveled building site in Worcester was drawn as a lake (31 Dec 2026).
python -m flood.site.ponds: puts it right in the packed land blocks (page/data/map/b_*.bin)."""
import json, sys
from pathlib import Path
import numpy as np
from flood import core, places
from flood.site import base, pack

SIDE = 2252


def true_ponds(pond, street, house, lake, ways=.02):
    """[cell] the ponds that stay. street, house, lake: the same grid. A pond keeps its place where a fifth of it lies in a lake of the map, or where streets cover less than `ways` of it and no house stands in it"""
    from scipy.ndimage import label
    L, n = label(pond, np.ones((3, 3)))
    if not n: return pond
    f = lambda m: np.bincount(L[m & pond], minlength=n + 1); a = np.maximum(np.bincount(L.ravel(), minlength=n + 1), 1); keep = (f(lake) / a >= .2) | ((f(street) / a < ways) & (f(house) / a < .01)); keep[0] = False; return keep[L]


def main(d=core.HERE / 'site/page/data/map'):
    from rasterio.features import rasterize; from shapely.geometry import LineString, Polygon; import shapely
    _, dec = base.towns(); W = json.loads((places.ROOT / 'docs/water.json').read_text()); lakes = [g if g.is_valid else g.buffer(0) for r in W['lakes'] + W['areas'] if len(q := dec(r, 0)) > 3 for g in [Polygon(q)]]; T = shapely.STRtree(lakes); gone = 0
    from affine import Affine
    for f in sorted(Path(d).glob('b_*.bin')):
        B = pack.read(f); i, j = map(int, f.stem.split('_')[1:]); x0, y0 = i * 9000 - 4, j * 9000 - 4; A = Affine(4, 0, x0, 0, 4, y0); p = np.unpackbits(B['pond'])[:SIDE * SIDE].reshape(SIDE, SIDE) > 0; burn = lambda G: rasterize(G, (SIDE, SIDE), transform=A, dtype='u1') > 0 if G else np.zeros((SIDE, SIDE), bool)
        def chains(n, xy): at = np.cumsum(np.r_[0, n.astype(int)]); return [np.cumsum(xy[a:b].astype(float), 0) / 10 + [i * 9000, j * 9000] for a, b in zip(at, at[1:])]
        road = burn([LineString(q).buffer(3) for q in chains(B['road_n'], B['road_xy']) if len(q) > 1]); at = np.cumsum(np.r_[0, B['house_n'].astype(int)]); first = np.cumsum(B['house_xy'][at[:-1]].astype(float), 0); H = []
        for k, (a, b) in enumerate(zip(at, at[1:])):
            q = np.concatenate([[first[k]], first[k] + np.cumsum(B['house_xy'][a + 1:b].astype(float), 0)]) / 10 + [i * 9000, j * 9000]
            if len(q) > 3: H.append(Polygon(q))
        t = true_ponds(p, road, burn(H), burn([lakes[k] for k in T.query(shapely.box(x0, y0, x0 + SIDE * 4, y0 + SIDE * 4), predicate='intersects')])); n = int((p & ~t).sum()); gone += n * 16
        if n: B['pond'] = np.packbits(t); pack.write(f, **B)
        print(f.stem, 'pond cells', int(p.sum()), 'taken out', n, flush=True)
    print('taken out in all', round(gone / 1e4), 'ha')


if __name__ == '__main__': main(*sys.argv[1:])
