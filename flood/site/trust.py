"""Which water on a road the page believes (rules/closed.md). Rule 1: a point that the model puts under 15 cm or more in ordinary rain is not believed in a storm. Rule 2: away from rivers and lakes a street is open again 6 hours after the last hour with 1 mm of rain or more at that place.
python -m flood.site.trust <folder with p_*.bin> <storm> <hours folder of the ordinary rain> <corner x> <corner y>: the closed pieces of the street views cut again by both rules"""
import functools, json, sys
from pathlib import Path
import numpy as np
from flood import core, places
from flood.site import heights, pack

WET, AFTER, SMALL, SIDE = 15, 6, 1., 100.      # cm in ordinary rain; hours after the last hour with SMALL mm; metres from a river or lake that rule 2 leaves alone


@functools.lru_cache(2)
def usual(folder):
    """-> {road point: deepest cm in ordinary rain}, {basin: [square] deepest cm of the town run}"""
    from flood.site.storm import near
    pts, deep = {}, {}
    for f in sorted(Path(folder).glob('hours_*.npz')):
        z = np.load(f); b = f.stem.split('_')[1]; R, P, cm, _ = heights.again(z, b); deep[b] = z['depth'].max(0)
        for k, v in zip(near(R, P), cm.max(0).tolist()): pts[k] = max(pts.get(k, 0), v)
    return pts, deep


@functools.lru_cache(1)
def _wild():
    import shapely; from flood.site import base
    _, dec = base.towns(); W = json.loads((places.ROOT / 'docs/water.json').read_text()); G = [shapely.LineString(q) for r in W['rivers'] if len(q := dec(r, 1)) > 1] + [g if g.is_valid else g.buffer(0) for r in W['lakes'] + W['areas'] if len(q := dec(r, 0)) > 3 for g in [shapely.Polygon(q)]]; return shapely.STRtree(G)


def by_river(P):
    import shapely
    on = np.zeros(len(P), bool)
    if len(P): on[_wild().query(shapely.points(P), predicate='dwithin', distance=SIDE)[0]] = True
    return on


def last_hour(storm, P):
    """[point] the last hour of the storm, counted as in the hours file (0 is the quiet hour), in which water on a street away from rivers is still believed; a very large number beside rivers"""
    from pyproj import Transformer
    z = np.load(core.HERE / f'data/storms/{storm}.npz'); lo, la = Transformer.from_crs(6348, 4326, always_xy=True).transform(*np.asarray(P, float).T); i = np.abs(z['lat'][None] - la[:, None]).argmin(1); j = np.abs(z['lon'][None] - lo[:, None]).argmin(1); wet = z['rain'][:, i, j] >= SMALL * 100; last = np.where(wet.any(0), len(wet) - wet[::-1].argmax(0), 0); return np.where(by_river(P), 10 ** 6, last + AFTER)


def believe(storm, folder, R, P, cm):
    """-> cm with the hours of rule 2 cut off, [point] True where rule 1 does not believe the water"""
    from flood.site.storm import near
    U = usual(str(folder))[0]; no = np.array([U.get(k, 0) >= WET for k in near(R, P)], bool); T = last_hour(storm, P); return np.where(np.arange(len(cm))[:, None] <= T[None], cm, 0), no


def recut(path, storm, folder, corner):
    """One street view: its pieces by both rules, and the depth that is told of a road"""
    from flood.site import base; from flood.site.storm import near, runs
    q = pack.read(path); n = q['span_n'].astype(int)
    if not len(n): return 0, 0
    P = np.concatenate([np.cumsum(a, 0) for a in np.split(q['span_xy'].astype(float), np.cumsum(n)[:-1])]) / 10 + corner; R = np.repeat(q['span_road'], n); U = usual(str(folder))[0]; no = np.array([U.get(k, 0) >= WET for k in near(R, P)], bool); T = last_hour(storm, P) * 60; at = np.cumsum(np.r_[0, n]); out = []; cm = np.zeros((len(n), len(q['minute'])), int)
    foot = base.paths()
    for k, h, a, b, kind, deep in q['piece'].astype(int).tolist():
        if int(q['span_road'][k]) in foot: continue
        s = np.s_[at[k] + a:at[k] + b + 1]; live = q['minute'][h] <= T[s]
        for new, on in ((kind, live & ~no[s]), *(((3, live & no[s]),) if kind == 2 else ())):
            for u, v in runs(on):
                if v - u >= 3: out.append((k, h, a + u, a + v - 1, new, deep)); cm[k, h] = max(cm[k, h], deep if new < 3 else 0)
    was = int((q['piece'][:, 4] == 2).sum()); q['piece'] = np.array(out, 'i2').reshape(-1, 6); q['span_cm'] = pack.steps(cm.astype('u2'), 1); pack.write(path, **q); return was, int((q['piece'][:, 4] == 2).sum())


if __name__ == '__main__':
    d, storm, folder, x, y = sys.argv[1:]; t = np.array([recut(f, storm, folder, (float(x), float(y))) for f in sorted(Path(d).glob('p_*.bin'))]); print('street views', len(t), 'closed pieces', t.sum(0))
