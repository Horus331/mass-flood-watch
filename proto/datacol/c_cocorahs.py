"""CoCoRaHS rain observers (CC BY 4.0, credit CoCoRaHS): the 'Flooding' answer (No / Minor / Moderate / Severe) and flood words in the notes, District 3 counties, all years.
WARNING: days with a blank answer are not saved here, and people who rarely answer do so mostly when it floods: compare within one observer (daily_rain_*.csv.gz has every day's rain).
'No' is an observer saying nothing flooded around them that day: the only open source with a stated negative. It speaks for the area round the observer, not for one road."""
import requests, time, sys, os, io, csv, re, gzip, datetime as dt, collections, concurrent.futures as cf
sys.path.insert(0, os.path.dirname(__file__)); from scrub import scrub
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; OUT = 'docs/proto/datacol/cocorahs'; os.makedirs(OUT, exist_ok=True)
B = 'https://data.cocorahs.org/export/exportreports.aspx'
W = re.compile(r'(?i)flood|washed? ?out|under ?water|standing water|water (over|on|across|in) (the |my |our )?(road|street|driveway|rt|route)|road(s|way)? (is |was |are |were )?(closed|impass)|impassable|ponding|overflow|over (its|the) banks|culvert|storm drain')
def g(a):
    t, s, e, cty = a
    for k in range(4):
        try:
            r = requests.get(B, params=dict(ReportType=t, dtf=1, Format='CSV', State='MA', County=cty, ReportDateType='reportdate', StartDate=s.strftime('%-m/%-d/%Y'), EndDate=e.strftime('%-m/%-d/%Y'), TimesInGMT='False', responsefields='all'), headers=UA, timeout=150)
            if r.ok: return a, r.text
        except Exception: pass
        time.sleep(8 * (k + 1))
    return a, None
y0, y1 = int(sys.argv[1]), int(sys.argv[2]); jobs = []
for y in range(y0, y1):
    for m in range(1, 13):
        s = dt.date(y, m, 1); e = (s + dt.timedelta(32)).replace(day=1) - dt.timedelta(1)
        if s <= dt.date.today(): jobs += [('Daily', s, min(e, dt.date.today()), c) for c in ('WR', 'MD', 'NF')]
    jobs += [('SigWx', dt.date(y, 1, 1), dt.date(y, 12, 31), c) for c in ('WR', 'MD', 'NF')]
K, N, fail = [], collections.Counter(), []
with cf.ThreadPoolExecutor(3) as ex:
    for (t, s, e, c), x in ex.map(g, jobs):
        if x is None: fail.append((t, str(s), c)); continue
        rd = csv.reader(io.StringIO(re.sub(r'\n\s*\n', '\n', x)), skipinitialspace=True); H = next(rd, [])
        for v in rd:
            if len(v) < 10: continue
            if len(v) > len(H): v = v[:len(H) - 1] + [', '.join(v[len(H) - 1:])]
            d = dict(zip(H, v)); fl = (d.get('Flooding') or '').strip(); no = (d.get('Notes') or '').strip(); N[t, s.year, fl or '-'] += 1
            if not fl and not W.search(no) and t == 'Daily': continue
            K.append([t, d['ObservationDate'], d['ObservationTime'], d['StationNumber'], d['StationName'], d['Latitude'], d['Longitude'], d['TotalPrecipAmt'], fl, d.get('PrecipBegan', ''), d.get('PrecipEnded', ''), d.get('PrecipDurationAmt', ''), d.get('PrecipDurationMin', ''), scrub(no)[:600] if W.search(no) else ''])
with gzip.open(f'{OUT}/cocorahs_{y0}.csv.gz', 'wt', newline='') as f: w = csv.writer(f); w.writerow('report,date,time_local,station,station_name,lat,lon,rain_in,flooding,precip_began,precip_ended,dur_amt_in,dur_min,notes'.split(',')); w.writerows(K)
print(len(K), 'failed', fail); [print(k, v) for k, v in sorted(N.items())]
for r in [r for r in K if r[8] in ('Moderate', 'Severe') or r[13]][:60]: print(r)
