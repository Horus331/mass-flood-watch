"""A storm that rains the same rarity everywhere, for questions about places and not about one day: NOAA Atlas 14, T years, 24 hours, alternating blocks (the same rain as the old model's design run, sim/colab/lf_design.py),
then 12 dry hours, as there. Soil and rivers as they are on an average day of the year. -> flood/data/storms/design<T>.npz and base_flow.json. Run: python -m flood.prep.design_storm 10
Or a middle storm: python -m flood.prep.design_storm 10 78 -> mid78.npz, the same rain made smaller, so that 78 mm fall on average in the two squares of rules/everywhere.md."""
import json, sys, numpy as np
from flood.pieces import ground as G
sys.path.insert(0, 'sim/colab'); import lf_design as D

T = int(sys.argv[1]); s = f'design{T}'; H = 36; z = np.load('flood/data/storms/ev20261224.npz'); lat, lon = z['lat'], z['lon']; ny, nx = len(lat), len(lon)
C = json.load(open('flood/data/soil_store.json')); R = G.room(np.arange(8)); k, shape, drain = C['p']; start = np.mean(list(C['usual_wetness'].values()), 0)
r = np.stack(D.design_rain(T, lat, lon, H)).reshape(H, -1).astype(float); 
if len(sys.argv) > 2:
    at = [np.hypot(*np.meshgrid((lon - o) * .74, lat - a)).argmin() for a, o in ((42.266, -71.797), (42.517, -71.756))]; s = f'mid{sys.argv[2]}'; r *= float(sys.argv[2]) / r.sum(0)[at].mean()
t = np.full(r.shape, 15.); u = np.zeros(r.shape); q = lambda a: np.round(a * 100).astype('u2')
soil = np.stack([G.store(r, t, u, float(a) * k, shape=shape, drain=drain, start=start[n])[0] for n, a in enumerate(R)], 1)
np.savez_compressed(f'flood/data/storms/{s}.npz', paved=q(G.paved_runoff(r)).reshape(H, ny, nx), soil=q(soil).reshape(H, len(R), ny, nx), rain=q(r).reshape(H, ny, nx), lat=lat, lon=lon, t0='2001-01-01T00', lead=0)
B = json.load(open('flood/data/base_flow.json')); m = B['month']; B[s] = round(float(np.mean(list(m.values()) if isinstance(m, dict) else m)), 4); json.dump(B, open('flood/data/base_flow.json', 'w'), indent=0); print(s, r.sum(0).mean().round(1), 'mm, soil', soil.sum(0).mean((1,)).round(1), 'river', B[s])
