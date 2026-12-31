"""Dated river floods on named roads: the NWS says at which gauge height a named road floods (river_roads.csv, quoted), the USGS gauge says when that height was reached.
INFERRED, not seen: nobody reported these. Good for 'when', only as good as the NWS wording for 'where'."""
import requests, csv, os, time, datetime as dt, concurrent.futures as cf, collections, sys
UA = {'User-Agent': 'flood-research-bot/1.0 (academic flood research)'}; OUT = 'docs/proto/datacol/riverroads'; os.makedirs(OUT, exist_ok=True)
R = list(csv.DictReader(open('proto/datacol/river_roads.csv'))); G = sorted({r['usgs'] for r in R} | {'01095220', '01097000', '01110500', '01094400'})
def g(a):
    s, y = a
    for k in range(4):
        try:
            r = requests.get('https://waterservices.usgs.gov/nwis/iv/', params=dict(format='json', sites=s, parameterCd='00065', startDT=f'{y}-01-01T00:00Z', endDT=f'{y}-12-31T23:59Z'), headers=UA, timeout=120)
            if r.ok: return a, [(p['dateTime'], float(p['value'])) for t in r.json()['value']['timeSeries'] for v in t['values'] for p in v['value'] if float(p['value']) > -999]
            if r.status_code == 404: return a, []
        except Exception as e: pass
        time.sleep(5 * (k + 1))
    return a, None
H = collections.defaultdict(list); bad = []
with cf.ThreadPoolExecutor(4) as ex:
    for (s, y), v in ex.map(g, [(s, y) for s in G for y in range(2007, 2027)]):
        if v is None: bad.append((s, y))
        else: H[s] += [(dt.datetime.fromisoformat(t).astimezone(dt.timezone.utc), x) for t, x in v]
print('failed', bad); 
for s in G: h = H[s]; print(s, len(h), (str(min(h)[0])[:10], str(max(h)[0])[:10], 'max', max(x for _, x in h), 'median', sorted(x for _, x in h)[len(h) // 2]) if h else '')
O = []
for r in R:
    th = float(r['stage_ft']); cur = None
    for t, x in sorted(H[r['usgs']]):
        if x >= th:
            if cur and (t - cur[1]).total_seconds() <= 12 * 3600: cur[1] = t; cur[2] = max(cur[2], x)
            else:
                if cur: O.append((r, cur))
                cur = [t, t, x]
    if cur: O.append((r, cur))
with open(f'{OUT}/river_road_floods.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow('town,road,place,start_utc,end_utc,peak_ft,threshold_ft,usgs,lid,evidence'.split(','))
    for r, c in O: w.writerow([r['town'], r['road'], r['cross_or_place'], c[0].strftime('%Y-%m-%dT%H:%MZ'), c[1].strftime('%Y-%m-%dT%H:%MZ'), c[2], r['stage_ft'], r['usgs'], r['lid'], 'inferred: NWS road threshold + USGS stage'])
print(len(O), 'road-floods'); print(collections.Counter((r['town'], r['road']) for r, c in O)); print(collections.Counter(c[0].strftime('%Y-%m') for r, c in O))
