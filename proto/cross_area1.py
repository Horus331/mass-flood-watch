"""CROSS_AREA1 step 0 (2 Jan 2027, reads only, on Actions; the sandbox cannot reach services.arcgis.com): what does the MA Stream Crossing
Project service (USGS with UMass Amherst and MassDEP, ver. 2.0 July 2026, doi 10.5066/P9BL9CW4, CC0) hold? Our crossings_all.json read
only layer 0 (365 modelled sites, 7 in the District 3 box). This lists every layer and table of the same service (the URL in
crossings_all.json sources 'P'), its fields and how many features fall in the District 3 box. No model input; nothing live changes.

    python proto/cross_area1.py layers --out docs/proto/culverts/cross_area1_layers.json
"""
import argparse, json, os
import requests
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {'User-Agent': 'mfw-research-check'}
BOX = (-72.35, 41.95, -71.25, 42.80)      # lon/lat around the District 3 box


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('cmd'); ap.add_argument('--out', required=True); a = ap.parse_args()
    src = json.load(open(os.path.join(ROOT, 'docs', 'network', 'crossings_all.json')))['sources']['P']['url']
    svc = src.rsplit('/FeatureServer', 1)[0] + '/FeatureServer'
    S = requests.get(svc, params={'f': 'json'}, headers=UA, timeout=60).json(); out = dict(service=svc, description=(S.get('serviceDescription') or '')[:600], layers=[])
    for L in (S.get('layers') or []) + (S.get('tables') or []):
        u = f"{svc}/{L['id']}"; M = requests.get(u, params={'f': 'json'}, headers=UA, timeout=60).json()
        q = dict(where='1=1', returnCountOnly='true', f='json'); n_all = requests.get(u + '/query', params=q, headers=UA, timeout=60).json().get('count')
        n_box = None
        if M.get('geometryType'):
            q.update(geometry=','.join(map(str, BOX)), geometryType='esriGeometryEnvelope', inSR='4326', spatialRel='esriSpatialRelIntersects')
            n_box = requests.get(u + '/query', params=q, headers=UA, timeout=60).json().get('count')
        out['layers'].append(dict(id=L['id'], name=L.get('name'), geometry=M.get('geometryType'), count=n_all, count_d3_box=n_box,
                                  fields=[(f['name'], f.get('alias'), f.get('type')) for f in M.get('fields') or []]))
        print(L['id'], L.get('name'), M.get('geometryType'), n_all, n_box, flush=True)
    os.makedirs(os.path.dirname(a.out), exist_ok=True); json.dump(out, open(a.out, 'w'), indent=1)


if __name__ == '__main__':
    main()
