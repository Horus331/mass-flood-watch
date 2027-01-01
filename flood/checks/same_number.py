"""Version C, mark (4) of rules/when.md: the reported places of August 2021 and September 2023 on a version's deepest roads, at the page's own number of closed roads, both without the road points that stand in water in ordinary rain.
python -m flood.checks.same_number <folder of August> <folder of September> <folder of the ordinary rain, or the name of a small file in results/trial>     (folders of points_*.npz in results/, made by rebuild_peek.yml, word "points")"""
import collections, json, sys
from math import comb
import numpy as np
from flood import core, places, score as F
from flood.checks.next_storms import ordinary
from flood.checks.piece_by_piece import deepest
from flood.site import base

R = core.HERE / 'results'; WORDS = json.loads((core.HERE / 'truth/water_or_damage.json').read_text()); KEY = WORDS['pins']; SAYS = {(s, i): g for s, G in WORDS['storms'].items() for g, I in G.items() for i in I}      # rules/water_or_damage.md: three pins moved to the road that the record names, and what its words say


def luck(won, lost): n = won + lost; return sum(comb(n, k) for k in range(lost, n + 1)) / 2 ** n if n else 1.      # the chance of at least so many lost, if each could as well have gone the other way


def usual(name):
    """-> {basin: (road points, cm, the road of every point)} of the ordinary rain"""
    if (R / name).is_dir(): return {f.stem.split('_')[1]: (np.arange(len(z['road'])), z['ordinary25'], z['road']) for f in sorted((R / name).glob('points_*.npz')) for z in [np.load(f)]}
    road = {f.stem.split('_')[1]: np.load(f)['road'] for f in sorted((R / 'design_stored').glob('points_*.npz'))}; return {b: (*v, road[b]) for b, v in ordinary(name).items() if b in road}


def depths(folder, storm, U, foot):
    """-> {basin: {road: cm that three points in a row have, where the ordinary rain lets them count}}"""
    D = {}
    for f in sorted((R / folder).glob('points_*.npz')):
        z = np.load(f); b = f.stem.split('_')[1]
        if storm not in z.files or b not in U: continue
        assert np.array_equal(z['road'], U[b][2]), f'{b}: the ordinary rain has other road points than {storm}'
        u = np.zeros(len(z['road']), int); u[U[b][0]] = U[b][1]; D[b] = {r: c for r, c in deepest(z['road'], np.where(u >= 15, 0, z[storm].astype(int))).items() if r not in foot}
    return D


def whole(D): return {r: max(d.get(r, 0) for d in D.values()) for r in set().union(*D.values())}


def unjudged(s, V, T, N, name):
    """Beside the mark, decides nothing: the basins where no place was reported, closed roads (30 cm) that the new version has and next.yaml has not, and the reverse."""
    told = {r for x in T['sites'] for r in KEY.get(x['id'], x['roads'])}; C = {v: collections.defaultdict(dict) for v in V}
    for v, D in V.items():
        for b, d in D.items():
            for r, c in d.items(): C[v][name(b)][r] = max(C[v][name(b)].get(r, 0), c)
    shut = lambda v, b: {r for r, c in C[v][b].items() if c >= 30}; quiet = [b for b in sorted(C['page']) if not told & set().union(*[C[v][b] for v in C])]; rows = sorted(((b, *[len(shut(v, b)) for v in ('page', 'next', 'new')], shut('new', b) - shut('next', b), shut('next', b) - shut('new', b)) for b in quiet), key=lambda x: -len(x[4]) - len(x[5]))
    print(f'{s}: {len(quiet)} basins without a reported place, where nothing judges the roads; closed page {sum(x[1] for x in rows)}, next {sum(x[2] for x in rows)}, new {sum(x[3] for x in rows)}; new and not next {sum(len(x[4]) for x in rows)}, next and not new {sum(len(x[5]) for x in rows)}')
    for b, p, n, c, more, less in [x for x in rows if x[4] or x[5]][:8]: print(f'   {b} page {p} next {n} new {c}; new only {len(more)}', [f'{N[r]} {C["new"][b][r]} cm' for r in sorted(more, key=lambda r: -C['new'][b][r])[:4]], f'next only {len(less)}', [f'{N[r]} {C["next"][b][r]} cm' for r in sorted(less, key=lambda r: -C['next'][b][r])[:4]])


def main(august, september, rain, joined='site_c_aug2021'):
    join = json.loads((core.HERE / f'experiments/{joined}.json').read_text()).get('join', []); name = lambda b: next((g[-1] for g in join if b in g), b)
    low = {b for g in join for b in g[:-1]}      # computed together with the basin below, under its name
    T = F.truth('tuning')['storms']; N = places.road_names(); foot = base.paths(); U = {'page': usual('dec28_stored'), 'next': usual('dec28_next'), 'new': usual(rain)}; won, lost, n, drawn = [], [], {'page': 0, 'new': 0}, {'page': [0, 0, []], 'new': [0, 0, []]}; by = collections.defaultdict(lambda: [0, 0, 0])
    for s, f in (('aug2021', august), ('sep2023', september)):
        V = dict(page=depths('tuning_stored', s, U['page'], foot), next=depths('tuning_next', s, U['next'], foot), new=depths(f, s, U['new'], foot)); Bp, Bc, P, C = set(V['page']), set(V['new']), whole(V['page']), whole(V['new']); assert Bp - Bc <= low and Bc <= Bp, f'{s}: not the same basins, {sorted(Bp ^ Bc)}'
        first = lambda D, k: sorted(D, key=lambda r: (-D[r], r))[:k]; k = sum(c >= 30 for c in P.values()); own = sum(c >= 30 for c in C.values()); A, B = set(first(P, k)), first(C, k); edge = C[B[-1]]; B = set(B)
        print(f'{s}: page {k} closed roads, the new one closes {own}; its {k} deepest go down to {edge} cm, {len(A & B)} of them are the page\'s')
        for v, D in (('page', P), ('new', C)):      # beside the mark: as the map draws it, each at its own 30 cm
            shut = {r for r, c in D.items() if c >= 30}; hit = [x for x in T[s]['sites'] if shut & set(KEY.get(x['id'], x['roads']))]; drawn[v][0] += len(hit); drawn[v][1] += len(shut); drawn[v][2] += [SAYS[s, x['id']] for x in hit]
        for x in T[s]['sites']:
            q = KEY.get(x['id'], x['roads']); a, b = bool(A & set(q)), bool(B & set(q)); n['page'] += a; n['new'] += b; t = by[s, SAYS[s, x['id']]]; t[0] += 1; t[1] += a; t[2] += b
            if a != b: (won if b else lost).append((s, max(V['page'], key=lambda g: max(V['page'][g].get(r, -1) for r in q)), x['id'] + ' ' + SAYS[s, x['id']], ' / '.join(sorted({N[r] or '?' for r in q})), max(P.get(r, 0) for r in q), max(C.get(r, 0) for r in q)))
        unjudged(s, V, T[s], N, name)
    print('as the map draws them, at 30 cm:', {v: f'{a} places on {b} closed roads, {t.count("water")} of them with water' for v, (a, b, t) in drawn.items()})
    p = luck(len(won), len(lost)); ok = bool(p >= .05 and n['new'] >= .9 * n['page'])
    for w, L in (('won', won), ('lost', lost)): print(w, len(L)); [print('  ', *x[:4], f'| page {x[4]} cm, new {x[5]} cm') for x in L]; print('   by basin', dict(collections.Counter(x[1] for x in L)))
    print(f'places: page {n["page"]}, new {n["new"]} (at least {.9 * n["page"]:.1f} needed); chance of so many lost by luck {p:.3f} (fails under 0.05). Mark (4) {"MET" if ok else "NOT met"}')
    print('beside the mark, by what the record says [places, page, new]:', *[f'{s} {g} {v}' for (s, g), v in sorted(by.items())], '| water, both storms', [sum(v[i] for (_, g), v in by.items() if g == 'water') for i in range(3)], '| all else', [sum(v[i] for (_, g), v in by.items() if g != 'water') for i in range(3)], sep='\n   ')
    (R / 'same_number.json').write_text(json.dumps(dict(folders=[august, september, rain], places=n, won=won, lost=lost, chance=round(p, 4), met=ok), indent=0)); return ok


if __name__ == '__main__': main(*sys.argv[1:])
