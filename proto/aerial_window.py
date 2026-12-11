"""MassGIS 2023 orthophoto (public; acknowledgement requested) for one EPSG:26986 window, resampled onto a north-up grid in that CRS, for
figures that overlay model output (reporting only).  Runs on a GitHub runner (the tile host is not reachable from every sandbox).

    python proto/aerial_window.py --win 178520,919652,179000,919992 --res 0.3 --z 19 --out docs/proto/figs/aerial_L1_pair
-> <out>.png (rows north to south) and <out>.json (window, res, source)
"""
import argparse, io, json, math, os, urllib.request
import numpy as np
from PIL import Image
from pyproj import Transformer

URL = 'https://tiles.arcgis.com/tiles/hGdibHYSPO59RG1h/arcgis/rest/services/orthos2023/MapServer/tile/{z}/{y}/{x}'
UA = {'User-Agent': 'mass-flood-watch research figure (WPI); one window'}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--win', required=True); ap.add_argument('--res', type=float, default=0.3)
    ap.add_argument('--z', type=int, default=19); ap.add_argument('--out', required=True); a = ap.parse_args()
    x0, y0, x1, y1 = [float(v) for v in a.win.split(',')]; r = a.res
    nx, ny = int(round((x1 - x0) / r)), int(round((y1 - y0) / r))
    X, Y = np.meshgrid(x0 + (np.arange(nx) + 0.5) * r, y1 - (np.arange(ny) + 0.5) * r)
    lon, lat = Transformer.from_crs(26986, 4326, always_xy=True).transform(X, Y)
    n = 2 ** a.z
    px = (lon + 180) / 360 * n * 256
    py = (1 - np.log(np.tan(np.radians(lat)) + 1 / np.cos(np.radians(lat))) / math.pi) / 2 * n * 256
    tx0, tx1, ty0, ty1 = int(px.min() // 256), int(px.max() // 256), int(py.min() // 256), int(py.max() // 256)
    M = np.zeros(((ty1 - ty0 + 1) * 256, (tx1 - tx0 + 1) * 256, 3), np.uint8); miss = 0
    for ty in range(ty0, ty1 + 1):
        for tx in range(tx0, tx1 + 1):
            try:
                b = urllib.request.urlopen(urllib.request.Request(URL.format(z=a.z, x=tx, y=ty), headers=UA), timeout=30).read()
                M[(ty - ty0) * 256:(ty - ty0 + 1) * 256, (tx - tx0) * 256:(tx - tx0 + 1) * 256] = np.asarray(Image.open(io.BytesIO(b)).convert('RGB'))
            except Exception: miss += 1
    ix = np.clip((px - tx0 * 256).astype(int), 0, M.shape[1] - 1); iy = np.clip((py - ty0 * 256).astype(int), 0, M.shape[0] - 1)
    os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True)
    Image.fromarray(M[iy, ix]).save(a.out + '.png', optimize=True)
    json.dump(dict(window=[x0, y0, x1, y1], res_m=r, crs='EPSG:26986', zoom=a.z, tiles=(tx1 - tx0 + 1) * (ty1 - ty0 + 1), tiles_missing=miss,
                   source='MassGIS 2023 statewide orthoimagery (orthos2023 tile service)'), open(a.out + '.json', 'w'), indent=1)
    print('ok', nx, ny, 'missing tiles', miss)


if __name__ == '__main__':
    main()
