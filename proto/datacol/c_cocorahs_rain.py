"""Daily rain of every day (rain only: no answers, no notes) for the District 3 observers who have said both yes and no to CoCoRaHS's flooding question. CC BY 4.0, credit CoCoRaHS.
python c_cocorahs_rain.py y0 y1"""
import requests, time, sys, os, io, csv, re, gzip, json, datetime as dt, concurrent.futures as cf
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; OUT = 'docs/proto/datacol/cocorahs'; S = set(json.load(open(f'{OUT}/stations_yes_and_no.json')))
def g(a):
    s, e, cty = a
    for k in range(4):
        try:
            r = requests.get('https://data.cocorahs.org/export/exportreports.aspx', params=dict(ReportType='Daily', dtf=1, Format='CSV', State='MA', County=cty, ReportDateType='reportdate', StartDate=s.strftime('%-m/%-d/%Y'), EndDate=e.strftime('%-m/%-d/%Y'), TimesInGMT='False'), headers=UA, timeout=150)
            if r.ok and 'StationNumber' in r.text[:600]: return a, r.text
        except requests.RequestException: pass
        time.sleep(8 * (k + 1))
    return a, None
y0, y1 = int(sys.argv[1]), int(sys.argv[2]); J = []; K = {}; fail = []
for y in range(y0, y1):
    for m in range(1, 13):
        s = dt.date(y, m, 1); e = (s + dt.timedelta(32)).replace(day=1) - dt.timedelta(1)
        if s <= dt.date.today(): J += [(s, min(e, dt.date.today()), c) for c in sorted({x.split('-')[1] for x in S})]
with cf.ThreadPoolExecutor(3) as ex:
    for a, x in ex.map(g, J):
        if x is None: fail.append((str(a[0]), a[2])); continue
        rd = csv.reader(io.StringIO(re.sub(r'\n\s*\n', '\n', x)), skipinitialspace=True); H = next(rd, []); i, j, k, h = (H.index(n) for n in ('ObservationDate', 'StationNumber', 'TotalPrecipAmt', 'ObservationTime'))
        for v in rd:
            if len(v) > max(i, j, k, h) and v[j] in S: K[v[j], v[i]] = (v[h], v[k])
with gzip.open(f'{OUT}/daily_rain_{y0}.csv.gz', 'wt', newline='') as f:
    w = csv.writer(f); w.writerow(['station', 'date', 'time_local', 'rain_in']); w.writerows([*a, *b] for a, b in sorted(K.items()))
print(len(K), 'station-days', len({a for a, _ in K}), 'of', len(S), 'stations; failed', fail)
