"""Made-up roads and calls: a list that knows them wins, one that is chance does not, names meet, days that touch are one storm."""
import datetime as dt
import numpy as np
from flood.checks import worcester_calls as W


def test_names(): assert W.plain('W Boylston St') == W.plain('West Boylston Street (Route 12)') and W.plain('Main St') == 'main street' and W.plain('') == ''


def test_storms():
    d = lambda n: dt.date(2020, 1, n); assert W.storms([d(1), d(2), d(4), d(2), d(9)]).tolist() == [0, 0, 1, 0, 2]


def test_reading():
    g = np.random.default_rng(5); A = list(range(1000)); bad = g.permutation(1000)[:30]; t = np.zeros(1000); t[bad] = 1; luck = np.zeros(1000); luck[g.permutation(1000)[:30]] = 1; rows = [(dt.date(2020, 1, 1) + dt.timedelta(3 * int(k)), int(g.choice(bad) if g.random() < .5 else g.integers(1000)), 0, True) for k in np.arange(300) // 2]
    T = {'new ranking': t, 'the same without water': luck, 'length x cars': luck, 'old model': luck, 'busiest roads': t}; v = W.reading(rows, T, A, 500); assert v['n_calls'] == 300 and v['storms'] == 150
    for u in ('calls', 'places once'): assert v[u]['new ranking minus length x cars'][1] > 0 and v[u]['new ranking minus busiest roads'] == [0, 0, 0]
