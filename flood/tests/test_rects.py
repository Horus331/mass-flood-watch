import json
import numpy as np
import pytest
pytest.importorskip('zstandard')


def test_pieces_join_without_a_gap(tmp_path, monkeypatch):
    """Two cores of one basin side by side: each square from its own core, nothing missing at the line, nothing beyond."""
    from shapely.geometry import box
    from flood.site import pack, rects
    monkeypatch.setattr(rects.base, 'outline', lambda: box(0, 0, 12000, 3000)); C = [(5820, 0, 6360, 3000, 18., (6000, 0, 12000, 3000), 19.), (-180, 0, 6360, 3000, 18., (0, 0, 6000, 3000), 19.)]; monkeypatch.setattr(rects, 'cut', lambda *a, **k: C); monkeypatch.setattr(rects, 'together', lambda f: set())
    for m, (x, y, w, h, *_) in enumerate(C):
        x0 = max(x, 0); n = (x + w - x0) // 3; e = x0 + 1.5 + 3 * np.arange(n); T = np.broadcast_to(np.where(e < 6000, 10, 20), (1000, n)).astype('u1').copy(); T[:, (e < 6000) == (m == 0)] = 99      # wrong water beyond the core
        np.savez(tmp_path / f'{m}.npz', top=T, since=T, until=T, outside=np.broadcast_to(e > 12000, T.shape), about=json.dumps(dict(basin='b', res=3, x0=x0, y0=0)))
    B = rects.join(tmp_path, tmp_path / 'out', 'x'); assert set(B) == {(0, 0), (1, 0)}; A = np.hstack([B[0, 0]['top'], B[1, 0]['top']])[:1000, :4000]
    assert (A[:, :2000] == 10).all() and (A[:, 2000:] == 20).all() and np.hstack([B[0, 0]['have'], B[1, 0]['have']]).sum() == 4000 * 1000
    assert (pack.read(tmp_path / 'out/fine_0_0.bin')['top'] == B[0, 0]['top']).all()
