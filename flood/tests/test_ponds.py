"""A pond keeps its level behind its dam, holds a flood back, and spills at the level the lidar saw."""
import numpy as np
from flood import water
from flood.pieces import terrain as T


def _valley():
    """2 m ground: a valley falling 1 in 100 to the east, with a pond of 120 x 200 m held by a dam that is 1 m higher than the water."""
    ny, nx = 200, 400; y, x = np.indices((ny, nx)); Z = 60 - .02 * x + np.abs(y - 100) * .06; Z[70:130, 100:200] = 57.4; Z[60:140, 200:204] = 58.4; return Z.astype('f4')


def test_a_pond_is_found_and_keeps_its_level():
    Z = _valley(); m = T.ponds(Z); assert m[80:120, 110:190].all() and m.sum() < 62 * 102
    k = 10; still = m.reshape(20, k, 40, k).mean((1, 3)) > .5; B, _, brook = T.brook_beds(Z, k, brook_m2=2e4, dig=True, pond=still); assert B[70:130, 100:200].min() >= 57.4 - .01      # the brook is not dug through it
    assert B[60:140, 200:204].min() < 57.45      # and the dam is open down to the water


def test_a_pond_holds_a_flood_back():
    Z = _valley(); k = 10; m = T.ponds(Z); still = m.reshape(20, k, 40, k).mean((1, 3)) > .5; out = {}
    for name, pond in (('through', None), ('pond', still)):
        B, _, _ = T.brook_beds(Z, k, brook_m2=2e4, dig=True, pond=pond); start = np.zeros((20, 40))
        if pond is not None: B[m] -= 1.5; start = (m * 1.5).reshape(20, k, 40, k).mean((1, 3))
        g = water.prepare(B, k=k, rough=.05); dry = water.run(g, np.zeros((1, 20, 40)), 1, start=start, open_edge=False); assert np.abs(dry['left'] - start).sum() * 400 < 20      # still water stays
        rain = np.zeros((3, 20, 40)); rain[0, 10, 1] = 3.6e6 / 400 * 2; rim = np.zeros((20, 40), 'f4'); rim[:, -1] = 1e7; out[name] = water.run(g, rain, 3, start=start, sink=rim, open_edge=False)['out_m3s']
    assert out['pond'][0] < .8 * out['through'][0], out


def test_a_real_piece_of_valley_does_not_leak():
    """The whole step on the made-up valley, set so that the dam cuts through the middle of a 20 m square: after two dry hours the pond still stands."""
    from flood.pieces import steps
    Z = np.roll(_valley(), 5, 1); Z[:, :5] = 60; here = steps.places, steps.T.openings, steps.T.hidden_culverts, steps.T.roads
    try:
        steps.T.openings = lambda Z, x, y: (Z, 0); steps.T.hidden_culverts = lambda Z, road: (Z, 0); steps.T.roads = lambda x, y, nx, ny: np.zeros((ny, nx), bool); entries, steps._entries = steps._entries, lambda *a: ([], None)
        o = steps.culverts_and_beds(dict(street_m=Z, ground_m=Z.copy(), box=(280000, 4680000, 800, 400), place='x'), brook_ha=2, pond_m=1.5)
    finally: _, steps.T.openings, steps.T.hidden_culverts, steps.T.roads = here; steps._entries = entries
    st = o['standing_m']; rim = np.zeros(st.shape, 'f4'); rim[:, -1] = 1e7; assert st.sum() > 5
    left = water.run(water.prepare(o['ground_m'], k=10, rough=.05), np.zeros((2,) + st.shape), 2, start=st, sink=rim, open_edge=False); assert left['out_m3s'].sum() * 3600 < .02 * st.sum() * 400
