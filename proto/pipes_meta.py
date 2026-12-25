#!/usr/bin/env python3
"""Who published each public drain layer that proto/pipes_discover.py found, and on what terms (25 Dec 2026). Reads only what ArcGIS Online shows to anyone.
Writes docs/proto/drains/PIPE_SOURCES.json."""
import json, re, sys, time, urllib.parse, urllib.request
OUT = sys.argv[1]; d = json.load(open('docs/proto/drains/PIPE_DISCOVERY2.json'))      # first run read PIPE_DISCOVERY.json and wrote PIPE_SOURCES.json
d['services'] = [s for s in d['services'] if re.search(r'Grafton_MS4_Service|Maynard_MS4/|03212025_stormwater|Stormwater_Utilities_public_view|PeopleGIS_Stormwater|Stormwater_layers|Gardner_Additional', s['service'])]
def get(u, **q):
    q['f'] = 'json'
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u + '?' + urllib.parse.urlencode(q), headers={'User-Agent': 'research-download'}), timeout=45))
        except Exception as e: err = e; time.sleep(2)
    return {'error': repr(err)[:100]}
out, orgs = [], {}
for s in d['services']:
    if '.arcgis.com/' not in s['service'] or not any((l['count'] or 0) > 100 for l in s['layers']): continue
    m = get(s['service']); item = m.get('serviceItemId'); i = get(f'https://www.arcgis.com/sharing/rest/content/items/{item}') if item else {}
    o = s['service'].split('.arcgis.com/')[1].split('/')[0]
    if o not in orgs: p = get(f'https://www.arcgis.com/sharing/rest/portals/{o}'); orgs[o] = {k: p.get(k) for k in ('name', 'urlKey')}
    strip = lambda t: re.sub(r'<[^>]+>', ' ', t or '')[:1500]
    out.append({'service': s['service'], 'title': s['title'], 'item_title': i.get('title'), 'owner_is_town_or_firm': None, 'org': orgs[o], 'access': i.get('access'), 'terms': strip(i.get('licenseInfo')), 'credit': strip(i.get('accessInformation')),
                'about': strip(i.get('description')) or i.get('snippet'), 'made': i.get('created'), 'changed': i.get('modified'), 'capabilities': m.get('capabilities'), 'copyright': m.get('copyrightText')})
json.dump({'sources': out}, open(OUT, 'w'), indent=0)
print(len(out))
