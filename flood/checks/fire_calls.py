"""rules/when.md, 'Fire calls': where a fixed ranking puts the roads that the fire departments' own records call flooded. The key is private: only totals are printed.
python -m flood.checks.fire_calls <street_floods_private.csv>   -> flood/results/fire_calls.json"""
import csv, json, sys
import numpy as np
from flood import core, rank as R, score as F
from flood.site import tend


def main(path):
    W, every, A = tend._all(); in_ = set(A); held = json.loads((core.HERE / 'truth/held_windows.json').read_text()); day = lambda s: np.datetime64(str(s)[:10]); sealed = [(day(a), (np.datetime64(a, 'h') + np.timedelta64(int(h), 'h')).astype('M8[D]')) for a, h in held.values()]
    rows = [x for x in csv.DictReader(open(path)) if not x['do_not_use_flag'].strip() and x['grade'] == 'believable']; clash = [x for x in rows if any(a - np.timedelta64(1, 'D') <= day(x['date_local']) <= b + np.timedelta64(1, 'D') for a, b in sealed)]; rows = [x for x in rows if x not in clash]; spots = {(int(x['segment']), x['date_local']): x['road_already_in_db'] == 'True' for x in rows}; out = dict(calls=len(rows) + len(clash), in_a_sealed_window=len(clash)); spots = {k: v for k, v in spots.items() if k[0] in in_}; L, C = F.lengths(), F.load_model('traffic', {'storms': {}}, whole=True); n = round(len(A) * tend.SHARE)
    lists = {'ranking': R.second('design10', W, every), 'without water': R.second('design10', None, every), 'length x cars': {r: L.get(r, 100.) * 10 ** C.get(r, 2.8) for r in A}, 'busiest': {r: C.get(r, 2.8) for r in A}, 'longest': {r: L.get(r, 100.) for r in A}, 'water alone': W}; top = {k: set(sorted(A, key=lambda r: -v.get(r, 0))[:n]) for k, v in lists.items()}
    for name, K in (('all places', list(spots)), ('roads no earlier report names', [k for k, v in spots.items() if not v])):
        d = np.array([k[1] for k in K]); D = np.unique(d); g = np.random.default_rng(0).integers(0, len(D), (10000, len(D))); m = np.array([(d == x).sum() for x in D]); h = {k: np.array([[r in t for r, _ in K]])[0] for k, t in top.items()}; s = {k: np.array([v[d == x].sum() for x in D]) for k, v in h.items()}; even = {k: sum(L.get(r, 100.) for r in t) / sum(L.get(r, 100.) for r in A) for k, t in top.items()}; over = {k: np.round(np.percentile(s[k][g].sum(1) - even[k] * m[g].sum(1), [2.5, 97.5]) * len(K) / m[g].sum(1).mean(), 1).tolist() for k in top}; q = out[name] = dict(places=len(K), days=len(D), hits={k: int(v.sum()) for k, v in h.items()}, by_chance={k: round(v * len(K), 1) for k, v in even.items()}, hits_above_chance=over)      # chance: calls spread evenly along the roads
        print(name, q)
        for b in ('without water', 'length x cars'): z = s['ranking'] - s[b]; lo, hi = np.percentile(100 * z[g].sum(1) / m[g].sum(1), [2.5, 97.5]); q[f'ranking minus {b}'] = [round(100 * z.sum() / len(K), 1), round(lo, 1), round(hi, 1)]; print('   ranking minus', b, q[f'ranking minus {b}'], 'of 100')
    print(out['calls'], out['in_a_sealed_window']); (core.HERE / 'results/fire_calls.json').write_text(json.dumps(out, indent=0)); return out


if __name__ == '__main__': main(sys.argv[1])
