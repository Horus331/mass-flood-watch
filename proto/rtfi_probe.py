"""USGS Real-Time Flood Impacts (RTFI) in District 3: impact locations near USGS gauges and the gauge height at which each floods.

Open API, no key (https://api.waterdata.usgs.gov/rtfi-api/openapi.json). Descriptive label source for the 24 Dec 2026 storm only
(PREREG Op note 32): not a scored source.
    python proto/rtfi_probe.py points  --out docs/proto/obs/rtfi            # District 3 impact locations (+ which road segment within 60 m)
    python proto/rtfi_probe.py flooding --start 2026-12-24 --end 2026-12-26 --out docs/proto/obs/rtfi   # locations flagged flooding
"""
import os, sys, json, argparse, requests
API = 'https://api.waterdata.usgs.gov/rtfi-api'
BBOX = '-72.35,41.98,-71.28,42.76'      # lon/lat box around MassDOT District 3 (box 128000,856000,206000,946000 EPSG:26986, rounded out)

def get(path, **q):
    r = requests.get(API + path, params=q, timeout=60, headers={'User-Agent': 'mass-flood-watch research'}); r.raise_for_status(); return r.json()

def in_d3(features):
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); out = []
    for f in features:
        lon, lat = f['geometry']['coordinates'][:2]; x, y = tr.transform(lon, lat)
        if 128000 <= x <= 206000 and 856000 <= y <= 946000: f['properties']['x'] = round(x); f['properties']['y'] = round(y); out.append(f)
    return out

def cmd_points(a):
    try: print('MA count:', get('/referencepoints/count/state/MA'))
    except Exception as e: print('MA count failed:', repr(e)[:200])
    try: print('totals by state:', json.dumps(get('/referencepoints/count/totals-by-state'))[:1500])
    except Exception as e: print('totals failed:', repr(e)[:200])
    G = get('/referencepoints/geojson', bbox=BBOX)
    if not G.get('features'): G = get('/referencepoints/geojson'); print('bbox query empty; whole set', len(G.get('features', [])))
    F = in_d3(G.get('features', []))
    os.makedirs(a.out, exist_ok=True)
    json.dump(dict(type='FeatureCollection', source=API + '/referencepoints/geojson', bbox=BBOX, features=F), open(os.path.join(a.out, 'rtfi_d3_points.geojson'), 'w'), indent=1)
    rows = [{k: f['properties'].get(k) for k in ('rp_id', 'site_name', 'rp_name', 'description', 'nwis_id', 'nws_id', 'rp_elevation', 'unit', 'active', 'days_flooded', 'range_max_value', 'range_max_date')} for f in F]
    json.dump(dict(n_in_box=len(G.get('features', [])), n_d3=len(F), points=rows), open(os.path.join(a.out, 'rtfi_d3_summary.json'), 'w'), indent=1)
    print(len(G.get('features', [])), 'in box;', len(F), 'in District 3'); [print(' ', r['nwis_id'], r['site_name'], '|', r['rp_name'], '|', (r['description'] or '')[:80]) for r in rows]

def cmd_flooding(a):
    G = get('/referencepoints/flooding/geojson', start_date=a.start, end_date=a.end, bbox=BBOX); F = in_d3(G.get('features', []))
    os.makedirs(a.out, exist_ok=True)
    json.dump(dict(type='FeatureCollection', source=API + '/referencepoints/flooding/geojson', window=[a.start, a.end], features=F),
              open(os.path.join(a.out, f'rtfi_d3_flooding_{a.start}_{a.end}.geojson'), 'w'), indent=1)
    print(len(F), 'District 3 impact locations flagged flooding', a.start, a.end)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('points'); p.add_argument('--out', required=True)
    p = sp.add_parser('flooding'); p.add_argument('--start', required=True); p.add_argument('--end', required=True); p.add_argument('--out', required=True)
    a = ap.parse_args(); {'points': cmd_points, 'flooding': cmd_flooding}[a.cmd](a)
