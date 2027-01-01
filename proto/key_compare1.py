"""KEY_COMPARE1 (1 Jan 2027, LABEL_AUDIT1 step 4): the old model's practice runs (base_v1, the 15 start-in-rain storms from bw0_v1) read on
three answer keys, official and city-app / crowd places apart, beside the plain list 'length x cars' (segment length x AADT from
docs/graph_segments.json). Hit = any road of a place inside the run's top 3 % (yes / no; score_v2's tie shares are not used, so the old
key's model count can differ slightly from 11.0). Keys: 'old' (score_v2 site matches), 'frozen' (LABEL_AUDIT1: A1-A2 rows, moved rows at
their new roads, places merged), 'open_clean' (the rebuild's open key, flood/truth/open_clean.json at the commit saved beside the result).
Also the rebuild's two fair scores, as flood/score.py hits(): 'similar traffic' = the top 3 % taken inside each traffic group
(label_audit1/traffic_groups_rebuild.json), 'by length' = the top 3 % of road length, not of road count (length from graph_segments.json).
Ties broken at random five times and averaged, as there. Open storms only.

    python proto/key_compare1.py <open_clean.json>   -> docs/proto/rank/label_audit1/key_compare1.json
"""
import csv, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import score_v2 as SV, label_audit1 as LA
OUT = os.path.join(ROOT, 'docs', 'proto', 'rank', 'label_audit1')


KINDS = ('all roads', 'similar traffic', 'by length'); SEEDS = 5; TG = LEN = None


def topset(roads, v, kind):
    """{road: share of the 5 random tie-breaks in which it is inside the top 3 %} (flood/score.py hits())"""
    n = len(roads); G = np.array([TG.get(int(r), 0) for r in roads]) if kind == 'similar traffic' else np.zeros(n, int); acc = np.zeros(n)
    for s_ in range(SEEDS):
        top = np.zeros(n, bool); order = np.lexsort((np.random.default_rng(s_).random(n), -np.asarray(v, float)))
        for g_ in np.unique(G):
            q = order[G[order] == g_]
            if kind == 'by length':
                far = np.cumsum(LEN[roads[q]]); top[q[:max(1, int((far <= 0.03 * far[-1]).sum()))]] = True
            else: top[q[:max(1, round(0.03 * len(q)))]] = True
        acc += top
    return dict(zip(np.asarray(roads).tolist(), (acc / SEEDS).tolist()))


def hit(segs, top): return max((top.get(int(x), 0.0) for x in segs), default=0.0)


def main(oc_path):
    global TG, LEN
    G = json.load(open(os.path.join(ROOT, 'docs', 'graph_segments.json'))); P = G['props']
    LEN = np.asarray(P['len'], float); lxc = LEN * np.asarray([a or 0 for a in P['aadt']], float)
    TG = {int(r): i for i, g_ in enumerate(json.load(open(os.path.join(OUT, 'traffic_groups_rebuild.json')))['groups']) for r in g_}
    OC = json.load(open(oc_path))['storms']
    rows = {r['id']: r for r in csv.DictReader(open(os.path.join(OUT, 'rows.csv')))}
    T = {}; OV = []; PS = {}; CUR = [None]
    def add(key, who, segs, tops):
        t = T.setdefault(key, {}).setdefault(who, dict(places=0, **{f'{l} / {kd}': 0.0 for l in ('model', 'length_x_cars') for kd in KINDS}))
        t['places'] += 1
        z = PS.setdefault(f'{key} / {who}', {}).setdefault(CUR[0], {kd: [0, 0.0] for kd in KINDS})
        for kd in KINDS: z[kd][0] += 1; z[kd][1] += hit(segs, tops[kd][0]) - hit(segs, tops[kd][1])
        for kd in KINDS:
            t[f'model / {kd}'] += hit(segs, tops[kd][0]); t[f'length_x_cars / {kd}'] += hit(segs, tops[kd][1])
        a_, b_ = hit(segs, tops['all roads'][0]), hit(segs, tops['all roads'][1])      # gained / lost against the plain list (all roads)
        t['both'] = t.get('both', 0.0) + min(a_, b_); t['model only'] = t.get('model only', 0.0) + max(0.0, a_ - b_); t['list only'] = t.get('list only', 0.0) + max(0.0, b_ - a_)
    for storm, D in sorted(LA.runs('bw0_v1').items()):
        CUR[0] = storm
        g = json.load(open(os.path.join(D, 'segpd.json'))); sc = json.load(open(os.path.join(D, 'score_v2.json'))); b = sc['domains']['box']
        n = b['n_segments']; k = int(round(0.03 * n))
        seg = np.asarray(g['segment'], int); key = SV.rank_key(g['p'], np.asarray(g['depth'], float)); top_m = set(seg[np.argsort(-key, kind='mergesort')[:k]].tolist())
        uni = np.asarray(g.get('universe_segments') or [], int)
        if not len(uni): uni = seg                                    # sparse segpd: rank the plain list inside the same universe as written
        km = dict(zip(seg.tolist(), key.tolist()))
        tops = {kind: (topset(seg, np.asarray([km.get(int(x), 0.0) for x in seg]), kind), topset(seg, lxc[seg], kind)) for kind in KINDS}
        A_, B_ = tops['all roads']; sa = sum(A_.values()); ov = sum(min(A_[r], B_.get(r, 0.0)) for r in A_)
        OV.append((sa, ov))                                            # overlap of the two top 3 % lists, roads
        top_m, top_l = tops['all roads']
        cls = {r['id']: r.get('src_class') for f in sc['label_files'] for r in csv.DictReader(open(os.path.join(LA.LAB, f)))}
        for s in b['sites']:                                          # old key
            m = g['matches']; segs = set()
            for kk, v in m.items():
                if kk.split(':')[-1] == s['id']: segs |= set(int(x) for x in v)
            add('old', 'official' if cls.get(s['id']) == 'official' else 'crowd', segs, tops)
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
        for segs in pl.values(): add('frozen', 'official', segs, tops)
        for x in [x for x in (OC.get(storm) or {}).get('sites', []) if x.get('kind') in ('point', 'street')]:   # rebuild open_clean (road-only places are scored by road there)
            segs = set(int(v) for v in x.get('roads') or [])
            add('open_clean', x.get('who') or 'crowd', segs, tops)
    rng = np.random.default_rng(0)
    for kk, d in PS.items():                                   # 95 % range of (old model - length x cars) per 100 places, redrawing whole storms
        k0, w0 = kk.split(' / '); S_ = list(d); i = rng.integers(0, len(S_), (5000, len(S_)))
        for kd in KINDS:
            a = np.array([d[s_][kd][1] for s_ in S_]); n_ = np.array([d[s_][kd][0] for s_ in S_])
            lo, hi = np.percentile(100 * a[i].sum(1) / np.maximum(n_[i].sum(1), 1), [2.5, 97.5])
            T[k0][w0][f'model minus list per100 / {kd}'] = [round(100 * a.sum() / n_.sum(), 1), round(float(lo), 1), round(float(hi), 1)]
    out = {kk: {w: {a: (round(b, 1) if isinstance(b, float) else b) for a, b in v.items()} for w, v in d.items()} for kk, d in T.items()}
    json.dump(dict(rule=__doc__.split('\n')[0], list_overlap=dict(top_roads=round(sum(a for a, _ in OV)), shared=round(sum(b for _, b in OV)), share=round(sum(b for _, b in OV) / max(sum(a for a, _ in OV), 1), 3)), storms=len(LA.runs('bw0_v1')), open_clean_note='rebuild open_clean, two blind readers, 31 Dec', result=out),
              open(os.path.join(OUT, 'key_compare1.json'), 'w'), indent=1)
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main(sys.argv[1])
