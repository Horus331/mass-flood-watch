"""Street water on fine squares around the roads that the big run puts high (rules/finest.md). ARG file: {"experiment": "...yaml", "res": 1, "jobs": [[basin, storm, [roads], [i, n]], ...]} -> send/fine_<index>.npz: road, point number along it, water in m."""
import json, time
from pathlib import Path
import numpy as np
from flood import core


def main(arg, index, out):
    J = json.loads((core.HERE / arg).read_text()); O = Path(out, 'send'); O.mkdir(parents=True, exist_ok=True); conf = core.settings(core.HERE / J['experiment']); P = {}
    for k, v in conf['pieces'].items():      # every step up to the pipes, then the fine windows in place of the moving water
        P[k] = v
        if k == 'runoff': break
    t = time.time(); basin, storm, roads, part = J['jobs'][index]; tray = core.run({'pieces': {**P, 'fine': dict(use='streets', roads=roads, part=part, **{k: J[k] for k in ('res', 'hours', 'room', 'side') if k in J})}}, storm, {}, basin); R, d = tray['point_fine_m']; ok = np.isfinite(d)
    np.savez_compressed(O / f'{basin}_{storm}_{index}.npz', road=R[ok].astype('i4'), mm=np.minimum(d[ok] * 1000, 65000).astype('u2')); print(basin, storm, len(roads), 'roads', ok.sum(), 'points', round(100 * float((d[ok] > .15).mean()), 1), '% over 15 cm', round(time.time() - t), 's', flush=True)
