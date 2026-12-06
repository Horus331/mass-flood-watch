"""P5 d-buildings (data only, no model use): MassGIS Building Structures (2-D) in the P1 run boxes, with an OSM comparison.

    python proto/finegrid_buildings.py fetch --out <dir>     # <box>_buildings_massgis.json per run box + buildings_compare.json

Source: MassGIS Building Structures (2-D) FeatureServer layer 0 (statewide roof outlines from imagery), queried by the run box in
EPSG:26986. Comparison with OSM building ways (Overpass, same box): counts, footprint area, and the share of MassGIS footprint area
covered by OSM. Nothing here enters the solver; P1.3 / P4 decide how buildings are used, under their own rules."""
import argparse, json, os, sys, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from finegrid_dem import BOXES, PAD

URL = 'https://services1.arcgis.com/hGdibHYSPO59RG1h/ArcGIS/rest/services/Building_Structures/FeatureServer/0/query'
UA = {'User-Agent': 'mass-flood-watch research (github.com/Horus331/mass-flood-watch)'}


def run_box(b):
    x0, y0, x1, y1 = BOXES[b]; return (x0 - PAD, y0 - PAD, x1 + PAD, y1 + PAD)


def massgis(box):
    import requests
    x0, y0, x1, y1 = box; feats = []; off = 0
    while True:
        p = dict(where='1=1', geometry=f'{x0},{y0},{x1},{y1}', geometryType='esriGeometryEnvelope', inSR=26986, outSR=26986,
                 spatialRel='esriSpatialRelIntersects', outFields='*', returnGeometry='true', f='json', resultOffset=off, resultRecordCount=2000)
        for k in range(4):
            try:
                r = requests.get(URL, params=p, timeout=180, headers=UA); J = r.json(); break
            except Exception as e:
                print('massgis retry', k, repr(e)[:120]); time.sleep(10 * (k + 1))
        else:
            raise SystemExit('MassGIS query failed 4 times')
        if 'error' in J: raise SystemExit(f'MassGIS error {J["error"]}')
        F = J.get('features', []); feats += F; off += len(F)
        if not F or not J.get('exceededTransferLimit'): break
    return feats


def ring_area(r):
    a = np.asarray(r, float); x, y = a[:, 0], a[:, 1]
    return 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))


def cmd_fetch(a):
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    from pyproj import Transformer
    os.makedirs(a.out, exist_ok=True); tr = Transformer.from_crs(4326, 26986, always_xy=True); out = dict(source=URL, boxes={})
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from site_layers import osm_buildings
    for b in sorted(BOXES):
        rb = run_box(b); F = massgis(rb)
        P = []; attrs = set()
        for f in F:
            rings = (f.get('geometry') or {}).get('rings') or []
            if not rings: continue
            attrs |= set((f.get('attributes') or {}).keys())
            try:
                g = Polygon(rings[0], rings[1:]).buffer(0)
                if not g.is_empty: P.append(g)
            except Exception: pass
        json.dump(dict(source=URL, crs='EPSG:26986', box=rb, features=[dict(a=f.get('attributes'), rings=(f.get('geometry') or {}).get('rings')) for f in F]),
                  open(os.path.join(a.out, f'{b}_buildings_massgis.json'), 'w'))
        o = os.path.join(a.out, f'{b}_osm.json'); oi = osm_buildings(rb, o); Q = []
        if oi:
            for B in json.load(open(o))['buildings']:
                try:
                    g = Polygon([tr.transform(*p) for p in B['p']]).buffer(0)
                    if not g.is_empty: Q.append(g)
                except Exception: pass
        mu = unary_union(P) if P else None; ou = unary_union(Q) if Q else None
        inter = (mu.intersection(ou).area if (mu is not None and ou is not None) else 0.0)
        out['boxes'][b] = dict(run_box=rb, massgis_n=len(P), massgis_area_m2=round(mu.area if mu is not None else 0.0), massgis_fields=sorted(attrs),
                               osm_n=len(Q) if oi else None, osm_area_m2=round(ou.area) if ou is not None else None,
                               massgis_area_covered_by_osm=round(inter / mu.area, 3) if mu is not None and mu.area else None,
                               osm_area_covered_by_massgis=round(inter / ou.area, 3) if ou is not None and ou.area else None)
        print(b, out['boxes'][b])
    json.dump(out, open(os.path.join(a.out, 'buildings_compare.json'), 'w'), indent=1)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('fetch'); p.add_argument('--out', required=True); a = ap.parse_args()
    cmd_fetch(a)
