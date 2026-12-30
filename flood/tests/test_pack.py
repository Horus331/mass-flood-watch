"""The website's files come back as they went in."""
import numpy as np
from flood.site import pack


def back(r):
    """what unslope in app.js does"""
    A = np.zeros_like(r)
    for y in range(r.shape[0]):
        for x in range(r.shape[1]):
            a, b, c = (int(A[y, x - 1]) if x else 0), (int(A[y - 1, x]) if y else 0), (int(A[y - 1, x - 1]) if x and y else 0); A[y, x] = (int(r[y, x]) + (min(a, b) if c >= max(a, b) else max(a, b) if c <= min(a, b) else a + b - c)) % (np.iinfo(r.dtype).max + 1)
    return A


def test_slopes_come_back():
    g = np.random.default_rng(1)
    for t in ('u1', 'u2'): A = g.integers(0, np.iinfo(t).max + 1, (30, 40)).astype(t); assert (back(pack.slopes(A)) == A).all()


def test_calm_is_at_most_one_step_off_and_never_dries_a_street():
    A = np.clip(np.random.default_rng(2).integers(-1, 2, (20, 20, 60)).cumsum(2), 0, 255).astype('u1'); B = pack.calm(A); assert np.abs(A.astype(int) - B).max() <= 1 and ((A == 0) == (B == 0)).all()
