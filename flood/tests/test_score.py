"""The scorer must give back answers we already know. Run: python -m pytest flood/tests -q (or python -m flood.tests.test_score)"""
import numpy as np
from flood import score as S


def test_old_model_comes_out_the_same():
    t = S.truth('tuning'); g, n = S.total(S.score(S.load_model('old_model', t), t)); assert (g, n) == (44.0, 141)
    t = S.truth('open_raw'); g, n = S.total(S.score(S.load_model('old_model', t), t)); assert n == 251 and abs(g - 27.6) < 1e-9


def test_planted_answer_is_found():
    """A made-up model that knows the wet roads scores 100 % wherever they fit in the 3 % list."""
    t = S.truth('open'); m = {}
    for s, x in t['storms'].items():
        wet = {q['roads'][0] for q in x['sites']}; m[s] = {r: float(r in wet) for r in x['roads']}
    assert S.total(S.score(m, t))[0] == S.total(S.score(m, t))[1]


def test_blind_guess_is_near_chance():
    t = S.truth('open_raw'); r = np.random.default_rng(1); g = []
    for _ in range(20): g.append(np.divide(*S.total(S.score({s: dict(zip(x['roads'], r.random(len(x['roads'])))) for s, x in t['storms'].items()}, t))))
    assert .03 < np.mean(g) < .12            # a site has several roads, so chance is a little over 3 %


def test_traffic_alone_wins_nothing_on_the_fair_score():
    t = S.truth('open_raw'); g = S.traffic_groups(); r = np.random.default_rng(2)
    m = {s: {q: g.get(q, 0) + .5 * r.random() for q in x['roads']} for s, x in t['storms'].items()}
    head, fair = (np.divide(*S.total(S.score(m, t, groups=k))) for k in (None, g)); assert fair < .09 and head > 2 * fair


def test_same_model_twice_cannot_win():
    t = S.truth('open'); h = S.score(S.load_model('old_model', t), t); assert S.verdict(h, h)[0] == "CAN'T TELL"


def test_sealed_set_stays_shut():
    try: S.truth('held23')
    except PermissionError: return
    raise AssertionError('opened without a reason')


if __name__ == '__main__':
    for k, f in list(globals().items()):
        if k.startswith('test_'): f(); print('ok', k)
