"""Ordinary rain, the same everywhere: 25 mm in 6 hours (2, 4, 7, 6, 4, 2 mm), then 6 dry hours. It is half of the 6-hour rain that comes about once a year here, so it comes several times a year and closes hardly a road.
Soil and rivers as they are on an average day of the year, as in design_storm.py. For rules/closed.md: what the model puts under water in this rain it gets wrong. -> flood/data/storms/ordinary25.npz and base_flow.json. Run: python -m flood.prep.ordinary_storm"""
import json, numpy as np
from flood.pieces import ground as G

s = 'ordinary25'; mm = np.r_[2, 4, 7, 6, 4, 2, np.zeros(6)].astype(float); H = len(mm); z = np.load('flood/data/storms/ev20261224.npz'); lat, lon = z['lat'], z['lon']; ny, nx = len(lat), len(lon)
C = json.load(open('flood/data/soil_store.json')); R = G.room(np.arange(8)); k, shape, drain = C['p']; start = np.mean(list(C['usual_wetness'].values()), 0)
r = np.repeat(mm[:, None], ny * nx, 1); t = np.full(r.shape, 15.); u = np.zeros(r.shape); q = lambda a: np.round(a * 100).astype('u2')
soil = np.stack([G.store(r, t, u, float(a) * k, shape=shape, drain=drain, start=start[n])[0] for n, a in enumerate(R)], 1)
np.savez_compressed(f'flood/data/storms/{s}.npz', paved=q(G.paved_runoff(r)).reshape(H, ny, nx), soil=q(soil).reshape(H, len(R), ny, nx), rain=q(r).reshape(H, ny, nx), lat=lat, lon=lon, t0='2001-01-01T00', lead=0)
B = json.load(open('flood/data/base_flow.json')); B[s] = B['design10']; json.dump(B, open('flood/data/base_flow.json', 'w'), indent=0); print(s, r.sum(0).mean(), 'mm, soil water', soil.sum(0).mean(1).round(1), 'paved', G.paved_runoff(r).sum(0).mean().round(1), 'river', B[s])
