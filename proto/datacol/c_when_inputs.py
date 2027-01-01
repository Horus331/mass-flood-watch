"""Past values of the live feeds near Worcester, for docs/proto/datacol/WHEN_FEEDS_RULES.md: airport rain by hour and by minute, dam rain and pond levels every 15 minutes, wells and river flow by day. python c_when_inputs.py asos|dams|usgs"""
import sys, os, io, gzip, csv, time, collections, requests
sys.path[:0] = ['proto/datacol']
from web import get
O = 'docs/proto/datacol/when'; os.makedirs(O, exist_ok=True); I = 'https://mesonet.agron.iastate.edu/cgi-bin/request'; w = sys.argv[1]; UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}
def save(n, head, rows): f = gzip.open(f'{O}/{n}.csv.gz', 'wt', newline=''); c = csv.writer(f); c.writerow(head); c.writerows(rows); f.close(); print(n, len(rows), rows[:1], rows[-1:], flush=True)
def grab(u):
    for k in range(4):
        r = get(u, timeout=300)
        if not isinstance(r, str) and r.ok: return r.text
        print('again', r if isinstance(r, str) else (r.status_code, r.text[:200]), u[-120:], flush=True); time.sleep(20)
    return ''
if w == 'asos':
    H, M = [], []
    for y in range(2014, 2027):
        x = grab(f'{I}/asos.py?station=ORH&data=p01m&data=tmpc&year1={y}&month1=1&day1=1&year2={y + 1}&month2=1&day2=1&tz=Etc%2FUTC&format=onlycomma&latlon=no&missing=empty&trace=empty&report_type=3&report_type=4'); q = [r for r in csv.reader(io.StringIO(x))][1:]; H += [r[1:4] for r in q if len(r) > 3]; print(y, 'hourly', len(q), flush=True)
        n = 0
        for a, b in ((f'{y}-01-01', f'{y}-07-01'), (f'{y}-07-01', f'{y + 1}-01-01')):
            x = grab(f'{I}/asos1min.py?station=ORH&vars=precip&sts={a}T00:00Z&ets={b}T00:00Z&sample=1min&what=download&delim=comma&tz=UTC'); q = [r for r in csv.reader(io.StringIO(x))]; 
            if y == 2014 and a[5] == '0': print(q[:3])
            for r in q[1:]:
                try: v = float(r[-1])
                except ValueError: continue
                n += 1
                if v > 0: M.append([r[-2], v])
        print(y, 'minutes with a value', n, flush=True)
    save('orh_hourly', ['utc', 'mm', 'tempC'], H); save('orh_minute_wet', ['utc', 'inch'], M)
if w == 'dams':
    for s in ('HVDM3', 'CHLM3', 'HOLM3', 'STEM3', 'GROM3'):
        R = []
        for y in range(2014, 2027):
            x = grab(f'{I}/hads.py?stations={s}&network=MA_DCP&sts={y}-01-01T00:00Z&ets={y + 1}-01-01T00:00Z&delim=comma&what=txt'); q = list(csv.DictReader(io.StringIO(x))); print(s, y, len(q), list(q[0]) if q else x[:100], flush=True)
            for r in q:
                v = {k[:2]: r[k] for k in r if k and k[:3] in ('HPI', 'PCI', 'PPH', 'PPI') and k[2] in 'IH' and r[k] not in ('', None)}; p = r.get(next((k for k in r if k and k.startswith('PPH')), ''), ''); i = r.get(next((k for k in r if k and k.startswith('PPI')), ''), ''); c = v.get('PC', ''); h = v.get('HP', '')
                if p or c or i or (h and r['utc_valid'][14:16] == '00'): R.append([r['utc_valid'][:16], c, p, i, h])
        if R: save(s, ['utc', 'PC_in', 'hour_in', 'step_in', 'pool_ft'], R)
if w == 'usgs':
    for k, p in (('422341071464901', '72019'), ('422518071162501', '72019'), ('422805071480801', '72019'), ('422520071483001', '72019'), ('421851071312601', '72019'), ('422248071362401', '72019'), ('01110000', '00060'), ('01095220', '00060'), ('01109730', '00060')):
        R, u = [], f'https://api.waterdata.usgs.gov/ogcapi/v0/collections/daily/items?f=json&monitoring_location_id=USGS-{k}&parameter_code={p}&limit=10000&skipGeometry=true'
        while u:
            r = requests.get(u, headers=UA, timeout=120)
            if not r.ok: print(k, r.status_code, r.text[:200]); break
            j = r.json(); R += [[f['properties']['time'], f['properties']['statistic_id'], f['properties']['value']] for f in j['features']]; u = next((l['href'] for l in j.get('links', []) if l['rel'] == 'next'), None) if j['features'] else None; time.sleep(1)
        if R: save(f'usgs_{k}_{p}', ['day', 'stat', 'value'], sorted(R))
        else: print(k, 'nothing')
