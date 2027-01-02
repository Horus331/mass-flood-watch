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


def test_first_and_last_hour_with_15_and_30_cm():
    d = np.zeros((4, 1, 3), 'u2'); d[:, 0, 0] = [10, 20, 40, 20]; d[:, 0, 1] = [0, 15, 0, 0]; S = F.spans(d, 3, [(7, np.array([[.31, 0., .2]])), (8, np.array([[.1, 0., 0.]]))]); g = {k: v[0].tolist() for k, v in S.items()}
    assert g == dict(since=[4, 4, 7], until=[7, 4, 7], since30=[5, 255, 255], until30=[7, 255, 255])


def test_water_on_the_road_by_the_hour():
    """No hour deeper than the deepest water, dry points left out, 30 cm never by rounding; a culvert that runs over counts."""
    from flood.site import everywhere as V, pack, storm as st
    R, P = np.array([1, 1, 2, 3]), np.array([[0., 0], [9, 0], [30, 0], [60, 0]]); D = [np.array([.05, .1, .0, .02]), np.array([.29, .4, .0, .05]), np.array([.30, .2, .0, .0])]; by = dict(R=R, P=P, read=lambda f: f); key = list(st.near(R, P))[2]
    at, c = V.road_hours(by, [None, *[lambda d=d: d for d in D]], np.array([30, 38, 31, 5]), {key: np.array([0, 0, 31, 0])}); assert at.tolist() == [0, 1, 2]; q = pack.CM[c]; assert q.shape == (3, 4) and q[0].tolist() == [0, 0, 27, 30] and q[1].tolist()[1:] == [9, 39, 21] and q[2].tolist() == [0, 0, 30, 0]


def test_a_square_drawn_with_15_or_30_cm_has_an_hour():
    """The top came inside an hour, or rounding drew it deeper: the one hour that ends deepest. Squares with their own hours keep them, and the order holds."""
    d = np.zeros((4, 1, 4), 'u2'); d[:, 0, 0] = [3, 14, 13, 0]; d[:, 0, 1] = [0, 20, 28, 20]; d[:, 0, 2] = [20, 40, 20, 0]; d[:, 0, 3] = [5, 5, 5, 5]
    S = F.spans(d, 1, [(5, np.array([[.1, .1, .1, .145]]))], np.array([[18, 30, 42, 15]])); g = {k: v[0].tolist() for k, v in S.items()}; assert g == dict(since=[2, 2, 1, 5], until=[2, 4, 3, 5], since30=[255, 3, 2, 255], until30=[255, 3, 2, 255]) and S['since'].dtype == np.uint8
