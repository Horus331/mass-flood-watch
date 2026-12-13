"""Pull MassDOT Road Inventory curb, shoulder and width fields for District 3 (BACKLOG "Curbs at 1 m"; DATA_IDEAS item 29).
Run on GitHub Actions (.github/workflows/curbs_pull.yml); public data, read only.

    python proto/curbs_pull.py discover    -> docs/proto/curbs/services.json (Road Inventory layers and their fields)
    python proto/curbs_pull.py pull        -> docs/proto/curbs/road_inventory_d3.json.gz (curb fields + simplified lines, EPSG:26986)
"""
import gzip, json, os, re, sys, time
import requests
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'docs', 'proto', 'curbs')
HOSTS = ['https://gis.massdot.state.ma.us/arcgis/rest/services', 'https://gisstg.massdot.state.ma.us/arcgis/rest/services']
D3 = (128000, 856000, 206000, 946000)        # District 3 extent, EPSG:26986 (docs/network/crossings_d1.json)
WANT = re.compile(r'curb|shld|shoulder|surface_wd|surf_wd|med_type|street|rt_number|city|town|f_class|route', re.I)


def get(url, params=None, tries=4):
    for k in range(tries):
        try:
            r = requests.get(url, params=dict(params or {}, f='json'), timeout=60)
            if r.status_code == 200:
                j = r.json()
                if 'error' not in j: return j
                print('  arcgis error', str(j['error'])[:200], url[:120])
            else: print('  http', r.status_code, url[:120])
        except Exception as e: print('  err', repr(e)[:120], url[:120])
        time.sleep(3 * (k + 1))
    return None


KNOWN = ['https://gis.massdot.state.ma.us/arcgis/rest/services/Roads/RoadInventory/MapServer/0',      # used by tools/road_attrs.py (8 Nov 2026)
         'https://arcgisserver.digital.mass.gov/arcgisserver/rest/services/AGOL/MassDOT_Roads/MapServer/0']


def discover():
    """The Road Inventory layer that tools/road_attrs.py already reads first (one request each, short timeouts); the slow walk of every
    folder on the MassDOT host only if none of them has a curb field (the first run spent its whole hour on that walk)."""
    found = []
    for u in KNOWN:
        lj = get(u, tries=2)
        flds = [x['name'] for x in (lj or {}).get('fields', []) or []]
        curb = [x for x in flds if re.search('curb', x, re.I)]
        found.append(dict(url=u, name=(lj or {}).get('name'), geom=(lj or {}).get('geometryType'), n_fields=len(flds), curb_fields=curb, fields=flds))
        print(('CURB ' if curb else '     ') + u, (lj or {}).get('name'), curb, len(flds), 'fields')
        if curb: break
    if not any(x['curb_fields'] for x in found):
        for h in HOSTS[:1]:
            root = get(h, tries=2)
            if not root: continue
            for f in [''] + root.get('folders', []):
                j = get(f'{h}/{f}' if f else h, tries=2)
                for s in (j or {}).get('services', []):
                    if not re.search(r'road|invent|street', s['name'], re.I): continue
                    u = f"{h}/{s['name']}/{s['type']}"; m = get(u, tries=2)
                    for L in (m or {}).get('layers', []):
                        lj = get(f"{u}/{L['id']}", tries=2)
                        flds = [x['name'] for x in (lj or {}).get('fields', []) or []]
                        curb = [x for x in flds if re.search('curb', x, re.I)]
                        found.append(dict(url=f"{u}/{L['id']}", name=L.get('name'), geom=(lj or {}).get('geometryType'), n_fields=len(flds),
                                          curb_fields=curb, fields=flds))
                        print(('CURB ' if curb else '     ') + f"{u}/{L['id']}", L.get('name'), curb)
    os.makedirs(OUT, exist_ok=True); json.dump(dict(made=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), layers=found), open(f'{OUT}/services.json', 'w'), indent=1)
    return found


def pull():
    S = json.load(open(f'{OUT}/services.json'))['layers']
    L = [x for x in S if x['curb_fields'] and 'polyline' in (x['geom'] or '').lower()]
    if not L: raise SystemExit('no polyline layer with a curb field in services.json')
    L.sort(key=lambda x: ('gisstg' in x['url'], -x['n_fields'])); lay = L[0]; print('layer', lay['url'], lay['name'])
    fields = [f for f in lay['fields'] if WANT.search(f)]
    base = dict(where='1=1', geometry=','.join(map(str, D3)), geometryType='esriGeometryEnvelope', inSR='26986', spatialRel='esriSpatialRelIntersects',
                outFields=','.join(fields), outSR='26986', returnGeometry='true', maxAllowableOffset='2', geometryPrecision='1')
    ids = get(lay['url'] + '/query', dict(base, returnIdsOnly='true'))['objectIds'] or []; ids.sort(); print('features', len(ids))
    feats = []
    for k in range(0, len(ids), 500):
        j = get(lay['url'] + '/query', dict(base, objectIds=','.join(map(str, ids[k:k + 500])), where=''))
        if j is None: raise SystemExit(f'query failed at {k}')
        for f in j['features']:
            g = f.get('geometry') or {}
            feats.append(dict(a=f['attributes'], p=g.get('paths')))
        print(' ', k + len(j['features']), flush=True)
    os.makedirs(OUT, exist_ok=True)
    with gzip.open(f'{OUT}/road_inventory_d3.json.gz', 'wt') as fh:
        json.dump(dict(layer=lay['url'], name=lay['name'], fields=fields, crs='EPSG:26986', bbox=D3, simplified_m=2,
                       made=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), features=feats), fh)
    cf = lay['curb_fields'][0]; from collections import Counter
    c = Counter(str(f['a'].get(cf)) for f in feats); print('curb values', cf, c.most_common())
    json.dump(dict(layer=lay['url'], curb_field=cf, n=len(feats), curb_counts=dict(c)), open(f'{OUT}/summary.json', 'w'), indent=1)


if __name__ == '__main__':
    {'discover': discover, 'pull': pull}[sys.argv[1]]()
