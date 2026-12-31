"""All official and written reports side by side: truth/more.json, the official places of open_clean.json, and the published totals of the sealed look (its key is not opened). truth/RULE_OPEN.md. python -m flood.checks.official_pool"""
import json
import numpy as np
from flood import core, rank as R, score as F
from flood.checks.road_test import KINDS
from flood.checks.second_look import water
from flood.checks.sealed_look import PATHS, diff, lists, without

ME, SHOW = 'D ranking, fixed 10-year water', ('B the same without water', 'D ranking, fixed 10-year water', 'G busiest roads', 'G longest roads', 'G length x cars', 'G length x log cars', 'I chance')


def refit(t, D):
    """The ranking on t with weights from the two building storms alone, because the final weights saw the reports of more.json: (with the ten-year water, without water)"""
    b = F.truth('tuning'); W = water(['flood/results/tuning_stored']); more = ('drains', 'heaviest hour'); put = lambda q, w: {s: np.concatenate([R.features(dict(storms={s: X}), [{s: {r: w(s).get(r, 0.) for r in X['roads']}}] if w else [])[s], np.stack([R.column(R.FACTS[n][0](s), X, R.FACTS[n][1]) for n in more], 1)], 1) for s, X in q['storms'].items()}
    out = []
    for own, w in ((lambda s: W[s], lambda s: D), (None, None)): c = R.fit(b, put(b, own)); print('weights from the building storms', np.round(c, 2)); out.append(R.ranked(c, put(t, w), t))
    return out


def main():
    real = F.load_model; F.load_model = lambda n, t, **k: {s: {} for s in t['storms']} if n == 'old_model' else real(n, t, **k)      # the old model was never run on the storms of more.json
    D = water(['flood/results/design_stored'])['design10']; out, pool = {}, {k: {n: {} for n in SHOW} for k in KINDS}
    o = without(F.truth('open_clean'), PATHS); o = dict(o, storms={s: dict(X, sites=K) for s, X in o['storms'].items() if (K := [x for x in X['sites'] if x['who'] == 'official'])}); m = without(F.truth('more'), PATHS); print('look at more:', F.look('OFFICIAL_POOL: all official reports side by side', dict(m, name='more')), 'at open:', F.look('OFFICIAL_POOL: official places', dict(o, name='open')))
    for n, t, folder in (('more', m, ('flood/results/more_a', 'flood/results/more_b')), ('open, official', o, ('flood/results/open_stored',))):
        W = water(folder); t = dict(t, storms={s: X for s, X in t['storms'].items() if s in W}); A = lists(t, W, D)
        if n == 'more': A[ME], A['B the same without water'] = refit(t, D)
        k0 = sum(len(X['sites']) for X in t['storms'].values()); out[n] = dict(places=k0, storms=len(t['storms']), hits={}); print('\n' + n, k0, 'places in', len(t['storms']), 'storms;', ' / '.join(KINDS))
        for l in SHOW:
            h = {k: F.score(A[l], t, **q) for k, q in KINDS.items()}; out[n]['hits'][l] = [round(float(sum(v.sum() for v in h[k].values())), 1) for k in KINDS]; print(f'  {l:34s}', out[n]['hits'][l]); [pool[k][l].update({f'{n}:{s}': v for s, v in h[k].items()}) for k in KINDS]
    S = json.loads((core.HERE / 'results/sealed_look.json').read_text())['clean key']['scores']; out['sealed, published'] = dict(places=69, hits={l: [round(S[l][k] * 69 / 100) for k in KINDS] for l in SHOW}); print('\nsealed look, 69 places, from the published table'); [print(f'  {l:34s}', v) for l, v in out['sealed, published']['hits'].items()]
    print('\ntogether, and the paired range over storms of the two keys that are open'); N = sum(v['places'] for v in out.values()); out['together'] = dict(places=N, hits={l: [round(sum(v['hits'][l][i] for v in list(out.values())), 1) for i in range(3)] for l in SHOW}); [print(f'  {l:34s}', v, 'of', N) for l, v in out['together']['hits'].items()]
    out['ranking minus, more and open'] = {b: {k: diff(pool[k][ME], pool[k][b]) for k in KINDS} for b in SHOW if b[0] in 'BG'}; [print('  D minus', b, v) for b, v in out['ranking minus, more and open'].items()]
    (core.HERE / 'results/official_pool.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main()
