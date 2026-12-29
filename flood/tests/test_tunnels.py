"""A mapped tunnel is cut at its own width and depth, and the brook takes it instead of the street above."""
import numpy as np
from flood.pieces import terrain as T


def test_brook_runs_in_its_tunnel(tmp_path, monkeypatch):
    (tmp_path / 'flood/data').mkdir(parents=True); monkeypatch.setattr(T, 'ROOT', tmp_path); x = np.arange(100, 1500, 5.); np.savez(tmp_path / 'flood/data/tunnels.npz', n=[len(x)], xy=np.stack([x, np.full(len(x), 250.)], 1), floor=16 - .002 * x, width=np.full(len(x), 5.5))
    y, x_ = np.indices((250, 800)) * 2 + 1; Z = (20 - .002 * x_ + .01 * np.abs(y - 270)).astype('f4'); cut, wide = T.tunnels(Z, 0, 0); assert np.isclose(Z - cut, 4 + .01 * 80, atol=.6).any() and (cut[:, 60:700] < Z[:, 60:700] - 1).any(0).all() and ((cut < Z - 1).sum(0)[60:700] <= 4).all() and wide.max() == 5.5
    G, _, brook = T.brook_beds(cut, dig=True, brook_m2=2e4, tunnel=wide); assert brook[12, 10:70].all() and not brook[13:, 20:70].any(); assert ((G < Z - 3).sum(0)[200:600] <= 5).all()      # no wider than the tunnel
