"""MassDEP sewage-overflow notices (state open data hub; Mass.gov terms: public record, may be copied and used). The portal's own search service, small pages."""
import requests, re, json, os, time
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; OUT = 'docs/proto/datacol/sewage'; os.makedirs(OUT, exist_ok=True)
P = 'https://eeaonline.eea.state.ma.us/portal/dep/cso-data-portal/'; h = requests.get(P, headers=UA, timeout=60).text
js = requests.get(P + re.search(r'src="(main\.[0-9a-f]+\.js)"', h).group(1), headers=UA, timeout=60).text
print(re.findall(r'.{0,120}apiUrl\s*[:=]\s*.{0,160}', js)[:8]); print(re.findall(r'buildQuery\(t\)\{.{0,1800}', js)[:1]); c = sorted(set(re.findall(r'"(https?://[^"]+|/[A-Za-z/_-]*api[A-Za-z/_-]*/?)"', js))); print(c[:40])
for a in dict.fromkeys(re.findall(r'(?:apiUrl|baseUrl|webApi\w*)\s*[:=]\s*"([^"]+)"', js)):
    u = requests.compat.urljoin('https://eeaonline.eea.state.ma.us/', a); u = u if u.endswith('/') else u + '/'
    r = requests.get(u + 'Incident/GetIncidentsBySearchFields/', params=dict(municipality='FITCHBURG', pageNumber=1, pageSize=5), headers=UA, timeout=60); print(r.url, r.status_code, r.headers.get('content-type'), r.text[:2500])
