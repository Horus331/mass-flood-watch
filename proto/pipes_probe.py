#!/usr/bin/env python3
"""Look closely at one kind of public source found on 26 Dec 2026: the elevation-derived hydrography (EDH) maps of the Nashua basin, whose stormwater lines were
gathered from towns ('DataSource'). Lists who published them, the values of DataSource, the lines per town box, and sister maps. Reads only what is open to anyone."""
import json, sys, urllib.parse, urllib.request
def get(u, **q):
    q.setdefault('f', 'json')
    try: return json.load(urllib.request.urlopen(urllib.request.Request(u + '?' + urllib.parse.urlencode(q), headers={'User-Agent': 'research-download'}), timeout=60))
    except Exception as e: return {'err': repr(e)[:100]}
S = 'https://www.arcgis.com/sharing/rest/'; out = {}
B = 'https://services2.arcgis.com/AcNHAIhTDPOJkhQF/arcgis/rest/services'
out['server'] = [x.get('name') for x in get(B).get('services', [])]
items = {}
for q in ('EDH AND (Massachusetts OR MA OR Nashua OR Concord OR Blackstone OR Charles)', 'orgid:AcNHAIhTDPOJkhQF', '"elevation-derived hydrography" AND Massachusetts', '3DHP AND Massachusetts', 'MA_Nashua_EDH', 'EDH AND stormwater', 'stormwater connectivity', 'NV5 AND Massachusetts AND hydrography', 'storm AND (trace OR burn OR hydroenforce) AND Massachusetts', 'SuAsCo AND (storm OR drain OR EDH)', 'Blackstone AND (EDH OR stormwater)'):
    for r in get(S + 'search', q=q, num=100).get('results', []): items[r['id']] = {k: r.get(k) for k in ('title', 'type', 'url', 'snippet', 'extent', 'licenseInfo', 'accessInformation')}
out['items'] = [v for v in items.values() if any(k in json.dumps(v) for k in ('EDH', 'storm', 'Storm', 'hydro', 'Hydro', 'MA_'))][:200]
for u in [B + '/MA_Nashua_EDH_Map_20260709_B_WFL1/FeatureServer']:
    d = get(u); o = out[u] = {k: d.get(k) for k in ('description', 'serviceDescription', 'copyrightText', 'capabilities')}; o['layers'] = {}
    for l in d.get('layers', []):
        L = f"{u}/{l['id']}"; m = get(L); f = [x['name'] for x in m.get('fields') or []]; r = {'name': l['name'], 'geom': m.get('geometryType'), 'fields': f, 'count': get(L + '/query', where='1=1', returnCountOnly='true').get('count'), 'copyright': m.get('copyrightText'), 'description': (m.get('description') or '')[:400]}
        for k in ('DataSource', 'EDH', 'trace', 'Comment', 'FClass', 'EClass', 'Town', 'TOWN'):
            if k in f: r[k] = [[a['attributes'].get(k), a['attributes'].get('n')] for a in get(L + '/query', where='1=1', groupByFieldsForStatistics=k, outStatistics=json.dumps([{'statisticType': 'count', 'onStatisticField': m.get('objectIdField', 'OBJECTID'), 'outStatisticFieldName': 'n'}]), orderByFields='n DESC').get('features', [])][:60]
        o['layers'][l['id']] = r
json.dump(out, open(sys.argv[1], 'w'), indent=0); print(json.dumps(out)[:3000])
from blank_contacts import blank      # e-mails and phone numbers in the services' own texts are blanked
_s = open(sys.argv[1]).read(); open(sys.argv[1], 'w').write(blank(_s))
