"""Why does the model miss a reported site? Descriptive readout from a finished run's own grids (District coverage plan (a), 30 Nov 2026).

    python proto/site_diag.py sites                         # -> docs/proto/district/miss_sites.json (the 29 held-out sites + Marlborough; no model values)
    python proto/site_diag.py turing <NAME> [<NAME> ...]    # on Turing: results/<NAME>/site_diag.json
    python proto/site_diag.py report                        # -> docs/proto/district/MISSES.md

Per site, from the run's own solver input and output (nothing is changed, nothing is tuned):
  water   max depth at the site cell and within 30 / 60 / 120 m; distance to the nearest cell with >= 30 cm
  ground  site ground minus the lowest ground within 60 m (is it a low spot?); lidar-before-carving vs solver ground at the site
  rain    storm total and wettest hour at the site from the run's own rain.nc
"""
import csv, glob, json, os, sys

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'docs', 'proto', 'district')
RUNS = {'jul2021': 'dm_jul2021_ref', 'sep2021': 'dm_sep2021_ref', 'sep2022': 'dm_sep2022_ref', 'jul2023': 'dm_jul2023_ref',
        'aug2023': 'dm_aug2023_ref', 'aug2023b': 'dm_aug2023b_ref', 'aug2026': 'dm_aug2026_ref'}


def cmd_sites():
    sys.path.insert(0, os.path.join(ROOT, 'proto')); import district_map_eval as DM
    lab = {}
    for f in glob.glob(os.path.join(ROOT, 'proto', 'data', 'labels_*.csv')):
        for r in csv.DictReader(open(f)):
            if r.get('id') and r['id'] not in lab: lab[r['id']] = r
    S = []
    for s in DM.OOS:
        for i in DM.oos_sites(s) or []:
            r = lab.get(i)
            if not r or not r.get('lon'): S.append(dict(id=i, storm=s, run=RUNS[s], note='no coordinates in the label files')); continue
            S.append(dict(id=i, storm=s, run=RUNS[s], lon=float(r['lon']), lat=float(r['lat']), town=r.get('town'), road=r.get('road'),
                          type=r.get('type'), coord_quality=r.get('coord_quality'), quote=(r.get('quote') or '')[:200]))
    os.makedirs(OUT, exist_ok=True)
    json.dump(dict(about='The 29 held-out sites of DISTRICT_MAP_PREREG.md (strict sites of the short-lead box runs), for a descriptive '
                         'miss diagnosis on the live-settings District radar runs. No model value was read to build this list.', sites=S),
              open(os.path.join(OUT, 'miss_sites.json'), 'w'), indent=1)
    print(len(S), 'sites;', sum('lon' in s for s in S), 'with coordinates')


def cmd_turing(names):
    import numpy as np
    from pyproj import Transformer
    tr = Transformer.from_crs('EPSG:4326', 'EPSG:26986', always_xy=True)
    S = json.load(open(os.path.join(OUT, 'miss_sites.json')))['sites']
    work = os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood'))
    for name in names:
        res = os.path.join(ROOT, 'results', name); meta = json.load(open(os.path.join(res, 'flood_meta.json')))
        rd = os.path.join(work, 'run_' + meta['run']); o = os.path.join(rd, 'out')
        H = np.load(os.path.join(o, 'hmax.npy'), mmap_mode='r'); Z = np.load(os.path.join(o, 'z.npy'), mmap_mode='r')
        ZC = None
        if os.path.exists(os.path.join(o, 'z_raw.npz')):
            zz = np.load(os.path.join(o, 'z_raw.npz')); ZC = zz['z_raw_max10'] if 'z_raw_max10' in zz else zz['z_raw']
        R = None
        try:
            import netCDF4
            nc = netCDF4.Dataset(os.path.join(rd, 'rain.nc')); v = [k for k in nc.variables if nc.variables[k].ndim == 3][0]; R = nc.variables[v]
            ry = nc.variables[[k for k in nc.variables if k.lower() in ('y', 'northing', 'lat')][0]][:]
            rx = nc.variables[[k for k in nc.variables if k.lower() in ('x', 'easting', 'lon')][0]][:]
        except Exception as e:
            rain_err = repr(e)[:200]
        x0, y0, x1, y1 = meta['box']; res_m = meta['res_m']; ny, nx = H.shape; out = {}
        for s in S:
            if s.get('run') != name or 'lon' not in s: continue
            x, y = tr.transform(s['lon'], s['lat']); r0, c0 = int((y1 - y) // res_m), int((x - x0) // res_m)
            if not (0 <= r0 < ny and 0 <= c0 < nx): out[s['id']] = dict(note='outside the run grid'); continue
            k = int(150 // res_m); sl = (slice(max(0, r0 - k), r0 + k + 1), slice(max(0, c0 - k), c0 + k + 1))
            h = np.nan_to_num(np.asarray(H[sl], np.float32)); z = np.nan_to_num(np.asarray(Z[sl], np.float32))
            yy, xx = np.mgrid[sl[0], sl[1]]; d = np.hypot(yy - r0, xx - c0) * res_m
            row = dict(h_site=round(float(h[d == 0].max()), 3))
            for m in (30, 60, 120): row[f'h_max_{m}m'] = round(float(h[d <= m].max()), 3)
            wet = d[h >= 0.30]; row['dist_to_30cm_m'] = round(float(wet.min()), 0) if wet.size else None
            row['z_site_minus_min60'] = round(float(z[d == 0].max() - z[d <= 60].min()), 2)
            if ZC is not None: row['lidar_minus_solver_ground_site'] = round(float(np.asarray(ZC[r0, c0]) - np.asarray(Z[r0, c0])), 2)
            if R is not None:
                try:
                    iy = int(np.abs(np.asarray(ry) - y).argmin()); ix = int(np.abs(np.asarray(rx) - x).argmin()); ser = np.asarray(R[:, iy, ix], np.float64)
                    row['rain_series_max'] = round(float(ser.max()), 2); row['rain_series_sum'] = round(float(ser.sum()), 2)
                    row['rain_units'] = getattr(R, 'units', '?'); row['rain_steps'] = int(ser.size)
                except Exception as e:
                    row['rain_err'] = repr(e)[:120]
            out[s['id']] = row
        json.dump(dict(run=meta['run'], t0=meta.get('t0'), sites=out, rain_note=None if R is not None else locals().get('rain_err')),
                  open(os.path.join(res, 'site_diag.json'), 'w'), indent=1)
        print(name, len(out), 'sites')


def cmd_report():
    S = json.load(open(os.path.join(OUT, 'miss_sites.json')))['sites']; L = ['| Site | Town | Road / type | P (district radar) | depth at site / within 60 m / 120 m (m) | nearest 30 cm water (m) | site minus lowest ground within 60 m (m) | rain |', '|---|---|---|---|---|---|---|---|']
    for s in S:
        f = os.path.join(ROOT, 'docs', 'proto', 'turing', s['run'], 'site_diag.json')
        g = (json.load(open(f))['sites'].get(s['id']) if os.path.exists(f) else None) or {}
        seg = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'turing', s['run'], 'seg.json'))); P = dict(zip(seg['inbox'], seg['p_depth']))
        M = {m['id']: m['segs'] for m in seg['strict']}; p = max([P.get(x, 0) or 0 for x in M.get(s['id'], [])], default=None)
        L.append(f"| {s['id']} | {s.get('town','')} | {(s.get('road') or '')[:28]} {s.get('type','')} | {None if p is None else round(p, 2)} | "
                 f"{g.get('h_site')} / {g.get('h_max_60m')} / {g.get('h_max_120m')} | {g.get('dist_to_30cm_m')} | {g.get('z_site_minus_min60')} | "
                 f"{g.get('rain_series_sum')} {g.get('rain_units','')} |")
    open(os.path.join(OUT, 'MISSES_TABLE.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'sites'
    {'sites': cmd_sites, 'report': cmd_report}.get(c, lambda: cmd_turing(sys.argv[2:]))()
