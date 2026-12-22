"""HOLLOW2 (docs/proto/hollow/PREREG_HOLLOW2.md): MISS1 sites within 100 m of a HOLLOW1 deep-hollow road. Reads only.
    python proto/hollow2.py --out docs/proto/hollow
"""
import os, sys, json, csv, argparse
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..')
sys.path.insert(0, os.path.join(HERE, 'case')); sys.path.insert(0, HERE)
import case_sep2023 as C
import miss1 as M
from hollow1 import seg_points


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', default='docs/proto/hollow'); a = ap.parse_args()
    from pyproj import Transformer; from scipy.spatial import cKDTree
    tf = Transformer.from_crs(4326, 26986, always_xy=True)
    S = json.load(open(os.path.join(ROOT, 'docs/graph_segments.json')))
    H = list(csv.DictReader(open(os.path.join(ROOT, 'docs/proto/hollow/HOLLOW1.csv'))))
    hp, hs = [], []
    for r in H:
        ll = seg_points(S['geo'][int(r['segment'])]); xs, ys = tf.transform([p[0] for p in ll], [p[1] for p in ll])
        hp += list(zip(xs, ys)); hs += [int(r['segment'])] * len(xs)
    HT = cKDTree(np.array(hp))
    MJ = json.load(open(os.path.join(ROOT, 'docs/proto/case/MISS1.json')))
    why = {(s['storm'], s['site']): s for s in MJ['sites']}
    rows = []
    for rd in M.RUN_DIRS:
        rd = rd if os.path.isabs(rd) else os.path.join(ROOT, rd)
        if not os.path.exists(os.path.join(rd, 'segpd.json')): continue
        seg = json.load(open(os.path.join(rd, 'segpd.json'))); storm = seg['storm']
        base = storm[:-2] if storm[-2:] in ('w2', 'w3') else storm
        if base in M.S.HELDOUT or base in M.S.NEW16 or base in M.S.LOCKED or base in M.FINAL: raise SystemExit(f'{storm} refused')
        a1 = os.path.join(rd, 'score_v2_audit1.json'); sc = json.load(open(a1 if os.path.exists(a1) else os.path.join(rd, 'score_v2.json')))
        box = json.load(open(os.path.join(rd, 'flood_meta.json')))['box']; L = C.load_labels(box, storm); bykey = {}
        for kk in L: bykey.setdefault(L[kk]['id'], []).append(kk)
        for s in sc['domains']['box']['sites']:
            m = why.get((storm, s['id']))
            if m is None: continue
            keys = [kk for comp in s['id'].split('+') for kk in bykey.get(comp, [])]
            if not keys: continue
            xy = np.array([(L[kk]['x'], L[kk]['y']) for kk in keys])
            d, i = HT.query(xy); j = int(np.argmin(d))
            rows.append(dict(storm=storm, site=s['id'], hit=m['hit'], why=m['why'], dist_m=round(float(d[j]), 1), seg=hs[int(i[j])],
                             touch=bool(d[j] <= 100.0)))
    def rate(R):
        n = len(R); t = sum(r['touch'] for r in R); return dict(n=n, touch=t, rate=round(t / n, 4) if n else None)
    miss = [r for r in rows if not r['hit']]; caught = [r for r in rows if r['hit']]
    sep = [r for r in rows if r['storm'] == 'sep2023']
    out = dict(prereg='docs/proto/hollow/PREREG_HOLLOW2.md', sites_placed=len(rows), sites_in_miss1=len(MJ['sites']),
               all=rate(rows), missed=rate(miss), caught=rate(caught), street_misses=rate([r for r in miss if r['why'] == 'street']),
               sep2023=dict(all=rate(sep), missed=rate([r for r in sep if not r['hit']]), caught=rate([r for r in sep if r['hit']])),
               touching=[r for r in rows if r['touch']])
    mt, cr = out['missed'], out['caught']
    out['check_a_not_a_cause'] = mt['touch'] <= 5
    out['check_b_queue_ranking_test'] = bool(mt['touch'] > 5 and cr['rate'] is not None and mt['rate'] >= 2 * max(cr['rate'], 1e-9))
    json.dump(out, open(os.path.join(a.out, 'HOLLOW2.json'), 'w'), indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != 'touching'}, indent=1)); print(out['touching'])


if __name__ == '__main__':
    main()
