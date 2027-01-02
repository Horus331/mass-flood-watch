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
        np.savez(tmp_path / f'{m}.npz', top=T, since=T, until=T, outside=np.broadcast_to(e > 12000, T.shape), about=json.dumps(dict(basin='b', res=3, x0=x0, y0=0, seconds=1, hours=[1, 2])))
    B = rects.join(tmp_path, tmp_path / 'out', 'x'); assert set(B) == {(0, 0), (1, 0)}; A = np.hstack([B[0, 0]['top'], B[1, 0]['top']])[:1000, :4000]
    assert (A[:, :2000] == 10).all() and (A[:, 2000:] == 20).all() and np.hstack([B[0, 0]['have'], B[1, 0]['have']]).sum() == 4000 * 1000
    assert (pack.read(tmp_path / 'out/fine_0_0.bin')['top'] == B[0, 0]['top']).all(); rects.agree(tmp_path, tmp_path / 'out', 'x')
    pack.write(tmp_path / 'out/fine_9000_0.bin', **{k: np.where(v > 0, v - 1, 0).astype('u1') if k == 'top' else v for k, v in B[1, 0].items()})
    with pytest.raises(SystemExit): rects.agree(tmp_path, tmp_path / 'out', 'x')      # a map that lost water is refused


def test_every_rectangle_stands_on_the_grid_of_the_map():
    """All rectangles of the District, those too that begin outside the town run's box: their corner is a multiple of 3 m, or the joining refuses them after all the computing (60 of 370 did, found by the hourly check)."""
    from flood.site import everywhere, rects
    assert rects.off_grid('site_c_dec28') == []
    for z in range(0, 300, 20):
        a, c = everywhere.first(600, 600, 600 + z, 600 + z); assert (600 + z + a * 20) % 60 == 0 and a == c and a <= 2


def test_a_road_point_counts_once_and_from_its_own_core(tmp_path, monkeypatch):
    from shapely.geometry import box
    from flood.site import rects
    monkeypatch.setattr(rects.base, 'outline', lambda: box(0, 0, 12000, 3000)); C = [(-180, 0, 6360, 3000, 18., (0, 0, 6000, 3000), 19.), (5820, 0, 6360, 3000, 18., (6000, 0, 12000, 3000), 19.)]; monkeypatch.setattr(rects, 'cut', lambda *a, **k: C); monkeypatch.setattr(rects, 'together', lambda f: set()); P = np.array([[5900., 50.], [6100., 50.]])
    for m, x0 in enumerate((0, 5820)):
        T = np.zeros((1000, 2120), 'u1'); np.savez(tmp_path / f'{m}.npz', top=T, since=T, until=T, outside=T > 0, road=np.array([7, 7]), xy=P, cm=np.array([10, 99] if m == 0 else [99, 20]), cm20=np.array([1, 2]), about=json.dumps(dict(basin='b', res=3, x0=x0, y0=0)))
    rects.join(tmp_path, tmp_path / 'out', 'x'); z = np.load(tmp_path / 'out/roads.npz'); assert z['cm'].tolist() == [10, 20] and z['xy'].tolist() == P.tolist()
