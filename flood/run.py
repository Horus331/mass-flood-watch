"""Run one experiment.  python -m flood.run experiments/base.yaml --place 010700040204 --storms sep2023,aug2021 [--out folder]
Without --place it lists the places. Results: one file per place, for each storm the roads and their score."""
import argparse, json, time
from pathlib import Path
import numpy as np
from . import core, places


def run_place(conf, place, storms, out=None, say=print, sent='work/outflow', look=None):
    keep, res = {}, {}; Path(sent).mkdir(parents=True, exist_ok=True)
    for s in storms:
        t = time.time(); tray = core.run(conf, s, keep, place); v = tray['road_score']; res[s] = v; np.savez_compressed(Path(sent, f'{place}_{s}.npz'), **tray['outflow'])     # for the basin below
        say(s, f"{tray['rain_mm']:.0f} mm of rain, {len(v)} roads, {100 * np.mean([d > .15 for d in tray['road_depth_m'].values()] or [0]):.1f} % over 15 cm, {time.time() - t:.0f} s", flush=True)
        if look: look(place, s, tray)
        if out: Path(out).mkdir(parents=True, exist_ok=True); np.savez_compressed(Path(out, f'{place}.npz'), **{f'{k}_{n}': a for k, r in res.items() for n, a in (('road', np.array(list(r), 'i4')), ('value', np.array(list(r.values()), 'f4')))})
    return res


if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('experiment'); a.add_argument('--place'); a.add_argument('--storms', default='sep2023'); a.add_argument('--out'); a = a.parse_args()
    if not a.place: print('\n'.join(places.names()))
    else: run_place(core.settings(core.HERE / a.experiment if not Path(a.experiment).exists() else a.experiment), a.place, a.storms.split(','), a.out)
