"""KEY_COMPARE1 (1 Jan 2027, LABEL_AUDIT1 step 4): the old model's practice runs (base_v1, the 15 start-in-rain storms from bw0_v1) read on
three answer keys, official and city-app / crowd places apart, beside the plain list 'length x cars' (segment length x AADT from
docs/graph_segments.json). Hit = any road of a place inside the run's top 3 % (yes / no; score_v2's tie shares are not used, so the old
key's model count can differ slightly from 11.0). Keys: 'old' (score_v2 site matches), 'frozen' (LABEL_AUDIT1: A1-A2 rows, moved rows at
their new roads, places merged), 'open_clean' (the rebuild's open key, flood/truth/open_clean.json at the commit saved beside the result).
The rebuild's two fair scores (similar traffic, by length) are not computed here: their groups are defined there. Open storms only.

    python proto/key_compare1.py <open_clean.json>   -> docs/proto/rank/label_audit1/key_compare1.json
"""
import csv, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import score_v2 as SV, label_audit1 as LA
OUT = os.path.join(ROOT, 'docs', 'proto', 'rank', 'label_audit1')


def main(oc_path):
    G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); P = G['props']
    lxc = np.asarray(P['len'], float) * np.asarray([a or 0 for a in P['aadt']], float)
    OC = json.load(open(oc_path))['storms']
    rows = {r['id']: r for r in csv.DictReader(open(os.path.join(OUT, 'rows.csv')))}
    T = {}
    def add(key, who, h_m, h_l):
        t = T.setdefault(key, {}).setdefault(who, [0, 0, 0]); t[0] += 1; t[1] += h_m; t[2] += h_l
    for storm, D in sorted(LA.runs('bw0_v1').items()):
        g = json.load(open(os.path.join(D, 'segpd.json'))); sc = json.load(open(os.path.join(D, 'score_v2.json'))); b = sc['domains']['box']
        n = b['n_segments']; k = int(round(0.03 * n))
        seg = np.asarray(g['segment'], int); key = SV.rank_key(g['p'], np.asarray(g['depth'], float)); top_m = set(seg[np.argsort(-key, kind='mergesort')[:k]].tolist())
        uni = np.asarray(g.get('universe_segments') or [], int)
        if not len(uni): uni = seg                                    # sparse segpd: rank the plain list inside the same universe as written
        top_l = set(uni[np.argsort(-lxc[uni], kind='mergesort')[:k]].tolist())
        cls = {r['id']: r.get('src_class') for f in sc['label_files'] for r in csv.DictReader(open(os.path.join(LA.LAB, f)))}
        for s in b['sites']:                                          # old key
            m = g['matches']; segs = set()
            for kk, v in m.items():
                if kk.split(':')[-1] == s['id']: segs |= set(int(x) for x in v)
            add('old', 'official' if cls.get(s['id']) == 'official' else 'crowd', float(bool(segs & top_m)), float(bool(segs & top_l)))
        pl = {}                                                       # frozen key: official places only (crowd as in the old key)
        for r in rows.values():
            if r['storm'] != storm or r['action'] == 'out': continue
            kk = r['reason'].split(' to roads ')[-1] if r['action'] == 'moved' else r['id']
            if r['action'] == 'moved': segs = set(json.loads(kk))
            else:
                segs = set()
                for k2, v in g['matches'].items():
                    if k2.split(':')[-1] == r['id']: segs |= set(int(x) for x in v)
            pl.setdefault(kk, set()).update(segs)
        for segs in pl.values(): add('frozen', 'official', float(bool(segs & top_m)), float(bool(segs & top_l)))
        for x in [x for x in (OC.get(storm) or {}).get('sites', []) if x.get('kind') in ('point', 'street')]:   # rebuild open_clean (road-only places are scored by road there)
            segs = set(int(v) for v in x.get('roads') or [])
            add('open_clean', x.get('who') or 'crowd', float(bool(segs & top_m)), float(bool(segs & top_l)))
    out = {kk: {w: dict(places=v[0], model=v[1], length_x_cars=v[2]) for w, v in d.items()} for kk, d in T.items()}
    json.dump(dict(rule=__doc__.split('\n')[0], storms=len(LA.runs('bw0_v1')), open_clean_note='rebuild open_clean, two blind readers, 31 Dec', result=out),
              open(os.path.join(OUT, 'key_compare1.json'), 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main(sys.argv[1])
