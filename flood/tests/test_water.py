"""Made-up cases with known answers. A water engine that misses one of these is not used."""
import numpy as np, pytest
from flood import water


def test_still_lake_stays_still():
    r = np.random.default_rng(0); z = r.random((150, 150)) * 2; g = water.prepare(z); s = g['s']; v = np.maximum(3 - s, 0).mean(2)
    o = water.run(g, np.zeros((1, 30, 30)), 1, start=v, open_edge=False); assert abs(o['left'] - v).max() < 1e-3 and abs(o['top'] - 3).max() < 1e-3 and abs(o['balance']) < 1e-6


@pytest.mark.parametrize('S, n', [(.002, .03), (.01, .05), (.05, .1), (.15, .1)])
def test_rain_on_a_slope_reaches_the_textbook_depth(S, n):
    """Long plane, steady 50 mm/h: depth at distance x is (n q / sqrt(S)) ** 0.6 with q = rain x distance."""
    ny, nx = 6, 60; z = np.broadcast_to((nx * 5 - np.arange(nx * 5)) * 2 * S + 5, (ny * 5, nx * 5)).copy(); z[:5] = z[-5:] = np.nan; g = water.prepare(z, rough=n)
    o = water.run(g, np.full((1, ny, nx), 50.), 3); x = 40; q = 50 / 3.6e6 * (x + 1) * 10; want = (n * q / S ** .5) ** .6; got = water.level(o['left'][3, x], g['s'][3, x], 25)[0] - g['zx'][3, x, 0]   # steady depth where water passes from one square to the next
    assert abs(got / want - 1) < .10, (got, want); assert abs(o['balance']) < .01


def test_road_bank_holds_water_until_its_crest():
    """A 2 m wide bank, 1 m high, crosses the slope. A 10 m average would lose it. Water must stand behind it up to the crest and no higher than a few cm above."""
    z = np.broadcast_to(10 - np.arange(200) * .02, (50, 200)).copy(); z[:, 120] += 1; z[:5] = z[-5:] = 20; g = water.prepare(z); o = water.run(g, np.full((1, 10, 40), 100.), 8)
    crest = z[25, 120]; up = o['top'][5, 23]; assert crest - .02 < up < crest + .10, (up, crest); assert o['top'][5, 27] < crest - .5; assert abs(o['balance']) < .01


def test_dip_keeps_its_water_and_the_drain_empties_it():
    z = np.full((55, 55), 5.) + .02 * np.abs(np.arange(55) - 27) + .02 * np.abs(np.arange(55) - 27)[:, None]; g = water.prepare(z); rain = np.zeros((2, 11, 11)); rain[0] = 40
    a = water.run(g, rain, 2, open_edge=False); assert a['top'][5, 5] - 5 > .2; sink = np.zeros((11, 11)); sink[5, 5] = 5000; b = water.run(g, rain, 2, sink=sink, open_edge=False)
    assert b['top'][5, 5] < a['top'][5, 5] - .05 and abs(a['balance']) < 1e-6 and abs(b['balance']) < 1e-6; assert (b['taken'] <= 40 / 1e3 * 121).all() and (b['left'] >= 0).all()


def test_quick_level_is_the_plain_level():
    """water.c keeps the slice where the water stood; the level must be what the plain formula gives."""
    r = np.random.default_rng(3); g = water.prepare(np.sort(r.random((25, 25)) * 3, 0)); v = r.random((5, 5)) * 2; o = water.run(g, np.zeros((1, 5, 5)), 1e-6, start=v, open_edge=False); want = [[water.level(o['left'][y, x], g['s'][y, x], 25)[0] for x in range(5)] for y in range(5)]; assert abs(o['top'] - want).max() < 1e-3


def test_no_rain_no_water():
    o = water.run(water.prepare(np.random.default_rng(1).random((100, 100)) * 5), np.zeros((1, 20, 20)), 24); assert o['left'].sum() == 0 and o['steps'] < 1e6


def test_a_pipe_moves_water_and_loses_none():
    z = np.full((55, 55), 5.) + .02 * np.abs(np.arange(55) - 27) + .02 * np.abs(np.arange(55) - 27)[:, None]; z[:, 30:33] += 3; z[:, 33:] -= 3; g = water.prepare(z); rain = np.zeros((2, 11, 11)); rain[0] = 40
    a = water.run(g, rain, 2, open_edge=False); b = water.run(g, rain, 2, pipes=[[5, 5, 5, 9]], pipe_m3s=[.05], open_edge=False)
    assert 100 < b['carried'][0] <= .05 * 7200 + 1 and b['top'][5, 5] < a['top'][5, 5] and abs(b['balance']) < 1e-6
    c = water.run(g, rain, 2, pipes=[[5, 9, 5, 5]], pipe_m3s=[.05], open_edge=False); assert c['carried'][0] == 0      # not towards water that stands higher


def test_pipes_come_out_at_the_brook():
    from flood.pieces import terrain
    y, x = np.mgrid[:40, :40]; z = np.abs(x - 20) * .5 + y * .1; out = terrain.outfalls(z, np.ones(z.shape, bool), 20., brook_m2=20 * 20 * 60); r, c = np.divmod(out[30 * 40 + 3], 40); assert abs(c - 20) <= 1 and r <= 30
    far = out.reshape(40, 40); assert (z.ravel()[far] <= z + 1e-6).all(), 'no pipe runs uphill'


def test_a_brook_never_ends_in_a_hole():
    from flood.pieces import terrain
    y, x = np.mgrid[:400, :400]; z = np.abs(x - 200) * .1 + y * .02; z[200:210] += 2      # a road bank across the valley, with no culvert on the map
    q, n, _ = terrain.brook_beds(z, brook_m2=.02e6); assert n >= 1; f = terrain.fill(q); assert (f - q)[215:, 195:206].max() < .3 < (terrain.fill(z) - z).max()


def test_water_that_leaves_is_told_hour_by_hour():
    y, x = np.mgrid[:200, :200]; g = water.prepare(y * .04 + np.abs(x - 100) * .02, k=10); r = np.zeros((4, 20, 20), 'f4'); r[0] = 10; sink = np.zeros((20, 20), 'f4'); sink[0] = 1e7; o = water.run(g, r, 4, sink=sink, open_edge=False)
    assert len(o['out_m3s']) == 4 and o['out_m3s'].argmax() <= 1; assert abs(o['out_m3s'].sum() * 3600 - o['taken'].sum() * 400) < 1e-3 * o['fell'] and o['taken'].sum() * 400 > .5 * o['fell']


def test_bridges_are_put_back_and_underpasses_stay():
    from flood.pieces import terrain
    x = np.arange(0, 300, 2.); flat = np.full(len(x), 50.); b = flat.copy(); b[70:78] -= 3; assert abs(terrain.deck(b) - 50).max() < .01          # a 16 m gap 3 m deep
    u = 50 - np.maximum(4 - .08 * np.abs(x - 150), 0); assert abs(terrain.deck(u) - u).max() < .01                                             # an underpass with 8 % ramps
    s = 50 - .3 * np.exp(-((x - 150) / 12) ** 2); assert abs(terrain.deck(s) - s).max() < .01                                                   # a 30 cm street sag


def test_bends_in_a_brook_do_not_hold_water_back():
    """The same 1 m3/s down a 4 m wide bed with a turn at every second square runs as deep as down a straight one, whatever the time step."""
    ny, nx, k = 24, 40, 5; deep = []
    for bends in (False, True):
        r, c, path = 8, 1, [(8, 1)]
        while c < nx - 1:
            if bends and len(path) % 4 == 2: r += 1 if (len(path) // 4) % 2 else -1
            else: c += 1
            path.append((r, c))
        z = np.full((ny * k, nx * k), 60.)
        for i, (r, c) in enumerate(path):
            for r2, c2 in path[max(i - 1, 0):i + 1]: z[min(r, r2) * k + 2:max(r, r2) * k + 4, min(c, c2) * k + 2:max(c, c2) * k + 4] = np.minimum(z[min(r, r2) * k + 2:max(r, r2) * k + 4, min(c, c2) * k + 2:max(c, c2) * k + 4], 50 - .02 * i)
        g = water.prepare(z, rough=.04); rain = np.zeros((1, ny, nx)); rain[0, 8, 1] = 3.6e6 / 100
        for fast in (3., 99.):
            o = water.run(g, rain, 2, fast=fast); at = path[len(path) // 2 - 4:len(path) // 2 + 4]; deep.append(np.mean([water.level(o['left'][p], g['s'][p], 25)[0] - g['s'][p][0] for p in at]))
    print(deep); assert max(deep) / min(deep) < 1.15, deep
