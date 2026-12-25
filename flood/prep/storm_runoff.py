"""Water left on the ground, hour by hour, for every open storm on the 1 km rain grid: from paving, and from the eight soil groups. Uses the soil piece chosen in rules/ground.md, run for the
60 days before each storm (storms of 2026 start from the usual wetness of their month). -> flood/data/storms/<storm>.npz. Run: python -m flood.prep.storm_runoff (needs work/rain)"""
import json, os, sys, numpy as np
from flood.pieces import ground as G

W = os.environ.get('RAIN', 'work/rain'); C = json.load(open('flood/data/soil_store.json')); R = G.room(np.arange(8)); k, shape, drain = C['p']
NEED = sys.argv[3].split(',') if len(sys.argv) > 3 else json.load(open('flood/experiments/flow_first.json'))['storms']
for f in sorted(s + '.npz' for s in NEED)[int(sys.argv[1])::int(sys.argv[2])]:
    s = f[:-4]
    if os.path.exists(f'flood/data/storms/{s}.npz'): continue
    z = np.load(f'{W}/storms/{f}'); H, ny, nx = z['mm'].shape; b = f'{W}/before/{f}'
    if os.path.exists(b): q = np.load(b); r, t, u = (q[n].reshape(len(q['rain']), -1).astype(float) for n in ('rain', 'temp', 'sun')); start = [.6] * 8
    else: r = z['mm'].reshape(H, -1).astype(float); t = np.full(r.shape, 15.); u = np.zeros(r.shape); start = C['usual_wetness'][str(int(str(z['t0'])[5:7]))]
    w, _ = G.snow(r, t); soil = np.stack([G.store(w, t, u, float(a) * k, shape=shape, drain=drain, start=start[n])[0][-H:] for n, a in enumerate(R)], 1); q = lambda a: np.round(a * 100).astype('u2')
    np.savez_compressed(f'flood/data/storms/{s}.npz', paved=q(G.paved_runoff(w)[-H:]).reshape(H, ny, nx), soil=q(soil).reshape(H, len(R), ny, nx), rain=q(r[-H:]).reshape(H, ny, nx), lat=z['lat'].astype('f4'), lon=z['lon'].astype('f4'), t0=str(z['t0'])); print(s, H, 'rain', r[-H:].sum(0).mean().round(1), 'paved', soil.shape, 'soil', soil.sum(0).mean().round(2), round(os.path.getsize(f'flood/data/storms/{s}.npz') / 1e6, 2), 'MB', flush=True)
