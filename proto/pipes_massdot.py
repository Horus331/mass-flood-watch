#!/usr/bin/env python3
"""MassDOT's own storm drains on state roads in District 3 (25 Dec 2026): Stormwater asset service, public domain per its GeoDOT items. Anonymous queries.
Writes data/drainage/massdot_roads/<id>_<name>.geojson and provenance.json. Runs in pipes_public.yml (mode massdot)."""
import json, os, re, sys, time, urllib.parse, urllib.request
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SV = 'https://gis.massdot.state.ma.us/arcgis/rest/services/Assets/Stormwater/FeatureServer'
DROP = re.compile(r'creat|edit|user|inspector|crew|comment|remark|note|photo|globalid', re.I)
def get(u, **q):
    q.setdefault('f', 'json')
    for i in range(3):
        try:
            d = json.load(urllib.request.urlopen(urllib.request.Request(u, data=urllib.parse.urlencode(q).encode(), headers={'User-Agent': 'research-download'}), timeout=90))
            if 'error' in d: raise RuntimeError(str(d['error'])[:200])
            return d
        except Exception as e: err = e; time.sleep(3)
    raise err
s = get(SV); print(json.dumps({k: s.get(k) for k in ('copyrightText', 'description', 'layers')})[:3000]); prov = {'source': SV, 'downloaded_utc': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'access': 'public ArcGIS REST query, no token', 'layers': []}
for l in s['layers']:
    m = get(f"{SV}/{l['id']}"); F = [f['name'] for f in m.get('fields') or []]; print(l['id'], l['name'], m.get('geometryType'), F, flush=True)
    q = dict(where='1=1', geometry='-72.25,41.99,-71.20,42.75', geometryType='esriGeometryEnvelope', inSR=4326, spatialRel='esriSpatialRelIntersects')
    ids = sorted(get(f"{SV}/{l['id']}/query", returnIdsOnly='true', **q).get('objectIds') or []); feats = []
    for i in range(0, len(ids), 500):
        feats += get(f"{SV}/{l['id']}/query", objectIds=','.join(map(str, ids[i:i + 500])), outFields='*', outSR=4326, f='geojson')['features']
    for f in feats: f['properties'] = {k: v for k, v in (f.get('properties') or {}).items() if not DROP.search(k)}
    fn = f"{l['id']}_{re.sub('[^a-z0-9]+', '_', l['name'].lower()).strip('_')}.geojson"; json.dump({'type': 'FeatureCollection', 'features': feats}, open(os.path.join(OUT, fn), 'w'))
    prov['layers'].append({'id': l['id'], 'name': l['name'], 'file': fn, 'count_ids': len(ids), 'count_fetched': len(feats), 'copyright': m.get('copyrightText'), 'description': (m.get('description') or '')[:800]}); print('  ', len(ids), len(feats), flush=True)
json.dump(prov, open(os.path.join(OUT, 'provenance.json'), 'w'), indent=1)
