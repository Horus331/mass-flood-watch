#!/usr/bin/env python3
"""Download the public storm-drain layers found in the 14 Dec 2026 District 3 pipe audit (anonymous ArcGIS REST queries, no token; Mo asked
for the public layers to be downloaded, contact no one). Run by .github/workflows/pipes_public.yml (the sandbox cannot reach these hosts):
Run on a machine whose network allows these hosts (they were refused from the audit sandbox):
    python3 fetch_public_layers.py <out_dir>
Writes <out_dir>/<town>/<layerid>_<name>.geojson (EPSG:4326) and <town>/provenance.json. Standard library only."""
import json, os, re, sys, time, urllib.parse, urllib.request
OUT = sys.argv[1] if len(sys.argv) > 1 else 'pipes_audit'
TB2 = 'https://hostingdata2.tighebond.com/arcgis/rest/services'
LAYERS = [  # (town, service, layer id, short name, where)
 ('framingham', 'https://maps.framinghamma.gov/server/rest/services/Live_Drain_Data/MapServer', 1, 'drain_segment', '1=1'),
 ('framingham', 'https://maps.framinghamma.gov/server/rest/services/Live_Drain_Data/MapServer', 0, 'drain_structure', '1=1'),
 ('framingham', 'https://maps.framinghamma.gov/server/rest/services/Live_Drain_Data/MapServer', 2, 'drain_catchment', '1=1'),
 ('leominster', 'https://hostingdata3.tighebond.com/arcgis/rest/services/LeominsterMA/LeominsterDynamic/MapServer', 37, 'storm_pipes', '1=1'),
 ('leominster', 'https://hostingdata3.tighebond.com/arcgis/rest/services/LeominsterMA/LeominsterDynamic/MapServer', 35, 'catchbasin', '1=1'),
 ('leominster', 'https://hostingdata3.tighebond.com/arcgis/rest/services/LeominsterMA/LeominsterDynamic/MapServer', 36, 'storm_manhole', '1=1'),
 ('leominster', 'https://hostingdata3.tighebond.com/arcgis/rest/services/LeominsterMA/LeominsterDynamic/MapServer', 34, 'outfall', '1=1'),
 ('ashland', f'{TB2}/AshlandMA/AshlandStormwater/FeatureServer', 7, 'drainline', '1=1'),
 ('ashland', f'{TB2}/AshlandMA/AshlandStormwater/FeatureServer', 0, 'catchbasin', '1=1'),
 ('ashland', f'{TB2}/AshlandMA/AshlandStormwater/FeatureServer', 2, 'drain_manhole', '1=1'),
 ('ashland', f'{TB2}/AshlandMA/AshlandStormwater/FeatureServer', 3, 'outfall', '1=1'),
 ('ashland', f'{TB2}/AshlandMA/AshlandStormwater/FeatureServer', 5, 'culvert', '1=1'),
 ('northborough', f'{TB2}/NorthboroughMA/NorthboroughStormwater/FeatureServer', 4, 'drain_line', '1=1'),
 ('northborough', f'{TB2}/NorthboroughMA/NorthboroughStormwater/FeatureServer', 0, 'catch_basin', '1=1'),
 ('northborough', f'{TB2}/NorthboroughMA/NorthboroughStormwater/FeatureServer', 1, 'drain_manhole', '1=1'),
 ('northborough', f'{TB2}/NorthboroughMA/NorthboroughStormwater/FeatureServer', 2, 'outfall', '1=1'),
 ('northborough', f'{TB2}/NorthboroughMA/NorthboroughStormwater/FeatureServer', 6, 'drain_culvert', '1=1'),
 ('mendon', f'{TB2}/Mendon/MendonStormwater/FeatureServer', 4, 'drain_line', '1=1'),
 ('mendon', f'{TB2}/Mendon/MendonStormwater/FeatureServer', 3, 'catch_basin', '1=1'),
 ('mendon', f'{TB2}/Mendon/MendonStormwater/FeatureServer', 2, 'drain_manhole', '1=1'),
 ('mendon', f'{TB2}/Mendon/MendonStormwater/FeatureServer', 1, 'outfall', '1=1'),
 ('sturbridge', f'{TB2}/SturbridgeMA/SturbridgeStormwater/FeatureServer', 3, 'gravity_drains', '1=1'),
 ('sturbridge', f'{TB2}/SturbridgeMA/SturbridgeStormwater/FeatureServer', 2, 'catchbasin', '1=1'),
 ('sturbridge', f'{TB2}/SturbridgeMA/SturbridgeStormwater/FeatureServer', 1, 'manhole', '1=1'),
 ('sturbridge', f'{TB2}/SturbridgeMA/SturbridgeStormwater/FeatureServer', 0, 'outfall', '1=1'),
 ('webster', f'{TB2}/WebsterMA/WebsterStormwater/FeatureServer', 5, 'drain_line', '1=1'),
 ('webster', f'{TB2}/WebsterMA/WebsterStormwater/FeatureServer', 0, 'catch_basin', '1=1'),
 ('webster', f'{TB2}/WebsterMA/WebsterStormwater/FeatureServer', 2, 'drain_manhole', '1=1'),
 ('webster', f'{TB2}/WebsterMA/WebsterStormwater/FeatureServer', 3, 'outfalls', '1=1'),
 ('webster', f'{TB2}/WebsterMA/WebsterStormwater/FeatureServer', 4, 'culverts', '1=1'),
 ('worcester', 'https://services1.arcgis.com/j8dqo2DJE7mVUBU1/arcgis/rest/services/Catch_Basins_app_view/FeatureServer', 0, 'catch_basins', '1=1'),
 ('worcester', 'https://services1.arcgis.com/j8dqo2DJE7mVUBU1/arcgis/rest/services/Environmental/FeatureServer', 13, 'drainage_culverts', '1=1'),
]
NMSC = 'https://services2.arcgis.com/8sfNXBvIUURUO8wz/arcgis/rest/services/NMSC_Stormwater_Regional_Database_2025_Public_View_Layer/FeatureServer'
for town, tw in (('westford', 'Westford'), ('pepperell', 'Pepperell'), ('dunstable', 'Dunstable')):
    for lid, nm in ((6, 'storm_gravity_main'), (2, 'cb_inlet'), (0, 'drain_manhole'), (1, 'outfall'), (7, 'culvert')):
        LAYERS.append((town, NMSC, lid, nm, f"TownSource LIKE '%{tw}%'"))

# 25 Dec 2026, found by proto/pipes_discover.py: public services of the city, the town, its engineer or its regional council; nobody's terms forbid use
# (docs/proto/drains/PIPE_SOURCES.json). Left alone although readable: Oxford, Medway and Wayland, because those towns keep their own drain map closed.
WOR, MIL = 'https://services1.arcgis.com/j8dqo2DJE7mVUBU1/arcgis/rest/services/OpenGov_Permitting/FeatureServer', 'https://hostingdata3.tighebond.com/arcgis/rest/services/MillburyMA/MillburyDynamic/MapServer'
HUD, SOU = 'https://services8.arcgis.com/1u0TfRrqKZ1qeBTd/arcgis/rest/services/DPW_Drain_layers/FeatureServer', 'https://services5.arcgis.com/3C9IuZfVFLPdjgX8/arcgis/rest/services/Stormwater/FeatureServer'
MLS, MED = 'https://services1.arcgis.com/EFYIRUToGCsM2IHN/arcgis/rest/services/', 'https://services1.arcgis.com/pPCiBGKVEWinlhgU/arcgis/rest/services/HotSpot_Map_Drainage_WFL/FeatureServer'
MAY, UMM = 'https://services1.arcgis.com/v0Zv3cE6MiKgtU24/arcgis/rest/services/Maynard_MS4_(Public)/FeatureServer', 'https://services5.arcgis.com/kf28RYs2IwHSStOp/arcgis/rest/services/Stormwater_UMMS_Public/FeatureServer'
NEW = [('worcester', WOR, 8, 'drain_line'), ('millbury', MIL, 46, 'stormwater_pipes'), ('millbury', MIL, 43, 'catch_basins'), ('millbury', MIL, 45, 'stormwater_structures'), ('millbury', MIL, 44, 'outfalls'),
       ('hudson', HUD, 5, 'drainpipes'), ('hudson', HUD, 2, 'cb'), ('hudson', HUD, 1, 'drain_manhole'), ('hudson', HUD, 3, 'outfalls'), ('hudson', HUD, 6, 'culverts'),
       ('southborough', SOU, 2, 'stormwater_lines'), ('southborough', SOU, 1, 'stormwater_features'), ('southborough', SOU, 0, 'outfalls'),
       ('millis', MLS + 'Millis_MA_MS4_IDDE_ReferenceData_HS/FeatureServer', 11, 'stormwater_pipe'), ('millis', MLS + 'Millis_MA_Catchbasins_Investigation/FeatureServer', 0, 'catchbasins'),
       ('medfield', MED, 4, 'stormdrain_lines'), ('maynard', MAY, 36, 'catch_inlet'), ('maynard', MAY, 28, 'manhole'), ('maynard', MAY, 4, 'outfall'),
       ('shrewsbury', UMM, 5, 'gravity_pipe_umass_campus'), ('shrewsbury', UMM, 0, 'catch_inlet_umass_campus')]
GRA, MAC, DEV = ('https://services6.arcgis.com/snP5nfEOtm8UyhQT/arcgis/rest/services/Grafton_MS4_Service_Public/FeatureServer', 'https://services1.arcgis.com/v0Zv3cE6MiKgtU24/arcgis/rest/services/03212025_stormwater/FeatureServer',
                 'https://services8.arcgis.com/fmVOMrvu25KcUX35/arcgis/rest/services/Stormwater_Utilities_public_view/FeatureServer')          # found inside public web maps, 25 Dec, second search (PIPE_DISCOVERY2.json, PIPE_SOURCES2.json)
NEW += [('grafton', GRA, 4, 'gravity_pipes'), ('grafton', GRA, 2, 'catch_inlet'), ('grafton', GRA, 1, 'manhole'), ('grafton', GRA, 0, 'outfall'), ('grafton', GRA, 22, 'culvert'), ('maynard', MAC, 2, 'conveyance_pipes'),
        ('devens', DEV, 17, 'storm_pipe_lines'), ('devens', DEV, 7, 'catchbasin'), ('devens', DEV, 4, 'manhole'), ('devens', DEV, 2, 'outfall')]
# 31 Dec 2026: Townsend's and Clinton's layers on the Montachusett Regional Planning Commission's map server are NOT fetched here: its viewer has terms to accept, and they give no
# permission to republish, so this public repository does not hold them. Do not add them unless the commission says that sharing is fine. pipes_coverage.py reads a private copy when PIPES_PRIVATE is set.
LAYERS += [x + ('1=1',) for x in NEW] + [('littleton', NMSC, lid, nm, "TownSource LIKE '%Littleton%'") for lid, nm in ((6, 'storm_gravity_main'), (2, 'cb_inlet'), (0, 'drain_manhole'), (1, 'outfall'), (7, 'culvert'))]
# names of staff and free-text notes are not data about pipes and are not kept (layers fetched from 25 Dec on)
DROP = re.compile(r'creat|owner|^et_|(?<=.)by$|edit|user|operator|inspector|_insp$|crew|mapped|map_by|comment|remark|note|truck|globalid|photo|lucity|^asset.*by|illegal', re.I)

def get(url, params, post=False):
    body = urllib.parse.urlencode(params)
    req = (urllib.request.Request(url, data=body.encode(), headers={'User-Agent': 'research-download', 'Content-Type': 'application/x-www-form-urlencoded'})
           if post else urllib.request.Request(url + '?' + body, headers={'User-Agent': 'research-download'}))
    for i in range(4):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                out = json.load(r)
            if isinstance(out, dict) and 'error' in out: raise RuntimeError(str(out['error'])[:200])
            return out
        except Exception as e:
            err = e; time.sleep(3 * (i + 1))
    raise err

def esri2geo(f):                                # for servers without f=geojson (older MapServers): Esri JSON -> GeoJSON
    g = f.get('geometry') or {}
    if 'x' in g: geom = {'type': 'Point', 'coordinates': [g['x'], g['y']]}
    elif 'paths' in g: geom = {'type': 'MultiLineString', 'coordinates': g['paths']}
    elif 'rings' in g: geom = {'type': 'Polygon', 'coordinates': g['rings']}
    else: geom = None
    return {'type': 'Feature', 'properties': f.get('attributes', {}), 'geometry': geom}

def fetch_chunk(svc, lid, chunk):               # 14 Dec: Leominster's MapServer answered 404 to the long GET; POST, then Esri JSON
    q = {'objectIds': ','.join(map(str, chunk)), 'outFields': '*', 'outSR': 4326}
    try: return get(f'{svc}/{lid}/query', dict(q, f='geojson'), post=True).get('features', [])
    except Exception:
        return [esri2geo(f) for f in get(f'{svc}/{lid}/query', dict(q, f='json'), post=True).get('features', [])]

prov = {}
failed = []
for town, svc, lid, name, where in LAYERS:
    d = os.path.join(OUT, town); fn0 = f'{lid}_{name}.geojson'
    if os.path.exists(os.path.join(d, fn0)) or os.path.exists(os.path.join(d, fn0 + '.gz')): print('have', town, fn0); continue
    try:
        meta = get(f'{svc}/{lid}', {'f': 'json'}); svcmeta = get(svc, {'f': 'json'})
        ids = get(f'{svc}/{lid}/query', {'where': where, 'returnIdsOnly': 'true', 'f': 'json'}).get('objectIds') or []
    except Exception as e:                      # one dead service must not stop the other towns (Leominster's host gave 404, 14 Dec)
        failed.append((town, lid, name, str(e)[:120])); print('FAILED', town, lid, name, e, flush=True); continue
    os.makedirs(d, exist_ok=True)
    ids.sort(); feats = []
    try:
        for i in range(0, len(ids), 500):
            feats += fetch_chunk(svc, lid, ids[i:i + 500])
    except Exception as e:
        failed.append((town, lid, name, 'chunk: ' + str(e)[:120])); print('FAILED', town, lid, name, e, flush=True); continue
    if (town, lid) in {(x[0], x[2]) for x in NEW} or town == 'littleton':
        for f in feats: f['properties'] = {k: v for k, v in (f.get('properties') or {}).items() if not DROP.search(k)}
    fn = f'{lid}_{name}.geojson'
    json.dump({'type': 'FeatureCollection', 'features': feats}, open(os.path.join(d, fn), 'w'))
    old = os.path.join(d, 'provenance.json')
    if town not in prov and os.path.exists(old): prov[town] = json.load(open(old))
    p = prov.setdefault(town, {'town': town, 'downloaded_utc': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()),
                               'access': 'public ArcGIS REST query, no token', 'layers': []})
    p['layers'].append({'fetched_utc': time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()), 'service': svc, 'id': lid, 'name': meta.get('name'), 'where': where, 'file': fn,
                        'count_ids': len(ids), 'count_fetched': len(feats), 'geometry': meta.get('geometryType'),
                        'copyright': meta.get('copyrightText', ''), 'service_copyright': svcmeta.get('copyrightText', ''),
                        'description': (meta.get('description') or '')[:2000]})
    print(town, lid, name, len(ids), len(feats), flush=True)
    json.dump(p, open(os.path.join(d, 'provenance.json'), 'w'), indent=1)
print('failed layers:', json.dumps(failed, indent=0))
