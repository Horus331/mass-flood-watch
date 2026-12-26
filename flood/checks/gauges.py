"""The whole model above a river gauge, against the measured flow (rules/rivers.md): only what leaves at the gauge counts, `elsewhere` is the share that leaves over the rest of the rim. python -m flood.checks.gauges <gauge> <storm,storm> [experiment.yaml] [folder]"""
import json, sys, time
from pathlib import Path
import numpy as np
from flood import core, places
from flood.checks import river


def measured(gauge, storm, more=0):
    """Hourly flow (m3/s) over the storm's hours."""
    F = np.load(places.ROOT / 'flood/data/usgs_flow.npz'); z = np.load(places.ROOT / f'flood/data/storms/{storm}.npz'); h = int((np.datetime64(str(z['t0'])[:13]) - np.datetime64(int(F['t0']), 's').astype('datetime64[h]')) / np.timedelta64(1, 'h')); return F[gauge][h:h + z['rain'].shape[0] + 1 + more].astype(float)


def compare(model, real, km2):
    """Storm water only: both flows above the same rising line. -> highest flow and its hour, and mm, model then river"""
    line = lambda q: np.maximum(q - q[0] - river.SLOPE * km2 * np.arange(len(q)), 0); m, r = line(np.r_[model[0], model]), line(real); return dict(model=round(float(m.max()), 2), river=round(float(r.max()), 2), model_hour=int(m.argmax()), river_hour=int(r.argmax()), model_mm=round(float(river.above_line(np.r_[model[0], model], km2)), 2), river_mm=round(float(river.above_line(real, km2)), 2))


def main(gauge, storms, experiment='experiments/base.yaml', out=None):
    conf = core.settings(core.HERE / experiment); r = conf['pieces']['runoff']; conf['pieces']['runoff'] = dict(r if isinstance(r, dict) else dict(use=r), after=True); w = conf['pieces']['water']; conf['pieces']['water'] = dict(w if isinstance(w, dict) else dict(use=w), outlet_m=150); keep = {}; res = {}; km2 = json.loads((places.ROOT / 'flood/data/usgs_basins.json').read_text())[gauge]['km2']
    for s in storms:
        r = measured(gauge, s, 24 * (places.ROOT / f'flood/data/after/{s}.npz').exists())
        if not np.isfinite(r).all(): print(gauge, s, 'no river data', flush=True); continue
        t = time.time(); o = core.run(conf, s, keep, gauge)['outflow']; m = o['m3s']; res[s] = dict(compare(m, r, km2), elsewhere=round(o['elsewhere'], 3), flow=np.round(m, 2).tolist()); print(gauge, s, {k: v for k, v in res[s].items() if k != 'flow'}, round(time.time() - t), 's', flush=True)
        if out: Path(out).mkdir(parents=True, exist_ok=True); Path(out, f'{gauge}_{storms[0]}.json').write_text(json.dumps(res))
    return res


if __name__ == '__main__': main(sys.argv[1], sys.argv[2].split(','), *sys.argv[3:])
