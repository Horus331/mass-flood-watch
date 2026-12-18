"""High-water marks vs one model run (docs/proto/depth/PREREG_HWM2010.md).

    python proto/hwm_score.py --run-dir <w9 out dir> --marks docs/proto/depth/ofr2010_d3.csv --out hwm_score.json
    python proto/hwm_score.py selftest

For each mark inside the run box: the 60 m window around it (the gauge rule of proto/score.py); the nearest river or water cell in that
window (watermask), else the cell with the largest peak depth. Model peak water surface = model ground + peak depth there (z.npy + hmax.npy);
lidar surface = z_raw at that cell. Also the distance from the mark to the box edge, so the evaluation can keep each mark's best tile.
"""
import csv, json, os, sys
import numpy as np


def score(run_dir, marks_csv, k_m=60.0):
    meta = json.load(open(os.path.join(run_dir, 'meta.json'))); x0, y0, x1, y1 = meta['box']; res = float(meta['res_m'])
    H = np.load(os.path.join(run_dir, 'hmax.npy')); Z = np.load(os.path.join(run_dir, 'z.npy'))
    WM = np.load(os.path.join(run_dir, 'watermask.npy')).astype(bool) if os.path.exists(os.path.join(run_dir, 'watermask.npy')) else None
    ZR = np.load(os.path.join(run_dir, 'z_raw.npz'))['z_raw'] if os.path.exists(os.path.join(run_dir, 'z_raw.npz')) else Z
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); out = []; k = max(1, int(np.ceil(k_m / res)))
    for m in csv.DictReader(open(marks_csv)):
        if not m.get('elev_navd88_m'): continue
        x, y = tr.transform(float(m['lon']), float(m['lat']))
        if not (x0 <= x < x1 and y0 <= y < y1): continue
        r, c = int((y1 - y) // res), int((x - x0) // res)
        rs, cs = slice(max(0, r - k), r + k + 1), slice(max(0, c - k), c + k + 1)
        h, z, zr = H[rs, cs], Z[rs, cs], ZR[rs, cs]; lr, lc = r - rs.start, c - cs.start
        wm = WM[rs, cs] if WM is not None else None
        if wm is not None and wm.any():
            rr, cc = np.nonzero(wm); j = int(np.argmin((rr - lr) ** 2 + (cc - lc) ** 2)); i = (rr[j], cc[j]); how = 'water cell'
        else: i = np.unravel_index(int(np.argmax(h)), h.shape); how = 'deepest cell'
        obs = float(m['elev_navd88_m']); wse = float(z[i] + h[i]); lid = float(zr[i])
        out.append(dict(hwm_id=m['hwm_id'], source=m['source'], river=m['river'], town=m['town'], quality=m['quality'],
                        edge_m=round(float(min(x - x0, x1 - x, y - y0, y1 - y)), 0), cell=how, peak_depth_m=round(float(h[i]), 3),
                        window_max_depth_m=round(float(h.max()), 3), model_wse_m=round(wse, 3), lidar_m=round(lid, 3), obs_wse_m=round(obs, 3),
                        wse_error_m=round(wse - obs, 3), obs_rise_m=round(obs - lid, 3), model_rise_m=round(wse - lid, 3), dry=bool(h.max() < 0.01)))
    return dict(run=meta.get('run'), storm=os.environ.get('STORM'), box=meta['box'], res_m=res, marks=out)


def selftest():
    import tempfile
    d = tempfile.mkdtemp(); res = 20.0; box = [190000.0, 890000.0, 191000.0, 891000.0]; n = 50
    Z = np.full((n, n), 50.0, np.float32); Z[:, 25] = 48.0; H = np.zeros((n, n), np.float32); H[:, 25] = 2.5
    WM = np.zeros((n, n), np.uint8); WM[:, 25] = 1
    np.save(f'{d}/hmax.npy', H); np.save(f'{d}/z.npy', Z); np.save(f'{d}/watermask.npy', WM)
    np.savez(f'{d}/z_raw.npz', z_raw=Z + 0.5, z_raw_max10=Z); json.dump(dict(box=box, res_m=res, run='t'), open(f'{d}/meta.json', 'w'))
    from pyproj import Transformer
    lon, lat = Transformer.from_crs(26986, 4326, always_xy=True).transform(190000 + 23 * 20 + 10, 890000 + 500)    # 2 cells west of the river
    lon2, lat2 = Transformer.from_crs(26986, 4326, always_xy=True).transform(195000, 895000)                     # outside the box
    p = f'{d}/m.csv'
    with open(p, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['source', 'hwm_id', 'town', 'river', 'quality', 'lat', 'lon', 'elev_navd88_m'])
        w.writerow(['USGS', '1', 'X', 'R', 'G', lat, lon, '51.0']); w.writerow(['USGS', '2', 'X', 'R', 'G', lat2, lon2, '51.0'])
    S = score(d, p)['marks']
    assert len(S) == 1, S
    s = S[0]; assert s['cell'] == 'water cell' and abs(s['model_wse_m'] - 50.5) < 1e-6 and abs(s['wse_error_m'] + 0.5) < 1e-6, s
    assert abs(s['obs_rise_m'] - 2.5) < 1e-6 and abs(s['model_rise_m'] - 2.0) < 1e-6 and s['edge_m'] == 470, s
    print('hwm_score selftest OK: river cell picked, surface = ground + depth, lidar rise, box filter, edge distance')


if __name__ == '__main__':
    if 'selftest' in sys.argv: selftest(); sys.exit()
    import argparse
    ap = argparse.ArgumentParser(); ap.add_argument('--run-dir'); ap.add_argument('--marks', default='docs/proto/depth/ofr2010_d3.csv'); ap.add_argument('--out')
    a = ap.parse_args(); R = score(a.run_dir, a.marks); json.dump(R, open(a.out, 'w'), indent=0); print(len(R['marks']), 'marks scored')
