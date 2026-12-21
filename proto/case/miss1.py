"""MISS1 (docs/proto/case/PREREG_MISS1.md): every reported site the deployed model misses at 3 %, with one cause each, pooled over the
development storms and the open storms.  Reads segpd.json + score_v2_audit1.json + flood_meta.json per run (no new runs).
    python proto/case/miss1.py
"""
import csv, glob, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import case_sep2023 as C
ROOT = C.ROOT
RUN_DIRS = ['docs/proto/lit/segpd/inf1_sep2023_leominster_20m_base', 'docs/proto/lit/segpd/inf1_aug2021_worcester_20m_base'] + \
           sorted(glob.glob(os.path.join(ROOT, 'docs/proto/events_open/base_v1/open1_*_base')))
sys.path.insert(0, os.path.join(ROOT, 'proto')); import score_v2 as S
FINAL = {r['id'] for r in csv.DictReader(open(os.path.join(ROOT, 'docs/proto/events/storms.csv'))) if r.get('final_test') == 'True'}


def static_top(box, k):
    import math
    H = json.load(open(os.path.join(ROOT, 'docs/proto/scoring/benchmark_v3.json')))['tuning']['thresholds']['Hstar']
    SF = json.load(open(os.path.join(ROOT, 'docs/proto/static/static_flags.json')))['categories'].get('fema_sfha', {})
    x0, y0, x1, y1 = box; rows = []
    for r in csv.DictReader(open(os.path.join(ROOT, 'docs/proto/turing/d3_sep2023_t2/features_sep2023.csv'))):
        cx, cy = float(r['cx']), float(r['cy'])
        if not (x0 <= cx < x1 and y0 <= cy < y1): continue
        g = lambda kk, d=0.0: float(r[kk]) if r.get(kk) not in (None, '') else d
        s = int(r['segment']); b6 = (float(SF.get(str(s), 0.0)) / 100 + (g('hand_m', 20.0) <= H)) * C.V.get(r.get('road_class', ''), 1.0) * math.log10(1 + g('aadt'))
        rows.append((-b6, s))
    rows.sort(); return {s for _, s in rows[:k]}


def analyse(rd, SP, SA, CT):
    seg = json.load(open(os.path.join(rd, 'segpd.json'))); sc = json.load(open(os.path.join(rd, 'score_v2_audit1.json')))
    meta = json.load(open(os.path.join(rd, 'flood_meta.json'))); box = meta['box']; storm = seg['storm']
    if storm in S.HELDOUT or storm in S.NEW16 or storm in S.LOCKED or storm in FINAL: raise SystemExit(f'{storm} is held-out or locked (PREREG_MISS1)')
    B = sc['domains']['box']; n = B['n_segments']; k = int(round(C.SHARE * n)); hits = B['shares'][f'{C.SHARE:g}']['_hits']
    sid = np.array(seg['segment']); key = C.rank_key(seg['p'], seg['depth']); order = np.argsort(-key, kind='mergesort')
    rank = {int(sid[i]): r + 1 for r, i in enumerate(order)}; depth = dict(zip(map(int, sid), seg['depth']))
    L = C.load_labels(box, storm); top_static = static_top(box, k); bykey = {}
    for kk in L: bykey.setdefault(L[kk]['id'], []).append(kk)
    out = []
    for j, s in enumerate(B['sites']):
        keys = [kk for comp in s['id'].split('+') for kk in bykey.get(comp, [])]
        segs = sorted({g for kk in keys for g in seg['matches'].get(kk, [])})
        near = sorted({int(g) for kk in keys for g in seg['near'].get(kk, {})})
        xy = np.array([(L[kk]['x'], L[kk]['y']) for kk in keys]) if keys else np.zeros((0, 2))
        ds, di = C_ST.query(xy) if len(xy) else ([], [])
        dc = CT.query(xy)[0] if len(xy) else []
        types = sorted({L[kk]['type'] for kk in keys}) or s.get('types', [])
        r = dict(storm=storm, site=s['id'], hit=bool(hits[j] >= 0.5), types=types, towns=sorted({L[kk]['town'] for kk in keys if L[kk]['town']}),
                 best_rank=min([rank.get(g, n) for g in segs], default=n), best_depth_m=round(max([depth.get(g, 0) for g in segs], default=0), 2),
                 near_depth_m=round(max([depth.get(g, 0) for g in near], default=0), 2),
                 stream_m=round(float(np.min(ds)), 0) if len(ds) else None, stream_km2=float(SA[di[int(np.argmin(ds))]]) if len(ds) else None,
                 culvert_m=round(float(np.min(dc)), 0) if len(dc) else None, static_caught=bool(set(segs) & top_static))
        r['why'] = C.why(r)
        out.append(r)
    return dict(storm=storm, run=seg['run'], n_segments=n, k=k, sites=out)


def main():
    global C_ST
    from scipy.spatial import cKDTree
    SP, SA = C.streams_xy((100000, 860000, 260000, 980000)); C_ST = cKDTree(SP)
    CV = C.culverts_xy((100000, 860000, 260000, 980000)); CT = cKDTree(np.array([(c[0], c[1]) for c in CV]))
    runs = []
    for rd in RUN_DIRS:
        rd = rd if os.path.isabs(rd) else os.path.join(ROOT, rd)
        if not os.path.exists(os.path.join(rd, 'segpd.json')): print('no segpd yet:', os.path.basename(rd)); continue
        runs.append(analyse(rd, SP, SA, CT)); print(runs[-1]['storm'], sum(s['hit'] for s in runs[-1]['sites']), '/', len(runs[-1]['sites']))
    sites = [s for r in runs for s in r['sites']]; miss = [s for s in sites if not s['hit']]
    causes = [w for w in C.WHY if w != 'caught']; cnt = {w: sum(s['why'] == w for s in miss) for w in causes}
    rng = np.random.default_rng(0); st = sorted({s['storm'] for s in miss}); boot = {w: [] for w in causes}
    for _ in range(2000):
        pick = rng.choice(st, len(st)); M = [s for t in pick for s in miss if s['storm'] == t]
        for w in causes: boot[w].append(sum(s['why'] == w for s in M) / max(1, len(M)))
    top = max(cnt, key=cnt.get)
    res = dict(made_by='proto/case/miss1.py', prereg='docs/proto/case/PREREG_MISS1.md', n_runs=len(runs), n_sites=len(sites),
               caught=len(sites) - len(miss), missed=len(miss), counts=cnt,
               share_ci={w: [round(float(np.percentile(boot[w], q)), 3) for q in (2.5, 50, 97.5)] for w in causes},
               biggest=top, static_catches_model_miss=sum(s['static_caught'] for s in miss),
               static_catches_by_cause={w: sum(s['static_caught'] and s['why'] == w for s in miss) for w in causes},
               per_storm=[dict(storm=r['storm'], sites=len(r['sites']), caught=sum(s['hit'] for s in r['sites']),
                               **{w: sum((not s['hit']) and s['why'] == w for s in r['sites']) for w in causes}) for r in runs], sites=sites)
    json.dump(res, open(os.path.join(C.OUT, 'MISS1.json'), 'w'), indent=1)
    L = ['# MISS1: why the model misses reported sites (dev + open storms; held-out and locked storms excluded)', '',
         f"Pre-registration: PREREG_MISS1.md. {len(runs)} storm runs, {len(sites)} sites, {res['caught']} caught at 3 %, {len(miss)} missed.", '',
         f"**Biggest cause: {top}** ({cnt[top]} of {len(miss)} misses; share across storms {res['share_ci'][top][0]:.0%}-{res['share_ci'][top][2]:.0%}).", '',
         '| cause | misses | share (95 % over storms) | static H x V x C catches |', '|---|---|---|---|']
    L += [f"| {C.WHY[w]} | {cnt[w]} | {res['share_ci'][w][1]:.0%} ({res['share_ci'][w][0]:.0%}-{res['share_ci'][w][2]:.0%}) | {res['static_catches_by_cause'][w]} |" for w in causes]
    L += ['', '| storm | sites | caught | ' + ' | '.join(causes) + ' |', '|---' * (3 + len(causes)) + '|']
    L += [f"| {p['storm']} | {p['sites']} | {p['caught']} | " + ' | '.join(str(p[w]) for w in causes) + ' |' for p in res['per_storm']]
    open(os.path.join(C.OUT, 'MISS1.md'), 'w').write('\n'.join(L) + '\n')
    chart(res, causes)
    print(json.dumps({k: res[k] for k in ('n_runs', 'n_sites', 'caught', 'missed', 'counts', 'biggest', 'static_catches_model_miss')}, indent=1))


LABEL = dict(ranked='Water on the road,\nranked just below the cut', beside='Water next to the road,\nnot on it',
             small_stream='Small stream or culvert\nthe 20 m grid misses', stream_low='Bigger stream stayed\nin its banks',
             street='No stream nearby:\nstreet pipes / ponding')


def chart(res, causes):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    o = sorted(causes, key=lambda w: res['counts'][w]); v = [res['counts'][w] for w in o]; ci = [res['share_ci'][w] for w in o]
    fig, ax = plt.subplots(figsize=(10, 5.5))
    ax.barh(range(len(o)), v, color=['#d62728' if w == res['biggest'] else '#9e9e9e' for w in o])
    st = [res['static_catches_by_cause'][w] for w in o]
    for i, (x, c, s_) in enumerate(zip(v, ci, st)):
        ax.text(x + 0.5, i, f"{x} sites ({c[1]:.0%} of misses; range {c[0]:.0%}-{c[2]:.0%})   simple map score caught {s_}", va='center', fontsize=10)
    ax.set_yticks(range(len(o))); ax.set_yticklabels([LABEL[w] for w in o], fontsize=11); ax.set_xlabel('Reported flood sites the model missed at the 3 % road budget')
    ax.set_xlim(0, max(v) * 2.9); ax.spines[['top', 'right']].set_visible(False)
    ax.set_title(f"Why the model misses: {res['missed']} missed of {res['n_sites']} sites in {res['n_runs']} storms (held-out storms left out)", fontsize=12)
    fig.tight_layout(); fig.savefig(os.path.join(C.OUT, 'MISS1.png'), dpi=110); plt.close(fig)


if __name__ == '__main__':
    main()
