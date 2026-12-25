#!/usr/bin/env python3
"""Second, deeper search for public drain layers in District 3 (25 Dec 2026). Anonymous reads only; anything that asks for a token or refuses is written down
as closed and left alone. Runs in .github/workflows/pipes_public.yml (mode deep).
1. Every layer inside the public web maps and apps over the district (the first search looked at services by name, not at what maps contain).
2. Services found by town name, with no limit on their stated extent, and everything public in the towns' own ArcGIS organisations.
3. The other public servers those layers sit on: what they list to anyone.
Writes docs/proto/drains/PIPE_DISCOVERY2.json: drain-like layers with counts inside the district, and who owns the item."""
import json, os, re, sys, time, urllib.parse, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
OUT = sys.argv[1]; BOX = '-72.25,41.99,-71.20,42.75'; T0 = time.time()
TOWNS = 'Natick,Shrewsbury,Sudbury,Oxford,Franklin,Auburn,Uxbridge,Milford,Hopkinton,Charlton,Grafton,Westminster,Harvard,Wayland,Northbridge,Sutton,Groton,Spencer,Holliston,Lancaster,Leicester,Ashburnham,Southbridge,Medway,Dudley,Hubbardston,Townsend,Rutland,Douglas,Upton,North Brookfield,Bolton,Stow,Maynard,Blackstone,Shirley,Boxborough,Sterling,Ashby,Ayer,Oakham,Dunstable,Sherborn,Berlin,Brookfield,Holden,Boylston,Paxton,Lunenburg,Millville,East Brookfield,Bellingham,Princeton,Acton,West Boylston,Clinton,Hopedale,Devens,Medfield,Millbury'.split(',')
KEEP = re.compile(r'drain|storm|catch\s*_?basin|\bcb\b|outfall|manhole|\bmh\b|\bdmh\b|\bpipe|gravity|inlet|culvert|\bsw[A-Z_]|ms4|conduit', re.I)
NOT = re.compile(r'hydrant|water\s*main|watershed|sewer\s*manhole|\bgas\b|drainage\s*(area|basin)', re.I)
closed = []
def get(url, **q):
    q.setdefault('f', 'json'); u = url + ('&' if '?' in url else '?') + urllib.parse.urlencode(q)
    for i in range(2):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-download'}), timeout=30))
            if isinstance(d, dict) and 'error' in d: closed.append([url[:200], d['error'].get('code'), str(d['error'].get('message'))[:80]]); return None
            return d
        except urllib.error.HTTPError as e: closed.append([url[:200], e.code, str(e.reason)[:60]]); return None
        except Exception as e: err = e; time.sleep(1)
    closed.append([url[:200], 'no answer', repr(err)[:80]]); return None
S = 'https://www.arcgis.com/sharing/rest/'
def search(q, n=300):
    out, start = [], 1
    while 0 < start < n:
        d = get(S + 'search', q=q, num=100, start=start)
        if not d: break
        out += d['results']; start = d.get('nextStart', -1)
    return out
items = {}
first = json.load(open('docs/proto/drains/PIPE_DISCOVERY.json'))
for m in first['maps']: items[m['id']] = {'title': m['title'], 'type': m['type'], 'url': m.get('url'), 'owner': None}
def add(rs):
    for r in rs: items[r['id']] = {k: r.get(k) for k in ('title', 'type', 'url', 'owner', 'snippet', 'orgId')}
qs = []
for t in TOWNS:
    for w in ('drain', 'drainage', 'stormwater', 'storm', 'sewer', 'utilities', 'infrastructure', 'MS4', 'DPW', '"catch basin"', 'engineering'):
        qs.append(f'"{t}" AND {w} AND (MA OR Mass OR Massachusetts OR Town OR tags:MA) AND (type:"Feature Service" OR type:"Map Service" OR type:"Web Map" OR type:"Web Mapping Application" OR type:"Web Experience" OR type:"Vector Tile Service" OR type:"File Geodatabase" OR type:"Shapefile" OR type:"Layer Package" OR type:"PDF" OR type:"CSV")')
with ThreadPoolExecutor(8) as ex:
    for rs in ex.map(lambda q: search(q, 200), qs): add(rs)
print('items by town name', len(items), round(time.time() - T0), flush=True)
# organisations that call themselves the town of ...
orgs = {}
def org(t):
    o = []
    for q in (f'"Town of {t}"', f'{t} MA', f'{t}MA'):
        d = get(S + 'portals', q=q, num=20) or {}
        o += [(x['id'], x.get('name')) for x in d.get('results', []) if t.lower() in (x.get('name') or '').lower()]
    return o
with ThreadPoolExecutor(8) as ex:
    for o in ex.map(org, TOWNS): orgs.update(dict(o))
with ThreadPoolExecutor(8) as ex:
    for rs in ex.map(lambda o: search(f'orgid:{o} AND (type:"Feature Service" OR type:"Map Service" OR type:"Web Map")', 600), list(orgs)): add(rs)
print('organisations', len(orgs), 'items', len(items), round(time.time() - T0), flush=True)
# layers named inside web maps and apps
URL = re.compile(r'https?://[^\s"\'\\<>]+?/(?:FeatureServer|MapServer)', re.I)
def inside(i):
    if items[i]['type'] not in ('Web Map', 'Web Mapping Application', 'Web Experience'): return i, [], []
    d = get(S + f'content/items/{i}/data'); s = json.dumps(d) if d else ''
    return i, sorted(set(URL.findall(s))), sorted(set(re.findall(r'"(?:itemId|webmap)": ?"([0-9a-f]{32})"', s)))
svc, more, todo = {}, set(), [i for i in items]
for turn in range(2):
    with ThreadPoolExecutor(10) as ex:
        for i, us, ids in ex.map(inside, todo):
            for u in us: svc.setdefault(u.replace('http://', 'https://'), items[i]['title'])
            more |= set(ids) - set(items)
    todo = list(more)[:600]; more = set()
    with ThreadPoolExecutor(8) as ex:
        for r in ex.map(lambda i: get(S + f'content/items/{i}'), todo):
            if r and r.get('id'): items[r['id']] = {k: r.get(k) for k in ('title', 'type', 'url', 'owner', 'snippet')}
    todo = [i for i in todo if i in items]
for i, m in items.items():
    if m['type'] in ('Feature Service', 'Map Service') and m.get('url'): svc.setdefault(re.sub(r'/\d+/?$', '', m['url']).replace('http://', 'https://').rstrip('/'), m['title'])
print('services', len(svc), round(time.time() - T0), flush=True)
# other servers: list their folders
roots = sorted({re.match(r'(https?://.*?/rest/services)', u)[1] for u in svc if re.match(r'(https?://.*?/rest/services)', u) and '.arcgis.com' not in u and 'arcgisonline' not in u})
SKIP = re.compile(r'usgs|noaa|fema|epa\.gov|census|esri\.com|usda|nps\.gov|fws|gov/arcgis.*rest/services/?$^', re.I)
lists = {}
def walk(root, folder=''):
    d = get(root + ('/' + folder if folder else ''))
    if not d: return []
    s = [f"{root}/{x['name']}/{x['type']}" for x in d.get('services', []) if x['type'] in ('MapServer', 'FeatureServer')]
    for f in (d.get('folders') or [])[:80] if not folder else []: s += walk(root, f)
    return s
with ThreadPoolExecutor(10) as ex:
    for r, s in zip(roots, ex.map(lambda r: [] if SKIP.search(r) else walk(r), roots)): lists[r] = s
for r, s in lists.items():
    for u in s:
        if KEEP.search(u.split('/services/')[-1]) or any(t.replace(' ', '').lower() in u.lower() for t in TOWNS): svc.setdefault(u, 'listed on server')
done = {s['service'] for s in first['services']}
print('roots', len(roots), 'services', len(svc), round(time.time() - T0), flush=True)
def safe(u):
    try: return layers(u)
    except Exception as e: closed.append([u, 'error', repr(e)[:80]]); return None
def layers(u):
    if u in done or time.time() - T0 > 1200 or 'arcgisonline' in u: return None
    d = get(u); out = []
    if not d: return None
    for l in d.get('layers', []):
        nm = l.get('name') or ''
        if l.get('subLayerIds') or NOT.search(nm) or not (KEEP.search(nm) or KEEP.search(u.split('/services/')[-1])): continue
        m = get(f"{u}/{l['id']}")
        if not m or m.get('geometryType') not in ('esriGeometryPolyline', 'esriGeometryPoint'): continue
        c = get(f"{u}/{l['id']}/query", where='1=1', returnCountOnly='true', geometry=BOX, geometryType='esriGeometryEnvelope', inSR=4326, spatialRel='esriSpatialRelIntersects')
        if not c or not c.get('count'): continue
        x = get(f"{u}/{l['id']}/query", where='1=1', returnExtentOnly='true', outSR=4326, geometry=BOX, geometryType='esriGeometryEnvelope', inSR=4326)
        out.append({'id': l['id'], 'name': nm, 'geom': m['geometryType'][12:], 'count': c['count'], 'extent': (x or {}).get('extent'), 'fields': [f['name'] for f in m.get('fields') or []][:50], 'copyright': m.get('copyrightText', '')})
    return {'service': u, 'title': svc[u], 'layers': out} if out else None
with ThreadPoolExecutor(12) as ex: res = [r for r in ex.map(safe, sorted(svc)) if r]
files = [dict(v, id=k) for k, v in items.items() if v['type'] in ('File Geodatabase', 'Shapefile', 'Layer Package', 'PDF', 'CSV', 'Vector Tile Service')]
json.dump({'made_utc': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'orgs': orgs, 'services': res, 'files': files, 'servers': {r: len(s) for r, s in lists.items()}, 'server_lists': {r: s for r, s in lists.items() if len(s) < 400}, 'closed': closed[:800]}, open(OUT, 'w'), indent=0)
print('drain services', len(res), 'files', len(files), 'closed', len(closed), round(time.time() - T0))
