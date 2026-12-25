"""Does a limit on how fast rain soaks in help? Rules: flood/rules/ground.md, "Soak-in limit". Runs beside ground_squares.py, after its prep."""
import pickle, numpy as np
import ground_squares as S
from flood.pieces import ground as G
P = S.P = pickle.load(open('squares.pkl', 'rb')); E = S.E; r, share = P['way']['group']; F0 = np.array([2.5, 11, 5.7, 2.5, .6, 5.7, 4, 1.5]); river = P['river']
top = np.array([S.rain[a:z + 1, j].max() for a, z, j in zip(S.first, S.last, S.J)]); seven = ((E.site == '01175670') & (E.day == '2023-09-11')).to_numpy(); burst = S.ok & ~E.cold.to_numpy() & (top >= 12) & ~seven; hid = (E.year >= 2022).to_numpy() | E.new_gauge.to_numpy(); fit = E.fit.to_numpy()
err = lambda m, k: np.abs(np.log((m[k] + 1) / (river[k] + 1))).mean(); pv = G.paved_runoff(S.wet) * P['pav']; j, k = np.nonzero(share > 1e-4); w = S.wet[:, j]; M = {}; print('cloudbursts: fitted', (burst & fit).sum(), 'held back', (burst & hid).sum(), flush=True)
for a in (None, 1, 2, 4, 8, 16):
    x = 0 * w if a is None else w * np.exp(-a * F0[k] / np.maximum(w, 1e-6)); o = x + G.store(w - x, S.temp[:, j], S.sun[:, j], r[k], shape=.03, drain=.1)[0]; run = pv.copy(); np.add.at(run.T, j, (o * share[j, k]).T); m = M[a] = S.like(run, P['keep'])
    print(a, 'fitted %.4f' % err(m, S.FIT), 'cloudbursts: fitted %.3f held back %.3f' % (err(m, burst & fit), err(m, burst & hid)), 'total held back %.2f' % (m[burst & hid].sum() / river[burst & hid].sum()), 'Sevenmile Sep 2023 %.1f of %.1f' % (m[seven][0], river[seven][0]), flush=True)
a = min(M, key=lambda a: err(M[a], S.FIT)); print('chosen', a); [print(S.read(M[a], q, n, river)) for q, n in ((S.FIT, 'fitted'), (S.LATE, 'later years'), (S.NEW, 'never fitted'))]
