"""US Flood Database (Li et al. 2021, Zenodo 7545697, CC BY 4.0): which flood points does it hold in District 3, and how precise are they?"""
import requests, os, io, sys, zipfile, csv, re, json, time, sys
sys.path[:0] = ['proto', 'proto/datacol']
from flood_sources_log import towns, town_at
import pandas as pd
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; O = 'docs/proto/datacol/usfd'; os.makedirs(O, exist_ok=True)
j = requests.get('https://zenodo.org/api/records/7545697', headers=UA, timeout=60).json(); print(j['metadata']['title'], j['metadata'].get('license'), j['metadata'].get('version'))
T = towns()
def table(name, b):
    try:
        d = pd.read_excel(io.BytesIO(b)) if name.endswith(('xlsx', 'xls')) else pd.read_csv(io.BytesIO(b), low_memory=False)
    except Exception as e: print(name, 'unreadable', e); return
    L = {c.lower(): c for c in d.columns}; la = next((L[k] for k in L if k.startswith('lat')), None); lo = next((L[k] for k in L if k.startswith('lon')), None); print('\n##', name, len(d), list(d.columns)[:30], la, lo)
    if not la: return
    d[la] = pd.to_numeric(d[la], errors='coerce'); d[lo] = pd.to_numeric(d[lo], errors='coerce'); q = d[d[la].between(41.9, 42.8) & d[lo].between(-72.4, -71.1)].copy(); q['town'] = [town_at(T, x, y) for x, y in zip(q[lo], q[la])]; q = q[q.town.notna()]; print('in District 3', len(q)); print(q.head(15).to_string()[:3500])
    if len(q): q.to_csv(f"{O}/{re.sub(r'[^A-Za-z0-9]+', '_', name)[:60]}.csv.gz", index=False)
for f in j['files']:
    print(f['key'], f['size'], f['checksum'])
    if f['size'] > 9e8: print('too big, skipped'); continue
    b = requests.get(f['links']['self'], headers=UA, timeout=600).content
    if f['key'].endswith('.zip'):
        z = zipfile.ZipFile(io.BytesIO(b))
        for n in z.namelist():
            if n.lower().endswith(('.csv', '.xlsx', '.xls')) and '__MACOSX' not in n: table(n, z.read(n))
            else: print('  other', n)
    elif f['key'].lower().endswith(('.csv', '.xlsx', '.xls')): table(f['key'], b)
