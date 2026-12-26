"""A made-up valley with a dam across it: the wall holds, and the outlet lets out no more than it may."""
import numpy as np
from flood import water
from flood.pieces import steps as S


def test_dam_holds_and_lets_out_only_its_most():
    ny, nx = 200, 400; y, x = np.indices((ny, nx)); Z = (60 - .01 * x * 2 + .02 * np.abs(y - 100) * 2 + 0.).astype('f4')      # a valley that runs east, in 2 m squares
    Z[:, 240:246] = np.maximum(Z[:, 240:246], 66)                                          # the dam as the lidar sees it
    d = dict(name='made up', pool=[2 * 200, 200], foot=[2 * 290, 200], wall=[[486, 0], [486, 399]], crest_m=66, most_m3s=2.)
    i = (np.linspace(200, 290, 200)).astype(int); Z[98:103, i] = np.minimum(Z[98:103, i], 55.5)      # the way of the brook, cut through
    D = S._walls(Z, [d], 0, 0, 10); assert D.shape == (1, 5) and D[0, 4] == 2
    g = water.prepare(Z, k=10, rough=.05); rain = np.zeros((6, 20, 40), 'f4'); rain[:3, :, :20] = 60; sink = np.zeros((20, 40), 'f4'); sink[:, -1] = 1e7
    o = water.run(g, rain, 6, sink=sink, pipes=D[:, :4].astype(int), pipe_m3s=D[:, 4:].T, open_edge=False); out = o['out_m3s']
    assert abs(o['balance']) < 1e-3 and 0 < out.max() <= 2.01                               # 60 mm/h on 16 ha is 2.7 m3/s: more than the outlet takes
    assert o['left'][:, :24].sum() > 5 * o['left'][:, 25:].sum()
