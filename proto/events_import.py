"""Open storms from the District 3 event database (docs/proto/events) -> runnable storms and score labels.

    python proto/events_import.py make      # -> docs/proto/obs/catalog_open.json, proto/data/labels_<id>_events.csv, proto/turing/plans/open_base_v1.json
    python proto/events_import.py check     # the guards only

Which storms: tier A or B+, role 'new, available for testing / calibration', MRMS radar era (the model's rain reader: AWS Pass2 from
Oct 2020, IEM GaugeCorr/Pass2 before; Stage IV storms are left out). Never the frozen final-test storms (FROZEN_FINAL.json, re-derived
here from its rule and its sha256), never within 3 days of a locked storm (PROTOCOL.md §2), never an existing catalogue storm.
Window: from 12 h before the first report (whole hour) to 6 h after the last, 24 h at least, 48 h at most.
Labels: the storm's placed roads inside its best 20 km box (coord exact or approx; town-only reports are skipped as the scorer skips them).
Column src_class: 'official' (NWS, NOAA Storm Events, news or town record, curated) or 'crowd' (SeeClickFix 311 or a MassDOT crash on a
wet road only): crowd sites are not hand-checked (docs/proto/events/README.md) and are reported apart. Use: docs/proto/events_open/PREREG_OPEN1.md.
"""
import csv, datetime as dt, hashlib, json, math, os, re, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
EV = os.path.join(ROOT, 'docs', 'proto', 'events')
CAT = os.path.join(ROOT, 'docs', 'proto', 'obs', 'catalog_open.json')
DATA = os.path.join(ROOT, 'proto', 'data')
PLAN = os.path.join(ROOT, 'proto', 'turing', 'plans', 'open_base_v1.json')
LOCKED = ('aug2015', 'aug2018', 'aug2020', 'jul2018', 'oct2016')
OFFICIAL = ('NWS LSR', 'NOAA Storm Events', 'news / town record', 'curated label')
SALT = 'mfw-events-final-2026-12-13'


def P(s): return dt.datetime.strptime(s, '%Y-%m-%dT%H:%MZ')


def frozen():
    F = json.load(open(os.path.join(EV, 'FROZEN_FINAL.json'))); L = F['storms']
    if hashlib.sha256(' '.join(L).encode()).hexdigest() != F.get('sha256_of_list'): raise SystemExit('FROZEN_FINAL.json list does not match its sha256')
    if not all(by_rule(s) for s in L): raise SystemExit('a frozen storm does not follow the rule')
    return set(L)


def by_rule(sid): return int(hashlib.sha256((SALT + sid).encode()).hexdigest()[:8], 16) % 3 == 0


def locked_t0():
    c = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'obs', 'catalog.json')))['events']
    return {e['id']: P(e['t0']) for e in c if e['id'] in LOCKED}


def existing_ids():
    out = set()
    for f in ('catalog.json', 'catalog_cold.json', 'catalog_d456.json'):
        p = os.path.join(ROOT, 'docs', 'proto', 'obs', f)
        if os.path.exists(p): out |= {e['id'] for e in json.load(open(p))['events']}
    return out


def select():
    F = frozen(); LT = locked_t0(); EX = existing_ids()
    S = list(csv.DictReader(open(os.path.join(EV, 'storms.csv'))))
    out = []
    for r in S:
        if r['tier'] not in ('A', 'B+') or not r['role'].startswith('new, available'): continue
        if r['id'] in F or r.get('final_test') == 'True': raise SystemExit(f"frozen storm marked available: {r['id']}")
        if by_rule(r['id']) and r['tier'] in ('A', 'B+'): raise SystemExit(f"{r['id']} matches the frozen rule but is not frozen")
        if not r['rain_grid'].startswith('MRMS'): continue
        a, b = P(r['start_utc']), P(r['end_utc'])
        if any(abs((a - t).total_seconds()) < 3 * 86400 or abs((b - t).total_seconds()) < 3 * 86400 for t in LT.values()):
            raise SystemExit(f"{r['id']} within 3 days of a locked storm")
        if r['id'] in EX: raise SystemExit(f"{r['id']} already in a catalogue")
        out.append(r)
    return out


def window(r):
    a, b = P(r['start_utc']), P(r['end_utc'])
    t0 = (a - dt.timedelta(hours=12)).replace(minute=0)
    h = max(24, min(48, math.ceil((b + dt.timedelta(hours=6) - t0).total_seconds() / 3600)))
    return t0, h


def labels(sid, sites):
    rows = []
    for k, s in enumerate(x for x in sites if x['storm'] == sid and x['in_best_box'] == '1' and x['coord_quality'] in ('exact', 'approx')):
        src = [v.strip() for v in s['sources'].split(';')]
        t = P(s['t_utc']) if s['t_utc'] else None
        rows.append(dict(id=f"{sid.upper()}-{k + 1:03d}", name=f"{s['road']}: flooded", road=s['road'], town=s['town'].title(), type='flooded',
                         time_local=(t - dt.timedelta(hours=4 if 4 <= t.month <= 10 else 5)).strftime('%Y-%m-%dT%H:%M') if t else '',
                         time_quality='report' if t else 'none', lon=s['lon'], lat=s['lat'], coord_quality=s['coord_quality'],
                         source_url=s['url'], quote=(s['quote'] or '')[:300], source=s['sources'],
                         src_class='official' if any(x in OFFICIAL for x in src) else 'crowd'))
    return rows


def make():
    S = select(); sites = list(csv.DictReader(open(os.path.join(EV, 'sites.csv')))); ev = []; tasks = []
    for r in S:
        L = labels(r['id'], sites)
        if not L: continue
        t0, h = window(r); box = [int(float(v)) for v in r['box_26986'].split()]
        f = f"proto/data/labels_{r['id']}_events.csv"
        with open(os.path.join(ROOT, f), 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(L[0])); w.writeheader(); w.writerows(L)
        n_off = sum(1 for x in L if x['src_class'] == 'official')
        ev.append(dict(id=r['id'], date_local=r['date_local'], t0=t0.strftime('%Y-%m-%dT%H:%MZ'), hours=h, box_26986=box, towns=r['towns'].title().split(),
                       tier=r['tier'], season=r['season'], rain_grid=r['rain_grid'], labels=f, n_labels=len(L), n_official=n_off,
                       first_report_utc=r['start_utc'], last_report_utc=r['end_utc']))
        tasks.append(dict(name=f"open1_{r['id']}_base", storm=r['id'], arm='base', role=f"open set ({r['tier']}, {r['season']})",
                          env=dict(BOX=','.join(str(v) for v in box), HOURS=str(h), STORM=r['id'])))
    json.dump(dict(about='Open storms from the District 3 event database, runnable by w9 (storm_cfg) and scored with proto/data/labels_<id>_events.csv. '
                         'Made by proto/events_import.py; use: docs/proto/events_open/PREREG_OPEN1.md. Never the frozen final-test or locked storms.',
                   made=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), events=ev), open(CAT, 'w'), indent=1)
    sys.path.insert(0, os.path.join(ROOT, 'proto', 'turing')); import inlets_plan as IP
    B = json.load(open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'inflow_v1.json')))
    plan = dict(id='open_base_v1', about='Baseline runs of the open event-database storms (deployed settings), docs/proto/events_open/PREREG_OPEN1.md',
                results_root='open_base_v1', dest='docs/proto/events_open/base_v1', common=dict(B['common']), tasks=tasks)
    IP.check(plan); json.dump(plan, open(PLAN, 'w'), indent=1)
    print(f"{len(ev)} storms, {sum(e['n_labels'] for e in ev)} labels ({sum(e['n_official'] for e in ev)} official); plan {len(tasks)} tasks")
    return ev


if __name__ == '__main__':
    if sys.argv[1:] == ['make']: make()
    elif sys.argv[1:] == ['check']: print(len(select()), 'open MRMS-era storms pass the guards')
    else: raise SystemExit(__doc__)
