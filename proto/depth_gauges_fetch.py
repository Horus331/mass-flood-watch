"""Measured water levels for the open storms and a fresh District 3 high-water-mark check (DEPTH1 tier B, docs/proto/depth/PREREG_DEPTH1.md).

Run on a GitHub runner (the sandbox cannot reach USGS):
    python proto/depth_gauges_fetch.py gauges [--only id,id]   -> docs/proto/obs/gauges_<id>.json for the 69 open storms (USGS 15-min stage + flow
                                                       in each run box over the run window plus a day; proto/obs_fetch.gauges, unchanged)
    python proto/depth_gauges_fetch.py stn                     -> docs/proto/depth/stn_d3_check.json (every USGS STN high-water mark in MA, counted
                                                       inside District 3 towns, by event)
Data only: nothing is tuned on it.
"""
import argparse, datetime as dt, json, os, sys, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'proto'))


def storms():
    if '--hist' in sys.argv:     # storms before MRMS (docs/proto/obs/catalog_hist.json, docs/proto/depth/PREREG_HWM2010.md)
        return json.load(open(os.path.join(ROOT, 'docs', 'proto', 'obs', 'catalog_hist.json')))['events']
    P = json.load(open(os.path.join(ROOT, 'proto', 'turing', 'plans', 'open_ga3_v1.json')))
    ids = [t['storm'] for t in P['tasks']]
    C = {e['id']: e for e in json.load(open(os.path.join(ROOT, 'docs', 'proto', 'obs', 'catalog_open.json')))['events']}
    return [C[i] for i in ids if i in C]


def gauges(only=None):
    import obs_fetch as OF
    from pyproj import Transformer
    tr = Transformer.from_crs(26986, 4326, always_xy=True); out = {}
    for e in storms():
        if only and e['id'] not in only: continue
        f = os.path.join(ROOT, 'docs', 'proto', 'obs', f"gauges_{e['id']}.json")
        if os.path.exists(f): out[e['id']] = 'kept'; continue
        x0, y0, x1, y1 = e['box_26986']; (w, s), (E_, n) = tr.transform(x0, y0), tr.transform(x1, y1)
        t0 = dt.datetime.strptime(e['t0'], '%Y-%m-%dT%H:%MZ'); t1 = t0 + dt.timedelta(hours=int(e['hours']))
        a, b = (t0 - dt.timedelta(days=1)).strftime('%Y-%m-%d'), (t1 + dt.timedelta(days=1)).strftime('%Y-%m-%d')
        try:
            G, used = OF.gauges([w, s, E_, n], a, b)
        except Exception as ex:
            print(e['id'], 'failed', repr(ex)[:120]); out[e['id']] = 'failed'; continue
        json.dump(dict(bbox=[w, s, E_, n], start=a, end=b, gauges=list(G.values())), open(f, 'w'))
        out[e['id']] = f'{len(G)} gauges via {used}'; print(e['id'], out[e['id']]); time.sleep(1)
    json.dump(out, open(os.path.join(ROOT, 'docs', 'proto', 'depth', 'gauges_fetch_log_hist.json' if '--hist' in sys.argv else 'gauges_fetch_log.json'), 'w'), indent=1)


def stn():
    import requests, live_feeds as LF
    B = 'https://api.waterdata.usgs.gov/stnservices'
    def get(u):
        for k in range(4):
            r = requests.get(u, timeout=180, headers={'Accept': 'application/json'})
            if r.status_code == 200:
                try: return r.json()
                except Exception: pass
            print('http', r.status_code, u); time.sleep(5 + 5 * k)
    ev = {(e.get('event_id') or e.get('id')): e for e in (get(f'{B}/events/') or [])}
    hw = get(f'{B}/hwms/filteredhwms/?States=MA') or []
    pts = [(x.get('longitude_dd'), x.get('latitude_dd')) for x in hw]
    ok = [i for i, p in enumerate(pts) if p[0] is not None and p[1] is not None]
    towns = LF.town_of_points([pts[i][0] for i in ok], [pts[i][1] for i in ok])
    D3 = [dict(id=hw[i]['hwm_id'] if 'hwm_id' in hw[i] else hw[i].get('id'), event=hw[i].get('event_id') or hw[i].get('event'),
               event_name=(lambda e_: e_.get('event_name') or e_.get('name'))(ev.get(hw[i].get('event_id') or hw[i].get('event')) or {}) or hw[i].get('eventName'), town=t,
               lat=pts[i][1], lon=pts[i][0], elev_ft=hw[i].get('elev_ft'), height_above_gnd=hw[i].get('height_above_gnd') or hw[i].get('height_above_ground'),
               waterbody=hw[i].get('waterbody'), location=(hw[i].get('hwm_locationdescription') or hw[i].get('location_description') or '')[:100])
          for i, t in zip(ok, towns) if t]
    by = {}
    for r in D3: by[str(r['event_name'])] = by.get(str(r['event_name']), 0) + 1
    json.dump(dict(source=B + '/hwms/filteredhwms/?States=MA', fetched=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), ma_marks=len(hw),
                   d3_marks=len(D3), d3_by_event=by, d3=D3), open(os.path.join(ROOT, 'docs', 'proto', 'depth', 'stn_d3_check.json'), 'w'), indent=1)
    print('MA marks', len(hw), 'inside District 3 towns', len(D3), by)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('what', choices=['gauges', 'stn']); ap.add_argument('--only', default=''); ap.add_argument('--hist', action='store_true')
    a = ap.parse_args(); os.makedirs(os.path.join(ROOT, 'docs', 'proto', 'depth'), exist_ok=True)
    gauges(set(filter(None, a.only.split(',')))) if a.what == 'gauges' else stn()
