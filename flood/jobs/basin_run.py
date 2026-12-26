"""One small river basin, all its storms. ARG file: {"experiment": "...yaml", "storms": [...]}; the index picks the basin among those that hold roads of these storms.
-> send/<basin>.npz: for each storm its roads and their score; send/points_<basin>.npz: water every 2 m along the roads, in cm, 255 = 2.55 m or more."""
import json, time
from pathlib import Path
import numpy as np
from flood import core, places, run, score


def keep_points(O):
    """Saves the water at every road point of a basin, storm after storm, in cm, and every brook crossing (contract.yaml)."""
    seen = {}
    def look(p, s, tray):
        r, d = tray['point_depth_m']; pts = seen.setdefault(p, {}); pts['road'] = r.astype('i4'); pts[s] = np.clip(np.round(d * 100), 0, 255).astype('u1'); pts[s + '_brooks'] = tray['crossings'].astype('f4'); np.savez_compressed(O / f'points_{p}.npz', **pts)
    return look


def main(arg, index, out):
    J = json.loads((core.HERE / arg).read_text()); S = {}; [S.update({n: set(v['roads']) for n, v in score.truth(w)['storms'].items()}) for w in ('open', 'tuning')]; R = {n: set(places.place(n)[1].tolist()) for n in places.names()}; need = {n: [s for s in J['storms'] if r & S[s]] for n, r in R.items()}; name = sorted(n for n in need if need[n])[index]
    O = Path(out, 'send'); O.mkdir(parents=True, exist_ok=True); t = time.time(); print(name, need[name], flush=True)
    run.run_place(core.settings(core.HERE / J['experiment']), name, need[name], out=O, look=keep_points(O)); print('done', round(time.time() - t), 's')
