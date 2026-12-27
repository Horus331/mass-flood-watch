"""The ranking takes a new fact by one function, and every weight belongs to a fact that exists."""
import json, numpy as np
from flood import rank as R


def test_a_new_fact_is_one_function():
    @R.fact('test fact', listed=True)
    def f(storm): return np.arange(60000.)
    try: v = R.column(f('any'), dict(roads=[3, 1, 2]), True); assert v[0] > v[2] > v[1]
    finally: del R.FACTS['test fact']


def test_every_weight_has_its_fact():
    w = json.loads((R.ROOT / 'flood/data/rank_weights.json').read_text()); assert set(w) - {'log length', 'log cars', 'place by water'} <= set(R.FACTS)


def test_more_water_is_worse():
    r = list(range(300)); a = R.second('sep2023', {i: 0. for i in r}, r); b = R.second('sep2023', {i: 500. * (i == 7) for i in r}, r); assert b[7] - a[7] > 1 and max(b[i] - a[i] for i in r if i != 7) < b[7] - a[7]
