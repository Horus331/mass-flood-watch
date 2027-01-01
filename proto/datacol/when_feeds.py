"""The which-storm test of docs/proto/datacol/WHEN_FEEDS_RULES.md. Reads the collected feeds and Worcester's calls, opens no model output."""
import csv, gzip, json, datetime as dt, collections, zoneinfo, sys, numpy as np
D = 'docs/proto/datacol'; Z = zoneinfo.ZoneInfo('America/New_York'); U = dt.timezone.utc; T0 = dt.datetime(2014, 1, 1, tzinfo=U); N = 13 * 366 * 96; Q = lambda s: (dt.datetime.fromisoformat(s[:16].replace(' ', 'T')).replace(tzinfo=U) - T0).total_seconds() / 900
rd = lambda p: csv.DictReader(gzip.open(f'{D}/{p}', 'rt'))
# days that stay shut, same windows as place.py
d8 = lambda s: dt.date.fromisoformat(s[:10]); one = dt.timedelta(1); F = set(json.load(open('docs/proto/events/FROZEN_FINAL.json'))['storms']); W = [(d8(e['start']), d8(e['end'])) for e in json.load(open('docs/proto/obs/catalog.json'))['events']] + [(d8(s['start_utc']) - one, d8(s['end_utc']) + one) for s in csv.DictReader(open('docs/proto/events/storms.csv')) if s['id'] in F] + [(dt.date(2026, 12, 24), dt.date(2026, 12, 31))]
shut = lambda d: any(a <= d <= b for a, b in W)
def load():
    # rain, mm per quarter hour and per hour
    H = np.zeros(N // 4); temp = collections.defaultdict(list)
    best = {}
    for r in rd('when/orh_hourly.csv.gz'):
        k = r['utc'][:13]; v = float(r['mm'] or 0); best[k] = max(best.get(k, 0), v)
        if r['tempC']: temp[dt.datetime.fromisoformat(r['utc']).replace(tzinfo=U).astimezone(Z).date()].append(float(r['tempC']))
    for k, v in best.items(): H[int(Q(k + ':00') // 4)] = v
    M = np.zeros(N); have = collections.Counter()
    for r in rd('when/orh_minute_wet.csv.gz'): M[int(Q(r['utc']))] += float(r['inch']) * 25.4; have[r['utc'][:7]] += 1
    return H, M, temp, have
def series(n, pick='mean'):
    o = collections.defaultdict(list)
    for r in rd(f'when/{n}.csv.gz'):
        if r['value'] not in ('', None): o[d8(r['day'])].append((r['stat'], float(r['value'])))
    return {k: dict(v).get('00003', dict(v).get('00002', v[0][1])) for k, v in o.items()}
def normal(s, sign=1, log=False):
    """value the day before, in units of the spread for that month"""
    g = collections.defaultdict(list); f = (lambda v: np.log(max(v, .01))) if log else float
    for k, v in s.items(): g[k.month].append(f(v))
    st = {m: (np.mean(v), np.std(v) + 1e-6) for m, v in g.items()}
    def at(d):
        for b in range(1, 6):
            if d - b * one in s and d.month in st: return sign * (f(s[d - b * one]) - st[d.month][0]) / st[d.month][1]
        return np.nan
    return at
def main():
    H, M, temp, have = load()
    wells = {n: series(f'usgs_{n}_72019') for n in ('422341071464901', '422805071480801', '422520071483001', '422518071162501', '422248071362401', '421851071312601') if __import__('os').path.exists(f'{D}/when/usgs_{n}_72019.csv.gz')}; span = {n: sum(dt.date(2015, 1, 1) <= k for k in s) for n, s in wells.items()}; print('well days', span); well = next((n for n in wells if span[n] > 3600), max(span, key=span.get)); print('well used', well)
    gw = normal(wells[well], -1); q = normal(series('usgs_01110000_00060'), log=True); pool = collections.defaultdict(list)
    for r in rd('when/HVDM3.csv.gz'):
        if r['pool_ft'] and -5 < float(r['pool_ft']) < 60: pool[d8(r['utc'])].append(float(r['pool_ft']))
    pond = normal({k: float(np.median(v)) for k, v in pool.items()}); calls = collections.Counter()
    for r in rd('worcester/calls.csv.gz'):
        if r['type'] in ('Flooding Condition on Street', 'Catch Basin Not Taking Water', 'Manhole Full of Water/Water Coming out of Manhole') and r['date']: calls[d8(r['date'])] += 1
    c24 = np.convolve(H, np.ones(24))[:len(H)]; c3 = np.convolve(H, np.ones(3))[:len(H)]; X, Y, K, out = [], [], [], 0; d = dt.date(2015, 1, 1)
    while d < dt.date(2026, 12, 24):
        a = int(Q(dt.datetime(d.year, d.month, d.day, tzinfo=Z).astimezone(U).strftime('%Y-%m-%dT%H:%M')) // 4); w = slice(a, a + 24)
        if c24[w].max() >= 10:
            if shut(d): out += 1
            else:
                m15 = M[a * 4:(a + 24) * 4].max(); t = np.mean(temp[d]) if temp[d] else 10; X.append([c24[w].max(), m15 if M[a * 4:(a + 24) * 4].sum() > .5 * H[w].sum() else np.nan, H[w].max(), c3[w].max(), gw(d), q(d), pond(d), float(t < 0)]); Y.append(calls[d]); K.append(d)
        d += one
    X, Y = np.array(X), np.array(Y); print('wet days', len(Y) + out, 'kept shut', out, 'left', len(Y), 'with 2 calls or more', (Y >= 2).sum(), 'one', (Y == 1).sum(), 'none', (Y == 0).sum(), 'missing per feed', np.isnan(X).sum(0).tolist())
    k = Y != 1; X, K, y = X[k], [d for d, z in zip(K, k) if z], (Y[k] >= 2).astype(float); med = np.nanmedian(X, 0); G = np.where(np.isnan(X), [0, 0, 0, 0, 0, 0, 0, 0], X); G[:, 1] = np.where(np.isnan(X[:, 1]), X[:, 2] * np.nanmedian(X[:, 1] / np.maximum(X[:, 2], .1)), X[:, 1]); yr = np.array([d.year for d in K]); mo = np.array([d.year * 12 + d.month for d in K])
    L = lambda c: np.column_stack([np.log(G[:, i] + .5) if i < 4 else G[:, i] for i in c])
    def fit(A, b, lam=1.):
        m, s = A.mean(0), A.std(0) + 1e-9; B = np.c_[np.ones(len(A)), (A - m) / s]; w = np.zeros(B.shape[1]); R = lam * np.eye(len(w)); R[0, 0] = 0
        for _ in range(50): p = 1 / (1 + np.exp(-B @ w)); w += np.linalg.solve(B.T @ (B * (p * (1 - p))[:, None]) + R, B.T @ (b - p) - R @ w)
        return lambda C: np.c_[np.ones(len(C)), (C - m) / s] @ w, w
    def cv(c):
        A = L(c); o = np.zeros(len(y))
        for z in set(yr): t = yr == z; o[t] = fit(A[~t], y[~t])[0](A[t])
        return o
    auc = lambda s, t=slice(None): (lambda a, b: 100 * float(((a[:, None] > b) + .5 * (a[:, None] == b)).mean()))(s[t][y[t] == 1], s[t][y[t] == 0])
    S = {'rain in 24 hours': G[:, 0], 'most rain in 15 minutes': G[:, 1], 'most rain in 1 hour': G[:, 2], 'most rain in 3 hours': G[:, 3], 'ground water before': G[:, 4], 'river flow before': G[:, 5], 'pond level before': G[:, 6], 'formula, all feeds': cv(range(8)), 'formula, rain only': cv([0, 1, 2, 7]), 'formula without 24 hour rain': cv([1, 2, 4, 5, 6, 7])}
    S['formula, all feeds'] = cv([0, 2, 1, 4, 5, 6, 7]); g = np.random.default_rng(1); u = np.unique(mo); I = {m: np.flatnonzero(mo == m) for m in u}; BS = [np.concatenate([I[m] for m in g.choice(u, len(u))]) for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 10000)]; b0 = S['rain in 24 hours']; res = dict(days=len(y), flood=int(y.sum()), shut=out, well=well, lists={}); A0 = [auc(b0, b) for b in BS]
    for n, s in S.items():
        D_ = np.array([auc(s, b) for b in BS]) - A0; h = [auc(s, yr <= 2020) - auc(b0, yr <= 2020), auc(s, yr > 2020) - auc(b0, yr > 2020)]; lo, hi = np.percentile(D_, [2.5, 97.5]); res['lists'][n] = dict(score=round(auc(s), 1), gain=round(auc(s) - auc(b0), 1), low=round(float(lo), 1), high=round(float(hi), 1), halves=[round(x, 1) for x in h]); print(f'{n:30s}', res['lists'][n])
    f = res['lists']['formula, all feeds']; res['passed'] = bool(f['gain'] >= 3 and f['low'] > 0 and min(f['halves']) > 0); w = fit(L([0, 2, 1, 4, 5, 6, 7]), y)[1]; res['after_the_fact'] = {}; warm = np.nonzero((G[:, 7] == 0))[0]; summer = np.nonzero(np.array([5 <= d.month <= 10 for d in K]))[0]
    for nm, t in (('days above freezing', warm), ('May to October', summer), ('November to April', np.setdiff1d(np.arange(len(y)), summer)), ('days with good minute rain', np.nonzero(~np.isnan(X[:, 1]))[0])): res['after_the_fact'][nm] = dict(flood=int(y[t].sum()), days=len(t), **{n: round(auc(S[n], t), 1) for n in ('rain in 24 hours', 'most rain in 15 minutes', 'most rain in 3 hours', 'formula, all feeds', 'formula, rain only')}); print(nm, res['after_the_fact'][nm])
    res['weights'] = dict(zip(['24 h', '1 h', '15 min', 'ground water', 'river', 'pond', 'freezing'], np.round(w[1:], 2).tolist())); print('PASSED' if res['passed'] else 'NOT PASSED', res['weights']); json.dump(res, open(f'{D}/when/result.json', 'w'), indent=1)
if __name__ == '__main__': main()
