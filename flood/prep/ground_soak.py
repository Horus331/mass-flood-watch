"""Does a limit on how fast rain soaks in help? Rules: flood/rules/ground.md, "Soak-in limit". Run in the folder that holds fitdata.pkl."""
import pickle, numpy as np, pandas as pd
import run_fit as F                                  # prep/ground_run_fit.py under its working name
from flood.pieces import ground as G
W, E, b, g = pickle.load(open('fitdata.pkl', 'rb')); r, t, sun, w, eia, _, aws, ks, _, _ = W; j = E.site.map({s: i for i, s in enumerate(g)}).to_numpy()
ok = ~E.site.isin(['01172500', '01173000', '01173180', '01095375']); E['top'] = [r[a:z, k].max() for a, z, k in zip(E.i0, E.i1, j)]; E['day'] = pd.read_pickle('E.pkl').day.reindex(E.index)
seven = (E.site == '01175670') & (E.day == '2023-09-11'); burst = ~E.cold & (E.top >= 12) & ok & ~seven; hid = (E.year >= 2022) | E.new_gauge
print('soak-in from the soil map, mm/h', dict(zip(g, ks.round(1))), '\ncloudbursts: fitted', (burst & E.fit).sum(), 'held back', (burst & hid).sum())
S = lambda m: (lambda c: c[E.i1.to_numpy(), j] - c[E.i0.to_numpy(), j])(np.vstack([np.zeros(m.shape[1]), np.cumsum(m, 0)])); err = lambda m, k: np.abs(np.log((m[k] + 1) / (E.quick[k] + 1))).mean(); pv = G.paved_runoff(w); M = {}
for a in (None, .05, .1, .2, .5, 1, 2):
    x = 0 * w if a is None else w * np.exp(-a * ks / np.maximum(w, 1e-6)); m = M[a] = S(eia * pv + (1 - eia) * (x + G.store(w - x, t, sun, aws, shape=.03, drain=.1)[0]))
    print(a, 'fitted %.4f' % err(m, ok & E.fit), 'cloudbursts fitted %.3f held back %.3f' % (err(m, burst & E.fit), err(m, burst & hid)), 'Sevenmile Sep 2023 %.1f' % m[seven][0], 'measured %.1f' % E.quick[seven].iloc[0], 'cloudbursts total: model/river %.2f' % (m[burst & hid].sum() / E.quick[burst & hid].sum()))
a = min(M, key=lambda a: err(M[a], ok & E.fit)); print('chosen', a)
for k, n in ((ok & E.fit, 'fitted'), (ok & (E.year >= 2022), 'later years'), (ok & E.new_gauge, 'never fitted')): F.say(E[k], M[a][k], n)
