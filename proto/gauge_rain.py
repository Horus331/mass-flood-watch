"""P5 d-gauges-rain (data only): daily rain-gauge totals (GHCN-Daily, incl. CoCoRaHS and COOP stations) around District 3 for the
District storms, from the NCEI Access Data Service. No model use and no bias number here: comparing the gauges with MRMS and any
correction enter only under a pre-registered test (P4). Note for that test: MRMS Pass2 is itself gauge-corrected, so some of these
gauges are not independent of the radar product.

    python proto/gauge_rain.py fetch --out docs/proto/obs/gauge_rain
"""
import argparse, json, os, sys, time
from datetime import datetime, timedelta

URL = 'https://www.ncei.noaa.gov/access/services/data/v1'
SEARCH = 'https://www.ncei.noaa.gov/access/services/search/v1/data'   # station ids in the box (the data service needs explicit stations)
BBOX = '42.75,-72.35,41.95,-71.25'            # N,W,S,E around MassDOT District 3 (+ margin)
UA = {'User-Agent': 'mass-flood-watch research (github.com/Horus331/mass-flood-watch)'}
STORMS = {'sep2023': '2023-09-11T16:00Z/36', 'aug2021': '2021-08-19T09:00Z/18', 'aug2023b': '2023-08-18T05:00Z/18',
          'jul2021': '2021-07-09T08:00Z/18', 'sep2021': '2021-09-01T18:00Z/24', 'sep2022': '2022-09-05T06:00Z/18',
          'jul2023': '2023-07-14T08:00Z/18', 'aug2023': '2023-08-08T07:00Z/18', 'aug2026': '2026-08-03T04:00Z/18'}


def window(spec):
    t0, h = spec.split('/'); t0 = datetime.strptime(t0, '%Y-%m-%dT%H:%MZ'); t1 = t0 + timedelta(hours=int(h))
    # GHCN-D days are observer days (often 7 AM local), so take the calendar day before the start through the day after the end
    return (t0 - timedelta(days=1)).strftime('%Y-%m-%d'), (t1 + timedelta(days=1)).strftime('%Y-%m-%d')


def get_rows(requests, s, p):
    for k in range(4):
        try:
            r = requests.get(URL, params=p, timeout=180, headers=UA)
            if 400 <= r.status_code < 500:
                print(s, 'HTTP', r.status_code, r.text[:400])
                if 'includeStationName' in p: p = {kk: vv for kk, vv in p.items() if kk not in ('includeStationName', 'includeAttributes')}; continue
                return None
            r.raise_for_status(); return r.json()
        except Exception as e:
            print(s, 'retry', k, repr(e)[:150]); time.sleep(15 * (k + 1))
    return None


def cmd_fetch(a):
    import requests
    os.makedirs(a.out, exist_ok=True); summary = {}
    for s, spec in STORMS.items():
        d0, d1 = window(spec)
        try:
            q = dict(dataset='daily-summaries', bbox=BBOX, startDate=d0 + 'T00:00:00', endDate=d1 + 'T23:59:59', dataTypes='PRCP', limit=1000)
            J = requests.get(SEARCH, params=q, timeout=180, headers=UA).json()
            ids = sorted({st['id'] for r_ in J.get('results', []) for st in (r_.get('stations') or [])})
        except Exception as e:
            print(s, 'station search failed', repr(e)[:200]); ids = []
        print(s, 'stations found', len(ids))
        if not ids: summary[s] = dict(error='no stations from the NCEI search service'); continue
        rows = []
        for c in range(0, len(ids), 50):
            rows_c = get_rows(requests, s, dict(dataset='daily-summaries', dataTypes='PRCP', stations=','.join(ids[c:c + 50]), startDate=d0, endDate=d1,
                                                format='json', units='metric', includeStationLocation='1', includeStationName='1', includeAttributes='1'))
            if rows_c is None: rows = None; break
            rows += rows_c
        if rows is None:
            summary[s] = dict(error='NCEI data request failed'); continue

        st = {}
        for x in rows:
            sid = x.get('STATION'); v = x.get('PRCP')
            if sid is None: continue
            e = st.setdefault(sid, dict(name=x.get('NAME'), lat=float(x.get('LATITUDE')), lon=float(x.get('LONGITUDE')), days={}))
            if v not in (None, ''): e['days'][x.get('DATE')] = dict(mm=float(v), attr=x.get('PRCP_ATTRIBUTES'))
        for e in st.values(): e['total_mm'] = round(sum(d['mm'] for d in e['days'].values()), 1); e['n_days'] = len(e['days'])
        json.dump(dict(storm=s, window=[d0, d1], source=URL + ' daily-summaries PRCP (GHCN-Daily)', bbox=BBOX, stations=st),
                  open(os.path.join(a.out, f'{s}.json'), 'w'), indent=0)
        tot = sorted(e['total_mm'] for e in st.values() if e['n_days'])
        summary[s] = dict(window=[d0, d1], stations=len(st), with_data=len(tot), max_total_mm=tot[-1] if tot else None,
                          median_total_mm=tot[len(tot) // 2] if tot else None)
        print(s, summary[s])
    json.dump(dict(source=URL, bbox=BBOX, note='data only; no MRMS comparison here', storms=summary), open(os.path.join(a.out, 'SUMMARY.json'), 'w'), indent=1)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('fetch'); p.add_argument('--out', required=True); a = ap.parse_args()
    cmd_fetch(a)
