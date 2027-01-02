"""MassDOT's repeat-flood places opened one by one on the lidar itself, beside roads of the same kind near by (rules/when.md, 2 January 2027). No water is run here.
python -m flood.checks.open_places <MassDOT's list as csv> <out.json> [controls a place, 20]"""
import csv, json, re, sys
import numpy as np
from concurrent.futures import ProcessPoolExecutor
from flood import places
from flood.checks.how_often import TO, named
from flood.pieces import terrain as T

HALF, NEAR, FAR = 800, 120, 400


def have(x, y):
    """the survey tiles of the window are all on this machine"""
    L = T._lists(); s = range(-HALF, HALF + 1, HALF); return all((t := (L[0].get(k) or L[1].get(k))) and (T.TILES / f'{t[0]}.npz').exists() for k in {(int((x + a) // T.SIDE), int((y + b) // T.SIDE)) for a in s for b in s})


def line(P, x, y, reach=250):
    """The road's own line through its point nearest to (x, y): points in order, metres along it from there. P: points every 2 m, in drawing order, several roads one after the other."""
    d = np.hypot(*(P - (x, y)).T); i = int(d.argmin()); cut = np.flatnonzero(np.hypot(*np.diff(P, axis=0).T) > 6) + 1; a = max([0, *cut[cut <= i]]); b = min([len(P), *cut[cut > i]]); return P[max(a, i - reach // 2):min(b, i + reach // 2 + 1)], i - max(a, i - reach // 2)


def ground(x, y):
    """-> raw 1 m, the same with our cuts on 2 m squares, corner"""
    x0, y0 = int(x) - HALF, int(y) - HALF; x0 -= x0 % 2; y0 -= y0 % 2; return T.mosaic(x0, y0, 2 * HALF, 2 * HALF, 1, True), T.mosaic(x0, y0, HALF, HALF, 2, True), x0, y0


def look(x, y, P, every):
    """P: the points of the named road, every: points of all roads (they decide what is a street sag)."""
    Z, G, x0, y0 = ground(x, y); F = T.fill(Z); at = lambda p, s: (((p[:, 1] - y0) // s).astype(int).clip(0, 2 * HALF // s - 1), ((p[:, 0] - x0) // s).astype(int).clip(0, 2 * HALF // s - 1))
    d = np.hypot(*(P - (x, y)).T); P = P[d <= FAR]; d = d[d <= FAR]; r, c = at(P, 1); hold = F[r, c] - Z[r, c]; side = np.zeros(len(P))
    for a in range(-8, 9, 2):
        for b in range(-8, 9, 2):
            if a * a + b * b <= 64: q, s = (r + a).clip(0, Z.shape[0] - 1), (c + b).clip(0, Z.shape[1] - 1); side = np.fmax(side, np.where(np.abs(Z[q, s] - Z[r, c]) < .5, F[q, s] - Z[q, s], 0))
    road = np.zeros(G.shape, bool); q = every[(np.abs(every - (x, y)) < HALF - 2).all(1)]; road[at(q, 2)] = True; from scipy.ndimage import binary_dilation; road = binary_dilation(road, iterations=3); M, n1 = T.openings(G, x0, y0); M, n2 = T.hidden_culverts(M, road); H = T.fill(M); G2 = T.fill(G); r2, c2 = at(P, 2); cut = H[r2, c2] - np.fmax(M[r2, c2], G[r2, c2]); two = G2[r2, c2] - G[r2, c2]
    near = d <= NEAR; top = lambda v, m: round(100 * float(np.nanmax(np.where(np.isfinite(v[m]), v[m], 0), initial=0)))
    L, i = line(P, x, y); rr, cc = at(L, 1); z = Z[rr, cc]; k = 5; z = np.convolve(np.pad(z, k // 2, 'edge'), np.ones(k) / k, 'valid'); j = int(np.nanargmin(z)) if np.isfinite(z).any() else 0; ends = float(min(z[0], z[-1]) - z[j]) if len(z) else 0
    return dict(raw=top(hold, near), raw2=top(two, near), cut=top(np.maximum(cut, 0), near), side=top(side, near), raw_far=top(hold, d <= FAR), cut_far=top(np.maximum(cut, 0), d <= FAR), sag_cm=round(100 * ends), sag_at=int(2 * abs(j - i)), line_m=2 * len(z), cuts=[int(n1), int(n2)])


def cause(v, above=None):
    if v['raw2'] >= 15 and v['cut'] < 15: return 'our cut'
    if v['cut'] >= 15: return 'hollow'
    if v['cut_far'] >= 15 or v['raw_far'] >= 15 and v['raw'] < 15: return 'pin'
    if above is not None and above < 1.5: return 'river'
    if v['raw'] >= 5: return 'shallow'
    return 'road sag' if v['sag_cm'] >= 30 and v['sag_at'] <= NEAR else 'slope'


def job(a): return look(*a)


def main(path, out, n=20):
    N = places.road_names(); R, P = places.road_points(range(len(places._roads()))); W = json.load(open('flood/results/why_dry.json')); g = np.random.default_rng(1); J = []; pins = []
    for q in csv.DictReader(open(path)):
        if not q['town']: continue
        x, y = TO.transform(float(q['lon']), float(q['lat'])); want = named(q['route'] or ''); d = np.hypot(*(P - (x, y)).T); near = np.flatnonzero(d <= FAR); ids = [r for r in set(R[near].tolist()) if any(re.search(rf'\b{re.escape(w)}\b', N[r]) for w in want)]; on = near[np.isin(R[near], ids)]; pins.append((x, y))
        if not len(on) or d[on].min() > NEAR: print('no such road near the pin:', q['town'], q['route']); continue
        J.append((q, x, y, P[on], P[d < 1.5 * HALF]))
    numbered = np.array(['Route' in v or 'US ' in v for v in N]); big = [i for i in range(len(N)) if N[i]]; work = [(None, *j[1:]) for j in J]; pins = np.array(pins); own = [j[0] for j in J]
    for q, x, y, p, _ in J:
        kind = bool(re.match(r'R(oute|te|t)\b', q['route'])); d = np.hypot(*(P - (x, y)).T); pool = np.flatnonzero((d <= 3000) & (numbered[R] == kind) & np.array([bool(v) for v in N])[R]); pool = g.permutation(pool); k = 0
        for i in pool[:4000]:
            u, v = P[i]
            if np.hypot(*(pins - (u, v)).T).min() < 400 or not have(u, v): continue
            e = np.hypot(*(P - (u, v)).T); name = N[R[i]]; m = re.search(r'Route \d+A?', name) if kind else None; same = [r for r in set(R[e <= FAR].tolist()) if (re.search(rf'\b{m[0]}\b', N[r]) if m else N[r] == name)]; work.append((q['town'] + ' | ' + q['route'] + ' | ' + q['location'], float(u), float(v), P[(e <= FAR) & np.isin(R, same)], P[e < 1.5 * HALF])); k += 1
            if k == int(n): break
        print(q['town'], q['route'], k, 'controls', flush=True)
    with ProcessPoolExecutor(4) as e: V = list(e.map(job, [w[1:] for w in work], chunksize=2))
    A = {}; C = []
    for q, w, v in zip(own + [None] * (len(work) - len(own)), work, V):
        if q: k = f'{q["town"]} | {q["route"]} | {q["location"]}'; a = W.get(k, {}); A[k] = dict(v, x=round(w[1]), y=round(w[2]), often=q['times_a_year_by_massdot'], model_hold=a.get('hold_cm'), above_river_m=a.get('above_river_m'), cause=cause(v, a.get('above_river_m')), cause_no_river=cause(v)); print(k[:60].ljust(60), A[k]['cause'], v)
        else: C.append(dict(v, of=w[0], x=round(w[1]), y=round(w[2]), cause=cause(v)))
    json.dump(dict(places=A, controls=C), open(out, 'w'), indent=0); tell(A, C)


def tell(A, C):
    """Share of places with each sign beside the chance of it at their own controls; p from 10,000 drawings of one control for each place."""
    g = np.random.default_rng(2); K = [[c for c in C if c['of'] == k] for k in A]; ok = [i for i, k in enumerate(K) if k]; V = list(A.values())
    for name, f in dict([(n, lambda v, n=n: (v.get('cause_no_river') or v['cause']) == n) for n in ('our cut', 'hollow', 'pin', 'shallow', 'road sag', 'slope')] + [('raw hold 15 cm', lambda v: v['raw'] >= 15), ('raw hold 5 cm', lambda v: v['raw'] >= 5), ('lane edge 5 cm', lambda v: v['side'] >= 5), ('lane edge 15 cm', lambda v: v['side'] >= 15), ('sag of 30 cm within 120 m', lambda v: v['sag_cm'] >= 30 and v['sag_at'] <= NEAR)]).items():
        s = np.array([np.mean([f(c) for c in K[i]]) for i in ok]); t = sum(f(V[i]) for i in ok); D = (g.random((10000, len(ok))) < s).sum(1); print(f'{name:28s} places {t:2d} of {len(ok)}, controls {s.sum():.1f}, p {(D >= t).mean():.3f}')


if __name__ == '__main__': main(*sys.argv[1:])
