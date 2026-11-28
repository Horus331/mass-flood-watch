"""Minimum time over 30 cm (docs/proto/duration/PREREG.md, frozen c43fa9da3). python proto/duration_eval.py -> docs/proto/duration/result.json"""
import csv, glob, json, os
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
T = os.path.join(ROOT, 'docs', 'proto', 'turing'); A = os.path.join(ROOT, 'docs', 'proto', 'archive')
HELD = {'jul2021': 'jul2021_worcester_20m', 'sep2021': 'sep2021_worcester_20m', 'sep2022': 'sep2022_webster_20m', 'jul2023': 'jul2023_worcester_20m',
        'aug2023': 'aug2023_metrowest_20m', 'aug2023b': 'aug2023b_millbury_20m', 'aug2026': 'aug2026_leominster_20m'}
QUIET = ['20261105_arc20261105', '20261122_arc20261122']; REPORT_ONLY = ['20261126_arc20261126']
DEV = {'sep2023': os.path.join(ROOT, 'docs/proto/ml/features_sep2023.csv'), 'aug2021': os.path.join(ROOT, 'docs/proto/ml/features_aug2021.csv')}
H_MIN = 1.0
cur = lambda r: float(r['p_close'] or 0) >= 0.5
d1 = lambda r: cur(r) and float(r['hours_over_30cm'] or 0) >= H_MIN

def rows_one(path): return list(csv.DictReader(open(path)))
def rows_boxes(folder):
    seen = {}
    for f in sorted(glob.glob(os.path.join(A, folder, 'radar', 'b*', 'features_*.csv'))):
        for r in csv.DictReader(open(f)):
            s = r['segment']
            if s not in seen or float(r['p_close'] or 0) > float(seen[s]['p_close'] or 0): seen[s] = r   # one row per segment: its worst box
    return list(seen.values())

def stats(R):
    sites = lambda f: {i for r in R if f(r) for i in (r.get('label_ids') or '').replace(';', ' ').replace('|', ' ').split() if i}
    allsites = {i for r in R for i in (r.get('label_ids') or '').replace(';', ' ').replace('|', ' ').split() if i}
    return dict(segments=len(R), sites=len(allsites), cur_closed=sum(map(cur, R)), d1_closed=sum(map(d1, R)),
                cur_hits=len(sites(cur)), d1_hits=len(sites(d1)))

def main():
    res = dict(prereg='docs/proto/duration/PREREG.md (c43fa9da3)', h_min=H_MIN, held={}, quiet={}, report_only={}, dev={})
    for s, d in HELD.items(): res['held'][s] = stats(rows_one(os.path.join(T, d, f'features_{s}.csv')))
    for f in QUIET: res['quiet'][f] = stats(rows_boxes(f))
    for f in REPORT_ONLY: res['report_only'][f] = stats(rows_boxes(f))
    for s, p in DEV.items(): res['dev'][s] = stats(rows_one(p))
    H = res['held'].values(); Q = res['quiet'].values(); P = lambda k, X: sum(x[k] for x in X)
    ch, dh = P('cur_hits', H), P('d1_hits', H); cc, dc = P('cur_closed', H) + P('cur_closed', Q), P('d1_closed', H) + P('d1_closed', Q)
    seg, sites = P('segments', H), P('sites', H)
    lift = lambda hits, closed: (hits / sites) / (closed / seg) if closed and sites else None
    pooled = dict(site_retention=dh / ch if ch else None, flag_reduction=1 - dc / cc if cc else None,
                  quiet_closed_cur=P('cur_closed', Q), quiet_closed_d1=P('d1_closed', Q),
                  lift_cur=lift(ch, P('cur_closed', H)), lift_d1=lift(dh, P('d1_closed', H)), hits_cur=ch, hits_d1=dh, sites=sites)
    c = [pooled['site_retention'] is not None and pooled['site_retention'] >= 0.90, pooled['flag_reduction'] is not None and pooled['flag_reduction'] >= 0.20,
         pooled['lift_d1'] is not None and pooled['lift_cur'] is not None and pooled['lift_d1'] >= pooled['lift_cur']]
    res.update(pooled=pooled, conditions=dict(site_retention=c[0], flag_reduction=c[1], lift=c[2]), verdict='pass' if all(c) else 'fail')
    json.dump(res, open(os.path.join(ROOT, 'docs/proto/duration/result.json'), 'w'), indent=1)
    print(json.dumps(res, indent=1))

def stage2():
    """Stage 2 (PREREG.md execution note): District 3 radar runs with live settings, dm_<storm>_ref seg.json + h30.json."""
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import numpy as np, district_map_eval as DM
    res = dict(prereg='docs/proto/duration/PREREG.md stage 2 (85b1ed662)', h_min=H_MIN, storms={})
    pool = dict(seg=0, sites=0, cc=0, dc=0, ch=0, dh=0)
    for s in DM.DEV + DM.OOS:
        d = os.path.join(T, f'dm_{s}_ref'); L = DM.load(f'dm_{s}_ref')
        if L is None or not os.path.exists(os.path.join(d, 'h30.json')): res['storms'][s] = 'missing'; continue
        D, F, inb = L; H = json.load(open(os.path.join(d, 'h30.json')))
        h = np.zeros(D['n_segments'], np.float32)
        for k, v in H.items(): h[int(k)] = float(v or 0)
        F1 = F & (h >= H_MIN)
        M = {m['id']: np.asarray(m['segs']) for m in D['strict']}
        ids = DM.oos_sites(s) if s in DM.OOS else list(M)
        hit = lambda FF: sum(1 for i in (ids or []) if i in M and len(M[i]) and FF[M[i]].any())
        r = dict(segments=int(inb.sum()), sites=len(ids or []), cur_closed=int(F.sum()), d1_closed=int(F1.sum()), cur_hits=hit(F), d1_hits=hit(F1))
        res['storms'][s] = r
        if s in DM.OOS:
            for k, v in (('seg', 'segments'), ('sites', 'sites'), ('cc', 'cur_closed'), ('dc', 'd1_closed'), ('ch', 'cur_hits'), ('dh', 'd1_hits')): pool[k] += r[v]
    done = all(isinstance(res['storms'].get(s), dict) for s in DM.OOS)
    P = pool; lift = lambda hits, closed: (hits / P['sites']) / (closed / P['seg']) if closed and P['sites'] else None
    pooled = dict(site_retention=P['dh'] / P['ch'] if P['ch'] else None, flag_reduction=1 - P['dc'] / P['cc'] if P['cc'] else None,
                  lift_cur=lift(P['ch'], P['cc']), lift_d1=lift(P['dh'], P['dc']), **P)
    c = [pooled['site_retention'] is not None and pooled['site_retention'] >= 0.90, pooled['flag_reduction'] is not None and pooled['flag_reduction'] >= 0.20,
         pooled['lift_d1'] is not None and pooled['lift_cur'] is not None and pooled['lift_d1'] >= pooled['lift_cur']]
    res.update(complete=done, pooled=pooled, conditions=dict(site_retention=c[0], flag_reduction=c[1], lift=c[2]),
               verdict=('pass' if all(c) else 'fail') if done else 'incomplete')
    json.dump(res, open(os.path.join(ROOT, 'docs/proto/duration/result_stage2.json'), 'w'), indent=1)
    print(json.dumps(res, indent=1))


if __name__ == '__main__':
    import sys
    stage2() if '--stage' in sys.argv and sys.argv[-1] == '2' else main()
