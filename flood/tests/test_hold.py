"""A window on a river must not lower it: with the level outside given, the water at the way out stays at it; without, it falls."""
import numpy as np
from flood import water


def test_hold():
    x = np.arange(100); z = np.repeat((10 - .002 * x)[None], 20, 0).astype('f4'); z[[0, -1]] = np.nan; z[:, 0] = np.nan; rain = np.zeros(z.shape, 'f4'); rain[1:-1, 1] = 2 / 18 * 3.6e6 / 4; start = np.where(np.isfinite(z), np.maximum(12 - np.nan_to_num(z), 0), 0).astype('f4')
    free = water.run_fine(z, 2., [rain], 1., rough=.04, start=start, fast=3.)['left']; held = water.run_fine(z, 2., [rain], 1., rough=.04, start=start, fast=3., hold=start)['left']
    level = lambda v: float(np.nanmedian((v + z)[5:-5, 90])); assert abs(level(held) - 12) < .15 and level(free) < 11.3
