"""A mapped tunnel has no wall inside it, however its line runs over the squares."""
import numpy as np
from flood import water
from flood.pieces import terrain as T


def test_no_wall_in_a_tunnel(monkeypatch, tmp_path):
    for turn in (0., .3, .785, 1.1, 1.57):
        s = np.arange(0, 301, 5.); P = np.c_[50 + s * np.cos(turn), 50 + s * np.sin(turn)]; (tmp_path / 'flood/data').mkdir(parents=True, exist_ok=True); np.savez(tmp_path / 'flood/data/tunnels.npz', n=[len(s)], xy=P, floor=np.full(len(s), 5., 'f4'), width=np.full(len(s), 1.5, 'f4')); monkeypatch.setattr(T, 'ROOT', tmp_path)
        Z, _ = T.tunnels(np.full((220, 220), 10., 'f4'), 0, 0); G = water.prepare(Z, k=10); ny, nx = G['s'].shape[:2]; seen, todo = {(2, 2)}, [(2, 2)]
        while todo:
            r, c = todo.pop()
            for q, e in (((r, c + 1), G['zx'][r, c, 0] if c < nx - 1 else 99), ((r, c - 1), G['zx'][r, c - 1, 0] if c else 99), ((r + 1, c), G['zy'][r, c, 0] if r < ny - 1 else 99), ((r - 1, c), G['zy'][r - 1, c, 0] if r else 99)):
                if e < 5.5 and q not in seen: seen.add(q); todo.append(q)
        assert (int(P[-1][1] // 20), int(P[-1][0] // 20)) in seen, turn
