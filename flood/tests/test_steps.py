"""The engine with time steps of its own per block (steps.c) against plain.c with short steps."""
import numpy as np
from flood import water


def _hill(n=150):
    y, x = np.mgrid[:n, :n]; z = 20 + .01 * x + .004 * y + .4 * np.sin(x / 9.) * np.cos(y / 13.); z[:, 70:73] -= .8; z[40:60, 20:45] = np.nan; return z.astype('f4')      # slopes, hollows, a ditch and a house


def test_same_water():
    z = _hill(); k = dict(rough=.04, fast=3.); a = water.run_fine(z, 3, [60.], .5, cfl=.15, **k); b = water.run_fine(z, 3, [60.], .5, cfl=.7, own=True, **k); d = np.abs(a['depth'] - b['depth'])[np.isfinite(z)]
    assert abs(b['balance']) < 1e-3 and d.mean() < .002 and np.percentile(d, 99) < .03 and b['work'] < 1


def test_nothing_lost_in_a_closed_box_and_still_water_stays():
    z = _hill(); start = np.where(np.isfinite(z), .2, 0).astype('f4'); o = water.run_fine(z, 3, [0.], .5, start=start, open_edge=False, own=True, cfl=.7); assert abs(o['left'].sum() / start.sum() - 1) < 1e-4
    flat = np.full((80, 100), 5., 'f4'); o = water.run_fine(flat, 3, [0.], .2, start=.5, open_edge=False, own=True, cfl=.7); assert np.abs(o['left'] - .5).max() < 1e-4


def test_sink_and_rim():
    z = np.full((64, 64), 3., 'f4'); s = np.zeros_like(z); s[30:34, 30:34] = 1e5; o = water.run_fine(z, 3, [50.], .5, sink=s, open_edge=False, own=True, cfl=.7); assert o['taken'][30:34, 30:34].sum() > 0 and o['taken'].sum() == o['taken'][30:34, 30:34].sum() and abs(o['balance']) < 1e-3
    o = water.run_fine(z, 3, [0.], .5, start=.3, open_edge=True, hold=np.full(z.shape, .2, 'f4'), own=True, cfl=.7); assert .19 < o['left'].mean() < .25
