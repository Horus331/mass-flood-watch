"""Download a town's public drainage layers from an ArcGIS FeatureServer, with provenance (docs/proto/marlborough/RESULTS.md §3).

    python proto/drainage_fetch.py --town marlborough \
        --service https://services3.arcgis.com/bpeS3swje8g57sok/arcgis/rest/services/Drainage_Data_Public_View/FeatureServer \
        --layers 0,3,4,7,8,9,15,83,1042,1047,1048 --out data/drainage/marlborough

Public services only: plain GET queries, no token, nothing bypassed. Each layer -> <out>/<layer id>_<slug>.geojson (EPSG:4326, all
attributes), and <out>/provenance.json (service URL, layer names, fields, counts, the service's own last-edit date, copyright text, time of
download).  Paged by objectId so every feature is fetched even past maxRecordCount.
"""
import argparse, datetime as dt, json, os, re, time
import requests

UA = {'User-Agent': 'MassFloodWatch research (WPI); public data download'}


def get(url, post=False, **p):
    for k in range(5):
        try:
            r = (requests.post(url, data=p, headers=UA, timeout=180) if post else requests.get(url, params=p, headers=UA, timeout=120))
            r.raise_for_status(); j = r.json()
            if 'error' in j: raise RuntimeError(j['error'])
            return j
        except Exception as e:
            if k == 4: raise
            time.sleep(5 * (k + 1))


def fetch_layer(svc, lid):
    meta = get(f'{svc}/{lid}', f='json')
    ids = get(f'{svc}/{lid}/query', where='1=1', returnIdsOnly='true', f='json')
    oid = ids.get('objectIdFieldName'); allids = sorted(ids.get('objectIds') or [])
    step = min(int(meta.get('maxRecordCount') or 1000), 1000); feats = []
    for i in range(0, len(allids), step):
        chunk = allids[i:i + step]
        j = get(f'{svc}/{lid}/query', post=True, objectIds=','.join(map(str, chunk)), outFields='*', outSR=4326, f='geojson')   # POST: long id lists
        feats += j.get('features', [])
    return meta, oid, allids, feats


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--town', required=True); ap.add_argument('--service', required=True)
    ap.add_argument('--layers', required=True); ap.add_argument('--out', required=True); a = ap.parse_args()
    svc = a.service.rstrip('/'); os.makedirs(a.out, exist_ok=True)
    root = get(svc, f='json')
    prov = dict(town=a.town, service=svc, downloaded_utc=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'),
                service_copyright=root.get('copyrightText'), service_description=root.get('serviceDescription'),
                spatial_reference=root.get('spatialReference'), access='public ArcGIS REST query, no token', layers=[])
    for lid in [int(x) for x in a.layers.split(',') if x.strip()]:
        meta, oid, allids, feats = fetch_layer(svc, lid)
        slug = re.sub(r'[^a-z0-9]+', '_', meta.get('name', str(lid)).lower()).strip('_')
        fn = f'{lid}_{slug}.geojson'
        json.dump(dict(type='FeatureCollection', features=feats), open(os.path.join(a.out, fn), 'w'), separators=(',', ':'))
        le = (meta.get('editingInfo') or {}).get('lastEditDate')
        prov['layers'].append(dict(id=lid, name=meta.get('name'), geometry=meta.get('geometryType'), file=fn, count_ids=len(allids),
                                   count_fetched=len(feats), last_edit_utc=dt.datetime.fromtimestamp(le / 1000, dt.timezone.utc).strftime('%Y-%m-%d') if le else None,
                                   copyright=meta.get('copyrightText'), description=meta.get('description'),
                                   fields=[dict(name=f['name'], type=f['type'], alias=f.get('alias')) for f in meta.get('fields', [])]))
        print(lid, meta.get('name'), len(feats), 'of', len(allids))
    pp = os.path.join(a.out, 'provenance.json')     # several services per town (e.g. Fitchburg: one service per layer): merge, keep each one's record
    if os.path.exists(pp):
        old = json.load(open(pp)); runs = old.get('runs') or [{k: v for k, v in old.items() if k != 'runs'}]
        runs = [r for r in runs if r.get('service') != prov['service']] + [prov]
        prov = dict(town=a.town, runs=runs, layers=[l for r in runs for l in r.get('layers', [])])
    json.dump(prov, open(pp, 'w'), indent=1)


if __name__ == '__main__':
    main()
