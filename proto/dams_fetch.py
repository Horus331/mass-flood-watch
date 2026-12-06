"""P5 d-dams (data only): MassGIS / DCR Office of Dam Safety dams layer around District 3. No model use here: dams as storage /
outlet structures enter only under their own pre-registered step (P4).

    python proto/dams_fetch.py --out docs/proto/obs/dams
"""
import argparse, collections, json, os, time

SVC = 'https://services1.arcgis.com/hGdibHYSPO59RG1h/ArcGIS/rest/services/Dams/FeatureServer'
BOX = (-72.35, 41.95, -71.25, 42.75)      # W, S, E, N around District 3 (+ margin)


def main():
    import requests
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    L = requests.get(SVC, params=dict(f='json'), timeout=120).json()
    layers = [(l['id'], l['name']) for l in L.get('layers', [])]; print('layers', layers)
    out = dict(source=SVC, box_WSEN=BOX, layers={})
    for lid, name in layers:
        feats = []; off = 0
        while True:
            p = dict(where='1=1', geometry=','.join(map(str, BOX)), geometryType='esriGeometryEnvelope', inSR=4326, outSR=4326,
                     spatialRel='esriSpatialRelIntersects', outFields='*', f='geojson', resultOffset=off, resultRecordCount=2000)
            for k in range(4):
                try:
                    r = requests.get(f'{SVC}/{lid}/query', params=p, timeout=180); r.raise_for_status(); J = r.json(); break
                except Exception as e:
                    print('retry', k, repr(e)[:150]); time.sleep(15 * (k + 1))
            else:
                raise SystemExit('query failed 4 times')
            F = J.get('features', []); feats += F; off += len(F)
            if not F or not (J.get('exceededTransferLimit') or (J.get('properties') or {}).get('exceededTransferLimit')): break
        fn = f'dams_layer{lid}.geojson'
        json.dump(dict(type='FeatureCollection', features=feats), open(os.path.join(a.out, fn), 'w'))
        keys = sorted({k for f in feats for k in (f.get('properties') or {})})
        haz = [k for k in keys if 'HAZ' in k.upper()]
        cnt = collections.Counter(str((f.get('properties') or {}).get(haz[0])) for f in feats) if haz else {}
        out['layers'][name] = dict(id=lid, file=fn, n=len(feats), fields=keys, hazard_field=haz[0] if haz else None, by_hazard=dict(cnt))
        print(name, len(feats), haz, dict(cnt))
    json.dump(out, open(os.path.join(a.out, 'SUMMARY.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
