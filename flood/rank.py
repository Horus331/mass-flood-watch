"""A ranking of roads from plain facts (length, cars) with or without water. Rule: rules/second.md, "what does the water add?".
place: -log of a road's place in a list, as a share of all roads. fit: most likely weights on reported spots. gain: how much likelier each report is than under another ranking.
A new fact about roads: write a function (storm) -> one number per road, with @fact("name") above it. python -m flood.checks.facts then tries it on two sets of storms, and it goes in or stays out by the rule."""
import csv, functools, json, re
import numpy as np
from scipy.optimize import minimize
from scipy.special import logsumexp
from scipy.stats import rankdata
from flood import score as F


def place(M, X): return -np.log(rankdata([-M.get(r, -1) for r in X['roads']]) / len(X['roads']))


def features(t, waters):
    """Per storm: [road, feature]. waters: water lists; a road takes the better of its places."""
    L, C = F.lengths(), F.load_model('traffic', {'storms': {}}, whole=True); out = {}
    for s, X in t['storms'].items():
        f = [np.log([max(L.get(r, 100.), 10.) for r in X['roads']]), np.log(10.) * np.array([C.get(r, 2.8) for r in X['roads']])]
        if waters: f.append(np.max([place(M[s], X) for M in waters], 0))
        out[s] = np.stack(f, 1)
    return out


def chances(w, A, X):
    """log chance of each reported spot: any of its roads"""
    v = A @ w; at = {r: i for i, r in enumerate(X['roads'])}; return np.array([logsumexp(v[[at[r] for r in x['roads'] if r in at]]) for x in X['sites']]) - logsumexp(v)


def slope(w, A, X):
    """how the summed log chance changes with each weight: mean feature on the reported roads minus mean feature on all roads"""
    v = A @ w; at = {r: i for i, r in enumerate(X['roads'])}; m = lambda i: np.exp(v[i] - logsumexp(v[i])) @ A[i]; all_ = m(slice(None)); return sum(m([at[r] for r in x['roads'] if r in at]) - all_ for x in X['sites'])


def fit(t, A, pull=1.):
    sd = np.concatenate(list(A.values())).std(0); sd[sd == 0] = 1; S = t['storms'].items(); f = lambda u: -sum(chances(u / sd, A[s], X).sum() for s, X in S) + pull * (u ** 2).sum() / 2
    return minimize(f, np.zeros(len(sd)), jac=lambda u: -sum(slope(u / sd, A[s], X) for s, X in S) / sd + pull * u, method='BFGS').x / sd


def ranked(w, A, t): return {s: dict(zip(X['roads'], (A[s] @ w).tolist())) for s, X in t['storms'].items()}


FACTS, ROOT = {}, F.HERE.parent


def fact(name, listed=False):
    """listed: only the road's place among the others counts, not the number itself"""
    def add(f): FACTS[name] = (f, listed); return f
    return add


def column(v, X, listed): q = np.asarray(v)[X['roads']]; return place(dict(zip(X['roads'], q.tolist())), X) if listed else q


@functools.lru_cache(1)
def middles():
    """lon, lat of the middle of every road"""
    from pyproj import Transformer; from flood.truth.plans import P, points
    m = []
    for i in range(len(P['road'])): a = points(i); d = np.r_[0, np.hypot(*np.diff(a, axis=0).T).cumsum()]; m.append([np.interp(d[-1] / 2, d, a[:, k]) for k in (0, 1)])
    return np.stack(Transformer.from_crs(26986, 4326, always_xy=True).transform(*np.array(m).T), 1)


@fact('drains')
@functools.lru_cache(1)
def drains(storm=None):
    """log of the rain (mm an hour) that the street's drains carry"""
    r = sorted((int(x['road']), float(x['pipe_mm_h'])) for x in csv.DictReader(open(ROOT / 'flood/data/road_drains.csv'))); return np.log(np.maximum([v for _, v in r], 1))


@fact('heaviest hour', listed=True)
@functools.lru_cache(128)
def heaviest_hour(storm):
    """most rain in one hour at the road, mm"""
    z = np.load(ROOT / f'flood/data/storms/{storm}.npz'); i, j = (np.abs(z[k][None] - w[:, None]).argmin(1) for k, w in (('lat', middles()[:, 1]), ('lon', middles()[:, 0]))); return z['rain'][:].max(0)[i, j] / 100


@functools.lru_cache(1)
def reports():
    """[(day the storm began, its roads)] from every key that is not sealed; long roads and landmarks are left out"""
    out = []
    for k in ('open', 'tuning', 'more'):
        for s, X in json.loads((F.HERE / f'truth/{k}.json').read_text())['storms'].items():
            f = ROOT / f'flood/data/storms/{s}.npz'; day = np.datetime64(str(np.load(f)['t0'])[:10]); out.append((day, [r for x in X['sites'] if x.get('kind') != 'road' for r in x['roads']]))
    return out


def flooded_before(storm):
    """1 where a road holds a reported spot of an earlier storm"""
    day = np.datetime64(str(np.load(ROOT / f'flood/data/storms/{storm}.npz')['t0'])[:10]); v = np.zeros(len(middles())); v[[r for d, L in reports() if d < day - 3 for r in L]] = 1; return v


def second(storm, water, roads, other=None):
    """The ranking of the second version: {road: score}, more is worse. water {road: number}, or None for the same ranking without water; other: the water of a second model, then a road takes the better of its two places. Weights: data/rank_weights.json and rank_weights_dry.json, fitted by checks/facts.py."""
    X = dict(roads=roads, sites=[]); w = json.loads((ROOT / f'flood/data/rank_weights{"" if water else "_dry"}.json').read_text()); A = features(dict(storms={storm: X}), [{storm: m} for m in (water, other) if m])[storm]
    v = A @ [w[n] for n in ('log length', 'log cars', 'place by water')[:A.shape[1]]] + sum(k * column(FACTS[n][0](storm), X, FACTS[n][1]) for n, k in w.items() if n in FACTS); return dict(zip(roads, v.tolist()))
