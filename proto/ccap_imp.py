"""Impervious share at 20 m for District 3 from the 1 m Massachusetts C-CAP High-Resolution Land Cover 2016 (class 2 "Impervious";
MassGIS / NOAA, public ImageServer gis.eea.mass.gov), for the opt-in LF_IMP_FILE test (docs/proto/imp/PREREG.md).

    python proto/ccap_imp.py --out data/imp/ccap2016_d3_20m.npz            # GitHub Actions (needs the internet)

Grid = the District 3 run box 128000, 856000, 206000, 946000 (EPSG:26986) at 20 m, row 0 = north, as w9_lisflood.py.  Tiles of 4 km are
requested at 1 m in EPSG:26986 (server-side reprojection, nearest neighbour) and counted per 20 x 20 block: share = pixels of class 2 /
400 (no-data 0 counts as not impervious).  Output: imp (uint8 %, 4500 x 3900), box, res_m, source, tiles_failed.
"""
import argparse, io, json, os, time, concurrent.futures as cf
import numpy as np, requests
from PIL import Image

SVC = 'https://gis.eea.mass.gov/imgsvr/rest/services/Hosted/Massachusetts_C_CAP_Land_Cover_High_Res_2016/ImageServer/exportImage'
BOX, RES, T = (128000, 856000, 206000, 946000), 20, 4000


def tile(x, y):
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


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); a = ap.parse_args()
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
