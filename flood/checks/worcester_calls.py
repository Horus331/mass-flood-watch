"""Worcester's street-flood calls against the frozen ranking and plain lists (rules/worcester_calls.md).
python -m flood.checks.worcester_calls count <calls.csv.gz> <orh_hourly.csv.gz>      how many calls are left and why; no list is opened
python -m flood.checks.worcester_calls read <calls.csv.gz> <orh_hourly.csv.gz>       the reading -> flood/results/worcester_calls.json"""
import collections, csv, datetime as dt, gzip, json, re, sys, zoneinfo
import numpy as np
from flood import core, places, rank as R, score as F
from flood.site import tend

Z, ONE, WET, SHARE = zoneinfo.ZoneInfo('America/New_York'), dt.timedelta(1), 10., .03
TYPES = ('Flooding Condition on Street', 'Catch Basin Not Taking Water', 'Manhole Full of Water/Water Coming out of Manhole')
SHORT = dict(st='street', rd='road', ave='avenue', av='avenue', dr='drive', ln='lane', ct='court', pl='place', blvd='boulevard', ter='terrace', terr='terrace', pkwy='parkway', cir='circle', sq='square', hwy='highway', tpke='turnpike', mt='mount', saint='st')


def plain(s):
    """'W Boylston St' and 'West Boylston Street (Route 12)' -> the same words"""
    w = re.sub(r'\(.*?\)|[^a-z0-9 ]', '', (s or '').lower()).split(); w = [dict(n='north', s='south', e='east', w='west').get(x, x) if i == 0 and len(w) > 2 else x for i, x in enumerate(w)]; return ' '.join(w[:-1] + [SHORT.get(w[-1], w[-1])]) if w else ''


def wet_days(path):
    """{day: largest 24 hours of rain at the airport that end on it, mm}"""
    U = dt.timezone.utc; T0 = dt.datetime(2014, 1, 1, tzinfo=U); H = np.zeros(14 * 366 * 24)
    best = {}
    for r in csv.DictReader(gzip.open(path, 'rt')): k = r['utc'][:13]; best[k] = max(best.get(k, 0.), float(r['mm'] or 0))
    for k, v in best.items(): H[int((dt.datetime.fromisoformat(k + ':00').replace(tzinfo=U) - T0).total_seconds() // 3600)] = v
    c = np.convolve(H, np.ones(24))[:len(H)]; out = {}; d = dt.date(2014, 12, 31)
    while d <= dt.date(2026, 12, 31): a = int((dt.datetime(d.year, d.month, d.day, tzinfo=Z) - T0).total_seconds() // 3600); out[d] = float(c[a:a + 24].max()); d += ONE
    return out


def windows(name):
    """[(first day, last day, roads of its spots)] of a key that made the ranking"""
    out = []
    for s, X in json.loads((F.HERE / f'truth/{name}.json').read_text())['storms'].items():
        z = np.load(F.HERE / f'data/storms/{s}.npz'); a = dt.datetime.fromisoformat(str(z['t0'])[:19]).replace(tzinfo=dt.timezone.utc); b = a + dt.timedelta(hours=len(z['rain'])); out.append((a.astimezone(Z).date() - ONE, b.astimezone(Z).date() + ONE, {r for x in X['sites'] for r in x['roads']}))
    return out


def calls(path, rain):
    """-> rows left [(day, road, type, wet)], and why the others went"""
    W, every, A = tend._all(); from flood.site import base; town = base.roads()[2]['town']; A = [r for r in A if (town[r] or '').title() == 'Worcester']; N = places.road_names(); Q, P = places.road_points(A); from scipy.spatial import cKDTree; from flood.checks.how_often import TO; K = cKDTree(P); nm = np.array([plain(n) for n in N], object); wet = wet_days(rain); fitted = windows('tuning') + windows('more'); seen = windows('open'); why = collections.Counter(); out = []; far = []
    near_open = [(a, b, cKDTree(P[np.isin(Q, list(r))]) if np.isin(Q, list(r)).any() else None) for a, b, r in seen]
    for c in csv.DictReader(gzip.open(path, 'rt')):
        if c['type'] not in TYPES: continue
        k = (lambda w, t=c['type']: why.update([(TYPES.index(t), w)])); k('all')
        if c['status'] == 'Cancelled': k('cancelled'); continue
        if not c['lat']: k('no point'); continue
        p = np.array(TO.transform(float(c['lon']), float(c['lat']))); d = dt.date.fromisoformat(c['date']); j = np.array(K.query_ball_point(p, 150), int); dist = np.hypot(*(P[j] - p).T) if len(j) else np.array([]); same = nm[Q[j]] == plain(c['street']) if len(j) else np.array([], bool)
        if same.any(): i = np.flatnonzero(same)[dist[same].argmin()]
        elif len(j) and dist.min() <= 30: i = int(dist.argmin()); k('other name, nearest within 30 m')
        else: k('no road'); continue
        if any(a <= d <= b for a, b, _ in fitted): k('in a storm the weights were fitted on'); continue
        if any(a <= d <= b and t is not None and t.query(p)[0] <= 150 for a, b, t in near_open): k('the same event as an open spot'); continue
        k('left, wet' if wet[d] >= WET else 'left, dry day'); out.append((d, int(Q[j[i]]), TYPES.index(c['type']), wet[d] >= WET)); far.append(float(dist[i]))
    print({TYPES[t][:28]: {w: n for (u, w), n in sorted(why.items()) if u == t} for t in range(3)}); print('metres from the point to the road, middle and 90 %:', np.percentile(far, [50, 90]).round(1)); return out, A, W, every


def lists(A, W, every):
    from flood.checks.plans_test import old
    L, C = F.lengths(), F.load_model('traffic', {'storms': {}}, whole=True); O = old(); return {'new ranking': R.second('design10', W, every), 'the same without water': R.second('design10', None, every), 'length x cars': {r: L.get(r, 100.) * 10 ** C.get(r, 2.8) for r in A}, 'busiest roads': {r: C.get(r, 2.8) for r in A}, 'longest roads': {r: L.get(r, 100.) for r in A}, 'water alone': W, 'old model': {r: O.get(r, 0.) for r in A}}


def tops(M, A, how, share=SHARE):
    """{list: [road of A] how surely it is inside, 0 to 1 (ties broken at random, 20 times)}"""
    L, C = F.lengths(), F.load_model('traffic', {'storms': {}}, whole=True); n = len(A); g = np.random.default_rng(3); c = np.array([C.get(r, 2.8) for r in A]) + 1e-9 * g.random(n); l = np.array([L.get(r, 100.) for r in A]); G = np.zeros(n, int); out = {}
    if how == 'like traffic and length':
        five = np.argsort(np.argsort(c)) * 5 // n
        for q in range(5): i = np.flatnonzero(five == q); G[i] = q * 4 + np.argsort(np.argsort(l[i])) * 4 // len(i)
    for k, v in M.items():
        x = np.array([v.get(r, 0.) for r in A], float); t = np.zeros(n)
        for _ in range(20):
            o = np.lexsort((g.random(n), -x))
            if how == 'by length': t[o[np.cumsum(l[o]) <= share * l.sum()]] += 1
            else:
                for q in np.unique(G): i = o[G[o] == q]; t[i[:max(1, round(share * len(i)))]] += 1
        out[k] = t / 20
    return out


def storms(days):
    """number of the storm of every call: days with calls that touch are one"""
    u = sorted(set(days)); n = np.r_[0, np.cumsum([(b - a).days > 1 for a, b in zip(u, u[1:])])].astype(int); m = dict(zip(u, n.tolist())); return np.array([m[d] for d in days])


def reading(rows, T, A, draws=10000):
    """calls and places: {list: per 100}, and the differences with their ranges"""
    at = {r: i for i, r in enumerate(A)}; i = np.array([at[r] for _, r, *_ in rows]); s = storms([r[0] for r in rows]); S = int(s.max()) + 1; g = np.random.default_rng(0); I = g.integers(0, S, (draws, S)); once = np.unique(i); M = np.zeros((S, len(once)), bool); M[s, np.searchsorted(once, i)] = True; n = np.bincount(s, minlength=S); out = {}
    came = np.stack([M[q].any(0) for q in I]); c = {k: np.bincount(s, t[i], S) for k, t in T.items()}; out['n_calls'], out['n_places'], out['storms'] = len(i), len(once), S
    for unit, here, again in (('calls', lambda k: 100 * T[k][i].mean(), lambda k: 100 * c[k][I].sum(1) / n[I].sum(1)), ('places once', lambda k: 100 * T[k][once].mean(), lambda k: 100 * (came @ T[k][once]) / came.sum(1))):
        d = {k: again(k) for k in T}; q = out[unit] = {'found': {k: [round(float(here(k)), 1), *np.percentile(d[k], [2.5, 97.5]).round(1).tolist()] for k in T}}
        for b in ('length x cars', 'the same without water', 'old model', 'busiest roads'): z = d['new ranking'] - d[b]; q[f'new ranking minus {b}'] = [round(float(here('new ranking') - here(b)), 1), *np.percentile(z, [2.5, 97.5]).round(1).tolist()]
    return out


def main(what, path, rain):
    rows, A, W, every = calls(path, rain); main_ = [r for r in rows if r[2] == 0 and r[3]]; s = storms([r[0] for r in main_]); print(len(A), 'roads of Worcester,', round(SHARE * len(A)), 'on a list;', len(main_), 'calls on', len({r[1] for r in main_}), 'places in', s.max() + 1, 'storms; most calls in one storm', np.bincount(s).max(), '; most at one place', collections.Counter(r[1] for r in main_).most_common(1)[0][1])
    if what != 'read': return
    M = lists(A, W, every); L = F.lengths(); l = np.array([L.get(r, 100.) for r in A]); known = {r for k in ('tuning', 'more', 'open') for _, _, q in windows(k) for r in q}; T = tops(M, A, 'all'); out = {'chance': {'by number': 3.0, 'by length': {k: round(100 * float((t * l).sum() / l.sum()), 1) for k, t in T.items()}}}
    for name, q, t in (('DECIDES: all roads, 3 %', main_, T), ('like traffic and length, 3 %', main_, tops(M, A, 'like traffic and length')), ('3 % of the road length', main_, tops(M, A, 'by length')), ('5 %', main_, tops(M, A, 'all', .05)), ('10 %', main_, tops(M, A, 'all', .1)), ('places no earlier report names', [r for r in main_ if r[1] not in known], T), ('all three water types', [r for r in rows if r[3]], T), ('dry days, a control', [r for r in rows if r[2] == 0 and not r[3]], T)):
        out[name] = v = reading(q, t, A); print('\n' + name, {k: v[k] for k in ('n_calls', 'n_places', 'storms')})
        for u in ('calls', 'places once'): print(' ', u); [print(f'    {k:44s}', x) for k, x in (*v[u]['found'].items(), *((k, x) for k, x in v[u].items() if k != 'found'))]
    d = [out['DECIDES: all roads, 3 %'][u]['new ranking minus length x cars'] for u in ('calls', 'places once')]; out['answer'] = 'WON' if all(x[1] > 0 for x in d) else 'LOST' if any(x[2] < 0 for x in d) or all(x[0] <= 0 for x in d) else "CAN'T TELL"; print('\nchance by length', out['chance']['by length'], '\n', out['answer'], d); (core.HERE / 'results/worcester_calls.json').write_text(json.dumps(out, indent=0))


if __name__ == '__main__': main(*sys.argv[1:])
