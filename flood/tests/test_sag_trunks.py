"""The pipe under a street hollow: as large as the paved land above it asks for, less what the inlets already use."""
import numpy as np
from flood.pieces import steps


def test_room_of_the_pipe_under_a_hollow():
    ny, nx = 12, 40; y, x = np.indices((ny, nx)); low = 20 - .1 * x + .02 * np.abs(y - 6.); low[6, 20] -= 1.; low[4:9, 30:] -= 3; on = np.ones(low.shape, bool); flat = np.arange(low.size); a = np.full(low.size, .5); pipe = np.full(low.size, 100.); p = np.stack([np.full(low.size, v) for v in (0., 40., 130.)]); out = np.full(low.size, 6 * nx + 35)
    tray = dict(sags=np.array([[6, 20, 6, 22], [6, 20, 6, 22]]), grid=dict(dx=20.), joined_share=a, pipe_mmh=pipe); ways, room = steps._sag_trunks(tray, low, on, flat, out, p)
    assert ways.tolist() == [[6, 20, 6, 35]] and room.shape == (3, 1); land = room[0, 0] * 3.6e6 / 100; assert 200 * 20 < land < low.size * 200; assert np.allclose(room[:, 0], [land * 100 / 3.6e6, land * 60 / 3.6e6, 0])
