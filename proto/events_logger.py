"""Record MassDOT's public roadway-events feed (http://events.massdot.evbg.net/) so every closure gets a timestamped history.
Runs every 15 min from .github/workflows/events_log.yml; appends new/changed events to docs/proto/obs/massdot_events/YYYY-MM.jsonl.

EVENTS_FEED1 (25 Dec 2026): until this date the parser took each direct child of the root as one event and flattened it, so when the feed
wraps its events in one element every poll logged ONE row (the last event; fields of earlier events could leak into it where the last one
lacked a tag). Polls logged items=1 while the bytes moved in steps of about 1,160 (1 to 7 events). Now each element that holds an EventId
child is one event (old behaviour only if no EventId is found), and the raw XML of every poll whose size changed is kept in raw/.
    python proto/events_logger.py selftest"""
import os, sys, json, hashlib, datetime as dt, requests, xml.etree.ElementTree as ET
URL = os.environ.get('EVENTS_URL', 'http://events.massdot.evbg.net/')
OUT = 'docs/proto/obs/massdot_events'
def flat(e):
    d = {}
    for c in e.iter():
        if c is e: continue
        if c.text and c.text.strip() and len(list(c)) == 0: d[c.tag.split('}')[-1]] = c.text.strip()
    return d
def tag(e): return e.tag.split('}')[-1]


def parse(content):
    """XML bytes -> list of flat event dicts (one per element holding an EventId child; old root-children rule as fallback)."""
    root = ET.fromstring(content)
    ev = [e for e in root.iter() if any(tag(c) == 'EventId' for c in e)]
    return [flat(e) for e in ev] if ev else [flat(e) for e in root if len(list(e))]


def selftest():
    one = '<Event><EventId>%s</EventId><RoadwayName>%s</RoadwayName>%s</Event>'
    wrapped = '<Root><Events>' + one % (1, 'A St', '<Direction>NB</Direction>') + one % (2, 'B St', '') + one % (3, 'C St', '') + '</Events></Root>'
    it = parse(wrapped.encode()); assert [x['EventId'] for x in it] == ['1', '2', '3'], it            # (a) all events, not the last only
    assert 'Direction' not in it[1] and it[0]['Direction'] == 'NB'                                      # (b) no fields mixed between events
    flatx = '<Root>' + one % (7, 'X Rd', '') + one % (8, 'Y Rd', '') + '</Root>'
    assert [x['EventId'] for x in parse(flatx.encode())] == ['7', '8']                                 # (c) unwrapped feed still works
    assert parse(b'<Root></Root>') == [] and parse(b'<Root><Events/></Root>') == []                    # (d) empty feed: 0 items, no crash
    ns = '<R xmlns="urn:x"><E><EventId>5</EventId><RoadwayName>Z</RoadwayName></E></R>'
    assert parse(ns.encode())[0]['EventId'] == '5'                                                      # namespaced tags
    print('events_logger selftest ok')


if sys.argv[1:] == ['selftest']: selftest(); raise SystemExit
r = requests.get(URL, timeout=60); r.raise_for_status()
now = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'); os.makedirs(OUT, exist_ok=True)
try: items = parse(r.content)
except ET.ParseError: items = []; open(f'{OUT}/last_raw.txt', 'w').write(r.text[:200000])
# keep the raw feed whenever its size changes (EVENTS_FEED1), so a parser fault can be checked against what the feed sent
lp = f'{OUT}/last_poll.txt'; prev = open(lp).read() if os.path.exists(lp) else ''
if f'bytes={len(r.content)}' not in prev:
    os.makedirs(f'{OUT}/raw', exist_ok=True); open(f'{OUT}/raw/{now.replace(":", "")}.xml', 'wb').write(r.content)
seen_p = f'{OUT}/seen.json'; seen = json.load(open(seen_p)) if os.path.exists(seen_p) else {}
new = 0
with open(f'{OUT}/{now[:7]}.jsonl', 'a') as f:
    for it in items:
        h = hashlib.sha1(json.dumps(it, sort_keys=True).encode()).hexdigest()
        if h in seen: continue
        seen[h] = now; f.write(json.dumps(dict(logged=now, **it)) + '\n'); new += 1
json.dump(seen, open(seen_p, 'w'))
open(f'{OUT}/last_poll.txt', 'w').write(f'{now} items={len(items)} new={new} bytes={len(r.content)}\n')
print(now, 'items', len(items), 'new', new)
