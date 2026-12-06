"""P5 d-fema-xs (data only): FEMA National Flood Hazard Layer cross-sections (and profile baselines) around District 3, from the public
NFHL map service. These carry the effective studies' cross-section lines and their 1 % water-surface elevations, not the channel
geometry itself (that sits in the study models / BLE downloads); a first step toward checking channel beds at the gauges (P4 only).

    python proto/fema_xs_fetch.py --out docs/proto/obs/fema_xs
"""
import argparse, json, os, time

SVC = 'https://hazards.fema.gov/arcgis/rest/services/public/NFHL/MapServer'
BOX = (-72.35, 41.95, -71.25, 42.75)     # W, S, E, N around District 3
WANT = ('cross-sections', 'profile baselines', 'base flood elevations')
UA = {'User-Agent': 'mass-flood-watch research (github.com/Horus331/mass-flood-watch)'}


def get(requests, url, params):
    for k in range(3):
        try:
            r = requests.get(url, params=params, timeout=240, headers=UA)
            if 400 <= r.status_code < 500: print('HTTP', r.status_code, r.text[:300]); return None
            r.raise_for_status(); return r.json()
        except Exception as e:
            print('retry', k, repr(e)[:150]); time.sleep(20 * (k + 1))
    return None


def main():
    import requests
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    M = get(requests, SVC, dict(f='json'))
    if not M: raise SystemExit('NFHL service description not reachable; nothing written')
    L = [(l['id'], l['name']) for l in M.get('layers', []) if l.get('name', '').lower() in WANT]
    print('layers:', L)
    if not L: raise SystemExit('wanted layers not found; nothing written')
    summ = {}
    for lid, name in L:
        feats, off = [], 0
        while True:
            J = get(requests, f'{SVC}/{lid}/query', dict(where='1=1', geometry=','.join(map(str, BOX)), geometryType='esriGeometryEnvelope', inSR=4326,
                                                          outSR=4326, spatialRel='esriSpatialRelIntersects', outFields='*', f='geojson',
                                                          resultOffset=off, resultRecordCount=1000))
            if J is None: break
            F = J.get('features', []); feats += F; off += len(F)
            if not F or len(F) < 1000: break
        fn = name.lower().replace(' ', '_').replace('-', '_') + '.geojson'
        json.dump(dict(type='FeatureCollection', features=feats), open(os.path.join(a.out, fn), 'w'))
        keys = sorted({k for f in feats for k in (f.get('properties') or {})})
        summ[name] = dict(layer=lid, file=fn, n=len(feats), fields=keys); print(name, len(feats))
    if not any(v['n'] for v in summ.values()): raise SystemExit('no features returned; nothing written')
    json.dump(dict(source=SVC, box_WSEN=BOX, layers=summ), open(os.path.join(a.out, 'SUMMARY.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
