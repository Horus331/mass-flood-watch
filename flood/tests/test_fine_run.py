import json
import numpy as np
from flood.site import fine_run as F


def test_heavy_hours():
    """The hour before the first 1 mm to three hours after the last 2.5 mm, as numbers that JSON can hold; a weak storm still gets its six wettest hours."""
    r = np.zeros(40); r[10:15] = [1, 5, 9, 3, 1]; h = F.heavy(r); json.dumps(h); assert h == (10, 17)
    r = np.zeros(40); r[20:26] = .5; assert F.heavy(r) == (21, 26); r = np.full(12, 5.); assert F.heavy(r) == (1, 12)


def test_later_water_moves_with_the_town_run():
    """A square that goes on rising in the town run rises as much on fine squares; one that gets wet only later stands at the town run's level; a falling one keeps its highest."""
    up = lambda A: A; dep = np.zeros((4, 1, 4), 'f4'); dep[:, 0] = [[.1, .1, 0, 0], [.5, .5, 0, 0], [.9, .3, .6, 0], [.7, .2, .4, 0]]; G = np.array([[10.2, 10., 10.1, 10.]]); o = dict(hours=(1, 1), dep=dep, low=np.full((1, 4), 10.), up=up, G=G, top=np.array([[.4, .6, 0., 0.]]))
    t = F.after(o, np.array([[.35, .5, 0., 0.]]), np.ones((1, 4), bool)); assert np.allclose(t, [[.75, .6, .5, 0]])


def test_runs_on_until_the_river_has_topped():
    """Where most water tops after the rain, the fine hours go on to it; a place that tops early keeps its hours; dry ground too."""
    d = np.zeros((21, 10, 10), 'u2'); d[1:, :, :5] = 40; d[1:, :, 5:] = (np.minimum(np.arange(1, 21), 15) * 10)[:, None, None]; z = dict(depth=d, box=[0, 0, 200, 200]); assert F.until(z, (0, 0, 200, 200), (1, 6)) == (1, 15) and F.until(z, (0, 0, 100, 200), (1, 6)) == (1, 6) and F.until(dict(z, depth=d * 0), (0, 0, 200, 200), (1, 6)) == (1, 6)


def test_goes_on_while_the_fine_river_rises():
    a = np.full((10, 10), .5); b = a.copy(); b[0, :3] += .02; assert F.rising(a, b) and not F.rising(a, a) and not F.rising(a, a - .1); b = a.copy(); b[0, 0] += .02; assert not F.rising(a, b)
