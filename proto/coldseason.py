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
BASE = dict(RES='20', LF_PARITY='1', LF_LOSS='cn', LF_CN_SCALE='0.88', LF_INFIL_MMH='2', LF_CN_AMC='II', LF_QOUT='1', LF_VOUT='1', PUBLISH_SLIM='1')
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


def jobs(a):
    C = json.load(open(a.catalog))['events']; out = []
    for e in C:
        if e.get('locked') or (a.only and e['id'] not in a.only.split(',')): continue
        for s, env in SETTINGS.items():
            name = f"cold{s.lower()}_{e['id']}"
            E = dict(BASE, NAME=name, STORM=e['id'], BOX=','.join(str(v) for v in e['box_26986']), HOURS=str(e['hours'])); E.update(env)
            # GPU solve, then CPU post after it (docs/proto/turing/QUEUE.md: no GPU left idle during post-processing)
            out.append(dict(id=name + '_solve', kind='run_storm', env=dict(E, STAGE='solve'), after=[],
                            sbatch=dict(partition='short', gres='gpu:1', constraint='A100|H100|H200', time='03:00:00', mem='96G')))
            out.append(dict(id=name + '_post', kind='run_storm', env=dict(E, STAGE='post'), after=[name + '_solve'],
                            sbatch=dict(partition='short', time='04:00:00', mem='96G')))
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['catalog', 'frost', 'jobs']); ap.add_argument('--out', default=OUT)
    ap.add_argument('--catalog', default=OUT); ap.add_argument('--only', default=''); a = ap.parse_args()
    dict(catalog=catalog, frost=frost, jobs=jobs)[a.cmd](a)
