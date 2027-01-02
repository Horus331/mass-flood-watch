"""KEY_REACH1 (2 Jan 2027, counts only, from the autopilot's backlog): labelled places per small river basin (HUC12, the rebuild's basin
map docs/network/basins/wbd_hu12_d3.geojson, a road in the basin that holds its middle point, as flood/places.py) across the open keys
of the practice storms: old labels (official / crowd) and the rebuild's open_clean (official / city app). A place goes to the basin of
the most of its roads (ties: lowest HUC). Ranks which basins with District 3 roads hold no or few reported places, for the data
collection. No sealed or frozen-final key is opened; no score.

    python proto/key_reach1.py   -> docs/proto/rank/key_reach1.json and KEY_REACH1.md
"""
import collections, csv, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import label_audit1 as LA
OUT = os.path.join(ROOT, 'docs', 'proto', 'rank')


def road_basin():
    from shapely import STRtree, points; from shapely.geometry import shape
    F = json.load(open(os.path.join(ROOT, 'docs', 'network', 'basins', 'wbd_hu12_d3.geojson')))['features']
    g = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json')))['geo']; m = []
    for s in g:
        s = s if isinstance(s[0], list) else [s]; a = np.array(s[0]); X, Y = np.cumsum(a[0::2]) / 1e5, np.cumsum(a[1::2]) / 1e5; m.append((X[len(X) // 2], Y[len(Y) // 2]))
    i, b = STRtree([shape(f['geometry']).buffer(0) for f in F]).query(points(np.array(m)), predicate='within')
    rb = {int(r): F[n]['properties']['huc'] for r, n in zip(i, b)}
    names = {f['properties']['huc']: f['properties']['name'] for f in F}
    return rb, names


def main():
    rb, names = road_basin(); roads_in = collections.Counter(rb.values())
    OC = json.load(open(os.path.join(OUT, 'label_audit1', 'open_clean_rebuild.json')))['storms']
    C = collections.defaultdict(collections.Counter); nobasin = collections.Counter()
    for storm, D in sorted(LA.runs('bw0_v1').items()):
        g = json.load(open(os.path.join(D, 'segpd.json'))); sc = json.load(open(os.path.join(D, 'score_v2.json')))
        cls = {r['id']: r.get('src_class') for f in sc['label_files'] for r in csv.DictReader(open(os.path.join(LA.LAB, f)))}
        places = []
        for s in sc['domains']['box']['sites']:
            segs = set()
            for k, v in g['matches'].items():
                if k.split(':')[-1] == s['id']: segs |= set(int(x) for x in v)
            places.append(('old / ' + ('official' if cls.get(s['id']) == 'official' else 'crowd'), segs))
        places += [('open_clean / ' + (x.get('who') or 'crowd'), set(int(v) for v in x['roads'])) for x in (OC.get(storm) or {}).get('sites', []) if x.get('kind') in ('point', 'street')]
        for key, segs in places:
            hb = collections.Counter(rb[s] for s in segs if s in rb)
            if not hb: nobasin[key] += 1; continue
            C[min(hb, key=lambda h: (-hb[h], h))][key] += 1
    keys = sorted({k for c in C.values() for k in c})
    rows = [dict(huc=h, name=names[h], roads=roads_in[h], **{k: C[h].get(k, 0) for k in keys}) for h in roads_in]
    rows.sort(key=lambda r: (-sum(r[k] for k in keys), -r['roads']))
    empty = sorted([r for r in rows if not sum(r[k] for k in keys)], key=lambda r: -r['roads'])
    json.dump(dict(rule=__doc__.split('\n')[0], keys=keys, no_basin=dict(nobasin), basins_with_roads=len(rows), basins_with_no_place=len(empty), rows=rows),
              open(os.path.join(OUT, 'key_reach1.json'), 'w'), indent=1)
    L = ['# KEY_REACH1: reported places per small river basin, practice storms (counts only; proto/key_reach1.py)', '',
         f'{len(rows)} basins hold District 3 roads; {len(empty)} of them hold no reported place in any open key of the practice storms.', '',
         '| basin | roads | ' + ' | '.join(keys) + ' |', '|---|---|' + '---|' * len(keys)]
    L += [f"| {r['name']} | {r['roads']} | " + ' | '.join(str(r[k]) for k in keys) + ' |' for r in rows if sum(r[k] for k in keys)]
    L += ['', '## Basins with the most roads and no reported place (first 25)', '', '| basin | HUC12 | roads |', '|---|---|---|']
    L += [f"| {r['name']} | {r['huc']} | {r['roads']} |" for r in empty[:25]]
    L += ['', f'Places with no road in any basin: {dict(nobasin)}.']
    open(os.path.join(OUT, 'KEY_REACH1.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L[:40]))


if __name__ == '__main__':
    main()
