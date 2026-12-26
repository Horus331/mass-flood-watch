"""A ranking of roads from plain facts (length, cars) with or without water. Rule: rules/second.md, "what does the water add?".
place: -log of a road's place in a list, as a share of all roads. fit: most likely weights on reported spots. gain: how much likelier each report is than under another ranking."""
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
