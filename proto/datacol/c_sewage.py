"""MassDEP sewage-overflow notices (state open data hub; Mass.gov terms: public record, may be copied and used). Uses the portal's own search service."""
import requests, re, json, os, time, sys
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; OUT = 'docs/proto/datacol/sewage'; os.makedirs(OUT, exist_ok=True)
P = 'https://eeaonline.eea.state.ma.us/portal/dep/cso-data-portal/'; h = requests.get(P, headers=UA, timeout=60).text
js = requests.get(P + re.search(r'src="(main\.[0-9a-f]+\.js)"', h).group(1), headers=UA, timeout=60).text
cf = sorted(set(re.findall(r'["\'`]([^"\'`\s]{0,80}\.json)["\'`]', js))); print(cf); api = None
for c in cf:
    r = requests.get(requests.compat.urljoin(P, c), headers=UA, timeout=60); print(r.url, r.status_code, r.text[:500])
    m = re.search(r'"API_ENDPOINT"\s*:\s*"([^"]+)"', r.text)
    if m: api = requests.compat.urljoin(P, m.group(1))
print('api', api); print(re.findall(r'buildQuery\(t\)\{.{0,2600}', js)[0][700:2600])
if not api: raise SystemExit
r = requests.get(api + 'Incident/GetIncidentsBySearchFields/', params=dict(Municipality='FITCHBURG', pageNumber=1, pageSize=3), headers=UA, timeout=60); print(r.url, r.status_code, r.text[:6000])
