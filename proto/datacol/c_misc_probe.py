import requests, re, time, json
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}
def g(u, n=1500, **k):
    try: r = requests.get(u, headers=UA, timeout=60, **k); print('\n##', r.url, r.status_code, r.headers.get('content-type'), len(r.content)); print(r.text[:n]); return r
    except Exception as e: print(u, repr(e)[:200])
r = g('https://eeaonline.eea.state.ma.us/portal/dep/cso-data-portal/', 200)
if r is not None:
    for s in re.findall(r'src="([^"]+\.js)"', r.text):
        j = requests.get(requests.compat.urljoin(r.url, s), headers=UA, timeout=60).text; print(s, len(j), sorted(set(re.findall(r'["\'`]([^"\'`\s]{0,80}/api/[^"\'`\s]{0,120})', j)))[:60], sorted(set(re.findall(r'https?://[^"\'`\s]{5,120}', j)))[:40]); [print('..', j[max(0, m.start()-150):m.end()+250]) for m in list(re.finditer(r'(?i)getincidents|searchIncident|ExportTo|incidentDateFrom', j))[:6]]
g('https://icejam.sec.usace.army.mil/ords/icejam_pub/', 500); 
q = '(flooded OR flooding) (Worcester OR Leominster OR Fitchburg OR Framingham OR Marlborough OR Milford OR Webster) sourcecountry:US'
time.sleep(1); g('https://api.gdeltproject.org/api/v2/doc/doc', 2500, params=dict(query=q, mode='artlist', format='json', maxrecords=20, timespan='7d'))
g('https://www.fema.gov/api/open/v1/IpawsArchivedAlerts', 1500, params={'$top': 1, '$orderby': 'sent desc'})
g('https://www.fema.gov/api/open/v1/IndividualAssistanceMultipleLossFloodProperties', 1200, params={'$top': 1})
