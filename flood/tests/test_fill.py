"""The beds fill until what comes in also leaves, and the storm starts from there."""
import numpy as np
from flood import water
from flood.pieces import steps as S


def tray():
    z = np.repeat((20 - np.arange(900) * .004)[None], 60, 0).astype('f4'); z[:25] += 3; z[35:] += 3; z[25:35, 400:600] = np.minimum(z[25:35, 400:600], z[30, 599] - 1.5)      # a river with a long deep pool in it
    g = water.prepare(z, k=10, rough=.04); q = np.zeros((6, 90)); q[3, 1] = .9; none = np.zeros((0, 4), int)
    return dict(storm='aug2021', place='01095220', grid=g, box=(0., 0., 1800., 120.), water_in_mm=np.zeros((3, 6, 90), 'f4'), street_pipes=(none, np.zeros((3, 0))), sags=none, flood_dams=np.zeros((0, 5)), inflow=[], closed_edge=np.zeros((6, 90), bool), standing_m=np.zeros((6, 90)), river_start=(q, 2))


def test_the_pool_is_full_before_the_storm():
    a, b = (S.moving(tray(), fill=f)['outflow']['m3s'] for f in (0, .95)); assert a[0] < .5 and .8 < b[0] < .95 and len(a) == len(b) == 3
