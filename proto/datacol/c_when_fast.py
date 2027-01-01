"""Airport rain by the minute and the Hodges Village pool, quarter by quarter, for WHEN_FEEDS_RULES.md"""
import sys, io, csv, gzip, time
sys.path[:0] = ['proto/datacol']
from web import get
I = 'https://mesonet.agron.iastate.edu/cgi-bin/request'; O = 'docs/proto/datacol/when/'; M, P = [], []
for y in range(2014, 2027):
    for a, b in ((f'{y}-01-01', f'{y}-04-01'), (f'{y}-04-01', f'{y}-07-01'), (f'{y}-07-01', f'{y}-10-01'), (f'{y}-10-01', f'{y + 1}-01-01')):
        r = get(f'{I}/asos1min.py?station=ORH&vars=precip&sts={a}T00:00Z&ets={b}T00:00Z&sample=1min&what=download&delim=comma&tz=UTC', timeout=240); n = 0
        if isinstance(r, str) or not r.ok: print(a, 'minute', r if isinstance(r, str) else (r.status_code, r.text[:200]))
        else:
            for x in csv.reader(io.StringIO(r.text)):
                try: v = float(x[3])
                except (ValueError, IndexError): continue
                n += 1
                if v > 0: M.append([x[2], v])
        r = get(f'{I}/hads.py?stations=HVDM3&network=MA_DCP&sts={a}T00:00Z&ets={b}T00:00Z&delim=comma&what=txt', timeout=240); k = 0
        if isinstance(r, str) or not r.ok: print(a, 'dam', r if isinstance(r, str) else (r.status_code, r.text[:200]))
        else:
            for x in csv.DictReader(io.StringIO(r.text)):
                h = next((x[c] for c in x if c and c.startswith('HPI') and x[c]), '')
                if x['utc_valid'][14:16] == '00' and h: P.append([x['utc_valid'][:16], h]); k += 1
        print(a, 'minutes', n, 'pool hours', k, flush=True)
for n, h, R in (('orh_minute_wet', ['utc', 'inch'], M), ('HVDM3', ['utc', 'pool_ft'], P)): f = gzip.open(O + n + '.csv.gz', 'wt', newline=''); c = csv.writer(f); c.writerow(h); c.writerows(R); f.close(); print(n, len(R))
