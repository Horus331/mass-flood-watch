"""A brook's bed is open from square to square, also where a strip of ground holds a second low spot beside it."""
import numpy as np
from flood import water
from flood.pieces import terrain as T


def test_a_second_low_spot_is_no_wall():
    Z = np.full((30, 50), 10., 'f4'); bed = 5 - np.arange(50) * .01; Z[15] = bed; Z[14, 18:20] = bed[18:20]; Z[15, 19] = 9.; Z[14, 20] = 9.; Z[15, 20] = bed[20]; Z[14, 19] = bed[19]; Z[14, 12] = 4.5      # the bed changes its row at the side of a square; row 14 also holds a hole of its own
    Z[14, 20] = bed[20]; G = water.prepare(Z, k=10); on = np.zeros((3, 5), bool); on[1] = True; low = G['s'][..., 0]; assert G['zx'][1, 1, 0] > 8      # the wall, with water all along
    H = T.open_beds(G, on); assert all(H['zx'][1, c, 0] <= max(low[1, c], low[1, c + 1]) + 1e-4 for c in range(4)); assert (H['zy'] == G['zy']).all() and (H['zx'][[0, 2]] == G['zx'][[0, 2]]).all() and (H['zx'][1, :, 1:] == G['zx'][1, :, 1:]).all()
