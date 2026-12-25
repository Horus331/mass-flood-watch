"""One-minute airport rain (Iowa Environmental Mesonet archive of NOAA ASOS) -> hours with 10 mm or more as twelve 5-minute steps. Rule: flood/rules/rain.md. -> flood/data/minute_rain.csv"""
import csv, datetime as dt, io, time, urllib.request
rows = []
for st in ('ORH', 'BED', 'OWD', 'BAF', 'BOS'):
    n = 0
    for y in range(2006, 2014):
        for a, b in ((f'{y}-01-01', f'{y}-05-01'), (f'{y}-05-01', f'{y}-09-01'), (f'{y}-09-01', f'{y + 1}-01-01')):
            u = f'https://mesonet.agron.iastate.edu/cgi-bin/request/asos1min.py?station={st}&vars=precip&sts={a}T00:00Z&ets={b}T00:00Z&sample=1min&what=download&delim=comma&tz=UTC'
            for k in range(4):
                try: t = urllib.request.urlopen(u, timeout=240).read().decode(); break
                except Exception as e: t = ''; print(st, a, repr(e)[:90], flush=True); time.sleep(15)
            h = {}
            for r in csv.DictReader(io.StringIO(t)):
                try: v = float(r['precip']) * 25.4; q = dt.datetime.strptime(r['valid(UTC)'][:16], '%Y-%m-%d %H:%M')
                except (KeyError, ValueError, TypeError): continue
                if 0 <= v < 12: s = h.setdefault(q.replace(minute=0), ([0.] * 12, [0] * 12)); s[0][q.minute // 5] += v; s[1][q.minute // 5] += 1
            for q, (m, c) in sorted(h.items()):
                if sum(m) >= 10 and min(c) >= 4: rows.append([st, q.isoformat()] + [round(x, 2) for x in m]); n += 1
            time.sleep(2)
    print(st, n, 'hours', flush=True)
with open('flood/data/minute_rain.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow(['station', 'hour_utc'] + [f'm{5 * i}' for i in range(12)]); w.writerows(rows)
