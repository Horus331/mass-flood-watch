"""The quick engine for plain squares gives the same water as the general one, and loses none."""
import numpy as np
from flood import water


def test_same_as_the_general_engine():
    g = np.random.default_rng(1); y, x = np.mgrid[:60, :70]; z = (.02 * x + .01 * y + 3 * np.exp(-((x - 30) ** 2 + (y - 25) ** 2) / 90.) * -1 + .1 * g.random((60, 70))).astype('f4') + 120; z[:5, :9] = np.nan; r = np.full((1, 60, 70), 50., 'f4'); s = np.zeros((60, 70), 'f4'); s[25, 30] = 3e4
    a = water.run(water.prepare(z, k=1, res=1., rough=.05), r, .5, sink=s, fast=3.); b = water.run_fine(z, 1., r, .5, rough=.05, sink=s, fast=3.); on = np.isfinite(z)
    assert a['steps'] == b['steps'] and abs(b['balance']) < 1e-4 and np.abs(np.maximum(a['top'] - z, 0)[on] - b['depth'][on]).max() < .003 and b['depth'][on].max() > .5
