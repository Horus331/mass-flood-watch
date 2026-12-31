"""The open key with its official rows read by two blind readers (truth/RULE_OPEN.md), made as truth/sealed_key.py makes the sealed one. python -m flood.truth.open_key <raw.json> -> truth/open_clean.json"""
import collections, json, sys
import numpy as np
from pyproj import Transformer
from flood.checks.more_look import network
from flood.truth import more as M
from flood.truth.build import HERE, XY


def main(raw):
    raw = json.load(open(raw)); A, B = ({(x['storm'], int(x['n'])): x for x in json.load(open(HERE / f'open_read/reader{i}.json'))} for i in (1, 2)); J = json.loads((HERE / 'open.json').read_text()); old = J['storms']; _, _, tree, of = network(); C = collections.Counter(); storms, notes = {}, []
    both = [(A[k]['water'] == B[k]['water'], A[k]['place'] == B[k]['place']) for k in A]; print('the readers agree on water', sum(a for a, _ in both), 'and on the kind of place', sum(b for _, b in both), 'of', len(both))
    for s, L in raw.items():
        if s not in old: continue
        roads = set(old[s]['roads']); spots, named = [], []
        for r in L:
            p = given = np.array(XY(float(r['lon']), float(r['lat'])))
            if r['app']: C['city app, read on 25 Dec, own point'] += 1
            else:
                a, b = A[s, r['n']], B[s, r['n']]
                if not a['water'] == b['water'] == 'yes': C['dropped: not water on a road by both readers'] += 1; notes.append((r['id'], 'dropped', a['water'], b['water'])); continue
                read = [np.array(XY(float(x['lon']), float(x['lat']))) for x in (a, b) if x['place'] == 'crossing' and x['lon'] is not None]; found = read[0] if len(read) == 2 and np.hypot(*(read[0] - read[1])) <= 150 else None
                far = found is not None and np.hypot(*(found - given)) > 500
                if r['coord_quality'] == 'exact' and not far: C['kept at its exact point'] += 1
                elif found is not None: p = found; C['at the crossing the text names, ' + ('moved over 150 m' if np.hypot(*(p - given)) > 150 else 'same place')] += 1; np.hypot(*(p - given)) > 150 and notes.append((r['id'], 'moved', round(float(np.hypot(*(p - given))))))
                else:
                    S = [i for i in M.town_idx(a['town']) if M.norm(M.graph()['props']['road'][i] or '') == M.norm(a['road'])] if M.norm(a['road']) == M.norm(b['road']) and M.norm(a['town']) == M.norm(b['town']) else []; S = [i for i in S if i in roads]
                    if not S: C['readers name different roads, or the road is not ranked'] += 1; notes.append((r['id'], 'no road', a['road'], b['road'])); continue
                    street = sum(2. * len(M.lines(i)) for i in S) <= M.LONGEST and a['place'] == b['place'] == 'street'; C['named road, short street' if street else 'named road, long or a landmark'] += 1; named.append(dict(id=r['id'], kind='street' if street else 'road', roads=sorted(S), who='official')); continue
            q = {int(of[i]) for i in tree.query_ball_point(p, 30)} & roads
            if not q: C['no ranked road within 30 m'] += 1; notes.append((r['id'], 'no ranked road')); continue
            spots.append((p, q, r))
        done = []
        for p, q, r in spots:
            near = [d for d in done if min(np.hypot(*(p - x)) for x in d['p']) <= 150]
            if near: near[0]['p'].append(p); near[0]['roads'] |= q; near[0]['app'] &= r['app']
            else: done.append(dict(p=[p], roads=set(q), id=r['id'], app=r['app']))
        sites = [dict(id=d['id'], kind='point', roads=sorted(d['roads']), who='crowd' if d['app'] else 'official') for d in done]; taken = {i for x in sites for i in x['roads']}
        for x in sorted(named, key=lambda x: x['kind'] == 'road'):
            if taken & set(x['roads']): C['the same road is in the key already'] += 1; continue
            sites.append(x); taken |= set(x['roads'])
        if sites: storms[s] = dict(roads=old[s]['roads'], sites=sites)
    for k, v in sorted(C.items()): print(f'{v:4d} {k}')
    for n in notes: print('  ', *n)
    print(len(storms), 'storms', dict(collections.Counter(x['kind'] for X in storms.values() for x in X['sites'])), '; the old key has', len(old), sum(len(X['sites']) for X in old.values())); (HERE / 'open_clean.json').write_text(json.dumps(dict(name='open_clean', sealed=False, about='Open storms, official rows read again by two blind readers on 31 Dec 2026 (RULE_OPEN.md).', storms=storms), separators=(',', ':')))


if __name__ == '__main__': main(*sys.argv[1:])
