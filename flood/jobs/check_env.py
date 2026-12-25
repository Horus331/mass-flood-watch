"""What this machine has: packages the new model needs, cores, memory, graphics cards, and whether it can fetch a lidar tile. ARG not used."""
import importlib, os, json, subprocess, time
from pathlib import Path


def main(arg, index, out):
    d = {}
    for m in ('numpy', 'scipy', 'numba', 'shapely', 'pyproj', 'rasterio', 'affine', 'yaml', 'torch', 'cupy'):
        try: d[m] = getattr(importlib.import_module(m), '__version__', 'yes')
        except Exception as e: d[m] = 'missing: ' + repr(e)[:80]
    d['cores'] = len(os.sched_getaffinity(0)); d['gpu'] = subprocess.run('nvidia-smi --query-gpu=name,memory.total --format=csv,noheader', shell=True, capture_output=True, text=True).stdout.strip()
    try:
        from flood.pieces import terrain as T; t = time.time(); d['tile'] = [int(x) for x in T.tile(180, 3133).shape]; d['tile_s'] = round(time.time() - t, 1)
    except Exception as e: d['tile'] = repr(e)[:300]
    try:
        import numpy as np; from flood import water; g = water.prepare(np.random.default_rng(0).random((2000, 2000)) * 2); r = np.full((1, 400, 400), 20.); water.run(g, r, .001); import numba; d['speed_ns'] = {}
        for n in sorted({1, 4, 8, 16, 32, 64, numba.config.NUMBA_NUM_THREADS}):
            if n <= numba.config.NUMBA_NUM_THREADS: numba.set_num_threads(n); t = time.time(); o = water.run(g, r, .2); d['speed_ns'][n] = round((time.time() - t) / o['steps'] / 160000 * 1e9, 1)
    except Exception as e: d['water'] = repr(e)[:300]
    Path(out, 'send').mkdir(parents=True, exist_ok=True); Path(out, 'send', 'env.json').write_text(json.dumps(d, indent=1)); print(d)
