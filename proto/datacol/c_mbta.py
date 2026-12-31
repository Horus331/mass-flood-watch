"""MBTA alert archive (LAMP, MassDOT developer licence: use, reproduce, redistribute with credit). Flood-related alerts only."""
import os, re, requests, collections
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; OUT = 'docs/proto/datacol/mbta'; os.makedirs(OUT, exist_ok=True)
for u in ('https://performancedata.mbta.com/lamp/tableau/alerts/LAMP_RT_ALERTS.parquet', 'https://performancedata.mbta.com/lamp/public/alerts/LAMP_RT_ALERTS.parquet'):
    r = requests.get(u, headers=UA, timeout=250); print(u, r.status_code, len(r.content))
    if r.ok: break
open('/tmp/a.parquet', 'wb').write(r.content)
import pandas as pd
d = pd.read_parquet('/tmp/a.parquet'); print(d.dtypes.to_string(), len(d)); 
t = [c for c in d.columns if 'text' in c or 'cause' in c or 'effect' in c]; print(t)
m = d[t].fillna('').astype(str).agg(' '.join, axis=1).str.contains(r'flood|high water|washout|washed out|water on the|standing water', case=False)
k = d[m]; print('flood rows', len(k)); 
for c in ('cause', 'cause_detail', 'effect'): 
    if c in d: print(d[c].value_counts().head(40).to_dict())
rc = [c for c in d.columns if 'route' in c.lower()]; print(rc)
k.to_csv('/tmp/k.csv', index=False)
h = [c for c in d.columns if c.startswith('header')]; ic = next((c for c in d.columns if c in ('id', 'alert_id')), None)
j = k.drop_duplicates(subset=[c for c in (ic, *h[:1]) if c]); print(len(j)); j.to_csv(f'{OUT}/mbta_flood_alerts_all.csv.gz', index=False)
w = j[j[rc].astype(str).agg(' '.join, axis=1).str.contains('CR-Worcester|CR-Fitchburg|CR-Franklin|Worcester|Fitchburg|Franklin')] if rc else j; print('D3 lines', len(w))
for x in w[h[0]].astype(str).unique()[:60]: print('-', x[:300])
