"""The 24 hours after each storm file: rivers peak after the rain. Same soil piece, carried on from the storm (prep/storm_runoff.py). -> flood/data/after/<storm>.npz: paved, soil, rain in 0.01 mm.
Only the river checks read it; roads are scored inside the storm's own hours. Where more rain fell here than in the storm file itself (rules/rain.md), the hours were added to the storm file and no file is left here: ev20150531, ev20240625, ev20250314. Run: python -m flood.prep.storm_after 0 1 (needs work/rain/before and work/rain/after)"""
import json, os, sys, numpy as np
from flood.pieces import ground as G

W = os.environ.get('RAIN', 'work/rain'); C = json.load(open('flood/data/soil_store.json')); R = G.room(np.arange(8)); k, shape, drain = C['p']; os.makedirs('flood/data/after', exist_ok=True)
for s in sorted(f[:-4] for f in os.listdir(f'{W}/after'))[int(sys.argv[1])::int(sys.argv[2])]:
    if not os.path.exists(f'flood/data/storms/{s}.npz') or s in ('ev20150531', 'ev20240625', 'ev20250314'): continue
    a, b, z = np.load(f'{W}/before/{s}.npz'), np.load(f'{W}/after/{s}.npz'), np.load(f'flood/data/storms/{s}.npz'); _, ny, nx = b['rain'].shape; A = len(b['rain']); H = len(z['rain'])
    r, t, u = (np.concatenate([a[n], b[n]]).reshape(-1, ny * nx).astype(float) for n in ('rain', 'temp', 'sun')); f = f'flood/data/phase/{s}.npz'; ph = np.zeros(r.shape, 'u1')
    if os.path.exists(f): ph[-H - A:] = np.load(f)['phase'].reshape(H + A, -1)
    w, _ = G.snow(r, t, phase=ph); soil = np.stack([G.store(w, t, u, float(x) * k, shape=shape, drain=drain, start=.6)[0][-H - A:] for x in R], 1); q = lambda v: np.round(v * 100).astype('u2')
    paved = q(G.paved_runoff(w)[-H - A:]); soil = q(soil); same = [int(np.abs(x[:H].reshape(z[n].shape).astype(int) - z[n]).max()) for n, x in (('paved', paved), ('soil', soil))]
    np.savez_compressed(f'flood/data/after/{s}.npz', paved=paved[H:].reshape(A, ny, nx), soil=soil[H:].reshape(A, len(R), ny, nx), rain=q(r[-A:]).reshape(A, ny, nx)); print(s, 'rain after', r[-A:].sum(0).mean().round(1), 'soil after', (soil[H:].sum(0).mean() / 100).round(2), 'storm part differs by', same, flush=True)
