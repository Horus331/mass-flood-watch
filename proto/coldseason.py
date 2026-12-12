"""Cold-season runoff test (docs/proto/coldseason/PREREG.md): catalogue, frost state, Turing jobs, scoring.

  catalog   October-April District 3 flood-report storms from the committed report files (obs/catalog/lsr_ma_flood_2014_2026.csv,
            stormevents_ma_flood_2014_2026.csv), grouped and boxed with the summer catalogue's rules (CATALOG.md): reports within 10 km of
            the District 3 extent, a new storm after an 18 h gap, the 20 x 20 km box (corners on a 1 km grid) holding the most road
            reports.  -> docs/proto/obs/catalog_cold.json.  Offline, no network.
  frost     CFGI (proto/ground_state.py, KORH daily climate via IEM) on each storm's start day -> 'frost' field.  Needs network (Actions).
  jobs      Turing run_storm requests for settings S0-S3 of every storm -> stdout (JSON list), to be added to jobs.json on turing-queue.

    python proto/coldseason.py catalog
"""
import os, sys, csv, json, re, math, argparse, datetime as dt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OBS = os.path.join(ROOT, 'docs', 'proto', 'obs'); OUT = os.path.join(OBS, 'catalog_cold.json')
D3_BOX = (128000.0, 856000.0, 206000.0, 946000.0)        # sim/colab/lf_domain.py
COLD_MONTHS = (10, 11, 12, 1, 2, 3, 4)
LOCKED = {'oct2016'}                                       # PROTOCOL.md locked test set: never run here
ROAD = re.compile(r'\b(road|rd|street|st|route|rte|rt|highway|hwy|ave|avenue|lane|ln|drive|dr|blvd|boulevard|turnpike|pike|i-\d+|'
                  r'interstate|closed|closure|impassable|underpass|bridge|culvert|washed|washout|ramp|intersection)\b', re.I)
SETTINGS = {'S0': {}, 'S1': {'LF_CN_AMC': 'III'}, 'S2': {'LF_CN_FROZEN': '1', 'LF_INFIL_MMH': '0'}, 'S3': {'LF_INFIL_MMH': '0'}}
BASE = dict(RES='20', LF_PARITY='1', LF_LOSS='cn', LF_CN_SCALE='0.88', LF_INFIL_MMH='2', LF_CN_AMC='II', LF_QOUT='1', LF_VOUT='1', PUBLISH_SLIM='1',
            LF_NOTCH_FIX='1', LF_CHAN_ENFORCE='1', LF_PHASE='1', PROTO_RES_CONSISTENT='1', PROTO_RC_START_H='rain')   # as the live forecast (forecast.yml: T2 terrain, snow kept out, depth from rain onset)
MRMS_AWS_FIRST = dt.datetime(2020, 10, 14)


def proj():
    import pyproj
    return pyproj.Transformer.from_crs(4326, 26986, always_xy=True)


def reports():
    T = proj(); R = []
    for x in csv.DictReader(open(os.path.join(OBS, 'catalog', 'lsr_ma_flood_2014_2026.csv'))):
        try: lon, lat = float(x['LON']), float(x['LAT'])
        except ValueError: continue
        t = dt.datetime.strptime(x['VALID'], '%Y%m%d%H%M')
        R.append(dict(src='LSR', t=t, lon=lon, lat=lat, text=(x.get('REMARK') or ''), town=(x.get('CITY') or '').title(), kind=x.get('TYPETEXT')))
    for x in csv.DictReader(open(os.path.join(OBS, 'catalog', 'stormevents_ma_flood_2014_2026.csv'))):
        try: lon, lat = float(x['BEGIN_LON']), float(x['BEGIN_LAT'])
        except ValueError: continue
        tz = {'EST-5': 5, 'EDT-4': 4}.get(x['CZ_TIMEZONE'], 5)
        t = dt.datetime.strptime(x['BEGIN_DATE_TIME'], '%d-%b-%y %H:%M:%S') + dt.timedelta(hours=tz)
        R.append(dict(src='SE', t=t, lon=lon, lat=lat, text=(x.get('EVENT_NARRATIVE') or '') + ' ' + (x.get('BEGIN_LOCATION') or ''),
                      town=(x.get('BEGIN_LOCATION') or '').title(), kind=x.get('EVENT_TYPE'), event_id=x.get('EVENT_ID')))
    for r in R: r['x'], r['y'] = T.transform(r['lon'], r['lat'])
    x0, y0, x1, y1 = D3_BOX
    return sorted([r for r in R if x0 - 1e4 <= r['x'] <= x1 + 1e4 and y0 - 1e4 <= r['y'] <= y1 + 1e4 and r['t'].month in COLD_MONTHS],
                  key=lambda r: r['t'])


FLOODY = re.compile(r'flood|impassable|water|washed|washout|stranded|stuck|closed|ponding|overflow', re.I)


def floodish(r):
    """A flood report, not a rain total: FLOOD / FLASH FLOOD types, or a HEAVY RAIN row whose text describes flooding."""
    return (r['kind'] or '').upper() in ('FLOOD', 'FLASH FLOOD') or bool(FLOODY.search(r['text']))


def group(R, gap_h=18):
    G, cur = [], []
    for r in R:
        if cur and (r['t'] - cur[-1]['t']).total_seconds() > gap_h * 3600: G.append(cur); cur = []
        cur.append(r)
    if cur: G.append(cur)
    return G


def best_box(rs, size=20000.0):
    road = [r for r in rs if ROAD.search(r['text'])]
    if not road: return None, 0, 0
    best = None
    xs = np.arange(math.floor(min(r['x'] for r in road) / 1000) * 1000 - size, max(r['x'] for r in road) + 1000, 1000)
    ys = np.arange(math.floor(min(r['y'] for r in road) / 1000) * 1000 - size, max(r['y'] for r in road) + 1000, 1000)
    for bx in xs:
        for by in ys:
            n = sum(1 for r in road if bx <= r['x'] < bx + size and by <= r['y'] < by + size)
            if best is None or n > best[0]: best = (n, bx, by)
    n, bx, by = best
    return [int(bx), int(by), int(bx + size), int(by + size)], n, len(road)


def catalog(a):
    R = [r for r in reports() if floodish(r)]; T = proj(); ev = []
    for rs in group(R):
        box, n_in, n_road = best_box(rs)
        if box is None or n_in < 3: continue                                  # at least 3 road flood reports in the box
        inb = [r for r in rs if box[0] <= r['x'] < box[2] and box[1] <= r['y'] < box[3]]
        cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
        if not (D3_BOX[0] <= cx <= D3_BOX[2] and D3_BOX[1] <= cy <= D3_BOX[3]): continue     # box centred outside District 3
        first, last = min(r['t'] for r in inb), max(r['t'] for r in inb)
        t0 = (first - dt.timedelta(hours=8)).replace(minute=0)
        hours = 18 if (last - t0).total_seconds() <= 14 * 3600 else 24 if (last - t0).total_seconds() <= 20 * 3600 else 36
        stem = first.strftime('%b%Y').lower(); k = sum(1 for e in ev if e['id'].startswith(stem))
        sid = stem + ('bcdefg'[k - 1] if k else '') + 'cold'
        inv = proj().__class__.from_crs(26986, 4326, always_xy=True)
        lo0, la0 = inv.transform(box[0], box[1]); lo1, la1 = inv.transform(box[2], box[3])
        ev.append(dict(id=sid, set='cold', date_local=(first - dt.timedelta(hours=5)).strftime('%Y-%m-%d'), t0=t0.strftime('%Y-%m-%dT%H:00Z'),
                       hours=hours, first_report_utc=first.strftime('%Y-%m-%dT%H:%MZ'), last_report_utc=last.strftime('%Y-%m-%dT%H:%MZ'),
                       box_26986=box, bbox_lonlat=[round(lo0, 3), round(la0, 3), round(lo1, 3), round(la1, 3)],
                       start=(t0 - dt.timedelta(days=1)).strftime('%Y-%m-%d'), end=(t0 + dt.timedelta(hours=hours + 24)).strftime('%Y-%m-%d'),
                       towns=sorted({r['town'] for r in inb if r['town']})[:8],
                       counts=dict(reports_in_box=len(inb), road_reports_in_box=n_in, lsr=sum(r['src'] == 'LSR' for r in inb), stormevents=sum(r['src'] == 'SE' for r in inb),
                                   reports_storm=len(rs)),
                       era='aws' if t0 >= MRMS_AWS_FIRST else 'iem', reports=[dict(src=r['src'], t=r['t'].strftime('%Y-%m-%dT%H:%MZ'), lon=round(r['lon'], 4),
                                                                              lat=round(r['lat'], 4), town=r['town'], kind=r['kind'], text=r['text'][:300]) for r in inb]))
    for e in ev:
        e['locked'] = e['date_local'].startswith('2016-10-2')        # = oct2016 of the summer catalogue (PROTOCOL.md locked set)
    out = dict(about='Cold-season (Oct-Apr) District 3 storms for docs/proto/coldseason/PREREG.md; built by proto/coldseason.py catalog from the committed '
                     'report files, offline. Storms marked locked are the PROTOCOL.md locked set and are never run here.', events=ev)
    json.dump(out, open(a.out, 'w'), indent=1)
    for e in ev: print(e['id'], e['date_local'], e['t0'], e['hours'], e['box_26986'], e['counts'], e['era'], 'LOCKED' if e['locked'] else '', e['towns'][:4])


def frost(a):
    """CFGI on each storm's t0 day from KORH daily climate (ground_state.cli_days / cfgi), written into the catalogue."""
    import ground_state as GS
    C = json.load(open(a.catalog))
    for e in C['events']:
        t0 = dt.datetime.strptime(e['t0'], '%Y-%m-%dT%H:%MZ').replace(tzinfo=dt.timezone.utc)
        try:
            S = [r for r in GS.cli_days('KORH', t0, days=150) if r[0] <= (t0 - dt.timedelta(days=1)).date().isoformat()]
            c, fr, per = GS.cfgi(S)
            e['frost'] = dict(state='frozen' if fr else 'thawed', cfgi=round(c, 1), snow_cm=per[-1][2] if per else None, t_mean_c=per[-1][1] if per else None,
                              last_day=per[-1][0] if per else None, n_days=len(per), source='KORH NWS daily climate via IEM; CFGI 83/56 (ground_state.py)')
        except Exception as x: e['frost'] = dict(state='unknown', error=repr(x)[:200])
        print(e['id'], e['frost'])
    json.dump(C, open(a.catalog, 'w'), indent=1)

# Road-level labels for the roads check (PREREG check 3): one row per named road site in the reports, placed with OpenStreetMap by
# proto/label_geocode.py on GitHub Actions (queries docs/proto/obs/labels_geocode_queries_cold*.json, written by hand from the report
# texts in catalog_cold.json). Vague sites ("sections of Route 9", "near the pumping station") and the Tyngsborough sinkhole are left out.
# time_local follows the label-file convention of UTC-4 (validate_points.py), whatever the season.
SITE_TYPE = {'mar2014cold:000': 'closed', 'mar2014cold:001': 'closed', 'oct2014cold:000': 'closed', 'oct2017cold:011': 'impassable',
             'oct2017bcold:001': 'impassable', 'apr2018cold:001': 'impassable', 'nov2018cold:000': 'closed', 'dec2020cold:001': 'closed'}
SITE_TIME = {'mar2014cold:000': '2014-03-30T13:31Z', 'mar2014cold:001': '2014-03-30T14:40Z', 'oct2014cold:000': '2014-10-23T02:50Z',
             'oct2014cold:001': '2014-10-23T02:55Z', 'oct2014cold:002': '2014-10-23T03:17Z', 'oct2014cold:003': '2014-10-23T04:20Z',
             'oct2017cold:000': '2017-10-25T00:05Z', 'oct2017cold:001': '2017-10-25T00:23Z', 'oct2017cold:002': '2017-10-25T01:19Z',
             'oct2017cold:010': '2017-10-25T02:05Z',
             **{f'oct2017cold:{i:03d}': '2017-10-25T01:35Z' for i in range(3, 10)}, 'oct2017cold:011': '2017-10-25T06:50Z', 'oct2017bcold:000': '2017-10-30T05:46Z',
             'oct2017bcold:001': '2017-10-30T05:54Z', 'oct2017bcold:002': '2017-10-30T05:54Z', 'oct2017bcold:003': '2017-10-30T05:54Z',
             'jan2018cold:000': '2018-01-12T21:24Z', 'jan2018cold:001': '2018-01-13T04:17Z', 'apr2018cold:000': '2018-04-16T19:33Z',
             'apr2018cold:001': '2018-04-16T22:20Z', 'nov2018cold:000': '2018-11-03T10:22Z', 'nov2018cold:001': '2018-11-03T11:55Z',
             'dec2020cold:000': '2020-12-25T15:49Z', 'dec2020cold:001': '2020-12-25T20:30Z'}


def net_place(q):
    """MassGIS road-network fallback (labels_expand.py helpers): crossing of a and b when they meet within 400 m, else the vertex of a
    nearest the report point; 'town' quality when the road's points near the report span more than 1.5 km."""
    import numpy as np
    sys.path.insert(0, HERE); import labels_expand as L
    from scipy.spatial import cKDTree
    global _NET
    if '_NET' not in globals(): _NET = L._net()
    G, T, TI = _NET; A = L._netpts(G, T, q['a'], [q['town']], q['near'])
    if A is None: return None
    if q.get('b'):
        B = L._netpts(G, T, q['b'], [q['town']], q['near'])
        if B is not None:
            d, j = cKDTree(B).query(A); i = d.argmin()
            if d[i] <= 400:
                lo, la = TI.transform(*((A[i] + B[j[i]]) / 2)); return lo, la, 'approx', f'graph_segments crossing, gap {d[i]:.0f} m'
    nx, ny = T.transform(*q['near']); d = np.hypot(A[:, 0] - nx, A[:, 1] - ny); i = d.argmin(); lo, la = TI.transform(*A[i])
    span = float(np.hypot(*(A.max(0) - A.min(0))))
    if d[i] > 3000: return None                       # the named road is nowhere near the report point: too unsure to place
    return lo, la, ('approx' if span <= 1500 else 'town'), f'graph_segments road vertex {d[i]:.0f} m from the report point (span {span:.0f} m)'


def labels(a):
    import glob
    R = {}
    for f in sorted(glob.glob(os.path.join(ROOT, 'docs/proto/obs/labels_geocode_osm_cold*_*.json'))):
        d = json.load(open(f)); d = d.get('results', d)
        for k, v in d.items():
            if v.get('pair') or v.get('single'): R[k] = v          # a later retry file fills what an earlier one missed
    C = {e['id']: e for e in json.load(open(a.catalog))['events']}
    Q = json.load(open(os.path.join(ROOT, 'docs/proto/obs/labels_geocode_queries_cold.json')))
    T_ = proj(); fwd = T_.transform; rows = {}; miss = []
    for q in Q:
        k = q['key']; sid = k.split(':')[0]; e = C[sid]; v = R.get(k); cq = 'approx'
        if not v:                     # OSM (Overpass) gave nothing: fall back on the MassGIS road names of docs/graph_segments.json
            P = net_place(q)
            if not P: miss.append(k); continue
            lon, lat, cq, how = P
        elif v.get('pair'): lon, lat = v['pair']['candidates'][0]['lonlat']; how = f"osm crossing, gap {v['pair']['candidates'][0]['gap_m']} m"
        else:
            s_ = v['single']; lon, lat = s_.get('nearest_vertex') or s_['centroid_vertex']; how = f"osm road vertex nearest the report point (road {s_['length_m']} m)"
            if s_['length_m'] > 1500: cq = 'town'         # a long road with only a town-rounded report point: the place along it is not known
        x, y = fwd(lon, lat); b = e['box_26986']
        if not (b[0] <= x <= b[2] and b[1] <= y <= b[3]): miss.append(k + ' (outside box)'); continue
        t = dt.datetime.strptime(SITE_TIME.get(k, e['first_report_utc']), '%Y-%m-%dT%H:%MZ') - dt.timedelta(hours=4)
        def nm(spec):
            alt = [v for v in spec.split('|') if not v.startswith('ref:')]
            return alt[0] if alt else ('I-' + spec[6:] if spec.startswith('ref:I ') else 'Route ' + spec.split()[-1])
        road = nm(q['a']); name = road + (f" at {nm(q['b'])}" if q['b'] else '')
        rows.setdefault(sid, []).append(dict(id=k.upper().replace(':', '-'), name=name, road=road, town=q['town'], type=SITE_TYPE.get(k, 'flooded'),
                                             time_local=t.strftime('%Y-%m-%dT%H:%M'), time_quality='report', lon=f'{lon:.5f}', lat=f'{lat:.5f}',
                                             coord_quality=cq, source_url='', quote=how, source='LSR/StormEvents (catalog_cold.json)'))
    for sid, rr in rows.items():
        p_ = os.path.join(ROOT, f'proto/data/labels_{sid}_reports.csv')
        with open(p_, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=list(rr[0])); w.writeheader(); w.writerows(rr)
        print(sid, len(rr), 'sites ->', os.path.relpath(p_, ROOT))
    print('not placed:', miss)


def _gauges(storm, s):
    """(site, obs rise, modelled rise) for one storm and setting, from the published run_storm score.json (rise floor 0.01 m)."""
    f = os.path.join(ROOT, f'docs/proto/turing/cold{s.lower()}v2_{storm}/score.json')
    if not os.path.exists(f): return None
    return [(g['site'], g['obs_rise_m'], max(g['model_rise_m'] or 0, 0.01)) for g in json.load(open(f)).get('gauges', [])
            if g.get('obs_rise_m') and g['obs_rise_m'] >= 0.05 and g.get('model_rise_m') is not None]


def rule(a):
    """Development step: median |ln(mod/obs rise)| per setting over apr2018cold + nov2018cold gauges -> the non-frozen arm of rule R."""
    dev = ['apr2018cold', 'nov2018cold']; out = {}
    for s in ('S0', 'S1', 'S3', 'S2'):
        G = [g for st in dev for g in (_gauges(st, s) or [])]
        miss = [st for st in dev if _gauges(st, s) is None]
        lr = [abs(math.log(m / o)) for _, o, m in G]
        out[s] = dict(n=len(G), missing_runs=miss, median_abs_ln=round(float(np.median(lr)), 3) if lr else None,
                      median_ratio=round(float(np.median([m / o for _, o, m in G])), 3) if G else None,
                      gauges=[dict(storm=st, site=g[0], obs=g[1], mod=g[2]) for st in dev for g in (_gauges(st, s) or [])])
        print(s, {k: v for k, v in out[s].items() if k != 'gauges'})
    ok = {s: out[s]['median_abs_ln'] for s in ('S0', 'S1', 'S3') if out[s]['median_abs_ln'] is not None and not out[s]['missing_runs']}
    if len(ok) == 3:   # PREREG: best of S0/S1/S3 on the development storms; a tie keeps S0 (the live setting)
        best = min(ok, key=lambda s: (ok[s], s != 'S0'))
        print(f'non-frozen arm: {best}  (median |ln| ' + ', '.join(f'{s} {v}' for s, v in ok.items()) + ')')
    else: print('not all three non-frozen arms have both development storms; no rule yet')
    json.dump(out, open(os.path.join(ROOT, 'docs/proto/coldseason/dev_gauges.json'), 'w'), indent=1) if len(ok) == 3 else None
    return out


NO_RAIN = {'mar2014cold', 'oct2014cold'}   # no MRMS hourly QPE before 2015 on AWS or the IEM mirror (Turing logs 12 Dec 19:51Z, PREREG note)
HELD = ['oct2017cold', 'oct2017bcold', 'jan2018cold', 'dec2020cold']


def heldout(a):
    """Checks 1-2 on the held-out storms, for the rule written in docs/proto/coldseason/RESULT.md (refuses to run before it exists).
    R per storm: S2 on CFGI-frozen storms, else the non-frozen arm chosen on the development storms. Storm-block bootstrap, 10000 draws."""
    res = os.path.join(ROOT, 'docs/proto/coldseason/RESULT.md')
    if not os.path.exists(res): raise SystemExit('RESULT.md with the rule must be committed first')
    m = re.search(r'non-frozen arm:\s*(S[013])', open(res).read())
    if not m: raise SystemExit('RESULT.md does not name the non-frozen arm')
    arm = m.group(1); C = {e['id']: e for e in json.load(open(a.catalog))['events']}
    per = {}
    for st in HELD:
        frozen = (C[st].get('frost') or {}).get('state') == 'frozen'
        R = _gauges(st, 'S2' if frozen else arm); S0 = _gauges(st, 'S0')
        if R is None or S0 is None: per[st] = dict(missing=True); continue
        d0 = {g[0]: g for g in S0}; rows = [(d0[g[0]], g) for g in R if g[0] in d0]
        per[st] = dict(frozen=frozen, arm='S2' if frozen else arm,
                       pairs=[dict(site=r[0], obs=r[1], s0=b[2], r=r[2], ln_s0=abs(math.log(b[2] / b[1])), ln_r=abs(math.log(r[2] / r[1]))) for b, r in rows])
    use = [st for st in HELD if per[st].get('pairs')]
    def stat(sts):
        P = [p for st in sts for p in per[st]['pairs']]
        return float(np.median([p['ln_s0'] for p in P]) - np.median([p['ln_r'] for p in P])), float(np.median([p['r'] / p['obs'] for p in P]))
    d, ratio = stat(use); rng = np.random.default_rng(20261212); B = []
    for _ in range(10000):
        smp = list(rng.choice(use, len(use)))
        if any(per[s]['pairs'] for s in smp): B.append(stat(smp)[0])
    lo = float(np.percentile(B, 2.5))
    out = dict(arm=arm, storms=use, n_pairs=sum(len(per[s]['pairs']) for s in use), improvement_median_abs_ln=round(d, 3), boot_p2_5=round(lo, 3),
               check1_pass=bool(d >= 0.25 and lo > 0), R_median_ratio=round(ratio, 3), check2_pass=bool(0.67 <= ratio <= 1.5),
               frozen_storms=[s for s in use if per[s]['frozen']], per_storm=per)
    json.dump(out, open(os.path.join(ROOT, 'docs/proto/coldseason/heldout_gauges.json'), 'w'), indent=1)
    print({k: v for k, v in out.items() if k != 'per_storm'})


def quiet(a):
    """Check 4 jobs: the 5 quiet prospective storms (docs/proto/archive, 38 radar boxes), run as S0 and as the arm --arm, same env as the
    winter set. Prints jobs.json entries (solve + post per box); names quiet<arm>v2_<sid>_<box>."""
    import glob
    out = []
    for cfg in sorted(glob.glob(os.path.join(ROOT, 'docs/proto/archive/2026*_arc*/radar/b*/config.json'))):
        c = json.load(open(cfg))
        for s in sorted({'S0', a.arm}):
            name = f"quiet{s.lower()}v2_{c['sid']}_{c['id']}"
            env = dict(BASE, **SETTINGS[s], STORM=c['sid'], BOX=c['box'], HOURS=str(c['hours']), T0=c['t0'], NAME=name)
            out.append(dict(id=f'{name}_solve', script='proto/turing/run_storm.slurm', env=dict(env, STAGE='solve'),
                            sbatch=dict(partition='short', gres='gpu:1', constraint='A100|H100|H200', time='03:00:00', mem='96G'), after=[]))
            out.append(dict(id=f'{name}_post', script='proto/turing/run_storm.slurm', env=dict(env, STAGE='post'),
                            sbatch=dict(partition='short', time='04:00:00', mem='96G'), after=[f'{name}_solve']))
    json.dump(out, open(a.jobs_out, 'w'), indent=1) if a.jobs_out else None
    print(len(out), 'jobs')


def jobs(a):
    C = json.load(open(a.catalog))['events']; out = []
    for e in C:
        if e.get('locked') or e['id'] in NO_RAIN or (a.only and e['id'] not in a.only.split(',')): continue
        for s, env in SETTINGS.items():
            name = f"cold{s.lower()}v2_{e['id']}"   # v2 ids below: the first batch (12 Dec 16:50Z) lacked T2 / LF_PHASE and was cancelled
            E = dict(BASE, NAME=name, STORM=e['id'], BOX=','.join(str(v) for v in e['box_26986']), HOURS=str(e['hours'])); E.update(env)
            if a.cpu:   # one CPU request (solver + post): same physics as the GPU build under LF_PARITY=1 (docs/proto/parity/PARITY.md)
                out.append(dict(id=name + '_cpu2', kind='run_storm', env=dict(E, LF_FORCE_CPU='1', LF_EXE='~/scratch/lisflood/build_cpu/lisflood', LF_EXE_CUDA='0'), after=[],
                                sbatch=dict(partition='long', ntasks='16', time='12:00:00', mem='96G')))
                continue
            # GPU solve, then CPU post after it (docs/proto/turing/QUEUE.md: no GPU left idle during post-processing)
            out.append(dict(id=name + '_solve', kind='run_storm', env=dict(E, STAGE='solve'), after=[],
                            sbatch=dict(partition='short', gres='gpu:1', constraint='A100|H100|H200', time='03:00:00', mem='96G')))
            out.append(dict(id=name + '_post', kind='run_storm', env=dict(E, STAGE='post'), after=[name + '_solve'],
                            sbatch=dict(partition='short', time='04:00:00', mem='96G')))
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['catalog', 'frost', 'jobs', 'labels', 'rule', 'heldout', 'quiet']); ap.add_argument('--out', default=OUT)
    ap.add_argument('--catalog', default=OUT); ap.add_argument('--only', default=''); ap.add_argument('--arm', default='S0', choices=['S0', 'S1', 'S2', 'S3']); ap.add_argument('--jobs-out', default=''); ap.add_argument('--cpu', action='store_true'); a = ap.parse_args()
    dict(catalog=catalog, frost=frost, jobs=jobs, labels=labels, rule=rule, heldout=heldout, quiet=quiet)[a.cmd](a)
