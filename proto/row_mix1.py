"""ROW_MIX1 (docs/proto/prospective/dec2026_24/PREREG.md Op note 95): MassDOT rows logged before the parser fix (25 Dec 07:56Z) can
carry another event's place.  Such a row counts as located only if its EventId has one place in the whole MassDOT log, or its point lies
within 150 m of a road segment whose name matches its RoadwayName; otherwise its cq becomes 'road_only' (listed by the scorer, not
counted).  Also counts the polls in the window, up to the fix, that dropped events (docs/proto/obs/massdot_events/EVENTS_FEED1_loss.json).

    python proto/row_mix1.py apply --reports <collect csv> --labels <labels csv> --out <csv> --t0 <UTC> --t1 <UTC>
    python proto/row_mix1.py selftest
"""
import argparse, csv, glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
LOG = os.path.join(ROOT, 'docs', 'proto', 'obs', 'massdot_events')
FIX = '2026-12-25T07:56:00Z'; NEAR_M = 150.0


def norm(name):
    """('I', 90) / ('R', 9) for numbered roads (RT-9, MA-9, US-20, Route 20, I-90 EB), else the upper-case words."""
    t = (name or '').upper().strip()
    m = re.match(r'^(I|INTERSTATE)[\s\-]*(\d+)', t)
    if m: return ('I', int(m.group(2)))
    m = re.match(r'^(RT|RTE|ROUTE|US|US ROUTE|MA|SR)[\s\-]*(\d+)', t)
    if m: return ('R', int(m.group(2)))
    return re.sub(r'[^A-Z0-9 ]', '', t).strip() or None


def places_by_event(rows):
    """EventId -> set of (lat, lon) rounded to 5 decimals over every logged copy; and (EventId, place) -> first logged time."""
    P, first = {}, {}
    for e in rows:
        k = e.get('EventId')
        try: q = (round(float(e['PrimaryLatitude']), 5), round(float(e['PrimaryLongitude']), 5))
        except Exception: q = None
        P.setdefault(k, set()).add(q)
        if q is not None and (k, q) not in first: first[(k, q)] = e.get('logged', '')
    return P, first


def load_log():
    R = []
    for p in sorted(glob.glob(os.path.join(LOG, '20*.jsonl'))):
        for line in open(p):
            try: R.append(json.loads(line))
            except Exception: pass
    return R


def decide(row, eid, P, first, names_near):
    """'source' (kept) or 'road_only'. names_near: normalised names of road segments within NEAR_M of the row's point."""
    q = (round(float(row['lat']), 5), round(float(row['lon']), 5))
    t = first.get((eid, q), '')
    if not t or t >= FIX: return 'source', 'logged after the fix' if t else 'copy not found in the log'
    if len({x for x in P.get(eid, set()) if x is not None}) <= 1: return 'source', 'one place'
    if norm(row.get('road')) is not None and norm(row.get('road')) in names_near: return 'source', 'road name within 150 m'
    return 'road_only', f"{len(P.get(eid, ()))} places, no matching road within 150 m"


def apply(a):
    import forward_score as F
    lab = {r['id']: r for r in csv.DictReader(open(a.labels))}
    P, first = places_by_event(load_log())
    names = {}
    for r in csv.DictReader(open(F.FEAT)): names[int(r['segment'])] = norm(r['road'])
    net = F.Net(); tr = F.ll2xy(); rows = list(csv.DictReader(open(a.reports))); moved = []; why = {}
    for r in rows:
        if r['source'] != 'massdot': continue
        m = re.search(r'EventId=([0-9]+)', lab.get(r['id'], {}).get('source_url', ''))
        if not m: why[r['id']] = 'no EventId'; continue
        x, y = tr.transform(float(r['lon']), float(r['lat'])); near = {names.get(i) for i in net.near(x, y, NEAR_M)}
        cq, w = decide(r, m.group(1), P, first, near); why[r['id']] = w
        if cq == 'road_only': r['cq'] = 'road_only'; moved.append(r['id'])
    with open(a.out, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()) if rows else ['source']); w.writeheader(); w.writerows(rows)
    L = json.load(open(os.path.join(LOG, 'EVENTS_FEED1_loss.json'))) if os.path.exists(os.path.join(LOG, 'EVENTS_FEED1_loss.json')) else None
    rep = dict(rule='ROW_MIX1', massdot_rows=sum(r['source'] == 'massdot' for r in rows), moved_to_road_only=len(moved), moved=moved, why=why,
               poll_loss=(L or {}).get('dec2026_24 (to fix)'))
    json.dump(rep, open(a.out.replace('.csv', '_rowmix1.json'), 'w'), indent=1)
    print('ROW_MIX1:', rep['massdot_rows'], 'MassDOT rows,', len(moved), 'moved to road only ->', a.out)


def selftest():
    log = [dict(EventId='A', PrimaryLatitude='42.1', PrimaryLongitude='-71.1', logged='2026-12-19T00:00:00Z'),
           dict(EventId='A', PrimaryLatitude='42.2', PrimaryLongitude='-71.2', logged='2026-12-19T01:00:00Z'),
           dict(EventId='B', PrimaryLatitude='42.3', PrimaryLongitude='-71.3', logged='2026-12-19T00:00:00Z'),
           dict(EventId='C', PrimaryLatitude='42.4', PrimaryLongitude='-71.4', logged='2026-12-26T00:00:00Z'),
           dict(EventId='C', PrimaryLatitude='42.5', PrimaryLongitude='-71.5', logged='2026-12-26T01:00:00Z')]
    P, first = places_by_event(log)
    assert decide(dict(lat='42.1', lon='-71.1', road='I-90'), 'A', P, first, set())[0] == 'road_only'
    assert decide(dict(lat='42.1', lon='-71.1', road='I-90 EB'), 'A', P, first, {('I', 90)})[0] == 'source'
    assert decide(dict(lat='42.3', lon='-71.3', road='RT-9'), 'B', P, first, set())[0] == 'source'
    assert decide(dict(lat='42.4', lon='-71.4', road='RT-9'), 'C', P, first, set())[0] == 'source'      # logged after the fix
    assert norm('RT-140') == norm('Route 140') == ('R', 140) and norm('US-20') == ('R', 20) and norm('I-495') == ('I', 495)
    print('selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd'); ap.add_argument('--reports'); ap.add_argument('--labels'); ap.add_argument('--out')
    ap.add_argument('--t0'); ap.add_argument('--t1'); a = ap.parse_args()
    apply(a) if a.cmd == 'apply' else selftest()
