"""DESIGN_VS_STORM2 (2 Jan 2027, descriptive, report only, from the autopilot): DESIGN_VS_STORM1 compared the fixed 10-year design map and
the storm runs at an equal count (top 3 % of each storm's roads). This adds each one's OWN closed-road count: the storm run's red line
(p_close >= 0.5 in that storm) and the map's red line (p_close >= 0.5 in the 10-year map), both over the storm's own roads, with length x
cars at the same count beside each. Same practice storms and keys as DESIGN_VS_STORM1. Open storms only; no mark; nothing changes.

Table layout, written before the numbers:
  key / reporter | places | equal 3 %: storm, map, length x cars | own count: storm (closed roads), length x cars at that count |
  own count: map (closed roads), length x cars at that count
Closed-road counts are summed over storms; hits are places whose roads include a chosen road.

    python proto/design_vs_storm2.py [map.csv]  -> docs/proto/rank/label_audit1/design_vs_storm2[_<map>].json
"""
import csv, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import score_v2 as SV, label_audit1 as LA, key_compare1 as KC
OUT = os.path.join(ROOT, 'docs', 'proto', 'rank', 'label_audit1')


def topk(roads, v, k):
    """{road: share of 5 random tie-breaks in which it is among the k highest} (k = 0 chooses nothing)"""
    n = len(roads); acc = np.zeros(n)
    for s_ in range(KC.SEEDS):
        order = np.lexsort((np.random.default_rng(s_).random(n), -np.asarray(v, float))); top = np.zeros(n, bool); top[order[:k]] = True; acc += top
    return dict(zip(np.asarray(roads).tolist(), (acc / KC.SEEDS).tolist()))


def main(map_csv):
    G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); P = G['props']
    KC.LEN = np.asarray(P['len'], float); lxc = KC.LEN * np.asarray([a or 0 for a in P['aadt']], float); KC.TG = {}
    dz, dp = {}, {}
    for r in csv.DictReader(open(map_csv)):
        s = int(r['segment']); dp[s] = float(r['p_close'] or 0)
        dz[s] = float(SV.rank_key(np.array([dp[s]]), np.array([float(r['peak_depth_m'] or 0)]))[0])
    OC = json.load(open(os.path.join(OUT, 'open_clean_rebuild.json')))['storms']
    T = {}; closed = dict(storm=0, map=0, roads=0)
    for storm, D in sorted(LA.runs('bw0_v1').items()):
        g = json.load(open(os.path.join(D, 'segpd.json'))); sc = json.load(open(os.path.join(D, 'score_v2.json')))
        seg = np.asarray(g['segment'], int); p = np.asarray(g['p'], float); key = SV.rank_key(g['p'], np.asarray(g['depth'], float))
        mk = np.array([dz.get(int(s), 0.0) for s in seg]); ks, km = int((p >= 0.5).sum()), int(sum(dp.get(int(s), 0.0) >= 0.5 for s in seg))
        closed['storm'] += ks; closed['map'] += km; closed['roads'] += len(seg)
        tops = dict(eq_storm=KC.topset(seg, key, 'all roads'), eq_map=KC.topset(seg, mk, 'all roads'), eq_lxc=KC.topset(seg, lxc[seg], 'all roads'),
                    own_storm=topk(seg, key, ks), own_storm_lxc=topk(seg, lxc[seg], ks), own_map=topk(seg, mk, km), own_map_lxc=topk(seg, lxc[seg], km))
        cls = {r['id']: r.get('src_class') for f in sc['label_files'] for r in csv.DictReader(open(os.path.join(LA.LAB, f)))}
        places = []
        for s in sc['domains']['box']['sites']:
            segs = set()
            for k, v in g['matches'].items():
                if k.split(':')[-1] == s['id']: segs |= set(int(x) for x in v)
            places.append(('old', 'official' if cls.get(s['id']) == 'official' else 'crowd', segs))
        places += [('open_clean', x.get('who') or 'crowd', set(int(v) for v in x['roads'])) for x in (OC.get(storm) or {}).get('sites', []) if x.get('kind') in ('point', 'street')]
        for k, who, segs in places:
            t = T.setdefault(f'{k} / {who}', dict(places=0, **{m: 0.0 for m in tops}))
            t['places'] += 1
            for m, tp in tops.items(): t[m] += KC.hit(segs, tp)
    R = {k: {a: (round(b, 1) if isinstance(b, float) else b) for a, b in v.items()} for k, v in T.items()}
    tag = os.path.splitext(os.path.basename(map_csv))[0]
    out = os.path.join(OUT, 'design_vs_storm2.json' if tag == 'roads_10yr' else f'design_vs_storm2_{tag}.json')
    json.dump(dict(rule=__doc__.split('\n')[0], map=os.path.relpath(map_csv, ROOT), closed_roads_summed=closed, result=R), open(out, 'w'), indent=1)
    print(tag, closed); print(json.dumps(R, indent=1))


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'docs', 'proto', 'design', 'roads_10yr.csv'))
