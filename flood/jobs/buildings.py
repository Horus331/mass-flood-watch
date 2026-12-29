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


def district(side=9000):
    """The whole of District 3, square after square, for the website: district.npz with one ring after the other. n: points in each ring; xy: decimetres from the corner, first the start of a ring, then the steps."""
    import numpy as np; from concurrent.futures import ThreadPoolExecutor
    B = json.loads((Path(__file__).parents[1] / 'data/site_blocks.json').read_text())['blocks']; at = lambda b: (b[0] * side, b[1] * side, (b[0] + 1) * side, (b[1] + 1) * side)
    with ThreadPoolExecutor(6) as X: G = list(X.map(lambda b: fetch(at(b)), B))
    out = {}
    for b, R in zip(B, G): out['n_%d_%d' % tuple(b)] = np.array([len(r) // 2 for r in R], 'u2'); out['xy_%d_%d' % tuple(b)] = np.array([v for r in R for v in r], 'i4'); print(b, len(R), flush=True)
    f = Path(__file__).parents[1] / 'data/buildings/district.npz'; np.savez_compressed(f, **out); print(sum(map(len, G)), 'rings', f.stat().st_size)


if __name__ == '__main__':
    if sys.argv[1:] == ['district']: district(); raise SystemExit
    for n in sys.argv[1:] or BOXES:
        R = fetch(BOXES[n]); f = Path(__file__).parents[1] / f'data/buildings/{n}.json'; f.parent.mkdir(exist_ok=True); f.write_text(json.dumps(dict(crs='EPSG:26919', box=BOXES[n], rings=R), separators=(',', ':'))); print(n, len(R), 'rings', f.stat().st_size)
