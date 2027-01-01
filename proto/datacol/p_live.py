"""Real test calls to live feeds that need no key. python p_live.py <part>. Output is the log only, plus small station lists in docs/proto/datacol/live/."""
import sys, json, os, re, collections, csv, gzip, time, datetime as dt
sys.path[:0] = ['proto', 'proto/datacol']
from web import get, robots
import requests
from flood_sources_log import towns, town_at
O = 'docs/proto/datacol/live'; os.makedirs(O, exist_ok=True); T = towns(); BOX = (-72.40, 41.95, -71.20, 42.80); UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}
inb = lambda x, y: BOX[0] <= x <= BOX[2] and BOX[1] <= y <= BOX[3]
def show(r, n=700): print(r if isinstance(r, str) else (r.status_code, r.headers.get('content-type'), len(r.content), r.text[:n].replace('\n', ' | ')))
def iem():
    for net in ('MA_DCP', 'MA_RWIS', 'MA_ASOS', 'MA_COOP', 'MA_COCORAHS'):
        r = get(f'https://mesonet.agron.iastate.edu/api/1/currents.json?network={net}')
        if isinstance(r, str) or not r.ok: print(net); show(r); continue
        D = r.json()['data']; q = [d for d in D if d.get('lon') and inb(d['lon'], d['lat'])]; print('\n##', net, len(D), 'in box', len(q)); c = collections.Counter(k for d in q for k, v in d.items() if v is not None and ('rain' in k or 'prec' in k or 'pcpn' in k or 'pday' in k or 'phour' in k)); print(c)
        for d in q: print(d['station'], d['name'], town_at(T, d['lon'], d['lat']), round(d['lat'], 3), round(d['lon'], 3), d.get('utc_valid'), {k: d.get(k) for k in ('phour', 'pday', 'precip_today', 'rstage', 'tmpf') if d.get(k) is not None})
    for s in ('HVDM3', 'BRRM3', 'GROM3'):
        r = get(f'https://mesonet.agron.iastate.edu/cgi-bin/request/hads.py?stations={s}&network=MA_DCP&sts=2026-12-28T12:00Z&ets=2026-12-28T20:00Z&delim=comma&what=txt'); print('\n', s); show(r, 1500)
def nws():
    S, u = [], 'https://api.weather.gov/stations?state=MA&limit=500'
    for _ in range(12):
        r = requests.get(u, headers=UA, timeout=60); j = r.json(); F = j.get('features', []); S += F; u = (j.get('pagination') or {}).get('next')
        if not F or not u: break
        time.sleep(1)
    q = [(f['properties']['stationIdentifier'], f['properties']['name'], f['properties'].get('provider'), f['properties'].get('subProvider'), *f['geometry']['coordinates']) for f in S]; q = [x for x in q if inb(x[4], x[5])]
    print('stations in MA', len(S), 'in box', len(q), collections.Counter((x[2], x[3]) for x in q)); D = [(x, town_at(T, x[4], x[5])) for x in q]; D = [d for d in D if d[1]]; print('in District 3', len(D), 'towns', len({d[1] for d in D})); rain = []; now = 0
    for x, t in D[:150]:
        r = requests.get(f'https://api.weather.gov/stations/{x[0]}/observations/latest', headers=UA, timeout=30); time.sleep(.3)
        if not r.ok: continue
        p = r.json()['properties']; g = {k: (p.get(k) or {}).get('value') for k in ('precipitationLastHour', 'precipitationLast3Hours', 'precipitationLast6Hours', 'temperature')}; now += 1; rain.append((x[0], x[1], x[2], t, p['timestamp'], g))
    print('answer', now, 'with a rain value', sum(any(v is not None for k, v in r[5].items() if k != 'temperature') for r in rain))
def usgs():
    for c, n in (('00045', 'rain'), ('72019', 'well depth'), ('72020', 'well level'), ('00065', 'river height'), ('00060', 'flow'), ('00054', 'reservoir storage'), ('62614', 'lake level'), ('62615', 'lake level 88'), ('72374', 'soil'), ('74207', 'soil moisture')):
        r = requests.get('https://api.waterdata.usgs.gov/ogcapi/v0/collections/latest-continuous/items', params=dict(f='json', bbox=','.join(map(str, BOX)), parameter_code=c, limit=500), headers=UA, timeout=60)
        if not r.ok: print(c, n); show(r); continue
        F = r.json().get('features', []); D = [(f['properties'].get('monitoring_location_id'), f['properties'].get('value'), f['properties'].get('unit_of_measure'), f['properties'].get('time'), town_at(T, *f['geometry']['coordinates'][:2]) if f.get('geometry') else None) for f in F]; print('\n##', c, n, len(D), 'in D3', sum(bool(d[4]) for d in D), 'fresh 3 h', sum(d[3] > (dt.datetime.utcnow() - dt.timedelta(hours=3)).isoformat() for d in D if d[3])); 
        if c not in ('00065', '00060'): print(*D, sep='\n')
        time.sleep(1)
    print({k: v for k, v in r.headers.items() if 'ate' in k.lower()}); r = requests.get('https://api.waterdata.usgs.gov/ogcapi/v1/collections', headers=UA, timeout=60); show(r, 300)
    r = requests.get('https://api.waterdata.usgs.gov/rtfi-api/referencepoints/state/25', headers=UA, timeout=60); show(r, 400)
def misc():
    for u in ('https://cwms-data.usace.army.mil/cwms-data/catalog/TIMESERIES?office=NAE&like=Barre.*&page-size=20', 'https://harvardforest1.fas.harvard.edu/weather/qfm.csv', 'https://harvardforest1.fas.harvard.edu/weather/hqf.csv',
              'https://madis-data.ncep.noaa.gov/madisPublic/cgi-bin/madisXmlPublicDir?rdr=&time=0&minbck=-119&minfwd=0&recwin=3&dfltrsel=1&state=MA&latll=41.95&lonll=-72.40&latur=42.80&lonur=-71.20&stanam=&stasel=0&pvdrsel=0&varsel=1&qctype=0&qcsel=1&xml=5&csvmiss=0&nvars=PCP1H&nvars=PCPRATE',
              'https://newa.cornell.edu/', 'https://newa.cornell.edu/terms-of-use', 'https://noaa-mrms-pds.s3.amazonaws.com/?list-type=2&prefix=CONUS/FLASH_QPE_ARI&delimiter=/&max-keys=50', 'https://noaa-mrms-pds.s3.amazonaws.com/?list-type=2&prefix=CONUS/&delimiter=/&max-keys=400',
              'https://noaa-hrrr-bdp-pds.s3.amazonaws.com/hrrr.20261228/conus/hrrr.t12z.wrfsubhf03.grib2.idx', 'https://www.fema.gov/api/open/v1/IpawsArchivedAlerts?$top=1', 'https://api-v3.mbta.com/vehicles?filter[route]=CR-Worcester'):
        h = u.split('/')[2]; print('\n##', u[:150], 'robots', robots(h)[1], repr(robots(h)[2][:200])); r = get(u, timeout=90)
        if not isinstance(r, str) and 'mrms' in u: print(r.status_code, re.findall(r'<Prefix>CONUS/([^<]+)/</Prefix>', r.text))
        elif not isinstance(r, str) and 'hrrr' in u: print(r.status_code, [l for l in r.text.splitlines() if 'PRATE' in l or 'APCP' in l][:12])
        else: show(r, 1800)
def arcgis():
    seen = {}
    for q in ('flooding', '"road closures"', '"work orders"', '"service requests"', 'flood', '"street flooding"', 'DPW requests', '"catch basin" requests', 'outage', 'incidents'):
        for s in range(1, 300, 100):
            r = requests.get('https://www.arcgis.com/sharing/rest/search', params=dict(f='json', q=f'{q} type:"Feature Service"', bbox='-72.40,41.95,-71.20,42.80', num=100, start=s, sortField='modified', sortOrder='desc'), headers=UA, timeout=60); j = r.json()
            for i in j.get('results', []):
                e = i.get('extent') or []
                if len(e) == 2 and e[1][0] - e[0][0] < 1.6 and e[1][1] - e[0][1] < 1.2 and town_at(T, (e[0][0] + e[1][0]) / 2, (e[0][1] + e[1][1]) / 2): seen[i['id']] = (time.strftime('%Y-%m-%d', time.gmtime(i['modified'] / 1000)), i['title'], i['owner'], town_at(T, (e[0][0] + e[1][0]) / 2, (e[0][1] + e[1][1]) / 2), i['url'], re.sub('<[^>]+>', ' ', i.get('licenseInfo') or '')[:160])
            time.sleep(.6)
            if len(j.get('results', [])) < 100: break
    print(len(seen)); [print(k, *v, sep=' | ') for k, v in sorted(seen.items(), key=lambda a: a[1], reverse=True)]
def worcester():
    B = 'https://services1.arcgis.com/j8dqo2DJE7mVUBU1/arcgis/rest/services'
    r = requests.get(B + '?f=json', headers=UA, timeout=60).json(); print([s['name'] for s in r['services'] if re.search('(?i)csr|work|311|incident|closure|flood|fire|storm|snow|rain|sewer', s['name'])])
    for s in [s['name'] for s in r['services'] if re.search('(?i)csrs|work_?orders', s['name'])]:
        m = requests.get(f'{B}/{s}/FeatureServer?f=json', headers=UA, timeout=60).json(); print('\n##', s, m.get('copyrightText'), m.get('serviceDescription', '')[:200], [(l['id'], l['name']) for l in m.get('layers', []) + m.get('tables', [])])
        for l in m.get('layers', []) + m.get('tables', []):
            i = requests.get(f"{B}/{s}/FeatureServer/{l['id']}?f=json", headers=UA, timeout=60).json(); print([(f['name'], f['type'][13:]) for f in i['fields']], i.get('maxRecordCount'), i.get('editingInfo'))
            F = [f['name'] for f in i['fields'] if re.search('(?i)^request_?type$|problem|^type$', f['name'])]
            for f in F[:1]:
                g = requests.get(f"{B}/{s}/FeatureServer/{l['id']}/query", params=dict(f='json', where='1=1', groupByFieldsForStatistics=f, outStatistics=json.dumps([dict(statisticType='count', onStatisticField=i['objectIdField'], outStatisticFieldName='n')])), headers=UA, timeout=90).json(); print(sorted([(a['attributes']['n'], a['attributes'][f]) for a in g.get('features', []) if re.search('(?i)flood|water|wash|basin|drain|manhole|sewer|sink', str(a['attributes'][f]))], reverse=True)[:40])
    r = requests.get('https://www.arcgis.com/sharing/rest/search', params=dict(f='json', q='owner:* "CSRS" Worcester', num=20), headers=UA, timeout=60).json()
    for i in r.get('results', []): print(i['title'], i['owner'], i['url'], re.sub('<[^>]+>', ' ', i.get('licenseInfo') or '')[:900])
def layers():
    for u in ('https://services1.arcgis.com/j8dqo2DJE7mVUBU1/arcgis/rest/services/Flood_Watch_2.0_Flooding/FeatureServer', 'https://services3.arcgis.com/9eghs4bJoZAGYedu/arcgis/rest/services/Road_Closures_Locations/FeatureServer'):
        m = requests.get(u + '?f=json', headers=UA, timeout=60).json(); print('\n##', u.split('/')[-2], {k: m.get(k) for k in ('description', 'copyrightText', 'capabilities', 'serviceItemId')}); i = requests.get(f"https://www.arcgis.com/sharing/rest/content/items/{m.get('serviceItemId')}?f=json", headers=UA, timeout=60).json(); print({k: re.sub('<[^>]+>', ' ', str(i.get(k)))[:1500] for k in ('title', 'snippet', 'description', 'licenseInfo', 'accessInformation', 'access', 'tags', 'created', 'modified')})
        for l in m.get('layers', []) + m.get('tables', []):
            d = requests.get(f"{u}/{l['id']}?f=json", headers=UA, timeout=60).json(); print(l, d.get('geometryType'), d.get('editingInfo'), d.get('hasAttachments')); print([(f['name'], f['type'][13:], [c['name'] for c in (f.get('domain') or {}).get('codedValues', [])][:12]) for f in d['fields']])
            n = requests.get(f"{u}/{l['id']}/query", params=dict(f='json', where='1=1', returnCountOnly='true'), headers=UA, timeout=60).json(); print('rows', n)
            safe = [f['name'] for f in d['fields'] if not re.search('(?i)name|mail|phone|contact|creator|editor|address|comment|descr|note|detail', f['name'])]; q = requests.get(f"{u}/{l['id']}/query", params=dict(f='json', where='1=1', outFields=','.join(safe), resultRecordCount=2000, returnGeometry='true', outSR=4326), headers=UA, timeout=60).json(); F = q.get('features', []); print(len(F), [x['attributes'] for x in F[:3] + F[-3:]])
            for f in d['fields']:
                if f['name'] in safe and 'Date' in f['type']: v = sorted(x['attributes'][f['name']] for x in F if x['attributes'].get(f['name'])); print(f['name'], len(v), [time.strftime('%Y-%m-%d', time.gmtime(a / 1000)) for a in (v[:1] + v[-1:])], collections.Counter(time.strftime('%Y', time.gmtime(a / 1000)) for a in v))
    W = {}
    for t in sorted(T):
        for k in ('flooding', 'flood', '"road closures"', '"street closures"', '"work orders"', 'closures'):
            r = requests.get('https://www.arcgis.com/sharing/rest/search', params=dict(f='json', q=f'{t.title()} {k} (type:"Feature Service" OR type:"Map Service") modified:[1735689600000 TO 1800000000000]', num=50, sortField='modified', sortOrder='desc'), headers=UA, timeout=60); time.sleep(.25)
            for i in r.json().get('results', []):
                x = i['title'] + ' ' + i['owner'] + ' ' + (i.get('snippet') or '') + ' '.join(i.get('tags') or [])
                if re.search(rf'(?i)\b{t}', x) and re.search(r'(?i)\bMA\b|massachusetts|worcester|framingham|' + t, x): W[i['id']] = (time.strftime('%Y-%m-%d', time.gmtime(i['modified'] / 1000)), t, i['title'], i['owner'], i['url'], i.get('extent'))
    print(len(W)); [print(*v, sep=' | ') for v in sorted(W.values(), key=lambda a: a[:2], reverse=True)]
def madis():
    u = 'https://madis-data.ncep.noaa.gov/madisPublic/cgi-bin/madisXmlPublicDir?rdr=&time=0&minbck=-119&minfwd=0&recwin=3&dfltrsel=1&state=MA&latll=41.95&lonll=-72.40&latur=42.80&lonur=-71.20&stanam=&stasel=0&pvdrsel=0&varsel=1&qctype=0&qcsel=1&xml=5&csvmiss=0&nvars=PCP1H&nvars=PCPRATE&nvars=PCP24H&nvars=SOILM&nvars=LAT&nvars=LON'; r = get(u, timeout=120); L = [[c.strip() for c in l.split(',')] for l in r.text.splitlines() if re.match(r'\s*(<[^>]+>)*\s*\w+\s*,\d\d/', l)]; print(r.text[600:900]); print(len(L), L[:4]); S = collections.defaultdict(list); [S[l[0]].append(l) for l in L]; print('stations', len(S), collections.Counter(v[0][3] for v in S.values()))
    N = {x[0]: x for x in json.load(open(f'{O}/nws_stations.json'))}; k = [s for s in S if s in N]; print('of these in District 3', len(k), 'towns', len({N[s][6] for s in k}), sorted({N[s][6] for s in k})); j = requests.get('https://madis.ncep.noaa.gov/madis_restrictions.shtml', headers=UA, timeout=60).text; print(re.sub(r'\s+', ' ', re.sub('<[^>]+>', ' ', j))[1500:6000])
def more():
    for u in ('https://services7.arcgis.com/tx9Uvjgzus1Kx8xQ/arcgis/rest/services/FITCHBURGMA_FLOWMETERS/FeatureServer', 'https://services1.arcgis.com/j8dqo2DJE7mVUBU1/arcgis/rest/services/Worcester_Flood_Watch_2.0_Pins_Public/FeatureServer'):
        m = requests.get(u + '?f=json', headers=UA, timeout=60).json(); i = requests.get(f"https://www.arcgis.com/sharing/rest/content/items/{m.get('serviceItemId')}?f=json", headers=UA, timeout=60).json(); print('\n##', {k: re.sub('<[^>]+>', ' ', str(i.get(k)))[:900] for k in ('title', 'snippet', 'description', 'licenseInfo', 'modified')})
        for l in m.get('layers', []) + m.get('tables', []):
            d = requests.get(f"{u}/{l['id']}?f=json", headers=UA, timeout=60).json(); print(l['name'], d.get('geometryType'), d.get('editingInfo'), [(f['name'], f['type'][13:]) for f in d['fields']]); print(requests.get(f"{u}/{l['id']}/query", params=dict(f='json', where='1=1', returnCountOnly='true'), headers=UA, timeout=60).json())
            if 'FLOWMETERS' in u: print(requests.get(f"{u}/{l['id']}/query", params=dict(f='json', where='1=1', outFields='*', resultRecordCount=3, returnGeometry='false'), headers=UA, timeout=60).text[-1500:])
def rainy():
    """how many public stations in District 3 report rain, and how often: towns and counts only, no station names"""
    u = 'https://madis-data.ncep.noaa.gov/madisPublic/cgi-bin/madisXmlPublicDir?rdr=&time=0&minbck=-119&minfwd=0&recwin=3&dfltrsel=1&state=MA&latll=41.95&lonll=-72.40&latur=42.80&lonur=-71.20&stanam=&stasel=0&pvdrsel=0&varsel=1&qctype=0&qcsel=1&xml=5&csvmiss=0&nvars=PCP1H&nvars=PCPRATE&nvars=PCP24H&nvars=LAT&nvars=LON'; S = {}; c = collections.Counter()
    for l in get(u, timeout=120).text.splitlines():
        v = [x.strip() for x in l.split(',')]
        if len(v) < 15 or not re.match(r'\d\d/\d\d/\d{4}', v[1]): continue
        t = town_at(T, float(v[13]), float(v[11])); c[v[0]] += 1
        if t: S[v[0]] = (v[3], t, float(v[5]) > -1, float(v[7]) > -1, float(v[9]) > -1)
    g = lambda q: (len(q), 'towns', len({x[1] for x in q}), collections.Counter(x[0] for x in q)); print('stations in District 3', g(list(S.values()))); print('hourly rain', g([x for x in S.values() if x[2]]), 'rate', g([x for x in S.values() if x[3]]), '24 h', g([x for x in S.values() if x[4]])); print('reports per station in 2 hours', collections.Counter(c.values())); print('towns with a rain value', sorted({x[1] for x in S.values() if x[2]}))
globals()[sys.argv[1]]()
