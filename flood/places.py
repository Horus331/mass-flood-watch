"""Where the model runs: small river basins (HUC12) and the roads in them."""
import functools, json, os, numpy as np
from pathlib import Path
from .pieces import terrain as T

ROOT = Path(__file__).resolve().parents[1]


@functools.lru_cache(1)
def _roads():
    g = json.loads((ROOT / 'docs/graph_segments.json').read_text())['geo']; return [s if isinstance(s[0], list) else [s] for s in g]


@functools.lru_cache(1)
def _basins():
    """{basin: (outline, its roads)}. A road belongs to the basin that holds its middle point."""
    from shapely import STRtree, points; from shapely.geometry import shape
    F = json.loads((ROOT / 'docs/network/basins/wbd_hu12_d3.geojson').read_text())['features']; m = []
    for s in _roads(): a = np.array(s[0]); X, Y = np.cumsum(a[0::2]) / 1e5, np.cumsum(a[1::2]) / 1e5; m.append((X[len(X) // 2], Y[len(Y) // 2]))
    i, b = STRtree([shape(f['geometry']).buffer(0) for f in F]).query(points(np.array(m)), predicate='within'); return {F[n]['properties']['huc']: (F[n]['geometry'], i[b == n]) for n in np.unique(b)}


ROOM = 250      # m of ground kept around the land above a gauge, so that the real ridge lies inside: a rim that cuts across a slope lets water out that belongs to the river


@functools.lru_cache(None)
def gauge_land(name):
    """The land above a river gauge: the full outline where we have it, with ROOM around it."""
    from shapely.geometry import mapping, shape; from shapely.ops import transform; from pyproj import Transformer
    f = ROOT / 'flood/data/gauge_outlines.json'; J = json.loads(f.read_text()) if f.exists() else {}; g = J.get(name) or json.loads((ROOT / 'flood/data/usgs_basins.json').read_text())[name]['geometry']
    to, back = (Transformer.from_crs(a, b, always_xy=True).transform for a, b in ((4326, T.CRS), (T.CRS, 4326))); return mapping(transform(back, transform(to, shape(g)).buffer(ROOM).simplify(2)))


_JOINED = {}      # {last basin: all basins that are computed as one with it, itself included}


def join(groups):
    """Basins to be computed as one piece of land, under the name of the last of them. A border between two basins often runs along a river: computed apart, the river falls out of its basin there (rules/when.md, 1 January 2027). groups: [[basin, basin, ...]], the last one gives the name; [] takes all apart again."""
    _JOINED.clear(); _JOINED.update({g[-1]: list(g) for g in groups}); km2.cache_clear()


def _whole(name): return next((k for k, g in _JOINED.items() if name in g), name)


def place(name):
    """(outline, roads) of a basin; one with no road of ours has an empty list. The number of a river gauge (8 digits) gives all the land above it, without roads."""
    if len(name) == 8: return gauge_land(name), np.array([], int)
    if name in _JOINED:
        from shapely.geometry import Polygon, mapping, shape; from shapely.ops import unary_union
        P = [_place(n) for n in _JOINED[name]]; g = unary_union([shape(a).buffer(1e-6) for a, _ in P]); g = Polygon(g.exterior) if g.geom_type == 'Polygon' else g; return mapping(g), np.unique(np.concatenate([r for _, r in P])).astype(int)
    return _place(name)


def _place(name):
    if name in _basins(): return _basins()[name]
    F = json.loads((ROOT / 'docs/network/basins/wbd_hu12_d3.geojson').read_text())['features']; return next(f['geometry'] for f in F if f['properties']['huc'] == name), np.array([], int)


@functools.lru_cache(1)
def _reach():
    """{basin: every road with a point in it}. One road in twenty crosses a basin edge."""
    from shapely import STRtree, linestrings; from shapely.geometry import shape
    F = json.loads((ROOT / 'docs/network/basins/wbd_hu12_d3.geojson').read_text())['features']; L, n = [], []
    for s, parts in enumerate(_roads()):
        for p in parts:
            a = np.array(p); q = np.c_[np.cumsum(a[0::2]), np.cumsum(a[1::2])] / 1e5
            if len(q) > 1: L.append(linestrings(q)); n.append(s)
    i, b = STRtree([shape(f['geometry']).buffer(0) for f in F]).query(np.array(L), predicate='intersects'); n = np.array(n); return {F[k]['properties']['huc']: np.unique(n[i[b == k]]) for k in np.unique(b)}


def touching(name):
    """Roads with any part in this basin."""
    return np.unique(np.concatenate([_reach().get(n, np.array([], int)) for n in _JOINED.get(name, [name])])).astype(int) if len(name) != 8 else np.array([], int)


@functools.lru_cache(1)
def _down(): return {f['properties']['huc']: f['properties']['tohuc'] for f in json.loads((ROOT / 'docs/network/basins/wbd_hu12_d3.geojson').read_text())['features']}


def above(name):
    """The basins that drain straight into this one."""
    own = _JOINED.get(name, [name]); return sorted({_whole(a) for a, b in _down().items() if b in own and a not in own})


def order(wanted):
    """These basins and every one above them, each after all that drain into it."""
    out = []
    def add(n):
        for a in above(n): add(a)
        if n not in out: out.append(n)
    for n in sorted({_whole(n) for n in wanted}): add(n)
    return out


@functools.lru_cache(None)
def km2(name):
    """Land that drains through the end of this basin: its own and all above it."""
    from shapely.geometry import shape; from shapely.ops import transform; from pyproj import Transformer
    f = Transformer.from_crs(4326, T.CRS, always_xy=True).transform; return sum(transform(f, shape(place(n)[0])).area for n in order([name])) / 1e6


def names(): return sorted(_basins())


def road_points(ids):
    """A point every 2 m along each road -> road number, x and y (UTM 19N)"""
    from pyproj import Transformer; from shapely.geometry import LineString
    f = Transformer.from_crs(4326, T.CRS, always_xy=True).transform; R, P = [], []
    for s in ids:
        for p in _roads()[s]:
            a = np.array(p); X, Y = f(np.cumsum(a[0::2]) / 1e5, np.cumsum(a[1::2]) / 1e5)
            if len(X) < 2: continue
            l = LineString(np.c_[X, Y]); q = [l.interpolate(t).coords[0] for t in np.arange(0, l.length + 1, 2)]; P += q; R += [s] * len(q)
    return np.array(R, int), np.array(P).reshape(-1, 2)


def road_names():
    """What people call every road: 'Main Street (Route 12)', or the street name of the state's road inventory where our road file has none."""
    ours = json.loads((ROOT / 'docs/graph_segments.json').read_text())['props']['road']; d = json.loads((ROOT / 'flood/data/street_names.json').read_text()); out = []
    for r, i in zip(ours, d['of']):
        n = d['names'][i]; n = '' if n.lower().startswith('ramp') else n; number = r.startswith(('Route ', 'I-', 'US ')); out.append(f'{n} ({r})' if number and n and r.lower() not in n.lower() else r or n)
    return out


if os.environ.get('FLOOD_JOIN'): join(json.loads((ROOT / f"flood/experiments/{os.environ['FLOOD_JOIN']}.json").read_text()).get('join', []))      # the name of a run's list: whoever reads its files knows its joined basins too (rebuild_site_pack.yml)
