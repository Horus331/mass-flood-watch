"""Rules 1 and 2 of rules/closed.md on made-up water."""
import numpy as np
from flood.site import storm as st, trust


def test_ordinary_water_is_not_a_closure():
    P = np.c_[np.arange(12) * 2., np.zeros(12)]; d = np.full((2, 12), 40); no = np.arange(12) < 6
    K = st.pieces(st.spans(np.ones(12, int), P, d, unsure=no)); assert {(k, a, b) for _, h, a, b, k, _ in K.tolist() if h == 0 and k > 1} == {(3, 0, 5), (2, 6, 11)}
    assert (st.over(d, no) == 40).all() and (st.over(d, np.ones(12, bool)) == 0).all()


def test_streets_open_again(monkeypatch):
    monkeypatch.setattr(trust, 'by_river', lambda P: P[:, 0] > 5e5); monkeypatch.setattr(trust, 'usual', lambda f: ({}, {}))
    P = np.array([[269000., 4683000.], [269000., 4683000.]]); import numpy as n; z = n.load(trust.core.HERE / 'data/storms/sep2023.npz'); t = trust.last_hour('sep2023', P); assert t[0] == t[1] and 0 < t[0] < 10 ** 6
