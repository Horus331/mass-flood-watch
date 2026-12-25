import numpy as np
from flood.checks import river
from flood.pieces import ground


def test_flat_river_and_wet_model_scores_badly():
    flat = np.full(40, 3.); assert river.above_line(flat, 50) == 0
    a, z = river.hours([10], [22], [10], 200); assert z[0] - a[0] >= 24, 'the window must stay open when the river does not rise'
    err, mid, _ = river.ratios([8., 10., 12.], [0., 0., 0.]); assert err > 2 and mid > 8


def test_model_that_is_the_river_scores_exactly():
    rng = np.random.default_rng(0); q = river.as_river(rng.exponential(1, 60), .9); mm = river.above_line(q * 50 / 3.6, 50); assert mm > 0; assert np.allclose(river.ratios([mm], [mm]), (0, 1, 1))


def test_sand_sheds_less_than_clay():
    rain = np.zeros((24 * 40, 2)); rain[::72] = 8; rain[-48:-36] = 7.; temp = np.full(rain.shape, 14.); sun = np.full(rain.shape, 120.)
    room = ground.room(np.array([1, 4])); out, _ = ground.store(rain, temp, sun, room, shape=.1, drain=.3); s = out[-48:].sum(0); assert s[0] < .5 * s[1], s
