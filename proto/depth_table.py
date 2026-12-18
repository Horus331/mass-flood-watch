"""Every road-depth observation with a depth bound in District 3, all storms we hold labels for (DEPTH1 collection step; rules of
proto/depth_obs.py bound(), fixed 3 Dec 2026, unchanged). Locked protocol storms are left out. Data only: nothing is compared here.

    python proto/depth_table.py   -> docs/proto/depth/road_depths_d3.csv and road_depths_d3.json (counts)
"""
import csv, glob, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'proto')); import depth_obs as DO, live_feeds as LF
LOCK = {'aug2015', 'aug2018', 'aug2020', 'jul2018', 'oct2016', 'oct2016cold'}


def main():
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'proto', 'data', 'labels_*.csv'))):
        storm = os.path.basename(f)[7:].rsplit('_', 1)[0]
        if storm in LOCK: continue
        for r in csv.DictReader(open(f)):
            rule, lo, hi = DO.bound((r.get('quote') or '') + ' ' + (r.get('name') or ''))
            if rule == 'S': continue
            try: lon, lat = float(r['lon']), float(r['lat'])
            except (TypeError, ValueError, KeyError): continue
            rows.append(dict(storm=storm, id=r.get('id'), road=r.get('road'), rule=rule, lo_m=lo, hi_m=hi, lon=lon, lat=lat,
                             coord_quality=r.get('coord_quality'), source=r.get('source'), src_class=r.get('src_class') or '', time_local=r.get('time_local')))
    T = LF.town_of_points([r['lon'] for r in rows], [r['lat'] for r in rows])
    rows = [dict(r, town=t) for r, t in zip(rows, T) if t]
    K = ['storm', 'id', 'road', 'town', 'rule', 'lo_m', 'hi_m', 'lon', 'lat', 'coord_quality', 'source', 'src_class', 'time_local']
    with open(os.path.join(ROOT, 'docs', 'proto', 'depth', 'road_depths_d3.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=K); w.writeheader(); w.writerows(rows)
    by = {}
    for r in rows: by.setdefault(r['storm'], {}).setdefault(r['rule'], 0); by[r['storm']][r['rule']] += 1
    S = dict(rows=len(rows), storms=len(by), by_rule={k: sum(1 for r in rows if r['rule'] == k) for k in 'QRO'}, by_storm=by)
    json.dump(S, open(os.path.join(ROOT, 'docs', 'proto', 'depth', 'road_depths_d3.json'), 'w'), indent=1); print(json.dumps({k: v for k, v in S.items() if k != 'by_storm'}))


if __name__ == '__main__':
    main()
