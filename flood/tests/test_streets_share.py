from flood.site.streets import share


def test_every_window_once_and_even():
    by = {'a': list(range(23)), 'b': [30, 31], 'c': [40], '': [99], 'd': list(range(50, 60))}
    S = share(by, 4); got = sorted(k for m in S for _, K in m for k in K)
    assert got == sorted(by['a'] + by['b'] + by['c'] + by['d'])
    load = [sum(5 + 2.2 * len(K) for _, K in m) for m in S]; assert max(load) - min(load) < 16
