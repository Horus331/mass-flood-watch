"""Does the water of a storm tell in which storm a known spot floods, better than the rain at the spot? rules/second.md, "WHEN". python -m flood.checks.when <folder,folder,...>   |   python -m flood.checks.when rehearse   (random water, not counted)"""
import json, sys, numpy as np
from flood import score as F
from flood.checks import more_look as m
from flood.checks.flow_score import by_road

FEW = 5; RAIN = ('most in 1 hour', 'most in 3 hours', 'total')


def rains(storm, xy):
    """The three rain numbers (mm) at points (lon, lat)"""
    z = np.load(m.ROOT / f'flood/data/storms/{storm}.npz'); r = z['rain'].astype(float) / 100; i, j = (np.array([abs(z[k] - v).argmin() for v in w]) for k, w in (('lat', xy[:, 1]), ('lon', xy[:, 0]))); q = r[:, i, j]; c = np.cumsum(np.r_[np.zeros((3, len(xy))), q], 0); return np.stack([q.max(0), (c[3:] - c[:-3]).max(0), q.sum(0)])


def main(folders):
    from pyproj import Transformer
    key = json.loads(m.KEY.read_text()); fake = folders == 'rehearse'; W = {}; g = np.random.default_rng(3)
    for f in ('flood/results/more_a', 'flood/results/more_b') if fake else folders.split(','):
        for s, d in by_road(f).items(): W.setdefault(s, {}).update({r: W.get(s, {}).get(r, 0.) + (g.random() if fake else v) for r, v in d.items()})
    W.pop('design10', None); told = {}      # roads that a key reports in a storm: they are no quiet comparison
    for t in (key, F.truth('open'), F.truth('tuning')):
        for s, X in t['storms'].items(): told.setdefault(s, set()).update(i for x in X['sites'] for i in x['roads'])
    P = [(s, x) for s, X in key['storms'].items() for x in X['sites'] if s in W]; mid = [m.points(x['roads'][len(x['roads']) // 2]) for _, x in P]; xy = np.stack(Transformer.from_crs(26986, 4326, always_xy=True).transform(*np.array([q[len(q) // 2] for q in mid]).T), 1); R = {s: rains(s, xy) for s in W}; rows, S = [], []
    for n, (s, x) in enumerate(P):
        v = lambda t: max((W[t].get(i, np.nan) for i in x['roads']), default=np.nan); O = [t for t in W if t != s and not told.get(t, set()) & set(x['roads']) and all(i in W[t] for i in x['roads'])]
        if len(O) < FEW or not np.isfinite(v(s)): continue
        beat = lambda a, b: (np.mean(b < a) + np.mean(b <= a)) / 2; q = np.array([R[t][:, n] for t in O]); w = np.array([v(t) for t in O]); own = R[s][:, n]
        rr = [beat(own[i], q[:, i]) for i in range(3)]; rows.append([beat(v(s), w), *rr, len(O)]); S.append((s, x, [], None))
    A = np.array(rows); m.SPOT[:] = [m.spots(S)]; print(f'{len(A)} of {len(P)} places have {FEW} other storms or more ({np.median(A[:, -1]):.0f} in the middle), {len(set(m.SPOT[0]))} spots')
    if not fake: print('look number', F.look('when: water against rain', key), 'at this key')
    out = {'water': m.tell('water of the model', A[:, 0], S)}
    for i, k in enumerate(RAIN): out[k] = m.tell('rain, ' + k, A[:, 1 + i], S)
    b = int(A[:, 1:4].mean(0).argmax()); d = m.tell(f'water minus rain ({RAIN[b]})', A[:, 0] - A[:, 1 + b], S, zero=0.); out['difference'] = d; m.tell('both, mean of the two', (A[:, 0] + A[:, 1 + b]) / 2, S); print('WATER KNOWS WHEN' if d['yes'] else 'RAIN IS BETTER' if max(d['spot'][1], d['storm'][1]) < 0 else 'NOT SETTLED'); out['bar'] = RAIN[b]; out['places'] = len(A)
    if not fake: json.dump(out, open(m.ROOT / 'flood/results/when.json', 'w'), indent=0)


if __name__ == '__main__': main(sys.argv[1])
