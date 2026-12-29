"""How much the rivers carry just before each storm: the middle of all river gauges we have, m3/s per km2 of land, at the first hour of the storm file; and the middle of every month, for comparison only: a storm without gauge data is left out until it has them. -> flood/data/base_flow.json
Run: python -m flood.prep.base_flow"""
import glob, json, os, numpy as np
from pathlib import Path

F = np.load('flood/data/usgs_flow.npz'); B = json.load(open('flood/data/usgs_basins.json')); G = [g for g in B if g in F.files and B[g]['geometry']]; Q = np.stack([F[g] / B[g]['km2'] for g in G]); t0 = np.datetime64(int(F['t0']), 's').astype('datetime64[h]')
month = (t0 + np.arange(Q.shape[1])).astype('datetime64[M]').astype(int) % 12; out = {'month': [round(float(np.nanmedian(Q[:, month == m])), 4) for m in range(12)]}
E = np.load('flood/data/usgs_early.npz'); g_ = [g for g in E.files if g in B]; Q_ = np.stack([E[g] / B[g]['km2'] for g in g_]); t_ = np.datetime64(int(E['t0']), 's').astype('datetime64[h]')      # the ten rivers of the soil piece, late 2007 to 2013
days = json.load(open('flood/data/usgs_days.json')) if os.path.exists('flood/data/usgs_days.json') else {}      # storms outside those years: the mean of the day before
was = json.load(open('flood/data/base_flow.json')) if os.path.exists('flood/data/base_flow.json') else {}
for f in sorted(glob.glob('flood/data/storms/*.npz')):
    h = int((np.datetime64(str(np.load(f)['t0'])[:13]) - t0) / np.timedelta64(1, 'h')); q = Q[:, h] if 0 <= h < Q.shape[1] else np.array(list(days.get(Path(f).stem, {}).get('flow', {0: np.nan}).values()))
    e = int((np.datetime64(str(np.load(f)['t0'])[:13]) - t_) / np.timedelta64(1, 'h')); q = Q_[:, e] if h < 0 <= e < Q_.shape[1] else q; need = 5 if h < 0 else 10
    if np.isfinite(q).sum() >= need: out[Path(f).stem] = round(float(np.nanmedian(q)), 4)
    elif Path(f).stem in was: out[Path(f).stem] = was[Path(f).stem]
    else: print(Path(f).stem, 'has no gauge day yet: left out, so that no run starts from a guess (jobs/usgs_days.py fetches it)')
out.update({k: was[k] for k in out if k in was})      # a value that runs have used stays; delete the file to make all again
json.dump(out, open('flood/data/base_flow.json', 'w'), indent=0); print(out)
