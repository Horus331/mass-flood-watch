"""The one look at the 23 sealed storms, rules/sealed.md. Lists A to I on three scores, then the three questions.
python -m flood.checks.sealed_look rehearse            the same on the two building storms, not counted; rehearse_stored: with the version that passed the river checks
python -m flood.checks.sealed_look <results folder> "<reason>"      THE look: opens the sealed keys, once, and writes it down"""
import json, sys, numpy as np
from flood import core, rank as R, score as F
from flood.checks import more_look as L
from flood.checks.plans_test import old
from flood.checks.road_test import KINDS, chance, whole
from flood.checks.second_look import BASE, water

PATHS = set(json.loads((core.HERE / 'data/footpaths.json').read_text())['roads']); DRAWS = 10000


def diff(a, b):
    """points of a minus b, and the 95 % range with whole storms drawn again"""
    S = list(a); d = np.array([a[s].sum() - b[s].sum() for s in S]); n = np.array([len(a[s]) for s in S]); i = np.random.default_rng(0).integers(0, len(S), (DRAWS, len(S))); return [round(float(v), 1) for v in (100 * d.sum() / n.sum(), *np.percentile(100 * d[i].sum(1) / n[i].sum(1), [2.5, 97.5]))]


def without(t, gone): return dict(t, storms={s: dict(X, roads=[r for r in X['roads'] if r not in gone], sites=K) for s, X in t['storms'].items() if (K := [dict(x, roads=q) for x in X['sites'] if x.get('kind') != 'road' and (q := [r for r in x['roads'] if r not in gone])])})


def lists(t, W, D):
    on = lambda M: {s: {r: M[s].get(r, 0.) for r in X['roads']} for s, X in t['storms'].items()}; N, fixed = on(W), on({s: D for s in t['storms']}); O = F.load_model('old_model', t); O = {s: {r: O[s].get(r, 0.) for r in X['roads']} for s, X in t['storms'].items()}
    A = {'A ranking with water': {s: R.second(s, N[s], X['roads'], O[s]) for s, X in t['storms'].items()}, 'a the same, new model only': {s: R.second(s, N[s], X['roads']) for s, X in t['storms'].items()}, 'B the same without water': {s: R.second(s, None, X['roads']) for s, X in t['storms'].items()}, 'C water alone': N, 'D ranking, fixed 10-year water': {s: R.second(s, fixed[s], X['roads']) for s, X in t['storms'].items()}, 'E old model': O,
         'F both models': {s: dict(zip(X['roads'], np.max([R.place(N[s], X), R.place(O[s], X)], 0).tolist())) for s, X in t['storms'].items()}}; lg, tr = F.lengths(), F.load_model('traffic', dict(storms={}), whole=True)
    A.update({'G busiest roads': F.load_model('traffic', t), 'G longest roads': F.load_model('length', t), 'G length x cars': F.load_model('length_traffic', t), 'G length x log cars': {s: {r: lg.get(r, 0.) * tr.get(r, 0.) for r in X['roads']} for s, X in t['storms'].items()}, 'H simple map': F.load_model('simple_map', t), 'I chance': chance(t)}); return A


def table(t, W, D, name):
    A = lists(t, W, D); H = {n: {k: F.score(m, t, **o) for k, o in KINDS.items()} for n, m in A.items()}; P = lambda n, k: round(100 * float(np.divide(*F.total(H[n][k]))), 1); print(f'\n{name}: {len(t["storms"])} storms, {sum(len(X["sites"]) for X in t["storms"].values())} spots\n{"top 3 %":32s}' + ''.join(f'{k:>18s}' for k in KINDS)); [print(f'{n:32s}' + ''.join(f'{P(n, k):18.1f}' for k in KINDS)) for n in H]
    return A, H, dict(scores={n: {k: P(n, k) for k in KINDS} for n in H})


def answers(t, A, H, me='A ranking with water'):
    G = [n for n in H if n[0] == 'G']; out = {}; ok = []; print(f'\n--- {me} ---')
    for k in ('all roads', 'similar traffic'): b = max(G, key=lambda n: F.total(H[n][k])[0]); d = diff(H[me][k], H[b][k]); ok.append(d); out[f'A minus best without water, {k}'] = [b, *d]; print(f'1. {me[0]} minus {b[2:]} ({k}): {d[0]:+.1f} ({d[1]:+.1f} to {d[2]:+.1f})')
    out['1'] = 'YES' if all(d[1] > 0 for d in ok) else 'in front but not settled' if all(d[0] > 0 for d in ok) else 'NO'; print('1. IS THE RANKING WORTH USING?', out['1'])
    lg = lambda n: {s: R.chances(np.ones(1), np.array([[A[n][s][r]] for r in X['roads']]), X) for s, X in t['storms'].items()}; a, b = lg(me), lg('B the same without water'); g = [round(v / 100, 3) for v in diff(a, b)]; fair = [diff(H[me][k], H['B the same without water'][k]) for k in ('similar traffic', 'by length')]
    out.update({'gain by water per report': g, 'A minus B, fair scores': fair, '2': 'YES' if g[1] > 0 and all(d[0] >= 0 for d in fair) else 'WORSE' if g[2] < 0 else 'not shown'}); print(f'2. gain by water per report {g[0]:+.3f} ({g[1]:+.3f} to {g[2]:+.3f}); {me[0]} minus B {fair[0]} and {fair[1]}\n2. DOES THE WATER HELP?', out['2'])
    f = [diff(H[me][k], H['E old model'][k]) for k in ('similar traffic', 'by length')]; out['A minus old, fair scores'] = f; out['3'] = 'better' if any(d[1] > 0 for d in f) and all(d[0] >= 0 for d in f) else 'worse' if any(d[2] < 0 for d in f) and all(d[0] <= 0 for d in f) else "can't tell"; print(f'3. {me[0]} minus old model', f, '\n3. NEW OR OLD?', out['3']); return out


def side(t, H, name):
    """Side readings, asked for on 31 Dec before any key was opened; none of them decides: the 95 % range of every list (whole storms drawn again), and the lists apart by the most rain in one hour at the reported place."""
    out = {}; Sx = list(t['storms']); g = np.random.default_rng(0).integers(0, len(Sx), (DRAWS, len(Sx))); n = np.array([len(t['storms'][s]['sites']) for s in Sx])
    rain = {s: np.array([max(R.heaviest_hour(s)[r] for r in x['roads']) for x in t['storms'][s]['sites']]) for s in Sx}; parts = {'20 mm or more': (20, 1e9), '8 to 20 mm': (8, 20), 'under 8 mm': (0, 8)}
    print(f'\n{name}: range of every list, all roads / similar traffic / by length; then found in the top 3 % of all roads by heaviest hour at the place'); m = {p: {s: (rain[s] >= a) & (rain[s] < b) for s in Sx} for p, (a, b) in parts.items()}; print('places', {p: int(sum(v.sum() for v in q.values())) for p, q in m.items()})
    for l in H:
        w = {k: [round(float(v), 1) for v in np.percentile(100 * np.array([H[l][k][s].sum() for s in Sx])[g].sum(1) / n[g].sum(1), [2.5, 97.5])] for k in KINDS}; c = {p: {k: int(sum(H[l][k][s][q[s]].sum() for s in Sx)) for k in KINDS} for p, q in m.items()}; out[l] = dict(range=w, found_by_rain=c); print(f'{l:32s}', *[w[k] for k in KINDS], '|', *[c[p]['all roads'] for p in parts])
    return dict(lists=out, places_by_rain={p: int(sum(v.sum() for v in q.values())) for p, q in m.items()})


def places(t, W, D):
    """Question 2, second measure: every place of the clean key, long roads too, against its stand-ins"""
    X = {s: dict(x, roads=[r for r in x['roads'] if r not in PATHS], sites=[dict(kind='point', **q) if 'kind' not in q else q for q in x['sites']]) for s, x in t['storms'].items()}; full = lambda m: np.array([m.get(i, 0.) for i in range(L.N)]); S = L.ready(X); O = F.load_model('old_model', t); mp = full(F.load_model('simple_map', dict(storms={}), whole=True)); d = full(D)
    return {n: L.tell(n, L.beats(S, M), S) for n, M in {'water of the storm': {s: full(W[s]) for s in X}, 'water of the 10-year storm': {s: d for s in X}, 'old model': {s: full(O[s]) for s in X}, 'simple map': {s: mp for s in X}, 'length': {s: L.LEN for s in X}}.items()}


def main(folder, why=None):
    """The 10-year storm of list D comes from the same version as the storms, so that A and D differ only in the storm (rules/sealed.md, order of 30 Dec 10:25Z)."""
    new = folder in ('rehearse_stored', 'flood/results/sealed_stored')
    if new: whole('flood/results/design_stored')
    D = water(['flood/results/design_stored'] if new else BASE)['design10']
    if folder.startswith('rehearse'): W = water(['flood/results/tuning_stored'] if new else BASE); K = {'clean key': F.truth('tuning')}
    else: assert why, 'say why'; whole(folder); W = water([folder]); K = {'clean key': F.truth('held23_clean', why), 'old key of 123 spots': F.truth('held23', why)}
    out = {}
    for n, t in K.items():
        A, H, out[n] = table(without(t, PATHS), W, D, n + ', footpaths out'); out[n]['side'] = side(without(t, PATHS), H, n)
        if n == 'clean key': out[n].update(answers(without(t, PATHS), A, H)); out[n]['new model only'] = answers(without(t, PATHS), A, H, 'a the same, new model only'); out[n]['places'] = places(t, W, D)
        out[n]['with footpaths'] = table(without(t, set()), W, D, n + ', footpaths in')[2]
    if not folder.startswith('rehearse'): (core.HERE / 'results/sealed_look.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main(*sys.argv[1:])
