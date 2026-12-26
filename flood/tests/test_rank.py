import numpy as np
from flood import rank as R


def case(helps):
    g = np.random.default_rng(3); t, A = {'storms': {}}, {}
    for s in 'abcdef':
        a = g.normal(size=(300, 3)); good = np.argsort(-a[:, 2]) if helps else g.permutation(300)
        t['storms'][s] = dict(roads=list(range(300)), sites=[dict(roads=[int(i)]) for i in good[:5]]); A[s] = a
    return t, A


def test_a_list_that_knows_gets_weight_and_a_blind_one_does_not():
    assert R.fit(*case(True))[2] > 1 and abs(R.fit(*case(False))[2]) < .5


def test_slope_is_the_slope():
    t, A = case(True); w = np.array([.3, -.2, .5]); f = lambda w: R.chances(w, A['a'], t['storms']['a']).sum(); e = 1e-5 * np.eye(3)
    assert np.allclose([(f(w + d) - f(w - d)) / 2e-5 for d in e], R.slope(w, A['a'], t['storms']['a']), atol=1e-4)
