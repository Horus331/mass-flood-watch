"""The clean key of the 23 sealed storms (rules/sealed.md, step 3), from the reports' own points and two blind readers. Shows counts only, never a place.
python -m flood.truth.sealed_key <raw.json> <reader1.json> <reader2.json> -> truth/held23_clean.json (sealed)"""
import collections, json, sys, numpy as np
from pyproj import Transformer
from scipy.spatial import cKDTree
from flood.truth.build import HERE, XY
from flood.checks.more_look import network
from flood.truth import more as M


def main(raw, r1, r2):
    raw = json.load(open(raw)); A, B = ({(x['storm'], int(x['n'])): x for x in json.load(open(f))} for f in (r1, r2)); old = json.loads((HERE / 'held23.json').read_text())['storms']; _, pts, tree, of = network(); C = collections.Counter(); storms = {}
    for s, L in raw.items():
        roads = set(old[s]['roads']); spots, named = [], []
        for r in L:
            a, b = A[s, r['n']], B[s, r['n']]
            if not a['water'] == b['water'] == 'yes': C['dropped: not water on a road by both readers'] += 1; continue
            given = np.array(XY(float(r['lon']), float(r['lat']))); read = [np.array(XY(float(x['lon']), float(x['lat']))) for x in (a, b) if x['place'] == 'crossing' and x['lon'] is not None]
            if r['coord_quality'] == 'exact': p = given; C['kept at its exact point'] += 1
            elif len(read) == 2 and np.hypot(*(read[0] - read[1])) <= 150: p = read[0]; C['at the crossing the text names, ' + ('moved over 150 m' if np.hypot(*(p - given)) > 150 else 'same place')] += 1
            else:      # the whole named road in that town: a short street counts like a spot, a long one only in the test against similar roads
                S = [i for i in M.town_idx(a['town']) if M.norm(M.graph()['props']['road'][i] or '') == M.norm(a['road'])] if M.norm(a['road']) == M.norm(b['road']) and M.norm(a['town']) == M.norm(b['town']) else []; S = [i for i in S if i in roads]
                if not S: C['readers name different roads, or the road is not ranked'] += 1; continue
                street = sum(2. * len(M.lines(i)) for i in S) <= M.LONGEST and a['place'] == b['place'] == 'street'; C['named road, short street' if street else 'named road, long or a landmark'] += 1; named.append(dict(id=r['id'], kind='street' if street else 'road', roads=sorted(S), who='official')); continue
            q = {int(of[i]) for i in tree.query_ball_point(p, 30)} & roads
            if not q: C['no ranked road within 30 m'] += 1; continue
            spots.append((p, q, r))
        done = []      # reports within 150 m of each other are one spot, as in the old key
        for p, q, r in spots:
            near = [d for d in done if min(np.hypot(*(p - x)) for x in d['p']) <= 150]
            if near: near[0]['p'].append(p); near[0]['roads'] |= q
            else: done.append(dict(p=[p], roads=set(q), id=r['id']))
        sites = [dict(id=d['id'], kind='point', roads=sorted(d['roads']), who='official') for d in done]; taken = {i for x in sites for i in x['roads']}
        for x in sorted(named, key=lambda x: x['kind'] == 'road'):
            if taken & set(x['roads']): C['the same road is in the key already'] += 1; continue
            sites.append(x); taken |= set(x['roads'])
        if sites: storms[s] = dict(roads=old[s]['roads'], sites=sites)
    for k, v in sorted(C.items()): print(f'{v:4d} {k}')
    n = collections.Counter(x['kind'] for X in storms.values() for x in X['sites']); print(len(storms), 'storms', dict(n), '; the old key has', sum(len(X['sites']) for X in old.values())); (HERE / 'held23_clean.json').write_text(json.dumps(dict(name='held23_clean', sealed=True, about='The 23 sealed storms, spots read again by two blind readers (rules/sealed.md). Opened once, 5 to 7 January 2027.', storms=storms), separators=(',', ':')))


if __name__ == '__main__': main(*sys.argv[1:])
