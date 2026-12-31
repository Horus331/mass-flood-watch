#!/usr/bin/env python3
"""Third search for public drain layers (26 Dec 2026): EVERY public ArcGIS Online service whose extent is small and lies over District 3, whatever its title.
The first two searches asked by words; a layer called 'Export_Output_7' is missed that way. The catalogue is listed month by month so no list is cut short.
A service is kept when a layer's name or its fields speak of drains or pipes. Anonymous reads only; what asks for a token is left.
Writes docs/proto/drains/PIPE_DISCOVERY3.json (no owner names)."""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request, datetime, collections
from concurrent.futures import ThreadPoolExecutor
OUT = sys.argv[1]; BOX = (-72.25, 41.99, -71.20, 42.80); BB = ','.join(map(str, BOX)); T0 = time.time(); fails = collections.Counter()
errs = collections.Counter()
def get(url, **q):
    again = q.pop('again', 0); q.setdefault('f', 'json'); u = url + ('&' if '?' in url else '?') + urllib.parse.urlencode(q)
    for i in range(3):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'research-download'}), timeout=40))
            if isinstance(d, dict) and 'error' in d:
                m = str(d['error'].get('message'))[:90]; errs[m] += 1
                if 'sharing/rest/search' in url and i < 2: time.sleep(8 + 12 * i); continue          # the catalogue answers 400 when asked too fast
                fails[str(d['error'].get('code'))] += 1; return None
            return d
        except urllib.error.HTTPError as e: fails[e.code] += 1; return None
        except Exception: time.sleep(1 + i)
    fails['no answer'] += 1; return None
S = 'https://www.arcgis.com/sharing/rest/search'; items = {}
ms = lambda y, m: int(datetime.datetime(y + (m - 1) // 12, (m - 1) % 12 + 1, 1, tzinfo=datetime.timezone.utc).timestamp() * 1000)
def listing(a):
    typ, lo, hi = a; q = f'type:"{typ}" AND access:public AND created:[{lo:019d} TO {hi:019d}]'; d = get(S, q=q, bbox=BB, num=1)
    n = (d or {}).get('total', 0)
    if n > 1500 and hi - lo > 86400000: m = (lo + hi) // 2; listing((typ, lo, m)); listing((typ, m + 1, hi)); return
    start = 1; tot[typ] += n
    while 0 < start <= 9900:
        d = get(S, q=q, bbox=BB, num=100, start=start)
        if not d: break
        for r in d['results']:
            e = r.get('extent') or []
            if len(e) != 2 or not r.get('url'): continue
            w, h, cx, cy = e[1][0] - e[0][0], e[1][1] - e[0][1], (e[0][0] + e[1][0]) / 2, (e[0][1] + e[1][1]) / 2
            if w < 1.1 and h < .9 and BOX[0] - .1 < cx < BOX[2] + .15 and BOX[1] - .1 < cy < BOX[3] + .1: items[r['id']] = {k: r.get(k) for k in ('title', 'type', 'url', 'snippet', 'extent', 'accessInformation', 'licenseInfo')}
        start = d.get('nextStart', -1)
tot = collections.Counter(); jobs = [(t, ms(y, m), ms(y, m + 1) - 1) for t in ('Feature Service', 'Map Service', 'Vector Tile Service', 'Feature Collection', 'Shapefile', 'File Geodatabase', 'CAD Drawing', 'KML', 'GeoJson') for y in range(2012, 2027) for m in range(1, 13)]
with ThreadPoolExecutor(5) as ex: list(ex.map(listing, jobs))
print('catalogue rows', dict(tot), 'small and local', len(items), dict(fails), errs.most_common(5), round(time.time() - T0), flush=True)
WORD = re.compile(r'drain|storm|catch\s*_?basin|\bcb\b|outfall|manhole|\bd?mh\b|\bpipe|gravity|inlet|culvert|sewer|conduit|\bms4\b|utilit|infrastr', re.I)
FLD = re.compile(r'diam|pipe|invert|\binv_|rim_?el|upstream|downstr|catch.?b|outfall|manhole|material|drain|storm|sump|grate', re.I)
def look(a):
    i, it = a; u = re.sub(r'/\d+/?$', '', it['url'].replace('http://', 'https://')).rstrip('/')
    if it['type'] not in ('Feature Service', 'Map Service') or time.time() - T0 > 5000: return None
    d = get(u); out = []
    for l in ((d or {}).get('layers') or [])[:60]:
        if l.get('subLayerIds'): continue
        nm = l.get('name') or ''; g = l.get('geometryType') or ''
        if g and g not in ('esriGeometryPolyline', 'esriGeometryPoint') and not WORD.search(nm): continue
        m = get(f"{u}/{l['id']}")
        if not m: continue
        f = [x['name'] for x in m.get('fields') or []]; hit = [x for x in f if FLD.search(x)]
        if not (WORD.search(nm) or len(hit) >= 2 or WORD.search(it['title'] or '')): continue
        c = get(f"{u}/{l['id']}/query", where='1=1', returnCountOnly='true', geometry=BB, geometryType='esriGeometryEnvelope', inSR=4326, spatialRel='esriSpatialRelIntersects')
        x = get(f"{u}/{l['id']}/query", where='1=1', returnExtentOnly='true', outSR=4326) if c and c.get('count') else None
        out.append({'id': l['id'], 'name': nm, 'geom': (m.get('geometryType') or '')[12:], 'count': (c or {}).get('count'), 'extent': (x or {}).get('extent'), 'fields': f[:60], 'copyright': re.sub(r'\S+@\S+', '', m.get('copyrightText') or '')[:200]})
    return {'service': u, 'title': it['title'], 'extent': it['extent'], 'licence': re.sub(r'<[^>]+>', ' ', it.get('licenseInfo') or '')[:600], 'layers': out} if out else None
with ThreadPoolExecutor(16) as ex: res = [r for r in ex.map(look, items.items()) if r]
files = [dict(id=k, title=v['title'], type=v['type'], extent=v['extent']) for k, v in items.items() if v['type'] not in ('Feature Service', 'Map Service')]
json.dump({'made_utc': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'catalogue_rows': dict(tot), 'local_items': len(items), 'fails': {str(k): v for k, v in fails.items()}, 'services': res, 'files': files,
           'titles': sorted({v['title'] or '' for v in items.values()})}, open(OUT, 'w'), indent=0)
print('kept services', len(res), 'files', len(files), dict(fails), round(time.time() - T0))
from blank_contacts import blank      # e-mails and phone numbers in the services' own texts are blanked
_s = open(sys.argv[1]).read(); open(sys.argv[1], 'w').write(blank(_s))
