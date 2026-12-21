"""Amendment 2 of docs/proto/events_open/PREREG_OPEN1.md: re-set the run window of the 7 open storms whose first run found no rain.

    python proto/events_open_a2.py windows [--only ev20230920] [--cache /tmp/a2mrms]   -> docs/proto/events_open/a2_windows.json
    python proto/events_open_a2.py make                                                -> catalog_open.json entries <id>w2, label copies,
                                                                                          proto/turing/plans/open_a2_v1.json
    python proto/events_open_a2.py selftest

Rule (Amendment 2, written before any score of these storms): the window is the 48 h block, on whole UTC hours, with the largest
District 3 mean radar rain, from the same MRMS hourly archive the model reads (sim/colab/w9_lisflood.py mrms_sources: AWS
MultiSensor_QPE_01H_Pass2, else the IEM mirror), that starts no earlier than 00:00 local on the linked rain event's first day and
ends no later than the storm's last report.  t0 = block start - 12 h (spin-up), length 48 h.  A block with less than 10 mm
District-maximum rain (largest 48 h total at any District 3 radar cell) drops the storm.  Labels, boxes and the model do not change.
The reruns get new storm ids <id>w2 (same labels, copied to proto/data/labels_<id>w2_events.csv) and task names open2_<id>w2_base,
so they are reported apart as "window re-set by Amendment 2".  Read-only on the model; nothing is scored here.
"""
import os, sys, csv, json, math, gzip, argparse, shutil, datetime as dt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab'))
EV = os.path.join(ROOT, 'docs', 'proto', 'events')
OUT = os.path.join(ROOT, 'docs', 'proto', 'events_open', 'a2_windows.json')
CAT = os.path.join(ROOT, 'docs', 'proto', 'obs', 'catalog_open.json')
PLAN = os.path.join(ROOT, 'proto', 'turing', 'plans', 'open_a2_v1.json')
STORMS = ['ev20200607', 'ev20210731', 'ev20230920', 'ev20240111', 'ev20241219', 'ev20260224', 'ev20260809']
# Amendment 3 (21 Dec 2026): the same window rule for the open runs whose box got less than half the District median station total of
# their linked rain event (flood_meta rain_total_max_mm < 0.5 x storms.csv rain_total_p50_in x 25.4); see PREREG_OPEN1.md Amendment 3.
STORMS_A3 = ['ev20151112', 'ev20151215', 'ev20161027', 'ev20170905', 'ev20180123', 'ev20180814', 'ev20201201', 'ev20210527', 'ev20230125',
             'ev20230314', 'ev20230706', 'ev20240124', 'ev20250216', 'ev20250428', 'ev20250510', 'ev20250517', 'ev20251023', 'ev20260303',
             'ev20260806']
SETS = dict(a2=dict(storms=STORMS, suffix='w2', out=OUT, plan=PLAN, plan_id='open_a2_v1', prefix='open2', dest='docs/proto/events_open/a2_v1',
                    rule='PREREG_OPEN1 Amendment 2'),
            a3=dict(storms=STORMS_A3, suffix='w3', out=OUT.replace('a2_windows', 'a3_windows'), plan=PLAN.replace('open_a2_v1', 'open_a3_v1'),
                    plan_id='open_a3_v1', prefix='open3', dest='docs/proto/events_open/a3_v1', rule='PREREG_OPEN1 Amendment 3'))
BLOCK_H, SPINUP_H, MIN_MAX_MM = 48, 12, 10.0
Z = lambda s: dt.datetime.strptime(s, '%Y-%m-%dT%H:%MZ')
ISO = lambda t: t.strftime('%Y-%m-%dT%H:%MZ')


def local_midnight_utc(day):
    """00:00 America/New_York on `day` (YYYY-MM-DD) as naive UTC."""
    from zoneinfo import ZoneInfo
    t = dt.datetime.strptime(day, '%Y-%m-%d').replace(tzinfo=ZoneInfo('America/New_York'))
    return t.astimezone(dt.timezone.utc).replace(tzinfo=None)


def search_range(sid):
    S = {r['id']: r for r in csv.DictReader(open(os.path.join(EV, 'storms.csv')))}
    R = {r['id']: r for r in csv.DictReader(open(os.path.join(EV, 'rain_events.csv')))}
    s = S[sid]; e = R[s['rain_event']]
    lo = local_midnight_utc(e['start'])
    lo = lo.replace(minute=0) + (dt.timedelta(hours=1) if lo.minute else dt.timedelta(0))      # whole UTC hour, not before midnight
    hi = Z(s['end_utc']).replace(minute=0)                                                     # block end on a whole hour <= last report
    return dict(storm=sid, rain_event=s['rain_event'], rain_event_days=[e['start'], e['end']], last_report_utc=s['end_utc'],
                earliest_start=ISO(lo), latest_end=ISO(hi)), lo, hi


def best_block(hours, mean, grids, union):
    """hours[i] = END of hour i; block of BLOCK_H hours ending at hours[k] starts at hours[k] - BLOCK_H h.  -> (k_end, mean_mm, max_mm)."""
    m = np.nan_to_num(np.asarray(mean, float)); best = None
    for k in range(BLOCK_H - 1, len(hours)):
        tot = float(m[k - BLOCK_H + 1:k + 1].sum())
        if best is None or tot > best[1] + 1e-9: best = (k, tot)
    if best is None: return None
    k = best[0]; G = [np.nan_to_num(g) for g in grids[k - BLOCK_H + 1:k + 1] if g is not None]
    mx = float((np.sum(G, 0).ravel()[union]).max()) if G else 0.0
    return k, best[1], mx


def fetch_hour(ts, cache):
    import w9_lisflood as W, live_feeds as LF
    for lab, url in W.mrms_sources(ts):
        p = os.path.join(cache, os.path.basename(url))
        if not os.path.exists(p):
            try:
                r = LF.http_get(url, timeout=120)
                if r.status_code != 200 or len(r.content) < 100: continue
                open(p, 'wb').write(r.content)
            except Exception as ex:
                print('  miss', lab, ts, repr(ex)[:120], flush=True); continue
        try:
            v, lat, lon = LF.grib_box(open(p, 'rb').read(), LF.LAT, LF.LON); return v, lat, lon, lab
        except Exception as ex:
            print('  bad', lab, ts, repr(ex)[:120], flush=True)
    return None, None, None, None


def windows(only=None, cache='/tmp/a2mrms', out_path=None, set_='a2'):
    Z_ = SETS[set_]; OUTP = out_path or Z_['out']
    import live_feeds as LF
    os.makedirs(cache, exist_ok=True)
    out = json.load(open(OUTP)) if os.path.exists(OUTP) else dict(storms={})
    for sid in (only or Z_['storms']):
        info, lo, hi = search_range(sid)
        hours, grids, means, prods, U = [], [], [], {}, None
        t = lo + dt.timedelta(hours=1)                       # first hour-ending stamp inside the range
        while t <= hi:
            v, lat, lon, lab = fetch_hour(t, cache)
            if v is not None and U is None: U = LF.town_index(lat, lon)[1]
            hours.append(t); grids.append(v); prods[lab or 'missing'] = prods.get(lab or 'missing', 0) + 1
            means.append(float(np.nanmean(v.ravel()[U])) if v is not None else np.nan)
            t += dt.timedelta(hours=1)
        info.update(n_hours=len(hours), products=prods, missing=[ISO(h) for h, g in zip(hours, grids) if g is None],
                    hourly=[dict(end=ISO(h), d3_mean=None if not np.isfinite(m) else round(m, 3)) for h, m in zip(hours, means)])
        if U is None:
            info.update(status='dropped', reason='no radar hour')
        elif len(hours) < BLOCK_H and set_ == 'a3':
            # PREREG_OPEN1 Amendment 4: under 48 h available -> the block is the whole span (earliest start to last report), same 12 h
            # spin-up, run length = spin-up + span; the 10 mm District-max rule still applies.  Reported apart as "short block".
            G = [np.nan_to_num(g) for g in grids if g is not None]; mx = float((np.sum(G, 0).ravel()[U]).max()) if G else 0.0
            tot = float(np.nansum(np.asarray(means, float))); s = hours[0] - dt.timedelta(hours=1)
            info.update(block_start=ISO(s), block_end=ISO(hours[-1]), block_d3_mean_mm=round(tot, 2), block_d3_max_mm=round(mx, 1),
                        t0=ISO(s - dt.timedelta(hours=SPINUP_H)), hours=SPINUP_H + len(hours), short_block=True,
                        status='dropped' if mx < MIN_MAX_MM else 'rerun',
                        reason=f'block District-max rain {mx:.1f} mm < {MIN_MAX_MM:.0f} mm' if mx < MIN_MAX_MM else None)
        elif len(hours) < BLOCK_H:
            info.update(status='dropped', reason=f'fewer than {BLOCK_H} hours between the earliest start and the last report, or no radar hour')
        else:
            k, tot, mx = best_block(hours, means, grids, U)
            s = hours[k] - dt.timedelta(hours=BLOCK_H)
            info.update(block_start=ISO(s), block_end=ISO(hours[k]), block_d3_mean_mm=round(tot, 2), block_d3_max_mm=round(mx, 1),
                        t0=ISO(s - dt.timedelta(hours=SPINUP_H)), hours=BLOCK_H,
                        status='dropped' if mx < MIN_MAX_MM else 'rerun',
                        reason=f'block District-max rain {mx:.1f} mm < {MIN_MAX_MM:.0f} mm' if mx < MIN_MAX_MM else None)
        print(sid, {k_: info.get(k_) for k_ in ('block_start', 'block_end', 'block_d3_mean_mm', 'block_d3_max_mm', 't0', 'status', 'products')}, flush=True)
        out['storms'][sid] = info
        json.dump(out, open(OUTP, 'w'), indent=1)          # saved per storm, so a long run that times out keeps what it found
    out.update(about=f"{Z_['rule']} windows (docs/proto/events_open/PREREG_OPEN1.md), made by proto/events_open_a2.py windows --set {set_}",
               rule=dict(block_h=BLOCK_H, spinup_h=SPINUP_H, min_district_max_mm=MIN_MAX_MM),
               made=ISO(dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)))
    json.dump(out, open(OUTP, 'w'), indent=1)


def make(set_='a2'):
    Z_ = SETS[set_]; A = json.load(open(Z_['out']))['storms'] if os.path.exists(Z_['out']) else {}
    for extra in sorted(__import__('glob').glob(Z_['out'].replace('.json', '_*.json'))): A.update(json.load(open(extra))['storms'])
    C = json.load(open(CAT)); ev = {e['id']: e for e in C['events']}
    sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing')); import inlets_plan as IP
    B = json.load(open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'open_base_v1.json')))
    tasks = []
    for sid in Z_['storms']:
        a = A.get(sid)
        if not a or a.get('status') != 'rerun': continue
        nid = sid + Z_['suffix']; e = dict(ev[sid]); src = os.path.join(ROOT, e['labels'])
        lab = f'proto/data/labels_{nid}_events.csv'; shutil.copyfile(src, os.path.join(ROOT, lab))
        e.update(id=nid, t0=a['t0'], hours=a['hours'], labels=lab, window_rule=Z_['rule'], base_storm=sid)
        C['events'] = [x for x in C['events'] if x['id'] != nid] + [e]
        box = ','.join(str(v) for v in e['box_26986'])
        tasks.append(dict(name=f"{Z_['prefix']}_{nid}_base", storm=nid, arm='base', role=f"open set, window re-set by {Z_['rule']} ({e['tier']}, {e['season']})",
                          env=dict(BOX=box, HOURS=str(a['hours']), STORM=nid)))
    json.dump(C, open(CAT, 'w'), indent=1)
    plan = dict(id=Z_['plan_id'], about=f"Open storms rerun with the window re-set by docs/proto/events_open/PREREG_OPEN1.md {Z_['rule'].split(' ', 1)[1]} (deployed settings)",
                results_root=Z_['plan_id'], dest=Z_['dest'], common=dict(B['common']), tasks=tasks)
    IP.check(plan); json.dump(plan, open(Z_['plan'], 'w'), indent=1)
    print(len(tasks), 'tasks ->', os.path.relpath(Z_['plan'], ROOT))


def selftest():
    h = [dt.datetime(2024, 1, 1) + dt.timedelta(hours=i) for i in range(100)]
    m = [0.0] * 100; m[60:70] = [2.0] * 10
    g = [np.zeros((3, 3)) for _ in h]
    for i in range(60, 70): g[i][1, 1] = 3.0
    U = np.zeros(9, bool); U[[3, 4, 5]] = True
    k, tot, mx = best_block(h, m, g, U)
    assert abs(tot - 20.0) < 1e-9 and abs(mx - 30.0) < 1e-9 and k - BLOCK_H + 1 <= 60 and k >= 69, (k, tot, mx)
    assert local_midnight_utc('2024-01-07') == dt.datetime(2024, 1, 7, 5) and local_midnight_utc('2020-06-05') == dt.datetime(2020, 6, 5, 4)
    info, lo, hi = search_range('ev20241219'); assert lo == dt.datetime(2024, 12, 17, 5) and hi == dt.datetime(2024, 12, 20, 22), info
    print('selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['windows', 'make', 'selftest'])
    ap.add_argument('--only', nargs='*'); ap.add_argument('--cache', default=os.environ.get('A2_CACHE', '/tmp/a2mrms')); ap.add_argument('--out')
    ap.add_argument('--set', default='a2', choices=sorted(SETS)); a = ap.parse_args()
    if a.cmd == 'windows': windows(a.only, a.cache, a.out, a.set)
    elif a.cmd == 'make': make(a.set)
    else: selftest()
