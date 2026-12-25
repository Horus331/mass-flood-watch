import numpy as np
from flood.pieces.dips import fill


def one(rain, basins=0., ha=1., paved=1., mm=(1, 4, 9), deep=.4, pipe=1e9):
    r = np.zeros((3, 1)); r[0] = rain; d, p = fill(np.array([ha]), np.array([paved]), np.array([mm]), np.array([deep]), np.array([basins]), np.array([pipe]), r, r * 0); return d[0], p[0]


def test_dry_stays_dry(): assert one(0, 1)[0] == 0
def test_no_drain_reaches_the_known_depths(): assert abs(one(4)[0] - .15) < 1e-9 and abs(one(9)[0] - .30) < 1e-9 and .05 < one(2.5)[0] < .15
def test_never_above_the_spill_level(): assert abs(one(500)[0] - .4) < 1e-9
def test_a_working_drain_keeps_light_rain_off(): d, p = one(5, basins=2); assert d == 0 and p < 1          # 25 m3 in the worst quarter hour, 27 m3 out
def test_strong_rain_beats_it(): d, p = one(40, basins=2); assert d > .3 and p > 1                         # 200 m3 in, 27 m3 out
def test_a_tight_pipe_counts(): assert one(5, basins=2, pipe=5.)[0] > one(5, basins=2)[0]
