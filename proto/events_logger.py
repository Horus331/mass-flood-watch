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
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from massdot_parse import parse, selftest     # EVENTS_FEED1: one parser for the logger and live_feeds


if sys.argv[1:] == ['selftest']: selftest(); raise SystemExit
r = requests.get(URL, timeout=60); r.raise_for_status()
now = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'); os.makedirs(OUT, exist_ok=True)
try: items = parse(r.content)
except ET.ParseError: items = []; open(f'{OUT}/last_raw.txt', 'w').write(r.text[:200000])
# keep the raw feed whenever its size changes (EVENTS_FEED1), so a parser fault can be checked against what the feed sent
lp = f'{OUT}/last_poll.txt'; prev = open(lp).read() if os.path.exists(lp) else ''
RAW = f'{OUT}/raw'
if f'bytes={len(r.content)}' not in prev or not os.path.isdir(RAW) or not os.listdir(RAW):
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
