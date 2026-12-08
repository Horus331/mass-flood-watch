"""P5 d-frost (data only): station soil temperature near District 3 (NRCS SCAN via the AWDB REST API), for a frozen-ground state per
storm / forecast cycle later. Nothing enters the model here; a frozen-ground state is used only after its own pre-registered test.

    python proto/frost_fetch.py --out docs/proto/obs/frost
"""
import argparse, json, math, os, time

API = 'https://wcc.sc.egov.usda.gov/awdbRestApi/services/v1'
CENTER = (42.35, -71.80)        # District 3, roughly
UA = {'User-Agent': 'mass-flood-watch research (github.com/Horus331/mass-flood-watch)'}


def get(requests, url, params):
    for k in range(3):
        try:
            r = requests.get(url, params=params, timeout=180, headers=UA)
            if 400 <= r.status_code < 500: print('HTTP', r.status_code, r.text[:400]); return None
            r.raise_for_status(); return r.json()
        except Exception as e:
            print('retry', k, repr(e)[:150]); time.sleep(15 * (k + 1))
    return None


def main():
    import requests
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--begin', default='2018-10-01'); ap.add_argument('--end', default='2026-12-05')
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    S = []
    # one state per request (the combined request timed out at the server, 6 Dec).  The stations endpoint has no stateCds parameter (that
    # was attempts 1-3): state and network are chosen with stationTriplets wildcards, stationId:stateCode:networkCode (AWDB REST API spec)
    for st in ('MA', 'NH', 'VT', 'CT', 'RI', 'NY'):
        S += get(requests, f'{API}/stations', dict(stationTriplets=f'*:{st}:SCAN,*:{st}:SNTL', elements='STO:*', activeOnly='false')) or []
    if not S: raise SystemExit('no stations returned; nothing written')
    def km(s):
        la, lo = float(s.get('latitude') or 0), float(s.get('longitude') or 0)
        return 6371 * math.hypot(math.radians(la - CENTER[0]), math.radians(lo - CENTER[1]) * math.cos(math.radians(CENTER[0])))
    S = sorted([dict(s, dist_km=round(km(s), 1)) for s in S], key=lambda s: s['dist_km'])
    near = [s for s in S if s['dist_km'] <= 250]
    print(len(S), 'stations with soil temperature;', len(near), 'within 250 km:', [(s.get('stationTriplet'), s.get('name'), s['dist_km']) for s in near][:20])
    data = {}
    for s in near:
        D = get(requests, f'{API}/data', dict(stationTriplets=s['stationTriplet'], elements='STO:*', duration='DAILY', beginDate=a.begin, endDate=a.end))
        if D: data[s['stationTriplet']] = D; print(s['stationTriplet'], 'series:', sum(len(x.get('data', [])) for x in D))
    json.dump(dict(source=API, begin=a.begin, end=a.end, stations=near, data=data), open(os.path.join(a.out, 'soil_temperature.json'), 'w'))
    json.dump(dict(source=API, n_stations_soil_temp=len(S), within_250km=[dict(id=s.get('stationTriplet'), name=s.get('name'), dist_km=s['dist_km'],
               got_data=s.get('stationTriplet') in data) for s in near]), open(os.path.join(a.out, 'SUMMARY.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
