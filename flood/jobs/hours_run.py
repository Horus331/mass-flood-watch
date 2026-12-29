"""A storm for the website: the same run as chain_run.py, with the water kept for every hour.
-> send/hours_<basin>_<storm>.npz, for the hour before the storm (0) and every hour of it:
   depth  [hour, y, x] cm above the lowest ground of each 20 m square; east, north [hour, y, x] m3/s across its east and north side; box, low, on
   road, xy, cm [hour, point]: water at the road points that ever get 5 cm or more, culverts that run over included"""
import time
import numpy as np
from flood import core, water
from flood.jobs import chain_run


def hours_of(H, tray, early):
    """The run hour by hour, from the last quiet hour on, and the roads read again in each of them with the model's own two pieces."""
    low = tray['grid']['s'][..., 0]; on = low < 9000; conf = core.settings(core.HERE / 'experiments/edges.yaml')['pieces']; opt = lambda n: {k: v for k, v in conf[n].items() if k != 'use'} if isinstance(conf[n], dict) else {}
    D, C = [], []
    for h in range(early - 1, len(H['top'])):
        t = dict(tray, level_m=np.where(on, np.maximum(H['top'][h], low), -9999.), flow_m3s=H['flow'][h].astype(float)); t.update(core.PIECES['roads.deepest']['f'](t, **opt('roads'))); t.update(core.PIECES['crossings.overtop']['f'](t, **opt('crossings')))
        C.append(np.clip(np.round(t['point_depth_m'][1] * 100), 0, 65535).astype('u2')); D.append(np.where(on, np.clip(np.round((t['level_m'] - low) * 100), 0, 65535), 0).astype('u2'))
    return np.stack(D), np.stack(C), t['point_depth_m'][0]


def main(arg, index, out):
    one = water.run; H = {}
    def run(*a, **k): H.clear(); return one(*a, hourly=H, **k)
    def keep(p, s, tray, O):
        from flood.pieces.steps import _kept
        t = time.time(); early = len(H['top']) - len(tray['water_in_mm']); D, C, R = hours_of(H, tray, max(early, 1)); wet = C.max(0) >= 5; xy = tray['road_points'][1][_kept(tray)]; low = tray['grid']['s'][..., 0]
        np.savez_compressed(O / f'hours_{p}_{s}.npz', depth=D, east=H['east'][max(early, 1) - 1:].astype('f2'), north=H['north'][max(early, 1) - 1:].astype('f2'), low=np.where(low < 9000, low, np.nan).astype('f4'), box=np.array(tray['box'], float), road=R[wet].astype('i4'), xy=xy[wet].astype('f8'), cm=C[:, wet]); print('hours kept', D.shape, round(time.time() - t), 's', flush=True)
    water.run = run
    try: chain_run.main(arg, index, out, keep)
    finally: water.run = one
