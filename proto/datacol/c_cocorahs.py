"""CoCoRaHS (CC BY 4.0) through its own export address: find which report types answer for Massachusetts."""
import requests, time
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}
B = 'https://data.cocorahs.org/export/exportreports.aspx'
def g(u, p):
    r = requests.get(u, params=p, headers=UA, timeout=80); print('\n##', r.url, r.status_code, r.headers.get('content-type'), len(r.content)); print(r.text[:1500]); time.sleep(1.5)
for t in ('Daily', 'SigWx', 'SignificantWeather', 'IntensePrecip', 'Hail'):
    g(B, dict(ReportType=t, dtf=1, Format='CSV', State='MA', ReportDateType='reportdate', StartDate='9/11/2023', EndDate='9/12/2023', TimesInGMT='False', responsefields='all'))
