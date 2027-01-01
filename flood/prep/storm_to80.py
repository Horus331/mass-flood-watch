"""Rain and soil water of a storm carried on to hour 80 after its own first hour, for rivers that reach their top late (the Assabet at Maynard, rules/when.md). -> flood/data/to80/<storm>.npz: paved, soil, rain in 0.01 mm, the hours after the storm file, as prep/storm_after.py makes them for 24 hours.
Rain, temperature and sunlight from AORC, pulled again with the 60 days before. python -m flood.prep.storm_to80 <storm> ..."""
import os, shutil, sys, tempfile
from pathlib import Path
import numpy as np
from flood.pieces import ground as G
from flood.prep import aorc_storm
import json

C = json.load(open('flood/data/soil_store.json')); R = G.room(np.arange(8)); O = Path('flood/data/to80')


def main(s, fs, upto=80):
    z = np.load(f'flood/data/storms/{s}.npz', allow_pickle=True); H = len(z['rain']); A = int(z['lead']) + upto + 1 - H; k, shape, drain = C['p']; d = tempfile.mkdtemp(); aorc_storm.W = d
    try:
        aorc_storm.pull(s, str(z['t0'])[:13], H + A, fs); a = np.load(f'{d}/before/{s}.npz'); _, ny, nx = a['rain'].shape; r, t, u = (a[n].reshape(-1, ny * nx).astype(float) for n in ('rain', 'temp', 'sun'))
    finally: shutil.rmtree(d)
    w, _ = G.snow(r, t, phase=np.zeros(r.shape, 'u1')); q = lambda v: np.round(v * 100).astype('u2')
    soil = q(np.stack([G.store(w, t, u, float(x) * k, shape=shape, drain=drain, start=.6)[0][-H - A:] for x in R], 1)); paved = q(G.paved_runoff(w)[-H - A:])
    off = {n: [round(float(x[:H].sum(0).mean() / 100), 2), round(float(z[n].reshape(x[:H].shape).sum(0).mean() / 100), 2)] for n, x in (('paved', paved), ('soil', soil), ('rain', q(r[-H - A:])))}; O.mkdir(exist_ok=True)
    np.savez_compressed(O / f'{s}.npz', paved=paved[H:].reshape(A, ny, nx), soil=soil[H:].reshape(A, len(R), ny, nx), rain=q(r[-A:]).reshape(A, ny, nx)); print(s, 'hours added', A, 'rain in them', r[-A:].sum(0).mean().round(1), 'mm; inside the storm, here against its own file:', off, flush=True)


if __name__ == '__main__':
    import s3fs
    fs = s3fs.S3FileSystem(anon=True, config_kwargs=dict(max_pool_connections=40)); [main(s, fs) for s in sys.argv[1:]]
