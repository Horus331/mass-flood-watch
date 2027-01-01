"""The storm-by-storm rain test of docs/proto/datacol/RAIN3_RULES.md. Opens no model output. python proto/datacol/t_rain3.py A | B"""
import csv, gzip, json, re, sys, glob, os, collections, datetime as dt, zoneinfo, numpy as np
sys.path[:0] = ['proto/datacol']; import when_feeds as W
Z = zoneinfo.ZoneInfo('America/New_York'); U = dt.timezone.utc; D = 'docs/proto/datacol'; NB = 10000
LISTS = ('rain in 24 hours', 'most rain in 3 hours', 'most rain in 1 hour', 'whole storm')
roll = lambda h, k: np.concatenate([[0], np.cumsum(h)])[k:] - np.concatenate([[0], np.cumsum(h)])[:-k]        # sums of k hours, starting at i
def storms(h, t0, gap=12, least=10.):
    """-> list of (first local day, last local day incl. 12 h, {list: mm}) ; h hourly mm, t0 UTC of h[0]"""
    wet = np.flatnonzero(h >= .25); out = []
    if not len(wet): return out
    for g in np.split(wet, np.flatnonzero(np.diff(wet) > gap) + 1):
        a, b = g[0], g[-1] + 1; x = h[a:b]; r = {n: float(roll(x, min(k, len(x))).max()) for n, k in zip(LISTS, (24, 3, 1, 10 ** 6))}
        if r['rain in 24 hours'] < least: continue
        L = lambda i: (t0 + dt.timedelta(hours=int(i))).astimezone(Z).date(); out.append((L(a), L(b + 12), r))
    return out
days = lambda a, b: [a + dt.timedelta(i) for i in range((b - a).days + 1)]
def give(S, D_):
    """records by day -> storm index (the wetter storm when two fit)"""
    at = collections.defaultdict(list)
    for i, (a, b, r) in enumerate(S):
        for d in days(a, b): at[d].append((r['whole storm'], i))
    o = collections.Counter(); lost = 0
    for d, n in D_.items():
        if at[d]: o[max(at[d])[1]] += n
        else: lost += n
    return o, lost
auc = lambda p, q: 100 * float(((p[:, None] > q) + .5 * (p[:, None] == q)).mean())
def boot(f, mo, seed=1):
    g = np.random.default_rng(seed); u = np.unique(mo); I = {m: np.flatnonzero(mo == m) for m in u}
    return [f(np.concatenate([I[m] for m in g.choice(u, len(u))])) for _ in range(NB)]
def partA(h, t0, name, gap=12, last=dt.date(2026, 12, 24)):
    calls = collections.Counter()
    for r in W.rd('worcester/calls.csv.gz'):
        if r['type'] in ('Flooding Condition on Street', 'Catch Basin Not Taking Water', 'Manhole Full of Water/Water Coming out of Manhole') and r['date']: calls[W.d8(r['date'])] += 1
    S = [s for s in storms(h, t0, gap) if dt.date(2015, 1, 1) <= s[0] and s[1] < last]; op = [s for s in S if not any(W.shut(d) for d in days(*s[:2]))]
    n, _ = give(op, {d: c for d, c in calls.items() if not W.shut(d)}); keep = [i for i in range(len(op)) if n[i] != 1]; y = np.array([n[i] >= 2 for i in keep]); mo = np.array([op[i][0].year * 12 + op[i][0].month for i in keep]); yr = np.array([op[i][0].year for i in keep])
    X = {l: np.array([op[i][2][l] for i in keep]) for l in LISTS}; A = lambda l, t: auc(X[l][t][y[t]], X[l][t][~y[t]]); al = np.arange(len(y)); res = dict(rain=name, gap=gap, storms=len(S), shut=len(S) - len(op), flood=int(y.sum()), quiet=int((~y).sum()), lists={})
    for l in LISTS:
        G = boot(lambda t: A(l, t) - A(LISTS[0], t), mo); res['lists'][l] = dict(score=round(A(l, al), 1), gain=round(A(l, al) - A(LISTS[0], al), 1), low=round(float(np.percentile(G, 2.5)), 1), high=round(float(np.percentile(G, 97.5)), 1), halves=[round(A(l, al[t]) - A(LISTS[0], al[t]), 1) for t in (yr <= 2020, yr > 2020)])
    print(json.dumps(res)); return res
def aorc():
    M, W_, n = [], [], None
    for y in range(2015, 2026): z = np.load(f'{D}/rain3/aorc_{y}.npz'); M.append(z['mean'] / 100.); W_.append(z['most'] / 100.); n = list(z['towns'])
    return np.concatenate(M), np.concatenate(W_), [x.upper() for x in n], dt.datetime(2015, 1, 1, tzinfo=U)
NAMES = re.compile(r'flood|inundat|under ?water|standing water|ponding|washed? ?out|washout|water (on|over|across|covering|in) |submerged|(feet|foot|inches|ft) of water', re.I)
CITY = re.compile(r'flood|standing water|ponding|under ?water|water (on|over|across|in) ', re.I)
def records():
    """(town, local day, family); family: flood (official, news), city app, other. Shut days go out here and are only counted."""
    o, out = [], 0
    loc = lambda s: dt.datetime.fromisoformat(s.replace('Z', '+00:00')).astimezone(Z).date()
    for r in csv.DictReader(gzip.open('docs/proto/events/reports.csv.gz', 'rt')):
        if not '2015' <= r['t_utc'][:4] <= '2026' or not r['town']: continue
        d = W.d8(r['t_utc']) if r['date_only'] == '1' else loc(r['t_utc']); scf = 'SeeClickFix' in r['source']
        fam = ('city app' if CITY.search(re.sub(r'(?i)drainage/flooding|/flooding', '', r['text'])) else 'other') if scf else 'other' if r['kind'] in ('water_crash', 'rain_total') else 'flood' if NAMES.search(r['text']) else 'other'
        if r['kind'] == 'rain_total': continue
        o.append((r['town'].upper(), d, fam, 'flash' if 'flash' in r['text'].lower() else ''))
    for r in csv.DictReader(gzip.open('/mnt/project-files/mass-flood-watch/data-collection/new_records.csv.gz', 'rt')):
        if not '2015' <= r['date'][:4] <= '2026' or not r['town'] or r['evidence'] == 'observer: flooding none': continue
        fam = 'flood' if r['source'].startswith(('news', 'NWS')) else 'other'; o.append((r['town'].upper(), W.d8(r['date']), fam, ''))
    k = [x for x in o if not W.shut(x[1])]; return k, len(o) - len(k)
def partB(m, T, t0, gap=12, fam=('flood',), say='', need=None):
    R, out = records(); by = collections.defaultdict(lambda: collections.defaultdict(list))
    for t, d, f, x in R: by[t][d].append((f, x))
    L = []; lost = shut = ns = nq = 0; used = set()
    for j, t in enumerate(T):
        if t == 'WORCESTER' or t not in by: continue
        S = [s for s in storms(m[:, j], t0, gap) if s[1] <= dt.date(2025, 12, 31)]; op = [s for s in S if not any(W.shut(d) for d in days(*s[:2]))]
        n, l = give(op, {d: 1 for d, v in by[t].items() if any(f in fam for f, _ in v)}); a, _ = give(op, {d: 1 for d in by[t]}); q = [i for i in range(len(op)) if not a[i]]
        if not n or len(q) < 20: continue
        lost += l; shut += len(S) - len(op); ns += len(op); nq += len(q); used.add(t)
        for i in n:
            fl = any(x for d in days(*op[i][:2]) for _, x in by[t].get(d, [])); r = {}
            for k in LISTS: z = np.array([op[c][2][k] for c in q]); v = op[i][2][k]; r[k] = 100 * float(((z < v) + .5 * (z == v)).mean())
            L.append((t, op[i][0], fl, r))
    if not L: return None
    yr = np.array([x[1].year for x in L]); mth = np.array([x[1].month for x in L]); mo = yr * 12 + mth; X = {k: np.array([x[3][k] for x in L]) for k in LISTS}; al = np.ones(len(L), bool); fl = np.array([x[2] for x in L])
    res = dict(name=say, flood=len(L), dates=len({x[1] for x in L}), towns=len(used), quiet=nq, no_storm_for_record=lost, shut=shut, enough=bool(len(L) >= 60 and len({x[1] for x in L}) >= 25 and len(used) >= 20), lists={})
    for k in LISTS:
        g = X[k] - X[LISTS[0]]; G = boot(lambda t: g[t].mean(), mo); res['lists'][k] = dict(score=round(X[k].mean(), 1), gain=round(g.mean(), 1), low=round(float(np.percentile(G, 2.5)), 1), high=round(float(np.percentile(G, 97.5)), 1), halves=[round(float(g[t].mean()), 1) for t in (yr <= 2020, yr > 2020)])
    w = (mth >= 5) & (mth <= 10); res['beside'] = {nm: dict(flood=int(t.sum()), **{k: round(float(X[k][t].mean()), 1) for k in LISTS[:3]}) for nm, t in (('May to October', w), ('November to April', ~w), ('flash flood named', fl), ('others', ~fl)) if t.sum() > 4}
    t3 = res['lists'][LISTS[1]]; res['verdict'] = 'too few records' if not res['enough'] else 'passed' if t3['gain'] >= 3 and t3['low'] > 0 and min(t3['halves']) > 0 else 'no better than 24 hours' if t3['high'] < 3 else 'not passed'
    print(json.dumps(res)); return res
if __name__ == '__main__':
    out = {}
    if sys.argv[1] == 'A':
        H = W.load()[0]; out['airport'] = [partA(H, W.T0, 'airport', g) for g in (12, 6, 24)]
        if os.path.exists(f'{D}/rain3/aorc_2025.npz'):
            m, w, T, t0 = aorc(); i = T.index('WORCESTER'); out['aorc'] = partA(m[:, i], t0, 'AORC Worcester', last=dt.date(2025, 12, 30)); a = int((t0 - W.T0).total_seconds() // 3600); out['airport to 2025'] = partA(H[a:a + len(m)], t0, 'airport to 2025', last=dt.date(2025, 12, 30))
        json.dump(out, open(f'{D}/rain3/partA.json', 'w'), indent=1)
    else:
        m, w, T, t0 = aorc(); out['test'] = partB(m, T, t0, say='test'); out['wettest cell'] = partB(w, T, t0, say='wettest cell'); out['6 dry hours'] = partB(m, T, t0, 6, say='6 dry hours'); out['24 dry hours'] = partB(m, T, t0, 24, say='24 dry hours')
        out['city app'] = partB(m, T, t0, fam=('city app',), say='city app'); json.dump(out, open(f'{D}/rain3/partB.json', 'w'), indent=1)
