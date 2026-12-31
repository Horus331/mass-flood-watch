"""Hourly radar rain (NCEP Stage IV through the IEM point service) at rounded points and UTC days. Runs on GitHub Actions.
Usage: stage4_points.py POINTS.csv.gz PART PARTS OUTDIR      POINTS has columns day,lat,lon (0.05 degree)
"""
import csv, gzip, json, os, sys, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
src, part, parts, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; os.makedirs(out, exist_ok=True)
L = list(csv.DictReader(gzip.open(src, 'rt')))[part::parts]


T0 = time.time(); LIMIT = 40 * 60          # points are in order of need; what is left at the limit is written as ERR


def one(r):
    if time.time() - T0 > LIMIT: return [r['day'], r['lat'], r['lon']] + ['ERR']
    u = f"https://mesonet.agron.iastate.edu/json/stage4.py?lat={r['lat']}&lon={r['lon']}&valid={r['day']}&tz=UTC"
    for k in range(5):
        try:
            J = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'mass-flood-watch research script'}), timeout=90))
            v = {int(x['end_valid'][11:13]) or 24: x['precip_in'] for x in J['data']}
            return [r['day'], r['lat'], r['lon']] + [v.get(h) for h in range(1, 25)]
        except Exception as e: err = e; time.sleep(4 * (k + 1))
    return [r['day'], r['lat'], r['lon']] + ['ERR']


t = time.time()
with ThreadPoolExecutor(3) as ex: R = list(ex.map(one, L))
with gzip.open(os.path.join(out, f'rain_{part}.csv.gz'), 'wt', newline='') as f: csv.writer(f).writerows([['day', 'lat', 'lon'] + [f'h{h}' for h in range(1, 25)]] + R)
print('rows', len(R), 'failed', sum(r[3] == 'ERR' for r in R), 'seconds', round(time.time() - t))
