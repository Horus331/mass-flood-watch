import os, subprocess, sys
import numpy as np


def _run(tmp, before, ahead, snow=()):
    """A made-up forecast: mm in the 24 hours before the cycle, mm in its 48 hours, hours with snow -> the storm file."""
    for d in ('rain/storms', 'rain/before', 'phase', 'out'): (tmp / d).mkdir(parents=True, exist_ok=True)
    shape = (3, 4); mm = np.zeros((48, *shape), 'f4'); mm[6:30] = ahead / 24; r = np.concatenate([np.zeros((1440, *shape), 'f4'), mm]); r[1416:1440] = before / 24; temp = np.full(r.shape, 8., 'f4'); ph = np.ones((48, *shape), 'u1'); ph[list(snow)] = 2
    np.savez(tmp / 'rain/storms/fc.npz', mm=mm, lat=np.arange(3.), lon=np.arange(4.), t0='2026-12-27T07'); np.savez(tmp / 'rain/before/fc.npz', rain=r, temp=temp, sun=np.zeros_like(r)); np.savez(tmp / 'phase/fc.npz', phase=ph)
    subprocess.run([sys.executable, '-m', 'flood.prep.storm_runoff', '0', '1', 'fc'], check=True, env=dict(os.environ, RAIN=str(tmp / 'rain'), OUT=str(tmp / 'out'), PHASE=str(tmp / 'phase'))); return np.load(tmp / 'out/fc.npz')


def test_a_forecast_made_while_it_rains(tmp_path):
    """With 1 mm or more in the day before the cycle the file begins 24 hours earlier; the forecast's rain-or-snow does not (this stopped the chain in the middle of a storm, found by the hourly check)."""
    dry = _run(tmp_path / 'a', 0, 48); assert dry['rain'].shape[0] == 48 and int(dry['lead']) == 0
    wet = _run(tmp_path / 'b', 24, 48); assert wet['rain'].shape[0] == 72 and int(wet['lead']) == 24 and str(wet['t0']).startswith('2026-12-26T07'); assert abs(wet['rain'][:24].sum(0).mean() / 100 - 24) < .2 and abs(wet['rain'][24:].sum(0).mean() / 100 - 48) < .2
    snow = _run(tmp_path / 'c', 24, 48, range(15, 20)); less = (snow['paved'].astype(int) - wet['paved']).mean((1, 2)); assert (less[24 + 15:24 + 20] < -50).all() and (less[:24 + 15] == 0).all()
