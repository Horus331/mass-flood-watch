import numpy as np
from flood.checks import stored_map as S


def test_no_rain_no_water():
    """Dry sky and a dry town run: nothing under water, whatever the maps hold; at a map's own rain and water the map itself comes back; beyond the last map the last one."""
    g = np.random.default_rng(1); a = g.integers(0, 90, (20, 30)).astype(float); b = a + g.integers(0, 60, a.shape); a20, b20 = np.where(a > 40, a, 0), np.where(b > 40, b, 0); low, high = np.full(a.shape, 17.), np.full(a.shape, 63.); M = [(a, a20), (b, b20)]; at = lambda mm, live: S.ladder(M, [low, high], np.full(a.shape, float(mm)), live)
    assert at(0, 0 * a).max() == 0 and np.allclose(at(63, b20), b) and np.allclose(at(17, a20), a) and np.allclose(at(200, b20), b); m = at(40, 0 * a); assert (m >= a - 1e-3).all() and (m <= b + 1e-3).all()
    assert np.allclose(at(8.5, 0 * a), a / 2)


def test_water_below_the_road_is_not_on_it():
    R = dict(xy=np.array([[4.5, 4.5], [4.5, 13.5]]), rise=np.full((2, 9), 32767)); R['rise'][0, 5] = -50; R['rise'][1, 4] = 5; M = np.full((6, 4), 60.); assert S.on_road(M, R, dict(x0=0, y0=0, res=3)).tolist() == [10., 60.]
