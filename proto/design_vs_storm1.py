"""DESIGN_VS_STORM1 (1 Jan 2027, descriptive, from the autopilot): does the old model's fixed 10-year design map (docs/proto/design/
roads_10yr.csv, DESIGN1; roads not listed are dry there) rank the reported places as well as its storm runs? Practice storms (base_v1 with
the 15 from bw0_v1), top 3 % of each storm's own roads, ties broken at random five times (key_compare1.topset); length x cars beside.
Keys: old (official / crowd) and the rebuild's open_clean (official / city app). Open storms only; no mark, nothing changes.

    python proto/design_vs_storm1.py   -> docs/proto/rank/label_audit1/design_vs_storm1.json
"""
import csv, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import score_v2 as SV, label_audit1 as LA, key_compare1 as KC
OUT = os.path.join(ROOT, 'docs', 'proto', 'rank', 'label_audit1')


def main():
    G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); P = G['props']
    KC.LEN = np.asarray(P['len'], float); lxc = KC.LEN * np.asarray([a or 0 for a in P['aadt']], float)
    KC.TG = {}
    dz = {}
    for r in csv.DictReader(open(os.path.join(ROOT, 'docs', 'proto', 'design', 'roads_10yr.csv'))):
        dz[int(r['segment'])] = float(SV.rank_key(np.array([float(r['p_close'])]), np.array([float(r['peak_depth_m'])]))[0])
    OC = json.load(open(os.path.join(OUT, 'open_clean_rebuild.json')))['storms']
    T, per, PS = {}, {}, {}
    for storm, D in sorted(LA.runs('bw0_v1').items()):
        g = json.load(open(os.path.join(D, 'segpd.json'))); sc = json.load(open(os.path.join(D, 'score_v2.json')))
        seg = np.asarray(g['segment'], int); key = SV.rank_key(g['p'], np.asarray(g['depth'], float))
        tops = dict(storm=KC.topset(seg, key, 'all roads'), design=KC.topset(seg, np.array([dz.get(int(s), 0.0) for s in seg]), 'all roads'),
                    length_x_cars=KC.topset(seg, lxc[seg], 'all roads'))
        cls = {r['id']: r.get('src_class') for f in sc['label_files'] for r in csv.DictReader(open(os.path.join(LA.LAB, f)))}
        places = []
        for s in sc['domains']['box']['sites']:
            segs = set()
            for k, v in g['matches'].items():
                if k.split(':')[-1] == s['id']: segs |= set(int(x) for x in v)
            places.append(('old', 'official' if cls.get(s['id']) == 'official' else 'crowd', segs))
        places += [('open_clean', x.get('who') or 'crowd', set(int(v) for v in x['roads'])) for x in (OC.get(storm) or {}).get('sites', []) if x.get('kind') in ('point', 'street')]
        for k, who, segs in places:
            h = {m: KC.hit(segs, t) for m, t in tops.items()}
            t = T.setdefault(f'{k} / {who}', dict(places=0, storm=0.0, design=0.0, length_x_cars=0.0, storm_only=0.0, design_only=0.0))
            t['places'] += 1; t['storm_only'] += max(0.0, h['storm'] - h['design']); t['design_only'] += max(0.0, h['design'] - h['storm'])
            for m in h: t[m] += h[m]
            z = PS.setdefault(f'{k} / {who}', {}).setdefault(storm, [0, 0.0]); z[0] += 1; z[1] += h['design'] - h['storm']
            if k == 'open_clean':
                q = per.setdefault(storm, dict(places=0, storm=0.0, design=0.0)); q['places'] += 1; q['storm'] += h['storm']; q['design'] += h['design']
    rng = np.random.default_rng(0)
    for k, d in PS.items():                                   # 95 % range of (map - storm) per 100 places, redrawing whole storms
        S_ = list(d); a = np.array([d[s][1] for s in S_]); n = np.array([d[s][0] for s in S_]); i = rng.integers(0, len(S_), (5000, len(S_)))
        lo, hi = np.percentile(100 * a[i].sum(1) / np.maximum(n[i].sum(1), 1), [2.5, 97.5]); T[k]['map_minus_storm_per100'] = [round(100 * a.sum() / n.sum(), 1), round(float(lo), 1), round(float(hi), 1)]
    R = {k: {a: (round(b, 1) if isinstance(b, float) else b) for a, b in v.items()} for k, v in T.items()}  # noqa
    P2 = {s: {a: (round(b, 1) if isinstance(b, float) else b) for a, b in v.items()} for s, v in per.items()}
    json.dump(dict(rule=__doc__.split('\n')[0], design_listed_segments=len(dz), result=R, open_clean_by_storm=P2), open(os.path.join(OUT, 'design_vs_storm1.json'), 'w'), indent=1)
    print(json.dumps(R, indent=1)); print({s: v for s, v in P2.items() if v['storm'] != v['design']})


if __name__ == '__main__':
    main()
