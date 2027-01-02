"""A real storm's own rain made larger or smaller by one number, for asking how well stored maps are read where no real storm stands (rules/everywhere.md, water against water only).
What runs off is worked out again from the scaled rain, at 15 degrees. The soil starts as wet as the storm found it: one number on the soil of an average day, found so that the storm itself (100) gives the soil water of its own file.
-> flood/data/storms/<storm>x<percent>.npz and the start of the rivers, which stays the storm's own. Run: python -m flood.prep.scaled_storm ev20080906 80 87 110"""
import json, sys, numpy as np
from flood.pieces import ground as G

src, z = sys.argv[1], np.load(f'flood/data/storms/{sys.argv[1]}.npz'); C = json.load(open('flood/data/soil_store.json')); R = G.room(np.arange(8)); k, shape, drain = C['p']; usual = np.mean(list(C['usual_wetness'].values()), 0); q = lambda a: np.round(a * 100).astype('u2')
H, ny, nx = z['rain'].shape; rain = z['rain'].reshape(H, -1) / 100.; t, u = np.full(rain.shape, 15.), np.zeros(rain.shape); off = lambda r, m: np.stack([G.store(r, t, u, float(a) * k, shape=shape, drain=drain, start=min(usual[n] * m, 1.))[0] for n, a in enumerate(R)], 1)
want = z['soil'].sum(0).mean() / 100; low, high = 0., 1.6
for _ in range(14): m = (low + high) / 2; low, high = (m, high) if off(rain, m).sum(0).mean() < want else (low, m)
own = off(rain, m).sum(0).reshape(8, ny, nx); print('soil at the start', round(m, 3), 'of an average day; soil water', own.mean((1, 2)).round(1), 'in the storm\'s own file', (z['soil'].sum(0).mean((1, 2)) / 100).round(1))
for p in sys.argv[2:]:
    s = f'{src}x{p}'; r = rain * float(p) / 100; soil = off(r, m); np.savez_compressed(f'flood/data/storms/{s}.npz', paved=q(G.paved_runoff(r)).reshape(H, ny, nx), soil=q(soil).reshape(H, len(R), ny, nx), rain=q(r).reshape(H, ny, nx), lat=z['lat'], lon=z['lon'], t0=z['t0'], lead=z['lead'])
    J = json.load(open('flood/data/base_flow.json')); J[s] = J[src]; json.dump(J, open('flood/data/base_flow.json', 'w'), indent=0); print(s, r.sum(0).mean().round(1), 'mm, soil', soil.sum(0).mean(1).round(1), 'river', J[s])
