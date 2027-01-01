"""Version C, mark (4) of rules/when.md: the reported places of August 2021 and September 2023 on a version's deepest roads, at the page's own number of closed roads, both without the road points that stand in water in ordinary rain.
python -m flood.checks.same_number <folder of August> <folder of September> <folder of the ordinary rain, or the name of a small file in results/trial>     (folders of points_*.npz in results/, made by rebuild_peek.yml, word "points")"""
import json, sys
from math import comb
import numpy as np
from flood import core, places, score as F
from flood.checks.next_storms import ordinary
from flood.checks.piece_by_piece import deepest
from flood.site import base

R = core.HERE / 'results'; KEY = {'AUDIT-aug2021-004': [27449]}      # Lamartine Street, tied by mistake to two highway ramps (rules/when.md, 1 January 2027)


def luck(won, lost): n = won + lost; return sum(comb(n, k) for k in range(lost, n + 1)) / 2 ** n if n else 1.      # the chance of at least so many lost, if each could as well have gone the other way


def usual(name):
    if not (R / name).is_dir(): return ordinary(name)
    return {f.stem.split('_')[1]: (np.arange(len(v)), v) for f in sorted((R / name).glob('points_*.npz')) for v in [np.load(f)['ordinary25']]}


def depths(folder, storm, U, foot):
    """-> {road: cm that three points in a row have, where the ordinary rain lets them count}, its basins"""
    D, B = {}, set()
    for f in sorted((R / folder).glob('points_*.npz')):
        z = np.load(f); b = f.stem.split('_')[1]
        if storm not in z.files or b not in U: continue
        u = np.zeros(len(z['road']), int); u[U[b][0]] = U[b][1]; B.add(b)
        for r, c in deepest(z['road'], np.where(u >= 15, 0, z[storm].astype(int))).items(): D[r] = max(D.get(r, 0), c)
    return {r: c for r, c in D.items() if r not in foot}, B


def main(august, september, rain, joined='site_c_aug2021'):
    low = {b for g in json.loads((core.HERE / f'experiments/{joined}.json').read_text()).get('join', []) for b in g[:-1]}      # computed together with the basin below, under its name
    T = F.truth('tuning')['storms']; N = places.road_names(); foot = base.paths(); U = {'page': ordinary('dec28_stored'), 'new': usual(rain)}; won, lost, n = [], [], {'page': 0, 'new': 0}
    for s, f in (('aug2021', august), ('sep2023', september)):
        (P, Bp), (C, Bc) = depths('tuning_stored', s, U['page'], foot), depths(f, s, U['new'], foot); assert Bp - Bc <= low and Bc <= Bp, f'{s}: not the same basins, {sorted(Bp ^ Bc)}'
        first = lambda D, k: sorted(D, key=lambda r: (-D[r], r))[:k]; k = sum(c >= 30 for c in P.values()); own = sum(c >= 30 for c in C.values()); A, B = set(first(P, k)), first(C, k); edge = C[B[-1]]; B = set(B)
        print(f'{s}: page {k} closed roads, the new one closes {own}; its {k} deepest go down to {edge} cm, {len(A & B)} of them are the page\'s')
        for x in T[s]['sites']:
            q = KEY.get(x['id'], x['roads']); a, b = bool(A & set(q)), bool(B & set(q)); n['page'] += a; n['new'] += b
            if a != b: (won if b else lost).append((s, x['id'], ' / '.join(sorted({N[r] or '?' for r in q})), max(P.get(r, 0) for r in q), max(C.get(r, 0) for r in q)))
    p = luck(len(won), len(lost)); ok = bool(p >= .05 and n['new'] >= .9 * n['page'])
    for w, L in (('won', won), ('lost', lost)): print(w, len(L)); [print('  ', *x[:3], f'| page {x[3]} cm, new {x[4]} cm') for x in L]
    print(f'places: page {n["page"]}, new {n["new"]} (at least {.9 * n["page"]:.1f} needed); chance of so many lost by luck {p:.3f} (fails under 0.05). Mark (4) {"MET" if ok else "NOT met"}')
    (R / 'same_number.json').write_text(json.dumps(dict(folders=[august, september, rain], places=n, won=won, lost=lost, chance=round(p, 4), met=ok), indent=0)); return ok


if __name__ == '__main__': main(*sys.argv[1:])
