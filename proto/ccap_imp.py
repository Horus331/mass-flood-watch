"""Impervious share at 20 m for District 3 from the 1 m Massachusetts C-CAP High-Resolution Land Cover 2016 (class 2 "Impervious";
MassGIS / NOAA, public ImageServer gis.eea.mass.gov), for the opt-in LF_IMP_FILE test (docs/proto/imp/PREREG.md).

    python proto/ccap_imp.py --out data/imp/ccap2016_d3_20m.npz            # GitHub Actions (needs the internet)

Grid = the District 3 run box 128000, 856000, 206000, 946000 (EPSG:26986) at 20 m, row 0 = north, as w9_lisflood.py.  Tiles of 4 km are
requested at 1 m in EPSG:26986 (server-side reprojection, nearest neighbour) and counted per 20 x 20 block: share = pixels of class 2 /
400 (no-data 0 counts as not impervious).  Output: imp (uint8 %, 4500 x 3900), box, res_m, source, tiles_failed.
"""
import argparse, io, json, os, time, concurrent.futures as cf
import numpy as np, requests
from PIL import Image, ImageFile

SVC = 'https://gis.eea.mass.gov/imgsvr/rest/services/Hosted/Massachusetts_C_CAP_Land_Cover_High_Res_2016/ImageServer/exportImage'
BOX, RES, T = (128000, 856000, 206000, 946000), 20, 4000


def tile(x, y, T=T):
    p = dict(bbox=f'{x},{y},{x + T},{y + T}', bboxSR=26986, imageSR=26986, size=f'{T},{T}', format='tiff', pixelType='U8', noData=0,
             interpolation='RSP_NearestNeighbor', f='image')
    for k in range(5):
        try:
            r = requests.get(SVC, params=p, timeout=300, headers={'User-Agent': 'MassFloodWatch research (WPI)'}); r.raise_for_status()
            a = np.asarray(Image.open(io.BytesIO(r.content)))
            if a.shape != (T, T): raise RuntimeError(f'shape {a.shape}')
            return (a == 2).reshape(T // RES, RES, T // RES, RES).sum(axis=(1, 3))
        except Exception as e:
            err = repr(e)[:120]; time.sleep(10 * (k + 1))
    raise RuntimeError(err)


def retry(path):
    """Second pass over the failed 4 km tiles (30 Nov: 57 edge tiles, 'image file is truncated', all on the CT/RI and NH borders):
    1 km sub-tiles, truncated images accepted (the missing tail is outside Massachusetts, no-data 0 = not impervious)."""
    ImageFile.LOAD_TRUNCATED_IMAGES = True
    D = dict(np.load(path)); imp = D['imp'].copy(); x0, y0, x1, y1 = (int(v) for v in D['box']); failed = json.loads(str(D['tiles_failed'])); still = []
    jobs = [(tx + i * 1000, ty + j * 1000) for tx, ty, _ in failed for i in range(4) for j in range(4)]
    with cf.ThreadPoolExecutor(6) as ex:
        fut = {ex.submit(tile, sx, sy, 1000): (sx, sy) for sx, sy in jobs}
        for f in cf.as_completed(fut):
            sx, sy = fut[f]
            try: c = f.result()
            except Exception as e: still.append([sx, sy, str(e)]); continue
            r0 = (y1 - (sy + 1000)) // RES; c0 = (sx - x0) // RES
            if r0 < 0 or c0 >= imp.shape[1] or r0 >= imp.shape[0]: continue
            h, w = min(c.shape[0], imp.shape[0] - r0), min(c.shape[1], imp.shape[1] - c0)
            imp[r0:r0 + h, c0:c0 + w] = np.round(c[:h, :w] / (RES * RES) * 100).astype(np.uint8)
    D.update(imp=imp, tiles_failed=json.dumps(still), retry='1 km sub-tiles of the failed 4 km tiles, truncated images accepted')
    np.savez_compressed(path, **D); print('retry done; still failed', len(still), 'mean %', round(float(imp.mean()), 2))


def main():
    global BOX
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); ap.add_argument('--retry', action='store_true')
    ap.add_argument('--box', help='x0,y0,x1,y1 (EPSG:26986, multiples of 20 m); default the District 3 run box. Added 3 Dec 2026 for the\n'
                    'recalibration H2 tier (PREREG_RECAL1.md amendment 1): four held-out catalogue boxes reach past the District 3 box.')
    a = ap.parse_args()
    if a.box:
        BOX = tuple(int(v) for v in a.box.split(',')); assert len(BOX) == 4 and all(v % RES == 0 for v in BOX) and BOX[0] < BOX[2] and BOX[1] < BOX[3], BOX
    if a.retry: return retry(a.out)
    x0, y0, x1, y1 = BOX; ny, nx = (y1 - y0) // RES, (x1 - x0) // RES; C = np.zeros((ny, nx), np.uint16); jobs, failed = [], []
    for ty in range(y0, y1, T):
        for tx in range(x0, x1, T): jobs.append((tx, ty))
    with cf.ThreadPoolExecutor(6) as ex:
        fut = {ex.submit(tile, tx, ty): (tx, ty) for tx, ty in jobs}
        for i, f in enumerate(cf.as_completed(fut)):
            tx, ty = fut[f]
            try: c = f.result()
            except Exception as e: failed.append([tx, ty, str(e)]); continue
            r0 = (y1 - (ty + T)) // RES; c0 = (tx - x0) // RES
            h, w = min(c.shape[0], ny - max(r0, 0)), min(c.shape[1], nx - c0)
            if r0 < 0: c = c[-r0:]; h = min(c.shape[0], ny); r0 = 0
            C[r0:r0 + h, c0:c0 + w] = c[:h, :w]
            if i % 50 == 0: print(i, len(jobs), flush=True)
    imp = np.round(C / (RES * RES) * 100).astype(np.uint8); os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    np.savez_compressed(a.out, imp=imp, box=np.array(BOX, float), res_m=float(RES), tiles_failed=json.dumps(failed),
                        source='Massachusetts C-CAP High-Resolution Land Cover 2016 (1 m), class 2 Impervious; ' + SVC)
    print('done', imp.shape, 'mean %', round(float(imp.mean()), 2), 'failed tiles', len(failed))


if __name__ == '__main__':
    main()
