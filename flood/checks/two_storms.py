"""The two building storms on the roads, versions side by side, every list on the three scores: both storms, then each alone.
python -m flood.checks.two_storms flood/results/second_free,flood/results/second_corps flood/results/tuning_stored"""
import sys, numpy as np
from flood import rank as R, score as F
from flood.checks.flow_score import by_road
from flood.checks.road_test import KINDS, whole


def main(folders):
    t = F.truth('tuning'); O = F.load_model('old_model', t); L = {}
    for f in folders:
        [whole(p) for p in f.split(',')]; W = by_road(f); n = f.split('/')[-1]; L[n] = {s: {r: W[s].get(r, -1.) for r in X['roads']} for s, X in t['storms'].items()}
        L[n + ' + old'] = {s: dict(zip(X['roads'], np.max([R.place(L[n][s], X), R.place(O[s], X)], 0).tolist())) for s, X in t['storms'].items()}
    L |= {'old model': O, **{k: F.load_model(k, t) for k in ('traffic', 'length', 'length_traffic')}}; S = list(t['storms'])
    print(f'{"":32s}' + ''.join(f'{str(k):>26s}' for k in ['both', *S]) + '   mean of the two fair scores, both storms')
    for n, m in L.items():
        row = [[100 * float(np.divide(*F.total(F.score(m, dict(t, storms={s: t['storms'][s] for s in q}), **o)))) for o in KINDS.values()] for q in [S, *[[s] for s in S]]]; print(f'{n:32s}' + ''.join('%26s' % ' / '.join(f'{v:.1f}' for v in r) for r in row) + f'{np.mean(row[0][1:]):8.1f}')
    a, b = (L[f.split('/')[-1]] for f in (folders[0], folders[-1]))
    for s in S: r = [k for k in a[s] if a[s][k] >= 0 and b[s].get(k, -1) >= 0]; x, y = np.array([a[s][k] for k in r]), np.array([b[s][k] for k in r]); print(s, len(r), 'roads; with 15 cm somewhere:', int((x > 0).sum()), '->', int((y > 0).sum()), '; metres over 15 cm:', round(x.sum() / 1000), 'km ->', round(y.sum() / 1000), 'km; same order', round(float(np.corrcoef(x.argsort().argsort(), y.argsort().argsort())[0, 1]), 3))
    print(sum(len(X['sites']) for X in t['storms'].values()), 'places reported', {s: len(X['sites']) for s, X in t['storms'].items()})


if __name__ == '__main__': main(sys.argv[1:])
