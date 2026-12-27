"""Key of more official flood reports (RULE_MORE.md): two readers' answers in more_read/ -> more.json (places per storm) and more_read/listed.csv (what stayed out, and why). Reads no model result. python -m flood.truth.more"""
import csv, json
from pathlib import Path
import numpy as np
from scipy.cluster.hierarchy import fcluster, linkage
from flood.truth.more_read.place_tool import LE, T, graph, norm, town_idx

HERE = Path(__file__).parent; LONGEST = 1000.      # m of a street named alone
OUT = {'ev20100301': 'undated: "the March 2010 flood"', 'ev20100318': 'tells of the locked storm of 14 March 2010',
       'ev20110308': 'the rain fell in a locked storm the day before', 'ev20160812': 'within 24 hours of a locked storm', 'ev20180925': 'within 24 hours of a held-out storm'}


def lines(i):
    """Points every 2 m along a road piece, Massachusetts plane"""
    A = []
    for part in LE._decode(graph()['geo'][i]):
        P = np.column_stack(T.transform([p[0] for p in part], [p[1] for p in part]))
        for a, b in zip(P[:-1], P[1:]): A.append(a + (b - a) * np.linspace(0, 1, int(np.hypot(*(b - a)) // 2) + 2)[:, None])
    return np.vstack(A)


def names(x): return {norm(x['road'])} | ({norm(w) for w in str(x.get('with') or '').replace(' to ', '|').split('|') if w.strip()} if x['method'] in ('crossing', 'stretch') else set())


def pairs(A, B):
    """The same place in the two readers' lists"""
    left = set(range(len(B)))
    for x in A:
        c = [((norm(x['road']) == norm(y['road'])) * 5 + (norm(str(x.get('with'))) == norm(str(y.get('with')))) * 3 + (x['method'] == y['method']) * 2 + len(set(x['reports']) & set(y['reports'])), j) for j, y in enumerate(B) if j in left and x['storm'] == y['storm'] and set(x['reports']) & set(y['reports']) and names(x) & names(y)]
        j = max(c)[1] if c else None; left.discard(j); yield x, None if j is None else B[j]
    for j in sorted(left): yield None, B[j]


def ends(x): return [np.array(T.transform(x[a], x[b])) for a, b in (('lon', 'lat'), ('lon2', 'lat2')) if x.get(a)]


def main():
    A, B = (json.loads((HERE / f'more_read/reader{k}.json').read_text()) for k in (1, 2)); G = graph(); out, kept = [], {}; near = {}
    def pieces(p):
        x, y = p
        for i in range(len(G['geo'])):
            if i not in near: near[i] = lines(i)
            L = near[i]
            if L[:, 0].min() - 30 < x < L[:, 0].max() + 30 and L[:, 1].min() - 30 < y < L[:, 1].max() + 30 and np.hypot(L[:, 0] - x, L[:, 1] - y).min() <= 30: yield i
    both = same = 0
    for a, b in pairs(A, B):
        z = a or b; tell = lambda why: out.append([z['storm'], z['town'], z['road'], z.get('with') or '', why])
        if a and b: both += 1; same += (a['answer'] == 'yes') == (b['answer'] == 'yes')
        if not (a and b): tell('one reader only'); continue
        if a['answer'] != 'yes' or b['answer'] != 'yes': tell('not water on a road' if a['answer'] != 'yes' and b['answer'] != 'yes' else 'readers differ'); continue
        p, q = ends(a), ends(b)
        if p and q:
            if len(p) != len(q) or max(np.hypot(*(u - v)) for u, v in zip(p, q)) > 150: tell('readers place it apart'); continue
            M = [(u + v) / 2 for u, v in zip(p, q)]; kept.setdefault(z['storm'], []).append(dict(at=M, what=f"{z['road']} at {z.get('with')}, {z['town']}"))
        elif norm(a['road']) == norm(b['road']) and norm(a['town']) == norm(b['town']):
            S = [i for i in town_idx(a['town']) if norm(G['props']['road'][i] or '') == norm(a['road'])]; far = sum(2. * len(lines(i)) for i in S)
            if S: short = far <= LONGEST and a['method'] == b['method'] == 'street'; kept.setdefault(z['storm'], []).append(dict(street=S, kind='street' if short else 'road', what=f"{a['road']}, {a['town']}" + (f" ({a['with']})" if a.get('with') else '')))
            else: tell('road not in the network')
        else: tell('readers name different roads or towns')
    storms = {}
    for s, K in sorted(kept.items()):
        if s in OUT: out += [[s, '', k['what'], '', OUT[s]] for k in K]; continue
        P = [k for k in K if 'at' in k]; sites = []
        if P:
            X = np.array([m for k in P for m in k['at']]); own = [n for n, k in enumerate(P) for _ in k['at']]; c = fcluster(linkage(X, 'single'), 150, 'distance') if len(X) > 1 else np.ones(1, int)
            joined = np.arange(len(P))      # a stretch is one place, whatever its two ends touch
            for g in np.unique(c): L = {joined[own[k]] for k in np.nonzero(c == g)[0]}; joined[np.isin(joined, list(L))] = min(L)
            for g in np.unique(joined):
                W = [P[n] for n in np.nonzero(joined == g)[0]]; R = sorted({i for k in W for m in k['at'] for i in pieces(m)}); what = '; '.join(sorted({k['what'] for k in W}))
                if R: sites.append(dict(id=f'{s}-p{g}', kind='point', roads=R, who='official', what=what))
                else: out.append([s, '', what, '', 'no road within 30 m'])
        done = {i for x in sites for i in x['roads']}
        for n, k in enumerate(sorted((k for k in K if 'street' in k), key=lambda k: k['kind'] == 'road')):
            if done & set(k['street']): out.append([s, '', k['what'], '', 'the same road is in the key already']); continue
            sites.append(dict(id=f'{s}-s{n}', kind=k['kind'], roads=sorted(k['street']), who='official', what=k['what'])); done |= set(k['street'])
        if sites: storms[s] = sites
    print(f'both readers list {both} places, agree on yes / not yes for {same}'); n = lambda k: sum(x['kind'] == k for S in storms.values() for x in S); print(len(storms), 'storms', n('point'), 'points', n('street'), 'short streets', n('road'), 'long roads or landmarks')
    (HERE / 'more.json').write_text(json.dumps(dict(name='more', sealed=False, about='Official reports in storms no model ran on (RULE_MORE.md). Roads to be ranked are added when the basins are chosen.', storms=storms), separators=(',', ':'), default=int))
    with open(HERE / 'more_read/listed.csv', 'w', newline='') as f: csv.writer(f).writerows([['storm', 'town', 'road', 'with', 'why it is not in the key']] + out)


if __name__ == '__main__': main()
