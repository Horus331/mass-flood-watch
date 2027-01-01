"""REPEAT_KEY1 (1 Jan 2027, from the autopilot; control for who reports what): do the places of the old model's practice keys sit on roads
with a 15 cm hollow in the 2 m ground more often than ordinary roads of the same basin, kind and length? Split by reporter. Open storms
only; no sealed or held-out key. Hollows: the rebuild's flood/data/dips.npz ('seen' roads, 'fill' = deepest hollow, m), copied as
docs/proto/rank/label_audit1/dips_rebuild_seen_fill.npz. Basins: docs/network/basins/wbd_hu12_d3.geojson (a road belongs to the HUC12 that
holds its middle point, as the rebuild's places.py). Marks (fixed by the autopilot before reading): for each place, the longest of its
roads against 40 roads of the same basin, same kind (numbered or not) and length within a third, none in the key; one-sided p from
10,000 draws of the controls.

    python proto/repeat_key1.py   -> docs/proto/rank/label_audit1/repeat_key1.json
"""
import csv, json, os, re, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import label_audit1 as LA
OUT = os.path.join(ROOT, 'docs', 'proto', 'rank', 'label_audit1'); NUM = re.compile(r'\b(route|rte|rt|i-|i |us |ma )\s*\d+', re.I)


def main():
    from shapely import STRtree, points; from shapely.geometry import shape
    G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); P = G['props']; n = G['n']
    mid = []
    for g in G['geo']:
        s = g if isinstance(g[0], list) else [g]; a = np.array(s[0]); X, Y = np.cumsum(a[0::2]) / 1e5, np.cumsum(a[1::2]) / 1e5; mid.append((X[len(X) // 2], Y[len(Y) // 2]))
    F = json.load(open(os.path.join(ROOT, 'docs', 'network', 'basins', 'wbd_hu12_d3.geojson')))['features']
    i, b = STRtree([shape(f['geometry']).buffer(0) for f in F]).query(points(np.array(mid)), predicate='within')
    basin = np.full(n, -1); basin[i] = b
    L = np.asarray(P['len'], float); num = np.array([bool(NUM.search(r or '')) for r in P['road']])
    D = np.load(os.path.join(OUT, 'dips_rebuild_seen_fill.npz')); seen = np.zeros(n, bool); fill = np.zeros(n)
    ok = D['seen'] < n; seen[D['seen'][ok]] = True; fill[D['seen'][ok]] = D['fill'][ok]; hol = seen & (fill >= 0.15)
    # places: old key (score_v2 site matches, by reporter) and the rebuild's open_clean (point / street places)
    keys = {}
    OC = json.load(open(os.path.join(OUT, 'open_clean_rebuild.json')))['storms']
    for storm, Dd in LA.runs('bw0_v1').items():
        sc = json.load(open(os.path.join(Dd, 'score_v2.json'))); g = json.load(open(os.path.join(Dd, 'segpd.json')))
        cls = {r['id']: r.get('src_class') for f in sc['label_files'] for r in csv.DictReader(open(os.path.join(LA.LAB, f)))}
        for s in sc['domains']['box']['sites']:
            segs = set()
            for k, v in g['matches'].items():
                if k.split(':')[-1] == s['id']: segs |= set(int(x) for x in v)
            if segs: keys.setdefault(('old', 'official' if cls.get(s['id']) == 'official' else 'crowd'), []).append(segs)
        for x in (OC.get(storm) or {}).get('sites', []):
            if x.get('kind') in ('point', 'street') and x.get('roads'): keys.setdefault(('open_clean', x.get('who') or 'crowd'), []).append(set(int(v) for v in x['roads']))
    inkey = set().union(*[s for v in keys.values() for s in v])
    rng = np.random.default_rng(0); res = {}
    for (k, who), places in keys.items():
        obs, probs, used = 0, [], 0
        for segs in places:
            segs = [s for s in segs if s < n and seen[s]]
            if not segs: continue
            r = max(segs, key=lambda s: L[s])
            c = np.nonzero((basin == basin[r]) & (num == num[r]) & (L >= L[r] * 2 / 3) & (L <= L[r] * 4 / 3) & seen)[0]
            c = np.array([x for x in c if x not in inkey])
            if basin[r] < 0 or len(c) < 10: continue
            c = rng.choice(c, size=min(40, len(c)), replace=False); probs.append(hol[c].mean()); obs += int(hol[r]); used += 1
        probs = np.array(probs); sims = (rng.random((10000, len(probs))) < probs).sum(1) if len(probs) else np.zeros(1)
        res[f'{k} / {who}'] = dict(places=len(places), used=used, with_hollow=obs, expected=round(float(probs.sum()), 1), p_one_sided=round(float((sims >= obs).mean()), 3))
    json.dump(dict(rule=__doc__.split('\n')[0], hollow_m=0.15, controls=40, result=res), open(os.path.join(OUT, 'repeat_key1.json'), 'w'), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    main()
