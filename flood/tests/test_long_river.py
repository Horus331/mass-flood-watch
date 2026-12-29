"""A long, even river must stand at the depth of Manning's formula whatever its angle to the grid, and in bends."""
import numpy as np, pytest
from flood import water


@pytest.mark.parametrize('angle, width, m3s, slope, bends', [(0, 40, 110, .0005, 0), (20, 40, 110, .0005, 0), (35, 40, 110, .0005, 0), (45, 40, 300, .004, 0), (20, 20, 50, .0005, 0), (0, 40, 110, .0005, 80)])
def test_a_river_stands_at_the_textbook_depth(angle, width, m3s, slope, bends, n=.04, L=2400, k=10):
    want = (m3s * n / (width * slope ** .5)) ** .6; t = np.radians(angle); nx = int(L * np.cos(t) / 2) // k * k + 4 * k; ny = int((L * np.sin(t) + width + 2 * bends + 240) / 2) // k * k + 2 * k; y, x = np.indices((ny, nx), dtype='f4') * 2 + 1; x -= 40; y -= 120 + width / 2 + bends; w = 2 * np.pi / 600
    u, v = x * np.cos(t) + y * np.sin(t), -x * np.sin(t) + y * np.cos(t); long = lambda u: np.sqrt(1 + (bends * w * np.cos(w * u)) ** 2); off = np.abs(v - bends * np.sin(w * u)) / long(u); uu = np.linspace(-200, L + 400, 2000); along = np.interp(u, uu, np.cumsum(long(uu)) * (uu[1] - uu[0]))
    Z = np.where(off <= width / 2, 50 - slope * along, 56 - slope * along).astype('f4'); Z[(off > width / 2 + 50) | (u < -30)] = np.nan; sh = lambda A: A.reshape(ny // k, k, nx // k, k); g = water.prepare(Z, k=k, rough=n); wet = sh((off <= width / 2) & np.isfinite(Z)); a = wet.sum((1, 3)) * (sh(u).mean((1, 3)) < 20); a = a / a.sum() * m3s * 3.6e6 / 400
    out = np.where((sh(x).max((1, 3)) >= x.max() - 41) & wet.any((1, 3)), 1e7, 0).astype('f4'); start = np.where(g['s'][..., 0] < 9000, sh(np.where(np.isfinite(Z), np.maximum(50 - slope * along + want - Z, 0), 0)).mean((1, 3)), 0); h = {}
    o = water.run(g, np.repeat(a[None], 3, 0).astype('f4'), 3, fast=5., sink=out, open_edge=False, hourly=h, start=start); E = np.repeat(np.repeat(h['top'][-1], k, 0), k, 1); q = (np.abs(u - L * .35) < 200) & (off < width / 4)
    assert abs(o['out_m3s'][-1] / m3s - 1) < .02 and .75 < (want / float(np.mean(E[q] - Z[q]))) ** (5 / 3) < 1.3
