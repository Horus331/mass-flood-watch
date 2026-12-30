import json
import numpy as np
from flood.site.streets import AROUND, MOST, cover, share, together


def test_every_window_once_and_even():
    ids = {'a': range(23), 'b': [30, 31], 'c': [40], '': [99], 'd': range(50, 60)}; by = {b: [(k, 2.2) for k in K] for b, K in ids.items()}
    S = share(by, 4); got = sorted(k for m in S for _, K in m for k in K)
    assert got == sorted(k for b, K in ids.items() if b for k in K)
    load = [sum(5 + 2.2 * len(K) for _, K in m) for m in S]; assert max(load) - min(load) < 24


def test_every_closed_metre_is_in_a_window_with_room_around():
    g = np.random.default_rng(3); p = np.concatenate([g.uniform(0, 20000, (300, 2)), g.normal(5000, 700, (4000, 2))]); W = np.array(cover(p)); assert W[:, 2:].max() <= MOST
    lo, hi = W[:, :2], W[:, :2] + W[:, 2:]; assert all(((q >= lo + AROUND) & (q <= hi - AROUND)).all(1).any() for q in p)


def test_windows_stand_one_behind_the_other(tmp_path):
    a, b = tmp_path / 'a', tmp_path / 'b'; a.mkdir(); b.mkdir(); (a / 'windows.json').write_text(json.dumps([[0, 0, 400, 400], [100, 0, 320, 340], [9000, 0, 400, 400]]))
    for k in range(3): (a / f'p_{k}.bin').write_bytes(bytes([k]) * (k + 5))
    for s in together(a, b): assert (b / f'v_{s[4]}.bin').read_bytes()[s[5]:s[5] + s[6]] == (a / f"p_{s[6] - 5}.bin").read_bytes()
