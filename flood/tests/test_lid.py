"""A covered tunnel: what comes in at its upper end comes out at its lower end, and the street above is whole."""
import numpy as np
from flood.pieces import terrain as T


def test_water_of_a_tunnel_comes_out_at_its_end():
    k, ny, nx = 10, 12, 40; x = np.arange(nx * k) * 2.; Z = np.repeat((50 - .02 * x)[None], ny * k, 0).astype('f4'); Z += (np.abs(np.arange(ny * k) - 60) * .05)[:, None].astype('f4'); cut = Z.copy(); cut[59:62, 100:300] -= 4; cut[59:62] = np.minimum.accumulate(cut[59:62], 1)      # a valley that runs east; the tunnel lies between 200 and 600 m
    tunnel = np.zeros((ny, nx)); tunnel[5:7, 10:30] = 2.; tunnel[:, 20] = 0; below, low, end, goes = T.lidded(cut, k, tunnel, brook_m2=1e4)
    u = np.flatnonzero(below); assert all(not below.ravel()[end[i]] and end[i] % nx >= 30 for i in u)
    assert goes and all(a % nx < 10 and b % nx >= 30 for a, b in goes if a // nx in (5, 6) and a % nx < 10) and any(a % nx == 9 for a, _ in goes)
    o = np.setdiff1d(np.arange(ny * nx), u); assert (end[o] == o).all()


def test_a_drain_ends_in_the_tunnel_below_it():
    Z = np.full((200, 200), 10., 'f4'); Z += (np.arange(200) * .01)[:, None].astype('f4'); Z[90:110, 90:110] -= 1; under = Z.copy(); under[:, 130:132] = 5; road = np.ones(Z.shape, bool)
    a, b = T.street_drains(Z, road, 10)[0], T.street_drains(Z, road, 10, under=under)[0]; assert len(b) == 1 and b[0][3] == 13 and (len(a) == 0 or a[0][3] != 13)
