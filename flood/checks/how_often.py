"""MassDOT's repeat-flood places against the two storms of fixed size (rules/when.md, 1 January 2027). python -m flood.checks.how_often <the list as csv> [folder of the 10-year storm] [name of the ordinary rain] [metres from the pin, 120] [metres where the list gives only a street and no spot on it, 120]"""
import csv, re, sys, warnings
import numpy as np
from pyproj import Transformer
from flood import core, places
from flood.checks.piece_by_piece import deepest
from flood.checks.same_number import R, usual

warnings.filterwarnings('ignore', category=DeprecationWarning); TO = Transformer.from_crs(4326, 6348, always_xy=True)


def named(text):
    """-> what the map may call it: '(Route 20' or 'May Street'"""
    m = re.match(r'R(?:oute|te|t)\.? ?(\d+A?)', text or ''); return [f'Route {m[1]}'] if m else [re.sub(r'\bSt\b\.?', 'Street', re.sub(r'\bDr\b\.?', 'Drive', re.sub(r'\bAve\b\.?', 'Avenue', re.sub(r'  +', ' ', t)))).strip(' .') for t in re.split(r',| and ', text or '') if t.strip()]


def where(b, road):
    """Places of the road points that a run keeps (those inside the basin), for the roads asked for. Where the outline and the run's 2 m ground differ by a few points at the edge, the points are spread evenly over the same stretch. -> {road: xy}"""
    import shapely; from shapely.ops import transform; from shapely.geometry import shape
    g = transform(lambda *a: TO.transform(*a[:2]), shape(places.place(b)[0])); shapely.prepare(g); R, P = places.road_points(places.touching(b)); out = {}
    for r in set(road.tolist()) & set(R.tolist()):
        p = P[R == r]; q = p[shapely.contains_xy(g, *p.T)]; m = int((road == r).sum()); q = q if len(q) else p; out[r] = q if len(q) == m else q[np.linspace(0, len(q) - 1, m).round().astype(int)]
    return out


def main(path, ten='design_stored', rain='dec28_stored', far=120, vague=120):
    far, vague = float(far), float(vague)
    N = places.road_names(); U = usual(rain); Z = {f.stem.split('_')[1]: np.load(f) for f in sorted((R / ten).glob('points_*.npz'))}; A, P0 = places.road_points(range(len(places._roads()))); out = []
    for q in csv.DictReader(open(path)):
        if not q['town']: continue
        x, y = TO.transform(float(q['lon']), float(q['lat'])); want = named(q['route'] or ''); reach = far if q['location'] else vague; got = [0, 0]; seen = set(); near = 1e9
        close = [r for r in set(A[np.hypot(P0[:, 0] - x, P0[:, 1] - y) <= reach].tolist()) if any(re.search(rf'\b{re.escape(w)}\b', N[r]) for w in want)]
        for b in Z:
            road = Z[b]['road']; mine = np.isin(road, close)
            if not mine.any(): continue
            xy = where(b, road[mine]); ok = np.zeros(len(road), bool)
            for r, p in xy.items(): d = np.hypot(p[:, 0] - x, p[:, 1] - y); ok[np.flatnonzero(road == r)[d <= reach]] = True; near = min(near, float(d.min()))
            if not ok.any(): continue
            seen |= {N[r] for r in set(road[ok].tolist())}; u = np.zeros(len(road), int); u[U[b][0]] = U[b][1]
            for k, v in enumerate((u, Z[b]['design10'].astype(int))): got[k] = max([got[k], *deepest(np.where(ok, road, -1), np.where(ok, v, 0)).values()])
        f = q['times_a_year_by_massdot']; f = float(f.split('/')[0]) / float(f.split('/')[1]) if '/' in f else float(f); out.append((f, got[0], got[1], bool(seen), q)); print(f'{f:5.1f} a year  {q["town"]:12s} {q["route"][:26]:26s} {(q["location"] or "")[:36]:36s}', f'ordinary {got[0]:3d} cm, 10-year {got[1]:3d} cm, {near:.0f} m, {sorted(seen)}' if seen else 'no such road near the pin')
    A = [o for o in out if o[3] and o[0] >= 1]; B = [o for o in out if o[3] and o[0] <= .2]; print(len(A), 'often,', len(B), 'rarely')
    for k, n in ((1, 'ordinary rain'), (2, '10-year storm')): print(f'{n}: 15 cm or more at {sum(o[k] >= 15 for o in A)} of {len(A)} often places, {sum(o[k] >= 15 for o in B)} of {len(B)} rarely places; the often one is deeper in {100 * np.mean([(a[k] > b[k]) + .5 * (a[k] == b[k]) for a in A for b in B]):.0f} of 100 pairs')


if __name__ == '__main__': main(*sys.argv[1:])
