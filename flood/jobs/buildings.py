"""Building outlines (MassGIS Building Structures, 2-D roof outlines) for named boxes in UTM 19N metres. Runs on GitHub (rebuild_buildings.yml), because the service is not reachable from everywhere.
-> flood/data/buildings/<name>.json: {"crs", "box", "rings": [[x0, y0, dx, dy, ...] in decimetres from the box corner]}, outer rings and courtyards alike; even-odd fill gives the roofs"""
import json, sys, time, urllib.parse as P, urllib.request as U
from pathlib import Path

BOXES = {'leominster': (268000, 4706000, 279000, 4718000)}
URL = 'https://services1.arcgis.com/hGdibHYSPO59RG1h/ArcGIS/rest/services/Building_Structures/FeatureServer/0/query?'


def get(q):
    for i in range(6):
        try:
            J = json.loads(U.urlopen(U.Request(URL + P.urlencode(q), headers={'User-Agent': 'flood-research'}), timeout=180).read())
            if 'error' not in J: return J
            print(J['error'], flush=True)
        except OSError as e: print('retry', i, str(e)[:80], flush=True)
        time.sleep(5 * 2 ** i)
    raise SystemExit('the building service did not answer')


def fetch(box):
    x0, y0, x1, y1 = box; out, off = [], 0
    while True:
        J = get(dict(where='1=1', geometry=f'{x0},{y0},{x1},{y1}', geometryType='esriGeometryEnvelope', inSR=26919, outSR=26919, spatialRel='esriSpatialRelIntersects', outFields='OBJECTID', orderByFields='OBJECTID', returnGeometry='true', f='json', resultOffset=off, resultRecordCount=2000)); F = J.get('features', []); off += len(F)
        for f in F:
            for r in (f.get('geometry') or {}).get('rings', []):
                q = [(round((x - x0) * 10), round((y - y0) * 10)) for x, y in r]; a = [*q[0]]
                for (u, v), (s, t) in zip(q, q[1:]): a += [s - u, t - v]
                out.append(a)
        if not F or not J.get('exceededTransferLimit'): return out


if __name__ == '__main__':
    for n in sys.argv[1:] or BOXES:
        R = fetch(BOXES[n]); f = Path(__file__).parents[1] / f'data/buildings/{n}.json'; f.parent.mkdir(exist_ok=True); f.write_text(json.dumps(dict(crs='EPSG:26919', box=BOXES[n], rings=R), separators=(',', ':'))); print(n, len(R), 'rings', f.stat().st_size)
