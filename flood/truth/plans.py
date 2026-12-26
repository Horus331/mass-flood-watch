"""Puts the towns' own lists of roads that flood (plans.csv) on the road map, by RULE_PLANS.md. -> plans_open.json and plans_sealed.json, in the shape score.py reads, with a town where a storm would be. Run: python -m flood.truth.plans"""
import csv, hashlib, json, re
from pathlib import Path
import numpy as np
from pyproj import Transformer
from scipy.spatial import cKDTree
HERE = Path(__file__).parent; G = json.load(open(HERE.parents[1] / 'docs/graph_segments.json')); P = G['props']; SHORT, MEET, AROUND = 1500, 100, 150
WORDS = dict(st='street', rd='road', ave='avenue', av='avenue', dr='drive', ln='lane', ct='court', cir='circle', pl='place', ter='terrace', hwy='highway', pkwy='parkway', blvd='boulevard', rte='route', rt='route', ma='route', us='route', sq='square', ext='extension', mt='mount', n='north', s='south', e='east', w='west')


def norm(s): return ''.join(WORDS.get(w, w) for w in re.sub(r'\b(ma|us|rte?|route)[- .]*(\d+)', r'route \2', s.lower().replace("'", '')).replace('.', ' ').replace('-', ' ').split())


def names(s):
    """'Route 135 (Milk Street) / Oak St' -> every name in it"""
    s = re.sub(r'\bat\b|\bnear\b|\band\b|&|\bto\b|\bbetween\b|\bintersection\b|\bfrom\b|;|,|/|\(|\)', '|', s); return [norm(x) for x in s.split('|') if x.strip()]


def points(i):
    out = []
    for part in ([G['geo'][i]] if not isinstance(G['geo'][i][0], list) else G['geo'][i]):
        a = np.array(part, float).reshape(-1, 2).cumsum(0) / 1e5; out.append(a)
    a = np.concatenate(out); return np.stack(XY(a[:, 0], a[:, 1]), 1)


XY = Transformer.from_crs(4326, 26986, always_xy=True).transform


def main():
    by = {}
    N = json.loads((HERE.parent / 'data/street_names.json').read_text())      # both names of a road: 'Route 12' in our road file, 'Main Street' in the state's
    for i, (r, t) in enumerate(zip(P['road'], P['town'])):
        for n in {norm(r), norm(N['names'][N['of'][i]])} - {''}: by.setdefault((t, n), []).append(i)
    towns = {}; [towns.setdefault(t, []).append(i) for i, t in enumerate(P['town'])]; R = list(csv.DictReader(open(HERE / 'plans.csv'))); S, lost = {}, []
    D3 = {f['properties']['name'].title() for f in json.load(open(HERE.parents[1] / 'docs/data.json'))['towns']['features'] if str(f['properties'].get('district')).split('.')[0] == '3'}
    dense = lambda a: np.concatenate([np.linspace(p, q, 2 + int(np.hypot(*(q - p)) // 20)) for p, q in zip(a[:-1], a[1:])]) if len(a) > 1 else a; pts = {}
    get = lambda i: pts[i] if i in pts else pts.setdefault(i, dense(points(i)))
    for r in R:
        t = r['town']
        if r['keep'] != 'ok' or t not in D3: continue
        own = sorted({i for n in names(r['road']) for i in by.get((t, n), [])})
        if not own: lost.append((t, r['road'])); continue
        meet = [i for n in names(r['cross']) for i in by.get((t, n), []) if i not in own]; found, how = own, 'short road' if sum(P['len'][i] for i in own) <= SHORT else 'long road'
        if meet:
            m = np.concatenate([get(i) for i in meet]); a = np.concatenate([get(i) for i in own]); d, _ = cKDTree(m).query(a)
            if d.min() <= MEET:
                c = a[d <= max(d.min() + 1, 30)]; found = [i for i in own if cKDTree(c).query(get(i))[0].min() <= AROUND]; how = 'crossing'
        S.setdefault(t, []).append([set(found), how])
    for t, L in S.items():      # rows that share a road piece are one spot; the best placed of them says where
        out = []
        for f, h in sorted(L, key=lambda x: ('crossing', 'short road', 'long road').index(x[1])):
            if not any(f & g for g, _ in out): out.append([f, h])
        S[t] = out
    n = {t: sum(h != 'long road' for _, h in L) for t, L in S.items()}; T = sorted([t for t in n if n[t]], key=lambda t: (-n[t], t)); key = lambda t: hashlib.sha256(('plans 2026-12-26 ' + t).encode()).hexdigest(); sealed = {min(T[i:i + 2], key=key) for i in range(0, len(T), 2)}
    for name, ts, about in (('plans_open', [t for t in T if t not in sealed], 'Half of the towns: roads their own plans say flood again and again.'), ('plans_sealed', [t for t in T if t in sealed], 'The other half. Opened once for a version that has earned it on the open half.')):
        J = dict(name=name, sealed=name == 'plans_sealed', about=about, storms={t: dict(roads=towns[t], sites=[dict(id=f'{t}-{k}', roads=sorted(int(i) for i in f), who=h) for k, (f, h) in enumerate(S[t]) if h != 'long road'], long=[dict(id=f'{t}-{k}', roads=sorted(int(i) for i in f), who=h) for k, (f, h) in enumerate(S[t]) if h == 'long road']) for t in ts})
        (HERE / f'{name}.json').write_text(json.dumps(J, separators=(',', ':'))); q = [x for X in J['storms'].values() for x in X['sites']]; print(name, len(ts), 'towns', len(q), 'spots', {h: sum(x['who'] == h for x in q) for h in ('crossing', 'short road')}, 'long roads apart', sum(len(X['long']) for X in J['storms'].values()), 'roads per spot', round(np.mean([len(x['roads']) for x in q]), 1), 'all roads', sum(len(X['roads']) for X in J['storms'].values()))
    print('not found by name', len(lost), lost[:60])


if __name__ == '__main__': main()
