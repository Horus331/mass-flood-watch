"""P1 fine-grid benchmark inputs (docs/proto/finegrid/PREREG.md): USGS 3DEP 1 m bare-earth lidar for each development box, fetched in tiles
from the 3DEP image service (native 1 m, nearest resampling, so no smoothing), then the grids the benchmark uses:
  1 m = as fetched; 0.5 m = each 1 m cell repeated 2 x 2 (PREREG §3: no finer lidar source used); 2, 5, 10 m = block means of the 1 m grid.

    python proto/finegrid_dem.py fetch --box L1 --out data/finegrid       # -> data/finegrid/L1_1m.npz ... L1_10m.npz (+ provenance.json)
    python proto/finegrid_dem.py selftest

Each npz: z (float32, metres NAVD88, rows north -> south), box (x0, y0, x1, y1, EPSG:26986), res_m. Read by sim/colab/w9_lisflood.py
through LF_FINE_DEM.
"""
import os, io, sys, json, argparse, time
import numpy as np

BOXES = {'L1': (176800, 918600, 178800, 920600), 'L2': (174000, 915500, 177000, 917500),
         'W1': (173000, 887200, 175000, 889200), 'M1': (196400, 898200, 198600, 900200)}
URL = 'https://elevation.nationalmap.gov/arcgis/rest/services/3DEPElevation/ImageServer/exportImage'
TILE = 1000   # px per request side (the service refuses large exports)
PAD = 200     # m of lidar beyond the box on every side, so a nested run can use a margin


def fetch_1m(box, tile=TILE):
    import requests, tifffile
    x0, y0, x1, y1 = box; nx, ny = int(x1 - x0), int(y1 - y0); Z = np.full((ny, nx), np.nan, np.float32); log = []
    for r0 in range(0, ny, tile):
        for c0 in range(0, nx, tile):
            h, w = min(tile, ny - r0), min(tile, nx - c0)
            bx = (x0 + c0, y1 - r0 - h, x0 + c0 + w, y1 - r0)
            q = dict(bbox=','.join(str(v) for v in bx), bboxSR=26986, imageSR=26986, size=f'{w},{h}', format='tiff', pixelType='F32',
                     interpolation='RSP_NearestNeighbor', noData=-9999, f='image')
            for k in range(4):
                try:
                    r = requests.get(URL, params=q, timeout=300)
                    if r.status_code == 200 and r.content[:2] in (b'II', b'MM'):
                        a = tifffile.imread(io.BytesIO(r.content)).astype(np.float32)
                        if a.shape != (h, w): raise ValueError(f'shape {a.shape} != {(h, w)}')
                        Z[r0:r0 + h, c0:c0 + w] = np.where(a < -1000, np.nan, a); log.append(dict(tile=[r0, c0], ok=True)); break
                    print('bad response', r.status_code, r.content[:120], flush=True)
                except Exception as e:
                    print('tile failed', bx, repr(e)[:160], flush=True)
                time.sleep(5 * (k + 1))
            else:
                log.append(dict(tile=[r0, c0], ok=False))
    return Z, log


def block_mean(Z, k):
    ny, nx = (Z.shape[0] // k) * k, (Z.shape[1] // k) * k
    return np.nanmean(Z[:ny, :nx].reshape(ny // k, k, nx // k, k), axis=(1, 3)).astype(np.float32)


def grids(Z1):
    """1 m grid -> {res: grid}. 0.5 m repeats each 1 m cell 2 x 2 (no new information); 2/5/10 m are block means."""
    import warnings
    out = {1.0: Z1, 0.5: np.repeat(np.repeat(Z1, 2, 0), 2, 1)}
    with warnings.catch_warnings():
        warnings.simplefilter('ignore', RuntimeWarning)
        for k in (2, 5, 10): out[float(k)] = block_mean(Z1, k)
    return out


def cmd_fetch(a):
    os.makedirs(a.out, exist_ok=True)
    x0, y0, x1, y1 = BOXES[a.box]; pb = (x0 - PAD, y0 - PAD, x1 + PAD, y1 + PAD)
    Z1, log = fetch_1m(pb); bad = sum(1 for t in log if not t['ok'])
    prov = dict(box=a.box, extent_with_pad=pb, pad_m=PAD, source=URL, request='exportImage, nearest neighbour, 1 m, EPSG:26986, F32',
                tiles=len(log), tiles_failed=bad, nan_cells_1m=int(np.isnan(Z1).sum()), fetched_utc=time.strftime('%Y-%m-%dT%H:%MZ', time.gmtime()),
                files={})
    for res, Z in grids(Z1).items():
        f = os.path.join(a.out, f"{a.box}_{('%g' % res).replace('.', 'p')}m.npz")
        np.savez_compressed(f, z=Z, box=np.array(pb, np.float64), res_m=np.float32(res))
        prov['files'][str(res)] = dict(file=os.path.basename(f), shape=list(Z.shape), nan=int(np.isnan(Z).sum()),
                                       zmin=float(np.nanmin(Z)), zmax=float(np.nanmax(Z)))
    json.dump(prov, open(os.path.join(a.out, f'{a.box}_provenance.json'), 'w'), indent=1); print(json.dumps(prov, indent=1))
    if bad: sys.exit(f'{bad} tiles failed')



MASSGIS_ITEM = '8bba74ddf38e4254aa08b83847e2501d'   # MassGIS Elevation Image Service (Lidar Terrain, 2021 Central-Eastern 0.5 m, NAVD88 Geoid18)


def cmd_probe05(a):
    """d-lidar05 (board card): find the MassGIS 0.5 m lidar image service, read its pixel size and source, and compare a 400 x 400 m patch
    at the centre of each box with the 3DEP 1 m grid (same request form). Writes inputs/lidar05_probe.json. Nothing enters the model."""
    import requests, tifffile
    it = requests.get(f'https://www.arcgis.com/sharing/rest/content/items/{MASSGIS_ITEM}', params=dict(f='json'), timeout=60).json()
    url = it.get('url'); out = dict(item=MASSGIS_ITEM, title=it.get('title'), type=it.get('type'), access=it.get('access'), url=url, boxes={})
    print(json.dumps(out, indent=1))
    if not url: raise SystemExit('no service url on the item')
    info = requests.get(url, params=dict(f='json'), timeout=60).json()
    out['service'] = {k: info.get(k) for k in ('pixelSizeX', 'pixelSizeY', 'spatialReference', 'pixelType', 'description', 'copyrightText', 'extent')}
    out['service']['description'] = (out['service'].get('description') or '')[:600]
    def get(svc, bx, n):
        q = dict(bbox=','.join(str(v) for v in bx), bboxSR=26986, imageSR=26986, size=f'{n},{n}', format='tiff', pixelType='F32',
                 interpolation='RSP_NearestNeighbor', noData=-9999, f='image')
        r = requests.get(svc.rstrip('/') + '/exportImage', params=q, timeout=300)
        if r.status_code != 200 or r.content[:2] not in (b'II', b'MM'): return None, f'{r.status_code} {r.content[:200]!r}'
        z = tifffile.imread(io.BytesIO(r.content)).astype(np.float32); return np.where(z < -1000, np.nan, z), None
    for b, (x0, y0, x1, y1) in BOXES.items():
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2; bx = (cx - 200, cy - 200, cx + 200, cy + 200)
        z05, e1 = get(url, bx, 800); z1, e2 = get(URL, bx, 400)
        if z05 is None or z1 is None: out['boxes'][b] = dict(error=e1 or e2); continue
        m = block_mean(z05, 2); d = m - z1; v = np.isfinite(d)
        rough = float(np.nanstd(z05 - np.repeat(np.repeat(m, 2, 0), 2, 1)))
        out['boxes'][b] = dict(patch=bx, nan_05=int(np.isnan(z05).sum()), mean_diff_m=round(float(np.nanmean(d)), 3), rmse_m=round(float(np.sqrt(np.nanmean(d[v] ** 2))), 3),
                               p95_absdiff_m=round(float(np.nanpercentile(np.abs(d[v]), 95)), 3), within_2x2_std_m=round(rough, 3),
                               zmin=round(float(np.nanmin(z05)), 2), zmax=round(float(np.nanmax(z05)), 2))
        print(b, out['boxes'][b], flush=True)
    os.makedirs(a.out, exist_ok=True); json.dump(out, open(os.path.join(a.out, 'lidar05_probe.json'), 'w'), indent=1)


INDEX_ZIP = 'https://s3.us-east-1.amazonaws.com/download.massgis.digital.mass.gov/shapefiles/state/LIDARINDEX_POLY_CURRENT_BEST.zip'


def cmd_tiles05(a):
    """d-lidar05 step 2: the MassGIS 'latest and best' lidar tile index -> DEM tiles covering each run box (box + PAD); download them and
    report format, pixel type, size, CRS, vertical units and the difference from 3DEP 1 m over the whole run box. Writes
    inputs/lidar05_tiles.json. Nothing enters the model."""
    import requests, zipfile, shapefile, rasterio
    from rasterio.warp import reproject, Resampling
    from rasterio.transform import from_origin
    wd = a.work; os.makedirs(wd, exist_ok=True)
    z = os.path.join(wd, 'idx.zip'); open(z, 'wb').write(requests.get(INDEX_ZIP, timeout=600).content); zipfile.ZipFile(z).extractall(os.path.join(wd, 'idx'))
    shp = [os.path.join(dp, f) for dp, _, fs in os.walk(os.path.join(wd, 'idx')) for f in fs if f.lower().endswith('.shp')][0]
    prj = open(shp[:-4] + '.prj').read() if os.path.exists(shp[:-4] + '.prj') else ''
    R = shapefile.Reader(shp); flds = [f[0] for f in R.fields[1:]]; out = dict(index=INDEX_ZIP, fields=flds, prj=prj[:300], boxes={})
    print('fields', flds, 'prj', prj[:120], flush=True)
    recs = [(sr.record.as_dict(), sr.shape.bbox) for sr in R.iterShapeRecords()]
    for b, bb in BOXES.items():
        rb = (bb[0] - PAD, bb[1] - PAD, bb[2] + PAD, bb[3] + PAD)
        hit = [d for d, (x0, y0, x1, y1) in recs if x0 < rb[2] and x1 > rb[0] and y0 < rb[3] and y1 > rb[1]]
        info = dict(tiles=[{k: d.get(k) for k in d if k.upper() in ('TILENAME', 'DEM_URL', 'PROJECT', 'YEAR', 'PROJ_NAME', 'COLLECT', 'QL', 'RES')} or d for d in hit])
        print(b, len(hit), 'tiles', info['tiles'][:3], flush=True)
        files = []
        for d in hit[:12]:
            u = d.get('DEM_URL') or d.get('dem_url')
            if not u: continue
            f = os.path.join(wd, os.path.basename(u.split('?')[0]))
            if not os.path.exists(f):
                r = requests.get(u, timeout=900)
                if r.status_code != 200: info.setdefault('errors', []).append(f'{u} {r.status_code}'); continue
                open(f, 'wb').write(r.content)
            if f.lower().endswith('.zip'):
                zipfile.ZipFile(f).extractall(f[:-4]); cand = [os.path.join(dp, x) for dp, _, xs in os.walk(f[:-4]) for x in xs if x.lower().endswith(('.tif', '.img', '.jp2'))]
                files += cand
            else: files.append(f)
        desc = []
        for f in files[:12]:
            with rasterio.open(f) as ds:
                desc.append(dict(file=os.path.basename(f), driver=ds.driver, dtype=ds.dtypes[0], res=list(ds.res), size=[ds.width, ds.height], crs=str(ds.crs)[:200],
                                 nodata=ds.nodata, units=ds.units, compression=str(ds.compression)))
        info['rasters'] = desc; print(b, desc[:2], flush=True)
        if files:   # mosaic onto the 0.5 m run grid (nearest) and compare with 3DEP 1 m
            nx, ny = int((rb[2] - rb[0]) / 0.5), int((rb[3] - rb[1]) / 0.5); Z = np.full((ny, nx), np.nan, np.float32); tr = from_origin(rb[0], rb[3], 0.5, 0.5)
            for f in files:
                with rasterio.open(f) as ds:
                    tmp = np.full((ny, nx), np.nan, np.float32)
                    reproject(rasterio.band(ds, 1), tmp, dst_transform=tr, dst_crs='EPSG:26986', resampling=Resampling.nearest, dst_nodata=np.nan, src_nodata=ds.nodata)
                    Z = np.where(np.isnan(Z), tmp, Z)
            info['cover_share'] = round(float(np.isfinite(Z).mean()), 4)
            np.savez_compressed(os.path.join(wd, f'{b}_massgis05.npz'), z=Z, box=np.array(rb, np.float64), res_m=np.float32(0.5))
            if a.compare:
                z1 = np.load(os.path.join(a.compare, f'{b}_1m.npz'))['z']; m = block_mean(Z, 2)[:z1.shape[0], :z1.shape[1]]; d = m - z1; v = np.isfinite(d)
                info['vs_3dep1m'] = dict(mean_diff_m=round(float(d[v].mean()), 3), rmse_m=round(float(np.sqrt((d[v] ** 2).mean())), 3),
                                         p95_absdiff_m=round(float(np.percentile(np.abs(d[v]), 95)), 3), frac_vals_integer=round(float(np.mean(np.abs(Z[np.isfinite(Z)][::97] % 1) < 1e-4)), 3))
            print(b, {k: info.get(k) for k in ('cover_share', 'vs_3dep1m')}, flush=True)
        out['boxes'][b] = info
    os.makedirs(a.out, exist_ok=True); json.dump(out, open(os.path.join(a.out, 'lidar05_tiles.json'), 'w'), indent=1, default=str)

def selftest():
    Z1 = np.arange(400, dtype=np.float32).reshape(20, 20); G = grids(Z1)
    assert G[0.5].shape == (40, 40) and G[0.5][1, 1] == Z1[0, 0] and G[2.0].shape == (10, 10)
    assert abs(G[2.0][0, 0] - np.mean(Z1[:2, :2])) < 1e-6 and G[10.0].shape == (2, 2) and G[5.0].shape == (4, 4)
    print('selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('fetch'); p.add_argument('--box', choices=sorted(BOXES), required=True); p.add_argument('--out', default='data/finegrid')
    p = sp.add_parser('probe05'); p.add_argument('--out', default='docs/proto/finegrid/inputs')
    p = sp.add_parser('tiles05'); p.add_argument('--out', default='docs/proto/finegrid/inputs'); p.add_argument('--work', default='work05'); p.add_argument('--compare', default='')
    sp.add_parser('selftest'); a = ap.parse_args()
    {'fetch': cmd_fetch, 'probe05': cmd_probe05, 'tiles05': cmd_tiles05, 'selftest': lambda a: selftest()}[a.cmd](a)
