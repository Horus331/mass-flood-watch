"""The open key read again, apart by who reported and with the top 3 % taken inside every town (truth/RULE_OPEN.md, 'Who reports, and where'). python -m flood.checks.open_mix"""
import collections, json
import numpy as np
from flood import core, score as F
from flood.checks.second_look import water
from flood.checks.sealed_look import PATHS, diff, lists, without
from flood.site import base

SHOW = ('A ranking with water', 'B the same without water', 'D ranking, fixed 10-year water', 'E old model', 'G busiest roads', 'G longest roads', 'G length x cars', 'G length x log cars', 'I chance')


def main():
    W, D = water(['flood/results/open_stored']), water(['flood/results/design_stored'])['design10']; t = without(F.truth('open_clean'), PATHS); B = base.roads()[2]; town = {r: (B['town'][r] or '').title() for X in t['storms'].values() for r in X['roads']}; print('look', F.look('OPEN_MIX: by reporter and by town', dict(t, name='open'))); A = lists(t, W, D); out = {}
    who = {s: np.array([x['who'] == 'official' for x in X['sites']]) for s, X in t['storms'].items()}; print('places', sum(len(v) for v in who.values()), 'official', sum(int(v.sum()) for v in who.values())); print('city-app places by town', collections.Counter(town[x['roads'][0]] for X in t['storms'].values() for x in X['sites'] if x['who'] != 'official').most_common(5))
    H = {n: F.score(A[n], t) for n in SHOW}; T = {n: F.score(A[n], t, groups=town) for n in SHOW}; cut = lambda h, f: {s: v[w] for s, v in h.items() if (w := f(who[s])).any()}
    for name, h, f in (('all', H, lambda w: w | True), ('official', H, lambda w: w), ('city app', H, lambda w: ~w), ('all, top 3 % inside each town', T, lambda w: w | True), ('official, inside each town', T, lambda w: w)):
        q = {n: cut(h[n], f) for n in SHOW}; k = sum(len(v) for v in q[SHOW[0]].values()); d = 'D ranking, fixed 10-year water'; out[name] = dict(places=k, hits={n: round(float(sum(v.sum() for v in q[n].values())), 1) for n in SHOW}, D_minus={b: diff(q[d], q[b]) for b in ('G length x cars', 'G length x log cars', 'B the same without water')}, A_minus_B=diff(q[SHOW[0]], q[SHOW[1]])); print('\n' + name, k); print('  ', out[name]['hits']); print('  ', 'D minus', out[name]['D_minus'], 'A minus B', out[name]['A_minus_B'])
    of = {}      # one place once: places of any storm that share a road are one, and count by the mean of their storms
    for X in t['storms'].values():
        for x in X['sites']: g = {of[r] for r in x['roads'] if r in of}; k = min(g) if g else len(of) + 1; of.update({r: k for r, v in list(of.items()) if v in g} | {r: k for r in x['roads']})
    ids = [of[x['roads'][0]] for X in t['storms'].values() for x in X['sites']]; U = sorted(set(ids)); once = lambda h: round(float(sum(np.mean([v for v, i in zip(np.concatenate([h[s] for s in t['storms']]), ids) if i == u]) for u in U)), 1); out['one place once'] = dict(places=len(U), hits={n: once(H[n]) for n in SHOW}, inside_town={n: once(T[n]) for n in SHOW}); print('\none place once', out['one place once'])
    (core.HERE / 'results/open_mix.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main()
