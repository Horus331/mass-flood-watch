"""MassDEP sewage-overflow notices (state open data hub; Mass.gov terms: public record, may be copied and used). Uses the portal's own search service."""
import requests, json, os, time, csv, collections, io
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; OUT = 'docs/proto/datacol/sewage'; os.makedirs(OUT, exist_ok=True); A = 'https://eeaonline.eea.state.ma.us/dep/CSOAPI/api/'
def g(p, n=700):
    r = requests.get(A + p, headers=UA, timeout=170); print('\n##', r.url[:230], r.status_code, r.headers.get('content-type'), len(r.content), r.text[:n] if 'json' in r.headers.get('content-type', '') else ''); time.sleep(1); return r
g('Metadata/GetMetadataForIncident', 1500)
ok = None
for q in ('IncidentFromDate=01/01/2026&IncidentToDate=12/31/2026&pageNumber=1&pageSize=10&&orderBy=incidentDate desc', 'IncidentFromDate=2026-12-01&IncidentToDate=2026-12-31&pageNumber=1&pageSize=10&', 'Municipality=Fitchburg&pageNumber=1&pageSize=10&', 'pageNumber=1&pageSize=10&', 'EventType=1&pageNumber=1&pageSize=10&'):
    r = g('Incident/GetIncidentsBySearchFields/?' + q, 3000)
    if r.ok and ok is None: ok = q
for q in ('Municipality=FITCHBURG&', 'IncidentFromDate=01/01/2022&IncidentToDate=12/31/2026&'):
    r = g('Incident/GetIncidentsForExcel/?' + q)
    if r.ok and len(r.content) > 3000:
        import openpyxl
        w = openpyxl.load_workbook(io.BytesIO(r.content), read_only=True).active; R = list(w.iter_rows(values_only=True)); print(len(R)); [print(x) for x in R[:6]]
