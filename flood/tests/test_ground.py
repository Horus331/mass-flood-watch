import numpy as np
from flood.pieces import ground as G
R = np.random.default_rng(0); H, N = 2000, 7; rain = np.where(R.random((H, N)) < .1, R.gamma(1, 3, (H, N)), 0.); temp = 10 + 12 * np.sin(np.arange(H) / 300)[:, None] + np.zeros((1, N)); sun = np.full((H, N), 150.)


def test_paving_sheds_all_but_a_film(): o = G.paved_runoff(rain); assert (o <= rain + 1.5).all() and .75 < o.sum() / rain.sum() < 1
def test_snow_keeps_every_drop(): w, s = G.snow(rain, temp); assert np.allclose(w.sum(0) + s[-1], rain.sum(0)) and (s >= 0).all()
def test_store_never_sheds_more_than_it_rains(): o, w = G.store(rain, temp, sun, 100.); assert (o >= 0).all() and (o <= rain + 1e-9).all() and (w >= 0).all() and (w <= 1).all()
def test_wet_soil_sheds_more_than_dry():
    x = np.zeros((48, 1)); x[:10] = 5; a = G.store(x, x * 0, x * 0, 100., start=.9)[0].sum(); b = G.store(x, x * 0, x * 0, 100., start=.2)[0].sum(); assert a > 3 * b > 0
def test_full_soil_sheds_everything(): x = np.full((5, 1), 10.); assert np.allclose(G.store(x, x * 0 - 20, x * 0, 50., start=1., drain=0.)[0], 10)


def test_a_weather_model_can_say_rain_or_snow():
    p = np.array([[5.], [5.], [5.]]); t = np.array([[-1.], [-1.], [3.]]); w, s = G.snow(p, t, phase=np.array([[1], [0], [2]], 'u1'))
    assert w[0, 0] == 5 and w[1, 0] == 0 and s[1, 0] == 5 and np.isclose(w.sum() + s[-1, 0], 15) and w[2, 0] < 1      # rain in cold air; snow by the rule; snow in warm air melts slowly
