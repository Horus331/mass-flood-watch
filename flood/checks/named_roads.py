"""Roads that the weather service says go under at a level the river reached on 28 to 31 December 2026 (rules/when.md, "The slow rivers"): are they wet in the model, and how often is another road as close to the same river? python -m flood.checks.named_roads"""
import json, re
import numpy as np
from flood import core, places
from flood.site import base, pack

NAMED = (('Causeway Street', 'Medfield', r'^causeway st'), ('Route 109 at the line', 'Medfield', r'^(main st|west main|.*109)'), ('Route 109 at the line', 'Millis', r'^(main st|.*109)'), ('Shaw Street', 'Medway', r'^shaw st'), ('Charles River Road', 'Medway', r'^charles river'), ('River Street', 'Natick', r'^river st'), ('Shore Drive', 'Wayland', r'^shore (dr|r)'), ('Pelham Island Road', 'Wayland', r'^pelham isl'), ('River Road', 'Wayland', r'^river r'), ('Route 20 at Route 27', 'Wayland', r'^(boston post|.*route 20)'))


def main():
    from scipy.spatial import cKDTree; from shapely.geometry import LineString, Point, Polygon; from shapely import STRtree
    T, dec = base.towns(); W = json.loads((places.ROOT / 'docs/water.json').read_text()); Q = np.concatenate([np.array([LineString(a).interpolate(t).coords[0] for t in np.arange(0, LineString(a).length, 10)]) for r in W['rivers'] if re.match('(charles|sudbury) r', (W['river_names'][r[0]] or '').lower()) for a in [dec(r, 1)] if len(a) > 1]); print(len(Q), 'points on the Charles and the Sudbury')
    N = [n or '' for n in places.road_names()]; R, P = places.road_points(range(len(N))); t = [q for q in T if q['n'] in {n[1] for n in NAMED} | {'Framingham', 'Sherborn', 'Franklin', 'Bellingham', 'Sudbury'}]; inside = np.zeros(len(P), bool); own = np.full(len(P), '', object)
    for q in t:
        for p in q['p']:
            g = Polygon(p[0]); import shapely; shapely.prepare(g); k = shapely.contains_xy(g, P[:, 0], P[:, 1]); own[k] = q['n']
    k = own != ''; D = np.full(len(P), 1e9); D[k] = cKDTree(Q).query(P[k])[0]; near = {}
    for r, d, w in zip(R[k].tolist(), D[k].tolist(), own[k].tolist()):
        if r not in near or d < near[r][0]: near[r] = (d, w)
    foot = base.paths(); near = {r: v for r, v in near.items() if r not in foot}; named = {r: i for r, (d, w) in near.items() for i, (_, town, pat) in enumerate(NAMED) if w == town and re.search(pat, N[r].lower())}; out = {}
    for v in ('dec28_stored', 'dec28_next'):
        b = pack.read(core.HERE / f'results/trial/{v}.bin'); cm = dict(zip(b['road'].tolist(), np.cumsum(b['cm'], 1, dtype='u2').max(1).tolist())); print(v)
        for i, (n, town, _) in enumerate(NAMED):
            rs = [r for r, j in named.items() if j == i]; deep = max((cm.get(r, 0) for r in rs), default=None); lo = min((near[r][0] for r in rs), default=None); out[f'{v} {n}, {town}'] = deep; print(f'  {n}, {town}: {len(rs)} pieces, nearest to the river {lo and round(lo)} m, deepest {deep} cm')
        for far in (50, 100, 200):
            a = [r for r, (d, w) in near.items() if d <= far and r not in named]; h = [r for r in named if near[r][0] <= far]; print(f'  within {far} m of the two rivers: named {sum(cm.get(r, 0) >= 15 for r in h)} of {len(h)} pieces wet, others {sum(cm.get(r, 0) >= 15 for r in a)} of {len(a)}')
    (core.HERE / 'results/named_roads.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main()
