"""Why does the model miss a reported site? Descriptive readout from a finished run's own grids (District coverage plan (a), 30 Nov 2026).

    python proto/site_diag.py sites                         # -> docs/proto/district/miss_sites.json (the 29 held-out sites + Marlborough; no model values)
    python proto/site_diag.py turing <NAME> [<NAME> ...]    # on Turing: results/<NAME>/site_diag.json
    python proto/site_diag.py rawrain <NAME> [<NAME> ...]   # on Turing: results/<NAME>/site_rawrain.json (radar rain BEFORE the loss model)
    python proto/site_diag.py cells                         # on Turing: results/miss_cells/site_cells.json (impervious share, CN, masks at each
                                                            #   site cell: w9 inputs only, LF_INPUTS_ONLY=1, a 2 km box per site, live settings)
    python proto/site_diag.py report                        # -> docs/proto/district/MISSES_TABLE.md

Per site, from the run's own solver input and output (nothing is changed, nothing is tuned):
  water   max depth at the site cell and within 30 / 60 / 120 m; distance to the nearest cell with >= 30 cm
  ground  site ground minus the lowest ground within 60 m (is it a low spot?); lidar-before-carving vs solver ground at the site
  rain    storm total and wettest hour at the site from the run's own rain.nc: this is the rain EXCESS the solver gets (after the CN loss and
          the 2 mm/h infiltration of the live settings), not the radar rain
  rawrain the radar rain itself at the site (MRMS hourly, the same product and hours as the run: w9_lisflood.mrms_fetch_raw, nearest 0.01 deg
          cell), so excess / raw = the share of the rain the loss model passes on at that site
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


def cmd_rawrain(names):
    import gzip, tempfile
    import numpy as np, pandas as pd, pygrib
    sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab')); import w9_lisflood as W
    S = json.load(open(os.path.join(OUT, 'miss_sites.json')))['sites']; gp = os.path.join(tempfile.mkdtemp(), 'q.grib2')
    for name in names:
        res = os.path.join(ROOT, 'results', name); meta = json.load(open(os.path.join(res, 'flood_meta.json')))
        sites = [s for s in S if s.get('run') == name and 'lon' in s]
        hours = int(round((len(meta['frames']) - 1) * meta['frame_min'] / 60)); t0 = pd.Timestamp(meta['t0'])
        ser = {s['id']: [] for s in sites}; prod = {}
        for h in range(hours):
            ts = t0 + pd.Timedelta(hours=h + 1)
            try: raw_, lab, url = W.mrms_fetch_raw(ts, W.mrms_http_fetch, os.environ.get('LF_MRMS_DIR'))
            except Exception as e:
                for s in sites: ser[s['id']].append(None)
                prod[ts.strftime('%Y-%m-%dT%H:%MZ')] = 'missing'; continue
            prod[ts.strftime('%Y-%m-%dT%H:%MZ')] = lab
            open(gp, 'wb').write(gzip.decompress(raw_)); g = pygrib.open(gp); m = g[1]; la, lo = m.latlons(); v = np.ma.filled(m.values, 0); g.close()
            lat1, lon1 = la[:, 0], np.where(lo[0, :] > 180, lo[0, :] - 360, lo[0, :])
            for s in sites:
                i = int(np.abs(lat1 - s['lat']).argmin()); j = int(np.abs(lon1 - s['lon']).argmin())
                x = float(v[i, j]); ser[s['id']].append(round(max(x, 0.0), 2))
        out = {k: dict(raw_total_mm=round(sum(x for x in a if x is not None), 1), raw_peak1h_mm=max([x for x in a if x is not None], default=None),
                       hours_missing=sum(x is None for x in a)) for k, a in ser.items()}
        json.dump(dict(run=meta['run'], t0=meta['t0'], hours=hours, products=prod, sites=out), open(os.path.join(res, 'site_rawrain.json'), 'w'), indent=1)
        print(name, len(out), 'sites')


def cmd_cells():
    """Static inputs at each site cell, built exactly as the live District run builds them (same grid origin 128000, 856000 at 20 m,
    LIVE settings of proto/district_map_eval.py), but only for a 2 km box around the site and with no solver run."""
    import subprocess, numpy as np
    from pyproj import Transformer
    sys.path.insert(0, os.path.join(ROOT, 'proto')); import district_map_eval as DM
    tr = Transformer.from_crs('EPSG:4326', 'EPSG:26986', always_xy=True)
    S = json.load(open(os.path.join(OUT, 'miss_sites.json')))['sites']; res_dir = os.path.join(ROOT, 'results', 'miss_cells'); os.makedirs(res_dir, exist_ok=True)
    work = os.path.expanduser(os.environ.get('LF_WORK', '~/scratch/lisflood')); out = {}
    for s in S:
        if 'lon' not in s: out[s['id']] = dict(note='no coordinates'); continue
        x, y = tr.transform(s['lon'], s['lat']); RES = 20
        x0 = 128000 + RES * int((x - 1000 - 128000) // RES); y0 = 856000 + RES * int((y - 1000 - 856000) // RES)
        box = f'{x0},{y0},{x0 + 2000},{y0 + 2000}'; npz = os.path.join(work, f'cells_{s["id"]}.npz')
        env = dict(os.environ, **{k: v for k, v in DM.LIVE.items() if k not in ('BOX', 'SEGDUMP')})
        env.update(BOX=box, STORM=s['storm'], HOURS='1', LF_INPUTS_ONLY='1', LF_SURR_SAVE='1', LF_SURR_OUT=npz, LF_NO_UPLOAD='1',
                   RUN_DIR=f'runs/cells_{s["id"]}', LF_FORCE_CPU='1')
        if os.path.exists(os.path.join(work, 'build_cpu', 'lisflood')): env.update(LF_EXE=os.path.join(work, 'build_cpu', 'lisflood'), LF_EXE_CUDA='0')
        p = subprocess.run([sys.executable, os.path.join(ROOT, 'sim', 'colab', 'w9_lisflood.py')], env=env, capture_output=True, text=True, timeout=1800)
        if not os.path.exists(npz): out[s['id']] = dict(note='inputs failed', tail=(p.stdout + p.stderr)[-300:]); continue
        d = np.load(npz); imp, cn, mask = d['imp'], d['cn'].astype(np.float32), d['mask']
        r, c = int((y0 + 2000 - y) // RES), int((x - x0) // RES); sl = (slice(max(0, r - 1), r + 2), slice(max(0, c - 1), c + 2))
        out[s['id']] = dict(box=box, imp_pct=int(imp[r, c]), imp_pct_max3x3=int(imp[sl].max()), cn=round(float(cn[r, c]), 1),
                            cn_max3x3=round(float(cn[sl].max()), 1), water=bool(mask[r, c] & 1), channel=bool(mask[r, c] & 2),
                            box_imp_mean_pct=round(float(imp.mean()), 1), box_cn_mean=round(float(cn.mean()), 1))
        print(s['id'], out[s['id']], flush=True)
    json.dump(dict(about='Impervious share (NLCD, %) and curve number (after AMC II and x 0.88, as live) at each held-out site cell and its 3x3 '
                         'neighbourhood; inputs only, no model run (proto/site_diag.py cells).', sites=out),
              open(os.path.join(res_dir, 'site_cells.json'), 'w'), indent=1)
    json.dump(dict(run='miss_cells'), open(os.path.join(res_dir, 'flood_meta.json'), 'w'))


def cmd_report():
    S = json.load(open(os.path.join(OUT, 'miss_sites.json')))['sites']; L = ['| Site | Town | Road / type | P (district radar) | depth at site / within 60 m / 120 m (m) | nearest 30 cm water (m) | site minus lowest ground within 60 m (m) | rain excess to solver | radar rain (total / peak hour) |', '|---|---|---|---|---|---|---|---|---|']
    for s in S:
        f = os.path.join(ROOT, 'docs', 'proto', 'turing', s['run'], 'site_diag.json')
        g = (json.load(open(f))['sites'].get(s['id']) if os.path.exists(f) else None) or {}
        fr = os.path.join(ROOT, 'docs', 'proto', 'turing', s['run'], 'site_rawrain.json')
        rr = (json.load(open(fr))['sites'].get(s['id']) if os.path.exists(fr) else None) or {}
        seg = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'turing', s['run'], 'seg.json'))); P = dict(zip(seg['inbox'], seg['p_depth']))
        M = {m['id']: m['segs'] for m in seg['strict']}; p = max([P.get(x, 0) or 0 for x in M.get(s['id'], [])], default=None)
        L.append(f"| {s['id']} | {s.get('town','')} | {(s.get('road') or '')[:28]} {s.get('type','')} | {None if p is None else round(p, 2)} | "
                 f"{g.get('h_site')} / {g.get('h_max_60m')} / {g.get('h_max_120m')} | {g.get('dist_to_30cm_m')} | {g.get('z_site_minus_min60')} | "
                 f"{g.get('rain_series_sum')} {g.get('rain_units','')} | {rr.get('raw_total_mm')} / {rr.get('raw_peak1h_mm')} mm |")
    open(os.path.join(OUT, 'MISSES_TABLE.md'), 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))


if __name__ == '__main__':
    c = sys.argv[1] if len(sys.argv) > 1 else 'sites'
    {'sites': cmd_sites, 'report': cmd_report, 'cells': cmd_cells, 'rawrain': lambda: cmd_rawrain(sys.argv[2:])}.get(c, lambda: cmd_turing(sys.argv[2:]))()
