"""The one look of the second version (new and old model together) at the open spots, rules/second.md "How the second version is judged".
python -m flood.checks.second_look rehearse   (on the building storms, not counted)   |   python -m flood.checks.second_look open <key_open.json of the shared key>"""
import json, sys, numpy as np
from flood import core, rank as R, score as F
from flood.checks.flow_score import by_road
from flood.checks.road_test import KINDS, chance, whole

KEY = core.HERE / 'truth/more.json'; OFF = []; BASE = ('flood/results/second_free', 'flood/results/second_corps'); RUN = 'flood/results/second_open'


def water(folders): return by_road(','.join(folders))


def official():
    """The key of official reports (points and short streets) and the model's water in those storms: for weights only"""
    t = json.loads(KEY.read_text()); B = water(('flood/results/more_a', 'flood/results/more_b')); t['storms'] = {s: dict(X, sites=S) for s, X in t['storms'].items() if s in B and (S := [x for x in X['sites'] if x['kind'] != 'road'])}; return t, {s: {r: B[s].get(r, -1.) for r in X['roads']} for s, X in t['storms'].items()}


def table(t, B, D, fit):
    """Every list on the three scores, then the differences that decide"""
    of = lambda W, t: {s: {r: W[s].get(r, -1.) for r in X['roads']} for s, X in t['storms'].items()}; N, O = of(B, t), F.load_model('old_model', t); put = lambda a, b: {s: dict(zip(X['roads'], np.max([R.place(a[s], X), R.place(b[s], X)], 0).tolist())) for s, X in t['storms'].items()}
    L = {'both together': put(N, O), 'new model': N, 'old model': O, 'new model, one 10-year storm': of({s: D for s in t['storms']}, t), **{n: F.load_model(n, t) for n in ('traffic', 'length', 'length_traffic', 'simple_map')}}; b, Bb = fit; G = {}
    for n, w, (d, wb) in (('FACTS', [], (b, [])), ('FACTS + NEW', [N], (b, [of(Bb, b)])), ('FACTS, official weights', [], (OFF[0], [])), ('FACTS + NEW, official weights', [N], (OFF[0], [OFF[1]]))): c = R.fit(d, R.features(d, wb)); print(n, 'weights', np.round(c, 2)); A = R.features(t, w); L[n] = R.ranked(c, A, t); G[n] = {s: R.chances(c, A[s], X) for s, X in t['storms'].items()}
    H = {n: {k: F.score(m, t, **o) for k, o in KINDS.items()} for n, m in L.items()}; S = {}; print(f'{t["name"]}: {len(t["storms"])} storms, {sum(len(X["sites"]) for X in t["storms"].values())} spots; roads with a depth {np.mean([v >= 0 for m in N.values() for v in m.values()]):.3f}\n{"":30s}' + ''.join(f'{k:>22s}' for k in KINDS))
    for n, h in H.items(): S[n] = {k: [round(100 * float(np.divide(*F.total(v))), 1), *(round(float(x), 1) for x in F.interval(v))] for k, v in h.items()}; print(f'{n:30s}' + ''.join(f'{v[0]:8.1f} ({v[1]:4.1f} to {v[2]:4.1f})' for v in S[n].values()))
    C = {k: round(float(np.mean([100 * np.divide(*F.total(F.score(chance(t, i), t, **o))) for i in range(12)])), 1) for k, o in KINDS.items()}; print(f'{"chance":30s}' + ''.join(f'{v:22.1f}' for v in C.values())); V = {}
    for b_ in ('old model', 'length', 'length_traffic', 'traffic', 'new model'):
        for k in KINDS: v = F.verdict(H['both together'][k], H[b_][k]); V[f'{b_}, {k}'] = [v[0], *(round(float(x), 1) for x in v[1:])]; print(f'both against {b_}, {k}: {v[1]:+.1f} ({v[2]:+.1f} to {v[3]:+.1f})')
    f = [V[f'old model, {k}'] for k in ('similar traffic', 'by length')]; old = 'BETTER than the old model' if any(v[2] > 0 for v in f) and all(v[1] >= 0 for v in f) else 'WORSE than the old model' if any(v[3] < 0 for v in f) and all(v[1] <= 0 for v in f) else "CAN'T TELL from the old model"
    under = [f'{a} ({k})' for a in ('length', 'length_traffic') for k in ('similar traffic', 'by length') if V[f'{a}, {k}'][1] <= 0]; print('By the rule:', old + ';', 'above both lists of long roads' if not under else 'NOT above ' + ', '.join(under))
    one = lambda other: {s: (lambda M: R.chances(np.ones(1), np.array([[M[r]] for r in X['roads']]), X))(R.second(s, N[s], X['roads'], O[s] if other else None)) for s, X in t['storms'].items()}; a, b_ = one(True), one(False); d = {s: a[s] - b_[s] for s in a}; lo, hi = F.interval(d); take = float(np.concatenate(list(d.values())).mean()); print(f'ranking with the better place of both models minus with the new one: {take:+.3f} ({lo / 100:+.3f} to {hi / 100:+.3f})', 'TAKE BOTH' if take > 0 else 'KEEP THE NEW ONE')
    d = {s: G['FACTS + NEW'][s] - G['FACTS'][s] for s in t['storms']}; lo, hi = F.interval(d); g = [round(float(x), 3) for x in (np.concatenate(list(d.values())).mean(), lo / 100, hi / 100)]; print('water beside length and cars, gain per report', g); return dict(scores=S, chance=C, differences=V, gain=g, better_place=round(take, 3), verdict=old, not_above=under)


def main(what, shared=None):
    B = water(BASE); b = F.truth('tuning'); OFF[:] = official()
    if what == 'rehearse': table(b, B, B['design10'], (b, B)); return
    whole(RUN); t = F.truth('open'); print('looks at these spots so far:', F.look('second version: both models together', t)); W = water([RUN]); out = {'open': table(t, W, B['design10'], (b, B)), 'shared key': table(json.load(open(shared)), W, B['design10'], (b, B))}; (core.HERE / 'results/second_look.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main(*sys.argv[1:])
