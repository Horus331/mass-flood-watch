"""MBTA alert archive (LAMP, MassDOT developer licence: use, reproduce, redistribute with credit). Flood-related alerts only; read in pieces, the file is large."""
import os, re, requests, collections, csv, gzip
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; OUT = 'docs/proto/datacol/mbta'; os.makedirs(OUT, exist_ok=True)
u = 'https://performancedata.mbta.com/lamp/tableau/alerts/LAMP_RT_ALERTS.parquet'
with requests.get(u, headers=UA, timeout=250, stream=True) as r:
    print(u, r.status_code, r.headers.get('content-length')); r.raise_for_status()
    with open('/tmp/a.parquet', 'wb') as f:
        for b in r.iter_content(1 << 20): f.write(b)
import pyarrow.parquet as pq
P = pq.ParquetFile('/tmp/a.parquet'); names = P.schema_arrow.names; print(P.metadata.num_rows, names)
idc = 'id' if 'id' in names else names[0]
want = [c for c in names if re.search(r'^id$|cause|effect|header_text|description_text|route_id|active_period|created|last_modified|stop_id|trip_id$|closed', c)]; txt = [c for c in want if re.search('text|cause|effect', c)]
R = re.compile(r'(?i)flood|high water|wash(ed)? ?-?out|standing water|water on the (track|road|right)'); S = {}; caus = collections.Counter(); lo = hi = None
for b in P.iter_batches(batch_size=60000, columns=want):
    d = b.to_pydict(); n = len(d[idc]); 
    for i in range(n):
        k = d[idc][i]
        if k in S: 
            S[k]['routes'].add(str(d.get('informed_entity.route_id', [''] * n)[i])); S[k]['stops'].add(str(d.get('informed_entity.stop_id', [''] * n)[i])); continue
        t = ' '.join(str(d[c][i] or '') for c in txt)
        if R.search(t): S[k] = dict({c: d[c][i] for c in want}, routes={str(d.get('informed_entity.route_id', [''] * n)[i])}, stops={str(d.get('informed_entity.stop_id', [''] * n)[i])})
print('flood alerts', len(S)); rows = []
for v in S.values(): v['routes'] = '|'.join(sorted(v['routes'])); v['stops'] = '|'.join(sorted(v['stops'])); rows.append(v)
if rows:
    with gzip.open(f'{OUT}/mbta_flood_alerts_all.csv.gz', 'wt', newline='') as f: w = csv.DictWriter(f, list(rows[0])); w.writeheader(); w.writerows(rows)
h = next(c for c in want if 'header_text' in c); D3 = [v for v in rows if re.search('CR-(Worcester|Fitchburg|Franklin)', v['routes'])]; print('District 3 rail lines', len(D3)); print(collections.Counter(str(v.get('active_period.start_timestamp') or v.get('created_timestamp'))[:4] for v in rows))
for v in D3[:80]: print('-', {k: str(v[k])[:240] for k in (h, 'active_period.start_datetime', 'created_datetime', 'cause_detail', 'stops') if k in v})
