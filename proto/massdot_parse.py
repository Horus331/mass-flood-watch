"""Shared MassDOT roadway-events feed parser (EVENTS_FEED1, 25 Dec 2026), used by proto/events_logger.py and proto/live_feeds.py.

The feed wraps its events in one element; taking each child of the root as one event gave one flattened row per poll (the last event, with
fields of earlier ones where it lacked a tag). Here each element holding an EventId child is one event; the old root-children rule is kept
only as a fallback when no EventId is found.
    python proto/massdot_parse.py selftest
"""
import sys
import xml.etree.ElementTree as ET


def tag(e): return e.tag.split('}')[-1]


def flat(e):
    d = {}
    for c in e.iter():
        if c is e: continue
        if c.text and c.text.strip() and len(list(c)) == 0: d[tag(c)] = c.text.strip()
    return d


def parse(content):
    """XML bytes -> list of flat event dicts."""
    root = ET.fromstring(content)
    ev = [e for e in root.iter() if any(tag(c) == 'EventId' for c in e)]
    return [flat(e) for e in ev] if ev else [flat(e) for e in root if len(list(e))]


def selftest():
    one = '<Event><EventId>%s</EventId><RoadwayName>%s</RoadwayName>%s</Event>'
    ll = '<PrimaryLatitude>%s</PrimaryLatitude><PrimaryLongitude>%s</PrimaryLongitude>'
    wrapped = '<Root><Events>' + one % (1, 'A St', '<Direction>NB</Direction>' + ll % (42.1, -71.1)) + one % (2, 'B St', '') + one % (3, 'C St', ll % (42.3, -71.3)) + '</Events></Root>'
    it = parse(wrapped.encode()); assert [x['EventId'] for x in it] == ['1', '2', '3'], it            # all events, not the last only
    assert 'Direction' not in it[1] and 'PrimaryLatitude' not in it[1] and it[0]['Direction'] == 'NB'  # no fields mixed between events
    assert it[2]['PrimaryLatitude'] == '42.3'
    flatx = '<Root>' + one % (7, 'X Rd', '') + one % (8, 'Y Rd', '') + '</Root>'
    assert [x['EventId'] for x in parse(flatx.encode())] == ['7', '8']                                 # unwrapped feed
    assert parse(b'<Root></Root>') == [] and parse(b'<Root><Events/></Root>') == []                    # empty feed
    ns = '<R xmlns="urn:x"><E><EventId>5</EventId><RoadwayName>Z</RoadwayName></E></R>'
    assert parse(ns.encode())[0]['EventId'] == '5'                                                      # namespaced tags
    print('massdot_parse selftest ok')


if __name__ == '__main__' and sys.argv[1:] == ['selftest']: selftest()
