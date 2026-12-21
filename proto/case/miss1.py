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
           sorted(glob.glob(os.path.join(ROOT, 'docs/proto/events_open/base_v1/open1_*_base'))) + \
           sorted(glob.glob(os.path.join(ROOT, 'docs/proto/events_open/a2_v1/open2_*_base')))
RERUN_DIRS = sorted(glob.glob(os.path.join(ROOT, 'docs/proto/events_open/a3_v1/open3_*_base')))     # Amendment 3 reruns (view c)
sys.path.insert(0, os.path.join(ROOT, 'proto')); import score_v2 as S
STORMS = {r['id']: r for r in csv.DictReader(open(os.path.join(ROOT, 'docs/proto/events/storms.csv')))}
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
    seg = json.load(open(os.path.join(rd, 'segpd.json')))
    a1 = os.path.join(rd, 'score_v2_audit1.json'); sc = json.load(open(a1 if os.path.exists(a1) else os.path.join(rd, 'score_v2.json')))  # Amendment 1 item 5
    meta = json.load(open(os.path.join(rd, 'flood_meta.json'))); box = meta['box']; storm = seg['storm']
    base = storm[:-2] if storm[-2:] in ('w2', 'w3') else storm
    if base in S.HELDOUT or base in S.NEW16 or base in S.LOCKED or base in FINAL: raise SystemExit(f'{storm} is held-out or locked (PREREG_MISS1)')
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
    p50 = float(STORMS.get(base, {}).get('rain_total_p50_in') or 0) * 25.4 if base.startswith('ev') else None
    rain = meta.get('rain_total_max_mm'); fault = bool(p50 and rain is not None and rain < 0.5 * p50)
    wet = float(np.sum(np.asarray(seg['depth']) >= C.WET)) / max(1, n)
    for r in out: r.update(rain_fault=fault, box_dry=wet < 0.01, base_storm=base)
    return dict(storm=storm, base_storm=base, run=seg['run'], n_segments=n, k=k, rain_mm=rain, p50_mm=round(p50, 1) if p50 else None,
                rain_fault=fault, wet_share=round(wet, 4), box_dry=wet < 0.01, sites=out)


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
    reruns = []
    for rd in RERUN_DIRS:
        if os.path.exists(os.path.join(rd, 'segpd.json')): reruns.append(analyse(rd, SP, SA, CT))
    causes = [w for w in C.WHY if w != 'caught']
    rr = {r['base_storm']: r for r in reruns}
    views = dict(all=runs, rain_ok=[r for r in runs if not r['rain_fault']],
                 rain_ok_plus_reruns=[r for r in runs if not r['rain_fault']] + [rr[r['base_storm']] for r in runs if r['rain_fault'] and r['base_storm'] in rr
                                                                                  and not rr[r['base_storm']]['rain_fault']],
                 reruns_rain_still_short=[x for x in reruns if x['rain_fault']] + [r for r in runs if r['rain_fault'] and r['storm'].endswith('w2')])      # OPEN1 Amendment 4 input check: counted apart
    def tally(R):
        M = [s for r in R for s in r['sites'] if not s['hit']]; W = [s for s in M if not s['box_dry']]
        return dict(runs=len(R), sites=sum(len(r['sites']) for r in R), missed=len(M), counts={w: sum(s['why'] == w for s in M) for w in causes},
                    box_dry_misses=sum(s['box_dry'] for s in M), outside_box_dry={w: sum(s['why'] == w for s in W) for w in causes})
    V = {k: tally(R) for k, R in views.items()}
    vc = V['rain_ok_plus_reruns']; top_c = max(vc['counts'], key=vc['counts'].get); top_w = max(vc['outside_box_dry'], key=vc['outside_box_dry'].get)
    verdict = 'street' if (top_c == 'street' and top_w == 'street') else 'short_of_water'      # Amendment 1 point 4 (superseded)
    # Amendment 2: STREET (street outside box-dry) vs WATER (box-dry misses + small_stream + stream_low outside box-dry), view (c)
    Rc = views['rain_ok_plus_reruns']
    def sw(R, drop_other=False):
        M = [x for r in R for x in r['sites'] if not x['hit'] and not (drop_other and set(x['types']) <= {'other_damage'})]
        st = sum(x['why'] == 'street' and not x['box_dry'] for x in M)
        wa = sum(x['box_dry'] or x['why'] in ('small_stream', 'stream_low') for x in M)
        return st, wa
    ST, WA = sw(Rc); loso = {r['storm']: sw([q for q in Rc if q is not r]) for r in Rc}; ST_o, WA_o = sw(Rc, True)
    rngb = np.random.default_rng(0); dif = []
    for _ in range(2000):
        pick = [Rc[i] for i in rngb.integers(0, len(Rc), len(Rc))]; a, b = sw(pick); dif.append(a - b)
    ok = ST > WA and all(a > b for a, b in loso.values()) and ST_o > WA_o
    verdict2 = dict(street=ST, water=WA, street_minus_water_ci=[int(np.percentile(dif, 2.5)), int(np.percentile(dif, 97.5))],
                    loso_fails=[k for k, (a, b) in loso.items() if not a > b], without_other_damage=[ST_o, WA_o],
                    verdict='street' if ok else 'short_of_water')
    A3W = os.path.join(ROOT, 'docs/proto/events_open/a3_windows_actions.json')
    dropped = {k for k, v in (json.load(open(A3W))['storms'].items() if os.path.exists(A3W) else []) if v.get('status') == 'dropped'}
    pending = sum(1 for r in runs if r['rain_fault'] and r['base_storm'] not in rr and not r['storm'].endswith('w2') and r['base_storm'] not in dropped)
    sites = [s for r in runs for s in r['sites']]; miss = [s for s in sites if not s['hit']]
    cnt = {w: sum(s['why'] == w for s in miss) for w in causes}
    rng = np.random.default_rng(0); st = sorted({s['storm'] for s in miss}); boot = {w: [] for w in causes}
    for _ in range(2000):
        pick = rng.choice(st, len(st)); M = [s for t in pick for s in miss if s['storm'] == t]
        for w in causes: boot[w].append(sum(s['why'] == w for s in M) / max(1, len(M)))
    top = max(cnt, key=cnt.get)
    res = dict(made_by='proto/case/miss1.py', prereg='docs/proto/case/PREREG_MISS1.md', n_runs=len(runs), n_sites=len(sites),
               caught=len(sites) - len(miss), missed=len(miss), counts=cnt,
               share_ci={w: [round(float(np.percentile(boot[w], q)), 3) for q in (2.5, 50, 97.5)] for w in causes},
               biggest=top, views=V, verdict_amendment1=verdict, verdict_amendment2=verdict2, verdict_final=pending == 0, reruns_pending=pending,
               runs=[{k: r[k] for k in ('storm', 'run', 'rain_mm', 'p50_mm', 'rain_fault', 'wet_share', 'box_dry')} for r in runs + reruns],
               static_catches_model_miss=sum(s['static_caught'] for s in miss),
               static_catches_by_cause={w: sum(s['static_caught'] and s['why'] == w for s in miss) for w in causes},
               per_storm=[dict(storm=r['storm'], sites=len(r['sites']), caught=sum(s['hit'] for s in r['sites']),
                               **{w: sum((not s['hit']) and s['why'] == w for s in r['sites']) for w in causes}) for r in runs], sites=sites)
    json.dump(res, open(os.path.join(C.OUT, 'MISS1.json'), 'w'), indent=1)
    L = ['# MISS1: why the model misses reported sites (dev + open storms; held-out and locked storms excluded)', '',
         f"Pre-registration: PREREG_MISS1.md. {len(runs)} storm runs, {len(sites)} sites, {res['caught']} caught at 3 %, {len(miss)} missed.", '',
         f"Largest location label (not the verdict; see below): {top} ({cnt[top]} of {len(miss)} misses; share across storms {res['share_ci'][top][0]:.0%}-{res['share_ci'][top][2]:.0%}).", '',
         '| cause | misses | share (95 % over storms) | static H x V x C catches |', '|---|---|---|---|']
    L += [f"| {C.WHY[w]} | {cnt[w]} | {res['share_ci'][w][1]:.0%} ({res['share_ci'][w][0]:.0%}-{res['share_ci'][w][2]:.0%}) | {res['static_catches_by_cause'][w]} |" for w in causes]
    L += ['', f"## Verdict (Amendment 2): **{verdict2['verdict']}**" + ('' if pending == 0 else f" (provisional: {pending} Amendment 3 reruns not in yet)"),
          '', f"STREET (street misses outside box-dry runs) {verdict2['street']} vs WATER (misses in box-dry runs + small/large stream misses outside) "
          f"{verdict2['water']}; STREET - WATER 95 % over storms {verdict2['street_minus_water_ci']}; without other_damage-only reports "
          f"{verdict2['without_other_damage'][0]} vs {verdict2['without_other_damage'][1]}."]
    L += ['', f"## Amendment 1 views: point-4 verdict (superseded) {verdict}" + ('' if pending == 0 else f" (provisional: {pending} Amendment 3 reruns not in yet)"), '',
          '| view | runs | sites | missed | ' + ' | '.join(causes) + ' | misses in box-dry runs | street outside box-dry |', '|---' * (6 + len(causes)) + '|']
    L += [f"| {k} | {v['runs']} | {v['sites']} | {v['missed']} | " + ' | '.join(str(v['counts'][w]) for w in causes) +
          f" | {v['box_dry_misses']} | {v['outside_box_dry']['street']} |" for k, v in V.items()]
    L += ['', '| storm | sites | caught | ' + ' | '.join(causes) + ' |', '|---' * (3 + len(causes)) + '|']
    L += [f"| {p['storm']} | {p['sites']} | {p['caught']} | " + ' | '.join(str(p[w]) for w in causes) + ' |' for p in res['per_storm']]
    open(os.path.join(C.OUT, 'MISS1.md'), 'w').write('\n'.join(L) + '\n')
    chart(res, causes)
    print(json.dumps({k: res[k] for k in ('n_runs', 'n_sites', 'caught', 'missed', 'counts', 'biggest', 'verdict_amendment1', 'verdict_amendment2', 'reruns_pending')}, indent=1))


def rain_panel(res):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    R = [r for r in res['runs'] if r.get('p50_mm')]; R.sort(key=lambda r: r['rain_mm'] / r['p50_mm'])
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(16, 6.5), gridspec_kw=dict(width_ratios=[1.4, 1]))
    x = np.arange(len(R)); a1.bar(x, [r['p50_mm'] for r in R], color='#cfd8dc', label='Rain the storm really had (middle station, mm)')
    a1.bar(x, [r['rain_mm'] for r in R], width=0.5, color=['#d62728' if r['rain_fault'] else '#1f77b4' for r in R],
           label='Rain the model got in its window (box max, mm)')
    a1.set_xticks(x); a1.set_xticklabels([r['storm'][2:] for r in R], rotation=90, fontsize=7); a1.set_ylabel('mm')
    a1.set_title(f"{sum(r['rain_fault'] for r in R)} of {len(R)} open storms: the model's time window missed most of the rain (red)", fontsize=11)
    a1.legend(fontsize=9, frameon=False); a1.spines[['top', 'right']].set_visible(False)
    V = res['views']['rain_ok']; causes = list(V['counts'])
    dry = [V['counts'][w] - V['outside_box_dry'][w] for w in causes]; wet = [V['outside_box_dry'][w] for w in causes]
    y = np.arange(len(causes)); a2.barh(y, dry, color='#bdbdbd', label='in storms where the model put 10 cm of water on under 1 % of roads')
    a2.barh(y, wet, left=dry, color='#d62728', label='in storms where the model did make floods')
    a2.set_yticks(y); a2.set_yticklabels([LABEL[w] for w in causes], fontsize=9); a2.legend(fontsize=8.5, frameon=False, loc='lower right')
    a2.set_title(f"Misses in storms with enough rain ({V['missed']})\ngrey = the model left the whole area almost dry", fontsize=11)
    a2.spines[['top', 'right']].set_visible(False)
    fig.tight_layout(); fig.savefig(os.path.join(C.OUT, 'MISS1_rain.png'), dpi=105); plt.close(fig)


LABEL = dict(ranked='Water on the road,\nranked just below the cut', beside='Water next to the road,\nnot on it',
             small_stream='Small stream or culvert\nthe 20 m grid misses', stream_low='Bigger stream stayed\nin its banks',
             street='No stream nearby:\nstreet pipes / ponding')


def chart(res, causes):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    o = sorted(causes, key=lambda w: res['counts'][w]); v = [res['counts'][w] for w in o]; ci = [res['share_ci'][w] for w in o]
    rain_panel(res)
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
