"""Side sources for the fire water-call study. Runs on GitHub Actions. Prints counts only.
  worcester : City of Worcester open data fire incidents (street name, zip, time; no house numbers are kept)
  rain      : hourly airport rain (IEM ASOS) and daily 4 km rain (PRISM through ACIS) over District 3, 2014-2025
Usage: side_fetch.py worcester|rain OUTDIR
"""
import csv, gzip, json, os, re, sys, time, urllib.parse, urllib.request
from collections import Counter
UA = {'User-Agent': 'mass-flood-watch research script'}


def get(u, data=None, tries=4):
    for k in range(tries):
        try: return urllib.request.urlopen(urllib.request.Request(u, data=data, headers=UA), timeout=180).read()
        except Exception as e: err = e; time.sleep(3 * (k + 1))
    raise err


def worcester(out):
    S = 'https://services1.arcgis.com/j8dqo2DJE7mVUBU1/arcgis/rest/services/'
    W = re.compile(r'water|flood|weather|storm|ice|basement|cellar|pump|leak', re.I)
    with gzip.open(os.path.join(out, 'worcester_fire.csv.gz'), 'wt', newline='') as fo:
        w = csv.writer(fo); w.writerow('src date time department type street zip'.split())
        for n in ('Fire_Incidents_2015_to_2020', 'Worcester_Fire_Incidents_-_2015_to_Present'):
            C = Counter(); D = Counter(); last = -1; tot = 0; ex = []
            while True:
                q = urllib.parse.urlencode(dict(where=f'ObjectId>{last}', outFields='*', returnGeometry='false', orderByFields='ObjectId', resultRecordCount=2000, f='json'))
                J = json.loads(get(f'{S}{n}/FeatureServer/0/query?{q}')); F = J.get('features', [])
                if not F: print(n, 'end', str(J.get('error'))[:200]); break
                for f in F:
                    a = f['attributes']; last = max(last, a['ObjectId']); tot += 1; t = a['Incident_Type'] or ''; C[t] += 1; D[(a['Date_Logged'] or '')[:12]] += 1
                    if W.search(t):
                        loc = re.sub(r'^\s*\d+[\w-]*\s+', '', a['Location'] or '')          # never keep a leading house number
                        w.writerow([n[:4] + n[-7:], a['Date_Logged'], a['Time_Logged'], a['Department'], t, loc, a['ZipCode']])
            print(n, tot, 'dates like', list(D)[:2], list(D)[-2:]); print([x for x in C.most_common(400) if W.search(x[0])]); print('types', len(C), C.most_common(25))


def rain(out):
    st = 'ORH FIT BED OWD ASH ORE BAF OWD PVD SFZ BOS CEF'.split()
    q = [('network', x) for x in ('MA_ASOS', 'NH_ASOS', 'RI_ASOS')] + [('station', s) for s in dict.fromkeys(st)] + [('year1', 2014), ('month1', 1), ('day1', 1), ('year2', 2026), ('month2', 1), ('day2', 1), ('tz', 'Etc/UTC'), ('lalo', 1), ('st', 1)]
    try:
        b = get('https://mesonet.agron.iastate.edu/cgi-bin/request/hourlyprecip.py?' + urllib.parse.urlencode(q)); open(os.path.join(out, 'asos_hourly.csv'), 'wb').write(b)
        L = b.decode().splitlines(); print('asos', len(L), L[:3], Counter(x.split(',')[0] for x in L))
    except Exception as e: print('asos failed', repr(e))
    G = {}
    for y in range(2014, 2026):
        p = dict(bbox='-72.45,41.95,-71.05,42.78', sdate=f'{y}-01-01', edate=f'{y}-12-31', grid='21', elems=[dict(name='pcpn')], meta='ll')
        J = json.loads(get('https://data.rcc-acis.org/GridData', data=urllib.parse.urlencode({'params': json.dumps(p)}).encode())); print('prism', y, len(J.get('data', [])), J.get('error'))
        G['meta'] = J['meta']; G[str(y)] = J['data']
    with gzip.open(os.path.join(out, 'prism_daily.json.gz'), 'wt') as f: json.dump(G, f)


if __name__ == '__main__': os.makedirs(sys.argv[2], exist_ok=True); globals()[sys.argv[1]](sys.argv[2])
