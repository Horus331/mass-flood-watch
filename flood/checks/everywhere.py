"""The fine water over whole areas against the town run, by the marks of rules/everywhere.md. python -m flood.checks.everywhere <MassDOT's list as csv> [folder, results/everywhere]"""
import csv, json, re, sys
from math import comb
from pathlib import Path
import numpy as np
from flood import core, places, score as F
from flood.checks.how_often import TO, named
from flood.checks.same_number import KEY, SAYS

ROOT = core.HERE / 'results/everywhere'; AREAS = {'010900030102': ('Worcester', 'aug2021'), '010700040103': ('Leominster', 'sep2023')}
ALL = None


def by_road(road, cm, least): r, n = np.unique(road[cm >= least], return_counts=True); return dict(zip(r.tolist(), (2 * n).tolist()))      # metres of a road under `least` cm


def inside(road):
    """Roads with half of their points or more in the area."""
    global ALL
    if ALL is None: R, _ = places.road_points(range(len(places._roads()))); ALL = np.bincount(R)
    r, n = np.unique(road, return_counts=True); return set(r[2 * n >= ALL[r]].tolist())


def sign(won, lost): n = won + lost; return sum(comb(n, k) for k in range(won, n + 1)) / 2 ** n if n else 1.


def main(path, folder=None):
    D = Path(folder) if folder else ROOT; Z = {tuple(f.stem.split('_')): {k: v for k, v in np.load(f).items() if k not in ('top', 'top20', 'dry', 'outside')} for f in sorted(D.glob('*.npz'))}; out = {}; T = F.truth('tuning')['storms']; N = places.road_names(); tally = {}
    for (b, s, r), z in Z.items():
        mine = inside(z['road']); m = np.isin(z['road'], list(mine)); road, xy = z['road'][m], z['xy'][m]; ways = {'20 m': z['cm20'][m], r.replace('m', ' m'): z['cm'][m]}; about = json.loads(str(z['about'])); print(f'\n{AREAS[b][0]}, {s}, {r}: {len(mine)} roads, {about["squares"] / 1e6:.1f} million squares, {about["seconds"] / 60:.0f} min for {about["hours"][1] - about["hours"][0] + 1} hours'); J = out[f'{b}_{s}_{r}'] = dict(about=about, roads=len(mine)); L = {w: {c: by_road(road, v, c) for c in (5, 15, 30)} for w, v in ways.items()}; shut = {w: {k for k, n in v[30].items() if n >= 6} for w, v in L.items()}
        for w, v in ways.items(): J[w] = dict(wet=len(L[w][15]), closed=len(shut[w]), km15=sum(L[w][15].values()) / 1e3, km30=sum(L[w][30].values()) / 1e3); print(f'  {w}: {len(L[w][15])} roads with 15 cm ({100 * len(L[w][15]) / len(mine):.0f} %), {len(shut[w])} closed, {J[w]["km15"]:.1f} km over 15 cm, {J[w]["km30"]:.1f} km over 30 cm')
        if s == AREAS[b][1]:
            P = [(SAYS[s, x['id']], [q for q in KEY.get(x['id'], x['roads']) if q in mine]) for x in T[s]['sites']]; P = [(a, q) for a, q in P if q]; told = {q for _, Q in P for q in Q}; n = len(shut['20 m']); first = {w: set(sorted(v[15], key=lambda k: -v[15][k])[:n]) for w, v in L.items()}
            for kind in ('water', 'rest'):
                Q = [q for a, q in P if (a == 'water') == (kind == 'water')]
                if not Q: continue
                hit = {w: [any(k in first[w] for k in q) for q in Q] for w in ways}
                for w in ways: J[w][kind] = dict(places=len(Q), at15=sum(any(k in L[w][15] for k in q) for q in Q), at30=sum(any(k in shut[w] for k in q) for q in Q), same_number=sum(hit[w])); print(f'  {kind}, {len(Q)} places, {w}: {J[w][kind]["at15"]} with 15 cm, {J[w][kind]["at30"]} closed, {J[w][kind]["same_number"]} among the first {n} roads')
                a, c = (np.array(hit[w]) for w in ways); won, lost = int((c & ~a).sum()), int((a & ~c).sum()); J[f'{kind}_won'], J[f'{kind}_lost'] = won, lost; print(f'    won {won}, lost {lost}')
                if kind == 'water': t = tally.setdefault(r, [0, 0]); t[0] += won; t[1] += lost
            for w in ways: J[w]['closed_unreported'] = len(shut[w] - told); print(f'  {w}: {len(shut[w] - told)} closed roads that nobody reported')
        if s == 'design10' or s.startswith('ordinary'):
            for q in csv.DictReader(open(path)):
                if not q['town']: continue
                x, y = TO.transform(float(q['lon']), float(q['lat'])); d = np.hypot(xy[:, 0] - x, xy[:, 1] - y) <= (120 if q['location'] else 1000); k = np.array([any(re.search(rf'\b{re.escape(f)}\b', N[i]) for f in named(q['route'])) for i in road]) if d.any() else d; k = d & k
                if k.any(): J.setdefault('repeat', {})[f'{q["route"]} {q["location"]}'] = {w: int(v[k].max()) for w, v in ways.items()}; print(f'  repeat place {q["route"][:28]:28s}', {w: int(v[k].max()) for w, v in ways.items()}, 'cm')
    for b, s in sorted({k[:2] for k in Z}):
        if (b, s, '2m') in Z and (b, s, '3m') in Z:
            A, B = Z[b, s, '2m'], Z[b, s, '3m']; key = lambda z: np.round(z['xy'] * 10).astype(int) @ [1, 10 ** 8]; _, i, j = np.intersect1d(key(A), key(B), return_indices=True); a, c = A['cm'][i] >= 15, B['cm'][j] >= 15; q = A['road'][i]; n = lambda v: np.bincount(q, v, minlength=q.max() + 1)[np.unique(q)]; rank = lambda v: np.unique(v, return_inverse=True, return_counts=True); R = lambda v: (lambda u, k, c: (np.cumsum(c) - (c - 1) / 2)[k])(*rank(v)); o = float(np.corrcoef(R(n(a)), R(n(c)))[0, 1]); f, w = float((a & c).sum() / a.sum()), float((c & ~a).sum() / c.sum()); out[f'{b}_{s}_3_against_2'] = dict(order=o, found=f, false=w); print(f'\n{AREAS[b][0]}, {s}: 3 m against 2 m: order {o:.2f}, found {f:.2f}, false {w:.2f}')
    for r, (won, lost) in tally.items(): p, q = sign(won, lost), sign(lost, won); out[f'mark_{r}'] = dict(won=won, lost=lost, p=p); print(f'\nMark, {r}, water places at equal numbers of roads, all areas: won {won}, lost {lost}, {100 * p:.1f} %:', 'FINDS MORE' if p < .05 else 'FINDS FEWER' if q < .05 else "CAN'T TELL")
    (core.HERE / 'results/everywhere.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main(*sys.argv[1:])
