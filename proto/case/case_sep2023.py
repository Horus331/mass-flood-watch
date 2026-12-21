"""CASE1: the 11 Sep 2023 Leominster storm (ev20230909, run inf1_sep2023_leominster_20m_base) as a case study.
Which reported sites the deployed model caught at the 3 % road budget, which it missed, and the likely reason for each miss.
Reads only files already on main (no new runs):
  docs/proto/lit/segpd/inf1_sep2023_leominster_20m_base/{segpd.json, score_v2_audit1.json, flood_meta.json}
  proto/data/{labels_sep2023_*.csv, audit_sep2023.csv}, docs/graph_segments.json, docs/drain/streams.json, docs/network/naacc_ma.json
Writes docs/proto/case/SEP2023_LEOMINSTER.{json,md} and SEP2023_LEOMINSTER.png.
This storm is a development storm (the 0.30 m rule was tuned on it), so it shows what the model does, not how well it would do on a new storm.
    python proto/case/case_sep2023.py
"""
import csv, glob, json, os, sys
import numpy as np
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
RUN = os.path.join(ROOT, 'docs/proto/lit/segpd/inf1_sep2023_leominster_20m_base')
OUT = os.path.join(ROOT, 'docs/proto/case'); STEM = 'SEP2023_LEOMINSTER'
SHARE = 0.03
NEAR_WET = 0.30          # water this deep within 60 m of the report but not on the matched road
WET = 0.10               # water on the matched road counted as "the model had water there"
STREAM_M, CULV_M = 150.0, 100.0
V = dict(arterial=0.7, highway=0.4)   # static H x V x C vulnerability (proto/bench_v3.features)
SMALL_KM2 = 10.0         # DEPTH1: under ~10-100 km2 the model barely rises at the gauges


def rank_key(p, d):
    return np.round(np.asarray(p, float), 3) * 1e4 + np.clip(np.asarray(d, float), 0, 9.99) / 10.0


def load_labels(box, storm='sep2023'):
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); x0, y0, x1, y1 = box; L = {}
    files = sorted(glob.glob(os.path.join(ROOT, f'proto/data/labels_{storm}_*.csv'))) + sorted(glob.glob(os.path.join(ROOT, f'proto/data/audit_{storm}.csv')))
    for f in files:
        for r in csv.DictReader(open(f)):
            try: lon, lat = float(r['lon']), float(r['lat'])
            except (TypeError, ValueError, KeyError): continue
            x, y = tr.transform(lon, lat)
            if not (x0 <= x < x1 and y0 <= y < y1): continue
            L[f'{os.path.basename(f)}:{r["id"]}'] = dict(id=r['id'], type=r.get('type', ''), road=r.get('road', ''), town=r.get('town', ''),
                                                       name=r.get('name', ''), coord=(r.get('coord_quality') or 'approx').strip(), lon=lon, lat=lat, x=x, y=y)
    return L


def streams_xy(box):
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); x0, y0, x1, y1 = box; m = 3000; P, A = [], []
    for area, c in json.load(open(os.path.join(ROOT, 'docs/drain/streams.json')))['lines']:
        lon, lat = np.array(c[0::2]), np.array(c[1::2]); x, y = tr.transform(lon, lat)
        if x.max() < x0 - m or x.min() > x1 + m or y.max() < y0 - m or y.min() > y1 + m: continue
        # densify to ~20 m
        for i in range(len(x) - 1):
            n = max(1, int(np.hypot(x[i + 1] - x[i], y[i + 1] - y[i]) // 20))
            t = np.arange(n) / n; P.append(np.column_stack([x[i] + t * (x[i + 1] - x[i]), y[i] + t * (y[i + 1] - y[i])])); A.append(np.full(n, area))
    return np.vstack(P), np.concatenate(A)


def culverts_xy(box):
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); x0, y0, x1, y1 = box; D = json.load(open(os.path.join(ROOT, 'docs/network/naacc_ma.json')))
    out = []
    for s in D['surveys']:
        try: x, y = tr.transform(float(s['lon']), float(s['lat']))
        except (TypeError, ValueError): continue
        if x0 - 500 <= x < x1 + 500 and y0 - 500 <= y < y1 + 500: out.append((x, y, s.get('xtype'), s.get('span_m'), s.get('evaluation')))
    return out


def roads_in_box(box):
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); x0, y0, x1, y1 = box
    S = json.load(open(os.path.join(ROOT, 'docs/graph_segments.json'))); out = {}
    for i, parts in enumerate(S['geo']):
        for d in parts:
            lon, lat = np.cumsum(d[0::2]) / 1e5, np.cumsum(d[1::2]) / 1e5
            x, y = tr.transform(lon, lat)
            if x.max() < x0 or x.min() > x1 or y.max() < y0 or y.min() > y1: continue
            out.setdefault(i, []).append((x, y))
    return out, S['props']


def why(s):
    if s['hit']: return 'caught'
    if s['best_depth_m'] >= WET: return 'ranked'
    if s['near_depth_m'] >= NEAR_WET: return 'beside'
    small = s['stream_m'] is not None and s['stream_m'] <= STREAM_M and (s['stream_km2'] or 0) < SMALL_KM2
    if small or (s['culvert_m'] is not None and s['culvert_m'] <= CULV_M) or set(s['types']) & {'culvert_failure', 'washout', 'bridge_damage'}: return 'small_stream'
    if s['stream_m'] is not None and s['stream_m'] <= STREAM_M: return 'stream_low'
    return 'street'


WHY = dict(caught='caught in the top 3 %',
           ranked='the model had water on the road, but other roads ranked higher (just outside the 3 % budget)',
           beside='the model had water within 60 m but not on the road itself',
           small_stream='dry in the model; a small stream or culvert is next to the site (the 20 m grid barely raises small streams, see DEPTH1)',
           stream_low='dry in the model; a larger stream is next to the site, but the model kept it in its banks',
           street='dry in the model; no stream or culvert nearby, so street drainage (pipes, catch basins) is the likely cause, and the model has no pipes')


def main():
    seg = json.load(open(os.path.join(RUN, 'segpd.json'))); sc = json.load(open(os.path.join(RUN, 'score_v2_audit1.json')))
    meta = json.load(open(os.path.join(RUN, 'flood_meta.json'))); box = meta['box']
    B = sc['domains']['box']; n = B['n_segments']; k = int(round(SHARE * n)); hits = B['shares'][f'{SHARE:g}']['_hits']
    sid = np.array(seg['segment']); key = rank_key(seg['p'], seg['depth']); order = np.argsort(-key, kind='mergesort')
    rank = {int(sid[i]): r + 1 for r, i in enumerate(order)}; depth = dict(zip(map(int, sid), seg['depth'])); pc = dict(zip(map(int, sid), seg['p']))
    L = load_labels(box); SP, SA = streams_xy(box); C = culverts_xy(box)
    from scipy.spatial import cKDTree
    ST = cKDTree(SP); CT = cKDTree(np.array([(c[0], c[1]) for c in C])) if C else None
    bykey = {}
    for kk in L: bykey.setdefault(L[kk]['id'], []).append(kk)
    sites = []
    for j, s in enumerate(B['sites']):
        keys = [kk for comp in s['id'].split('+') for kk in bykey.get(comp, [])]
        segs = sorted({g for kk in keys for g in seg['matches'].get(kk, [])})
        nearsegs = sorted({int(g) for kk in keys for g in seg['near'].get(kk, {})})
        xy = np.array([(L[kk]['x'], L[kk]['y']) for kk in keys]) if keys else np.zeros((0, 2))
        ds, di = ST.query(xy) if len(xy) else ([], [])
        dc = CT.query(xy)[0] if (CT is not None and len(xy)) else []
        r = dict(site=s['id'], hit=bool(hits[j] >= 0.5), types=sorted({L[kk]['type'] for kk in keys}) or s.get('types', []),
                 towns=sorted({L[kk]['town'] for kk in keys if L[kk]['town']}), roads=sorted({L[kk]['road'] for kk in keys if L[kk]['road']}),
                 names=[L[kk]['name'] for kk in keys][:3], lon=float(np.mean([L[kk]['lon'] for kk in keys])) if keys else None,
                 lat=float(np.mean([L[kk]['lat'] for kk in keys])) if keys else None, x=float(xy[:, 0].mean()) if len(xy) else None,
                 y=float(xy[:, 1].mean()) if len(xy) else None, segments=segs,
                 best_rank=min([rank.get(g, n) for g in segs], default=n), best_p=max([pc.get(g, 0) for g in segs], default=0),
                 best_depth_m=round(max([depth.get(g, 0) for g in segs], default=0), 2),
                 near_depth_m=round(max([depth.get(g, 0) for g in nearsegs], default=0), 2),
                 stream_m=round(float(np.min(ds)), 0) if len(ds) else None, stream_km2=float(SA[di[int(np.argmin(ds))]]) if len(ds) else None,
                 culvert_m=round(float(np.min(dc)), 0) if len(dc) else None)
        r['why'] = why(r); sites.append(r)
    cnt = {w: sum(s['why'] == w for s in sites) for w in WHY}
    leo = [s for s in sites if 'Leominster' in s['towns']]; cntL = {w: sum(s['why'] == w for s in leo) for w in WHY}
    res = dict(made_by='proto/case/case_sep2023.py', run=seg['run'], storm='sep2023 (ev20230909), development storm', share=SHARE, k=k,
               n_segments=n, n_sites=len(sites), hits=int(sum(s['hit'] for s in sites)), rain_total_max_mm=meta.get('rain_total_max_mm'),
               rain_total_mean_mm=meta.get('rain_total_mean_mm'), model_start=meta.get('t0'), reasons=WHY, counts=cnt,
               leominster=dict(n=len(leo), hits=int(sum(s['hit'] for s in leo)), counts=cntL), sites=sites)
    os.makedirs(OUT, exist_ok=True); json.dump(res, open(os.path.join(OUT, STEM + '.json'), 'w'), indent=1)
    figure(res, roads_in_box(box), set(int(sid[i]) for i in order[:k]), box, SP, SA, C)
    md(res)
    print(json.dumps(dict(hits=res['hits'], n=res['n_sites'], counts=cnt, leominster=res['leominster']), indent=1))


def figure(res, RP, top, box, SP, SA, C):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    roads, props = RP; S = res['sites']
    leo = [s for s in S if 'Leominster' in s['towns'] and s['x'] is not None]
    lx0, lx1 = min(s['x'] for s in leo) - 1500, max(s['x'] for s in leo) + 1500; ly0, ly1 = min(s['y'] for s in leo) - 1500, max(s['y'] for s in leo) + 1500
    fig, axes = plt.subplots(1, 2, figsize=(16, 8.5), gridspec_kw=dict(width_ratios=[1, 1.15]))
    col = dict(ranked='#e08a00', beside='#b05cc8', small_stream='#d62728', stream_low='#8c564b', street='#555555')
    for ax, (x0, y0, x1, y1), title in [(axes[0], box, 'Whole storm area'), (axes[1], (lx0, ly0, lx1, ly1), 'Leominster')]:
        for g, parts in roads.items():
            for x, y in parts:
                if g in top: ax.plot(x, y, color='#1f77b4', lw=2.2, zorder=2)
                else: ax.plot(x, y, color='#d9d9d9', lw=0.4, zorder=1)
        m = (SP[:, 0] > x0) & (SP[:, 0] < x1) & (SP[:, 1] > y0) & (SP[:, 1] < y1) & (SA >= 1)
        ax.scatter(SP[m, 0], SP[m, 1], s=0.3, color='#9ecae1', zorder=1)
        for s in S:
            if s['x'] is None: continue
            if s['hit']: ax.scatter(s['x'], s['y'], s=60, marker='o', facecolor='#2ca02c', edgecolor='k', lw=0.6, zorder=4)
            else: ax.scatter(s['x'], s['y'], s=70, marker='X', color=col[s['why']], edgecolor='k', lw=0.5, zorder=4)
        ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect('equal'); ax.set_xticks([]); ax.set_yticks([]); ax.set_title(title, fontsize=13)
    axes[0].add_patch(plt.Rectangle((lx0, ly0), lx1 - lx0, ly1 - ly0, fill=False, ec='k', lw=1, ls='--', zorder=5))
    from matplotlib.lines import Line2D
    h = [Line2D([], [], color='#1f77b4', lw=3, label=f"Roads the model ranked top 3 % ({res['k']} of {res['n_segments']})"),
         Line2D([], [], marker='o', ls='', mfc='#2ca02c', mec='k', ms=9, label=f"Report caught ({res['counts']['caught']})")]
    lab = dict(ranked='Missed: water on road, ranked just below', beside='Missed: water within 60 m, not on road',
               small_stream='Missed: small stream or culvert', stream_low='Missed: bigger stream stayed in banks', street='Missed: street drainage (no pipes in model)')
    h += [Line2D([], [], marker='X', ls='', color=col[w], mec='k', ms=9, label=f"{lab[w]} ({res['counts'][w]})") for w in col if res['counts'][w]]
    fig.legend(handles=h, loc='lower center', ncol=3, fontsize=10, frameon=False)
    fig.suptitle(f"11 Sep 2023 storm: {res['hits']} of {res['n_sites']} reported sites caught at the 3 % road budget "
                 f"(Leominster {res['leominster']['hits']} of {res['leominster']['n']})", fontsize=14)
    fig.tight_layout(rect=(0, 0.07, 1, 0.95)); fig.savefig(os.path.join(OUT, STEM + '.png'), dpi=110); plt.close(fig)


def md(res):
    c, cl = res['counts'], res['leominster']['counts']
    L = [f"# Case study: the 11 Sep 2023 storm (Leominster)", '',
         f"Made by proto/case/case_sep2023.py from the deployed run {res['run']} (no new runs). Figure: SEP2023_LEOMINSTER.png.", '',
         f"**{res['hits']} of {res['n_sites']} reported sites caught at the 3 % road budget** (top {res['k']} of {res['n_segments']} road segments; "
         f"published + written records). Leominster alone: {res['leominster']['hits']} of {res['leominster']['n']}.", '',
         'This is a development storm: the 0.30 m closure rule was tuned on it, so the result shows how the model behaves, '
         'not how well it would forecast a new storm.', '',
         f"Rain in the run: up to {res['rain_total_max_mm']} mm, {res['rain_total_mean_mm']} mm on average over the box. The run started dry at {res['model_start']} "
         '(before the start-up-water change of 20 Dec, which so far applies only to forecasts).', '',
         '## Why the misses were missed', '', '| reason | all sites | Leominster |', '|---|---|---|']
    L += [f"| {res['reasons'][w]} | {c[w]} | {cl[w]} |" for w in res['reasons']]
    L += ['', 'Rules (fixed before reading the result): on-road water >= 0.10 m = "ranked"; water >= 0.30 m within 60 m = "beside"; '
          'otherwise a stream line within 150 m draining < 10 km2, a NAACC culvert within 100 m, or a washout/culvert-failure report = "small stream"; '
          'a larger stream within 150 m = "stream stayed in banks"; anything else = "street drainage". These are likely reasons from location, not proof.', '',
          f"The 'ranked' sites sit at ranks {min(x['best_rank'] for x in res['sites'] if x['why']=='ranked')}-{max(x['best_rank'] for x in res['sites'] if x['why']=='ranked')} "
          f"of {res['n_segments']} (the cut is {res['k']}), so a 5.5 % budget would catch them; their water on the road was 0.12-0.18 m.", '',
          'The stream lines (docs/drain/streams.json) hold only channels draining about 5 km2 or more, so some "street drainage" sites may sit on a small '
          'unmapped brook (L072 is a bridge, for example). The street group is an upper bound for pipes.', '',
          'Not checked here: rain at each site (MRMS hour by hour), and whether a wet start would have changed the run. Both are on the queue.', '',
          '## Missed sites', '', '| site | town | road | type | rank | water on road m | water within 60 m | stream m (km2) | culvert m | reason |', '|---|---|---|---|---|---|---|---|---|---|']
    for s in sorted(res['sites'], key=lambda s: (s['hit'], s['why'], s['best_rank'])):
        if s['hit']: continue
        sk = f"{s['stream_m']:.0f} ({s['stream_km2']:.1f})" if s['stream_m'] is not None else '-'
        L.append(f"| {s['site']} | {', '.join(s['towns'])} | {', '.join(s['roads'])[:40]} | {', '.join(s['types'])} | {s['best_rank']} | {s['best_depth_m']} | "
                 f"{s['near_depth_m']} | {sk} | {s['culvert_m'] if s['culvert_m'] is not None else '-'} | {s['why']} |")
    open(os.path.join(OUT, STEM + '.md'), 'w').write('\n'.join(L) + '\n')


if __name__ == '__main__':
    main()
