import numpy as np
from flood.checks import stored_map as S


def test_no_rain_no_water():
    """Dry sky and a dry town run: nothing under water, whatever the maps hold; at a map's own rain and water the map itself comes back; beyond the last map the last one."""
    g = np.random.default_rng(1); a = g.integers(0, 90, (20, 30)).astype(float); b = a + g.integers(0, 60, a.shape); a20, b20 = np.where(a > 40, a, 0), np.where(b > 40, b, 0); low, high = np.full(a.shape, 17.), np.full(a.shape, 63.); M = [(a, a20), (b, b20)]; at = lambda mm, live: S.ladder(M, [low, high], np.full(a.shape, float(mm)), live)
    assert at(0, 0 * a).max() == 0 and np.allclose(at(63, b20), b) and np.allclose(at(17, a20), a) and np.allclose(at(200, b20), b); m = at(40, 0 * a); assert (m >= a - 1e-3).all() and (m <= b + 1e-3).all()
    assert np.allclose(at(8.5, 0 * a), a / 2)


def test_water_below_the_road_is_not_on_it():
    R = dict(xy=np.array([[4.5, 4.5], [4.5, 13.5]]), rise=np.full((2, 9), 32767)); R['rise'][0, 5] = -50; R['rise'][1, 4] = 5; M = np.full((6, 4), 60.); assert S.on_road(M, R, dict(x0=0, y0=0, res=3)).tolist() == [10., 60.]


def test_the_town_run_finds_its_own_rung():
    """Ladder by the town run: a live run as wet as a map reads that map, a dry one reads dry ground, and where no map has town water the rain decides."""
    g = np.random.default_rng(2); a20 = np.where(g.random((120, 120)) > .5, 40., 0); b20 = a20 * 2 + 5; M = [(a20 + 3, a20), (b20 + 9, b20)]; z = 0 * a20
    assert np.allclose(S.stage(M, a20, z), 1, atol=1e-3) and np.allclose(S.stage(M, b20, z), 2, atol=1e-3) and S.stage(M, z, z).max() < 1e-3
    N = [(z + 30, z), (z + 60, z)]; r = S.rank([z + 17, z + 63], z + 40); assert np.allclose(S.stage(N, z, r), r, atol=1e-5) and np.allclose(r, 1.5)


def test_the_reference_stays_the_ten_year_map(tmp_path, monkeypatch):
    """Two or three maps in the ladder: the one stored map it is measured against is the 10-year map in both."""
    import json
    from flood import core; from flood.site import pack
    g = np.random.default_rng(3); h = 99; a = json.dumps(dict(x0=0., y0=0., res=3)); xy = np.array([[6. + 3 * i, 150.] for i in range(90)]); d = tmp_path / 'results/x'; d.mkdir(parents=True); (tmp_path / 'results/everywhere_roads').mkdir(); base = g.integers(0, 60, (h, h)).astype(float)
    for s, k in (('ordinary25', .3), ('design10', 1.), ('design500', 2.5), ('live', .9)): top = pack.code(base * k, 3); cm = S.CM[top][50, 2:92].astype(int); np.savez(d / f'b_{s}_3m.npz', top=top, top20=top, dry=np.zeros((h, h), bool), about=a, xy=xy, cm=cm, cm20=cm, road=np.arange(90) // 9)
    np.savez(tmp_path / 'results/everywhere_roads/b_3m.npz', road=np.arange(90) // 9, xy=xy, rise=np.where(np.arange(9) == 4, 0, 32767)[None].repeat(90, 0).astype('i2'), about=a); monkeypatch.setattr(core, 'HERE', tmp_path); monkeypatch.setattr(S, 'most_rain', lambda s, x, y, hours=3: np.full(np.shape(x), dict(ordinary25=17., design10=63., design500=128., live=55.)[s]))
    two, three = (S.main('b', n, 'live', '3m', 'results/x') for n in ('ordinary25,design10', 'ordinary25,design10,design500')); assert two['closed, stored map moved'] == three['closed, stored map moved'] and 'closed, design500 moved' in three
