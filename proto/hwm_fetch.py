"""P5 d-hwm (data only): USGS high-water marks (STN Flood Event Viewer services) in and around District 3.
USGS said none were surveyed for Sept 2023; this lists what exists for other events, for the P3 depth table (added only under its rules).

    python proto/hwm_fetch.py --out docs/proto/obs/hwm
"""
import argparse, json, os, time

URL = 'https://stn.wim.usgs.gov/STNServices/HWMs/FilteredHWMs.json'
EVENTS = 'https://stn.wim.usgs.gov/STNServices/Events.json'
BOX = (41.95, -72.35, 42.75, -71.25)     # S, W, N, E around District 3 (+ margin)
UA = {'User-Agent': 'mass-flood-watch research (github.com/Horus331/mass-flood-watch)'}


def get(requests, url, params=None):
    for k in range(4):
        try:
            r = requests.get(url, params=params, timeout=180, headers=UA)
            if 400 <= r.status_code < 500: print('HTTP', r.status_code, r.text[:300]); return None
            r.raise_for_status(); return r.json()
        except Exception as e:
            print('retry', k, repr(e)[:150]); time.sleep(15 * (k + 1))
    return None


def main():
    import requests
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    H = get(requests, URL, dict(States='MA')) or []
    E = {e.get('event_id'): e for e in (get(requests, EVENTS) or [])}
    S, W, N, Ea = BOX; keep = []
    for h in H:
        try: la, lo = float(h.get('latitude_dd') or h.get('latitude')), float(h.get('longitude_dd') or h.get('longitude'))
        except (TypeError, ValueError): continue
        if S <= la <= N and W <= lo <= Ea:
            ev = E.get(h.get('event_id'), {}); h['_event_name'] = ev.get('event_name'); h['_event_start'] = ev.get('event_start_date'); keep.append(h)
    by = {}
    for h in keep: by.setdefault(h.get('_event_name') or str(h.get('event_id')), []).append(h)
    json.dump(dict(source=URL, box_SWNE=BOX, n_ma=len(H), n_box=len(keep), hwms=keep), open(os.path.join(a.out, 'hwm_district3.json'), 'w'), indent=0)
    summ = {k: dict(n=len(v), start=v[0].get('_event_start'), with_elev=sum(1 for h in v if h.get('elev_ft') not in (None, '')),
                    with_height_above_gnd=sum(1 for h in v if h.get('height_above_gnd') not in (None, ''))) for k, v in sorted(by.items())}
    json.dump(dict(source=URL, n_ma=len(H), n_box=len(keep), events=summ), open(os.path.join(a.out, 'SUMMARY.json'), 'w'), indent=1)
    print(len(H), 'MA HWMs;', len(keep), 'in the box'); print(json.dumps(summ, indent=1)[:3000])


if __name__ == '__main__':
    main()
