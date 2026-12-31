#!/usr/bin/env python3
"""Find public storm-drain layers for District 3 towns (25 Dec 2026). Anonymous reads only: a service that asks for a token or answers
401/403 is written down as closed and left alone. Runs in .github/workflows/pipes_public.yml (the sandbox cannot reach these hosts).
1. ArcGIS Online: every public feature/map service whose extent touches District 3 and whose text mentions drains or stormwater.
2. Named public servers of towns and their consultants: the services they list to anyone.
Writes docs/proto/drains/PIPE_DISCOVERY.json: service, layer, geometry, feature count inside District 3. Standard library only."""
import json, os, re, sys, time, urllib.parse, urllib.request, urllib.error
OUT = sys.argv[1] if len(sys.argv) > 1 else 'docs/proto/drains/PIPE_DISCOVERY.json'
BOX = (-72.25, 41.99, -71.20, 42.75)
WORDS = ['drain', 'drainage', 'stormwater', '"storm water"', '"storm drain"', '"storm sewer"', '"catch basin"', '"catch basins"', 'catchbasin', 'catchbasins',
         'outfall', 'outfalls', 'MS4', 'culvert', 'culverts', 'DPW', 'utilities', 'IDDE']
SERVERS = ['https://hostingdata2.tighebond.com/arcgis/rest/services', 'https://hostingdata3.tighebond.com/arcgis/rest/services',
           'https://hostingdata.tighebond.com/arcgis/rest/services', 'https://gis.worcesterma.gov/worcags/rest/services',
           'https://maps.natickma.org/server/rest/services', 'https://maps.framinghamma.gov/server/rest/services']
KEEP = re.compile(r'drain|storm|catch\s*_?basin|\bcb\b|outfall|manhole|\bpipe|gravity\s*_?main|inlet|culvert', re.I)
NOT = re.compile(r'sewer\s*manhole|water\s*main|hydrant', re.I)
closed = []

def get(url, **q):
    q.setdefault('f', 'json'); u = url + ('&' if '?' in url else '?') + urllib.parse.urlencode(q); err = None
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-download'}), timeout=45) as r: d = json.load(r)
            if isinstance(d, dict) and 'error' in d:
                e = d['error']; closed.append([url, e.get('code'), str(e.get('message'))[:90]]); return None
            return d
        except urllib.error.HTTPError as e:
            closed.append([url, e.code, e.reason]); return None
        except Exception as e: err = e; time.sleep(2 * (i + 1))
    closed.append([url, 'no answer', repr(err)[:90]]); return None

def agol():
    seen = {}
    for w in WORDS:
        for typ in ('Feature Service', 'Map Service', 'Web Map', 'Web Mapping Application', 'Web Experience'):
            start = 1
            while start > 0 and start < 1500:
                d = get('https://www.arcgis.com/sharing/rest/search', q=f'{w} type:"{typ}"', bbox=','.join(map(str, BOX)), num=100, start=start)
                if not d: break
                for r in d['results']:
                    e = r.get('extent') or []
                    if len(e) == 2 and (e[1][0] - e[0][0] > 1.2 or e[1][1] - e[0][1] > 1.0): continue      # state or national layer
                    seen[r['id']] = {k: r.get(k) for k in ('id', 'title', 'type', 'url', 'snippet', 'extent', 'accessInformation', 'licenseInfo', 'modified')}
                start = d.get('nextStart', -1); time.sleep(0.2)
    return seen

def layers(svc):
    d = get(svc)
    if not d: return []
    out = []
    for l in d.get('layers', []):
        nm = l.get('name', '')
        if not (KEEP.search(nm) or KEEP.search(svc.split('/services/')[-1])) or NOT.search(nm) or l.get('type') == 'Group Layer': continue
        m = get(f"{svc}/{l['id']}")
        if not m or 'Query' not in (m.get('capabilities') or 'Query'): continue
        if m.get('geometryType') not in ('esriGeometryPolyline', 'esriGeometryPoint'): continue
        c = get(f"{svc}/{l['id']}/query", where='1=1', returnCountOnly='true', geometry=','.join(map(str, BOX)), geometryType='esriGeometryEnvelope', inSR=4326,
                spatialRel='esriSpatialRelIntersects')
        x = get(f"{svc}/{l['id']}/query", where='1=1', returnExtentOnly='true', outSR=4326) if c and c.get('count') else None
        out.append({'id': l['id'], 'name': nm, 'geom': m['geometryType'][12:], 'count': (c or {}).get('count'), 'extent': (x or {}).get('extent'),
                    'fields': [f['name'] for f in m.get('fields') or []][:60], 'copyright': m.get('copyrightText', '')})
        time.sleep(0.1)
    return out

def walk(root, folder=''):
    d = get(root + ('/' + folder if folder else ''))
    if not d: return []
    s = [(f"{root}/{x['name']}/{x['type']}") for x in d.get('services', []) if x['type'] in ('MapServer', 'FeatureServer')]
    for f in (d.get('folders') or []) if not folder else []: s += walk(root, f)
    return s

items = {} if 'servers' in sys.argv else agol(); print('ArcGIS Online items', len(items), flush=True)
svcs = {}
for it in items.values():
    if it['type'] in ('Feature Service', 'Map Service') and it.get('url'): svcs[it['url'].rstrip('/')] = it['title']
lists = {}
for r in SERVERS:
    s = walk(r); lists[r] = s; print(r, len(s), flush=True)
    for u in s:
        if KEEP.search(u) or 'MillburyMA' in u or 'ViewPoint' in u or 'tighebond' not in r: svcs.setdefault(re.sub(r'/services/.*?/services/', '/services/', u), u.split('/')[-2])
from concurrent.futures import ThreadPoolExecutor
def one(x):
    u = re.sub(r'/\d+$', '', x[0]); L = layers(u); return {'service': u, 'title': x[1], 'layers': L} if L else None
if 'servers' not in sys.argv: svcs = {u: t for u, t in svcs.items() if any(o in u for o in ('arcgis.com', '/arcgis/', '/server/'))}
with ThreadPoolExecutor(8) as ex: res = [r for r in ex.map(one, sorted(svcs.items())) if r]
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump({'made_utc': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'services': res, 'maps': [v for v in items.values() if v['type'].startswith('Web')],
           'server_lists': lists, 'closed': closed}, open(OUT, 'w'), indent=0)
print('services with drain layers', len(res), 'closed', len(closed))
