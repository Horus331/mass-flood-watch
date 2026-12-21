"""SITEDIST1 (docs/proto/vol/PREREG_SITEDIST1.md): distance from report sites to wet roads, and site HAND percentiles, per bed and arm.
Reads segpd.json of docs/proto/vol/vol1_v1 and vol1_check_v1 (beds whose segpd is not in yet are skipped and listed).
    python proto/vol/sitedist1.py -> docs/proto/vol/SITEDIST1.{json,md,png}
"""
import csv, json, os, sys
import numpy as np
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'proto', 'case')); import case_sep2023 as C
OUT = os.path.join(ROOT, 'docs/proto/vol'); ARMS = 'abcd'
BEDS = [('vol1_v1', 'vol1', b) for b in ('sep2023', 'ev20170712', 'ev20221222', 'ev20230702', 'ev20231218')] + \
       [('vol1_check_v1', 'vol1c', b) for b in ('ev20180814w3', 'ev20230706w3', 'ev20250510w3')]
F = {}
for r in csv.DictReader(open(os.path.join(ROOT, 'docs/proto/turing/d3_sep2023_t2/features_sep2023.csv'))):
    g = lambda k: float(r[k]) if r.get(k) not in (None, '') else np.nan
    F[int(r['segment'])] = (g('hand_m'), g('area_km2'), g('cx'), g('cy'))


def seg_points(ids):
    """vertices (x, y in EPSG:26986) of road segments, from docs/graph_segments.json."""
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); S = json.load(open(os.path.join(ROOT, 'docs/graph_segments.json'))); P = {}
    for i in ids:
        xs, ys = [], []
        for d in S['geo'][i]:
            x, y = tr.transform(np.cumsum(d[0::2]) / 1e5, np.cumsum(d[1::2]) / 1e5); xs += list(x); ys += list(y)
        P[i] = np.column_stack([xs, ys])
    return P


def pct(v, pool):
    pool = np.asarray([p for p in pool if np.isfinite(p)]); return float((pool < v).mean() * 100) if len(pool) and np.isfinite(v) else None


def main():
    from scipy.spatial import cKDTree
    SP, SA = C.streams_xy((100000, 860000, 260000, 980000)); ST = cKDTree(SP)
    out, missing = [], []
    for root, pre, bed in BEDS:
        runs = {a: os.path.join(ROOT, 'docs/proto/vol', root, f'{pre}_{bed}_{a}', 'segpd.json') for a in ARMS}
        if not all(os.path.exists(p) for p in runs.values()): missing.append(bed); continue
        SG = {a: json.load(open(p)) for a, p in runs.items()}; m0 = SG['a']
        box_segs = [s for s, (h, ar, x, y) in F.items() if np.isfinite(x)]
        meta = json.load(open(os.path.join(os.path.dirname(runs['a']), 'flood_meta.json'))); x0, y0, x1, y1 = meta['box']
        inbox = [s for s in box_segs if x0 <= F[s][2] < x1 and y0 <= F[s][3] < y1]
        H = [F[s][0] for s in inbox]; H_nz = [h for h in H if h > 0]; A_ = [F[s][1] for s in inbox]
        # one site = the score_v2 site cluster (PREREG); its segments = all matched segments of its labels; hit flag from the control's 3 % mask
        a1 = os.path.join(os.path.dirname(runs['a']), 'score_v2_audit1.json'); sc = json.load(open(a1 if os.path.exists(a1) else os.path.join(os.path.dirname(runs['a']), 'score_v2.json')))
        bx = sc['domains']['box']; hits = bx['shares']['0.03']['_hits']; ids = {}
        for k in m0['matches']: ids.setdefault(k.split(':', 1)[1], []).append(k)
        sites, hitA = {}, {}
        for j, st in enumerate(bx['sites']):
            segs = sorted({g for comp in st['id'].split('+') for k in ids.get(comp, []) for g in m0['matches'][k]})
            if segs: sites[st['id']] = segs; hitA[st['id']] = bool(hits[j] >= 0.5)
        need = sorted({g for v in sites.values() for g in v} | {g for a in ARMS for g, d in zip(SG[a]['segment'], SG[a]['depth']) if d >= 0.10})
        P = seg_points(need)
        for a in ARMS:
            wet = [g for g, d in zip(SG[a]['segment'], SG[a]['depth']) if d >= 0.10]
            WT = cKDTree(np.vstack([P[g] for g in wet])) if wet else None
            for k, segs in sites.items():
                xy = np.vstack([P[g] for g in segs])
                dist = float(WT.query(xy)[0].min()) if WT is not None else None
                h = min(F.get(g, (np.nan,) * 4)[0] for g in segs); ar = max(F.get(g, (np.nan,) * 4)[1] for g in segs)
                out.append(dict(bed=bed, arm=a, site=k, caught_by_control=hitA[k], dist_to_wet_m=None if dist is None else round(dist), hand_m=h, area_km2=ar,
                                hand_pct_all=pct(h, H), hand_pct_nonzero=pct(h, H_nz) if h > 0 else None, area_pct=pct(ar, A_),
                                on_stream=bool(ST.query(xy)[0].min() <= 30), hand0=bool(h == 0)))
    S = {}
    for a in ARMS:
        R_ = [r for r in out if r['arm'] == a and r['dist_to_wet_m'] is not None]
        S[a] = dict(n=len(R_), median_dist_m=float(np.median([r['dist_to_wet_m'] for r in R_])) if R_ else None,
                    within_100m=sum(r['dist_to_wet_m'] <= 100 for r in R_), over_200m=sum(r['dist_to_wet_m'] > 200 for r in R_))
    # added after a first look at label-level numbers (21 Dec ~14:10Z): per bed, and sites the control missed; descriptive, reading unchanged
    PB = {}
    for b in sorted({r['bed'] for r in out}):
        for a in ARMS:
            R_ = [r for r in out if r['bed'] == b and r['arm'] == a and not r['caught_by_control'] and r['dist_to_wet_m'] is not None]
            PB[f'{b}:{a}'] = dict(missed_sites=len(R_), median_dist_m=float(np.median([r['dist_to_wet_m'] for r in R_])) if R_ else None,
                                  within_100m=sum(r['dist_to_wet_m'] <= 100 for r in R_))
    A0 = [r for r in out if r['arm'] == 'a']
    hp = [r['hand_pct_nonzero'] for r in A0 if r['hand_pct_nonzero'] is not None]
    res = dict(made_by='proto/vol/sitedist1.py', prereg='docs/proto/vol/PREREG_SITEDIST1.md', beds_missing=missing, by_arm=S,
               site_hand_pct_nonzero_median=float(np.median(hp)) if hp else None, sites_hand0=sum(r['hand0'] for r in A0),
               sites_on_stream=sum(r['on_stream'] for r in A0), n_sites=len(A0), per_bed_missed=PB, rows=out)
    far = all(S[a]['median_dist_m'] is not None and S[a]['median_dist_m'] > 200 for a in ARMS) and (res['site_hand_pct_nonzero_median'] or 0) > 50
    near = S['c']['n'] and S['c']['within_100m'] > S['c']['n'] / 2
    res['reading'] = 'where the water goes' if far else 'threshold or ranking' if near else 'mixed'
    json.dump(res, open(os.path.join(OUT, 'SITEDIST1.json'), 'w'), indent=1)
    L = ['# SITEDIST1: distance from report sites to wet roads (descriptive; PREREG_SITEDIST1.md)', '',
         f"Reading (rule written first): **{res['reading']}**. Beds not in yet: {missing or 'none'}.", '',
         '| arm | sites | median distance to a road with 0.10 m+ (m) | within 100 m | over 200 m |', '|---|---|---|---|---|']
    L += [f"| {a.upper()} | {S[a]['n']} | {S[a]['median_dist_m']} | {S[a]['within_100m']} | {S[a]['over_200m']} |" for a in ARMS]
    L += ['', f"Site HAND as a percentile of the box's roads, leaving out HAND 0: median {res['site_hand_pct_nonzero_median']}. "
          f"Sites with HAND 0 (stream-mask flaw or truly on a stream): {res['sites_hand0']} of {res['n_sites']}; within 30 m of a mapped stream: {res['sites_on_stream']}."]
    L += ['', '## Per bed, sites the control missed at 3 % (added after a first look; descriptive)', '',
          '| bed | missed sites | ' + ' | '.join(f'{a.upper()} median m / within 100 m' for a in ARMS) + ' |', '|---' * 6 + '|']
    for b in sorted({r['bed'] for r in out}):
        L.append(f"| {b} | {PB[b + ':a']['missed_sites']} | " + ' | '.join(f"{PB[b + ':' + a]['median_dist_m']} / {PB[b + ':' + a]['within_100m']}" for a in ARMS) + ' |')
    keep = open(os.path.join(OUT, 'SITEDIST1.md')).read().split('\n## Reconciliation', 1) if os.path.exists(os.path.join(OUT, 'SITEDIST1.md')) else ['']
    open(os.path.join(OUT, 'SITEDIST1.md'), 'w').write('\n'.join(L) + '\n' + ('\n## Reconciliation' + keep[1] if len(keep) > 1 else ''))   # keep the hand-written notes
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(10, 5)); col = dict(a='#9e9e9e', b='#1f77b4', c='#2ca02c', d='#d62728')
    bins = [0, 50, 100, 200, 500, 1000, 2000, 5000, 1e9]; lab = ['<50', '50-100', '100-200', '200-500', '0.5-1 km', '1-2 km', '2-5 km', '>5 km']
    for i, a in enumerate(ARMS):
        v = [r['dist_to_wet_m'] for r in out if r['arm'] == a and r['dist_to_wet_m'] is not None]
        h_, _ = np.histogram(v, bins); ax.bar(np.arange(len(lab)) + (i - 1.5) * 0.2, h_, 0.2, color=col[a], label=f"{a.upper()} (median {S[a]['median_dist_m']} m)")
    ax.set_xticks(range(len(lab))); ax.set_xticklabels(lab); ax.set_xlabel('distance from a reported flood spot to the nearest road the model puts 10 cm of water on')
    ax.set_ylabel('reported spots'); ax.legend(frameon=False); ax.spines[['top', 'right']].set_visible(False)
    ax.set_title('How far the model\'s water is from where people reported flooding', fontsize=12)
    fig.tight_layout(); fig.savefig(os.path.join(OUT, 'SITEDIST1.png'), dpi=110)
    print(json.dumps({k: res[k] for k in ('beds_missing', 'by_arm', 'site_hand_pct_nonzero_median', 'sites_hand0', 'sites_on_stream', 'n_sites', 'reading')}, indent=1))


if __name__ == '__main__':
    main()
