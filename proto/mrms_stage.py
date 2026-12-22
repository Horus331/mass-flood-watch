"""MRMS hourly rain before Oct 2020 from the dynamical.org copy (MRMS_SRC1, docs/proto/obs/MRMS_SRC1.md).

Iowa State's mtarchive no longer serves the MRMS archive before 2026 (IEM notices of 24 Sep 2025 and 9 Aug 2026; the archive paths
answer 403 since about 21 Dec 2026), so every storm before 2020-10-14 (when AWS noaa-mrms-pds starts) lost its rain source. dynamical.org
keeps the same NOAA MRMS hourly analysis as a public Zarr store (CC BY 4.0, no account): `precipitation_surface` is "Derived from
MultiSensor_QPE_01H_Pass2 from October 2020, GaugeCorr_QPE_01H before" — the same two products w9 used, on the same 0.01 deg grid,
stored as the mean rate over the previous hour (kg m-2 s-1 = mm/s).

This script runs on GitHub Actions (data.dynamical.org is not reachable from Turing's batch nodes or the agent sandbox) and writes, per
storm, one small file <storm>.npz: the hours the runs read (t0 + 1 .. t0 + HOURS, those before 2020-10-14), the 0.01 deg lat/lon of the
runs' boxes plus a margin, and the hourly rain in mm. w9_lisflood.py reads it (LF_MRMS_NPZ_DIR) before the IEM sources.

    python proto/mrms_stage.py hours  --plan proto/turing/plans/vol1s2_v1.json           # list what would be staged (no download)
    python proto/mrms_stage.py stage  --plan ... [--storms a,b] --out mrms_npz
    python proto/mrms_stage.py verify --out verify.json      # dynamical vs AWS Pass2 on post-2020 hours (time, units, grid)
"""
import argparse, datetime as dt, json, os, sys
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = 'https://data.dynamical.org/noaa/mrms/conus-analysis-hourly/latest.zarr'
AWS_FIRST = dt.datetime(2020, 10, 14)
MARGIN = 0.08    # deg around the boxes (w9 samples bilinearly within 0.05 deg of the cell centres)


def log(*a): print(*a, flush=True, file=sys.stderr)


def catalog():
    out = {}
    for f in ('catalog', 'catalog_cold', 'catalog_open', 'catalog_hist'):
        p = os.path.join(ROOT, 'docs', 'proto', 'obs', f + '.json')
        if os.path.exists(p):
            for e in json.load(open(p))['events']: out.setdefault(e['id'], e)
    return out


def box_ll(box):
    from pyproj import Transformer
    x0, y0, x1, y1 = (float(v) for v in box.split(','))
    tr = Transformer.from_crs(26986, 4326, always_xy=True)
    xs, ys = np.meshgrid(np.linspace(x0, x1, 9), np.linspace(y0, y1, 9)); lo, la = tr.transform(xs.ravel(), ys.ravel())
    return float(la.min()), float(la.max()), float(lo.min()), float(lo.max())


def needs(plan, storms=None):
    """{storm: dict(hours=[datetime], bbox=(la0, la1, lo0, lo1))} for the plan's tasks, hours before AWS_FIRST only."""
    P = json.load(open(os.path.join(ROOT, plan) if not os.path.isabs(plan) else plan)); C = catalog(); out = {}
    for t in P['tasks']:
        s = t['env'].get('STORM') or t['storm']
        if storms and s not in storms: continue
        e = C.get(s)
        if e is None or e.get('rain_src'): continue                       # design / Stage IV / unknown storms read no MRMS
        t0 = dt.datetime.strptime(t['env'].get('T0') or e['t0'], '%Y-%m-%dT%H:%MZ')
        H = int(t['env'].get('HOURS') or e['hours'])
        hrs = [t0 + dt.timedelta(hours=h + 1) for h in range(H)]
        hrs = [h for h in hrs if h < AWS_FIRST]
        if not hrs or 'BOX' not in t['env']: continue
        b = box_ll(t['env']['BOX']); r = out.setdefault(s, dict(hours=set(), bbox=list(b)))
        r['hours'] |= set(hrs); bb = r['bbox']
        r['bbox'] = [min(bb[0], b[0]), max(bb[1], b[1]), min(bb[2], b[2]), max(bb[3], b[3])]
    for r in out.values(): r['hours'] = sorted(r['hours'])
    return out


def open_ds():
    import xarray as xr
    return xr.open_zarr(URL)


def cut(ds, la0, la1, lo0, lo1):
    lat = ds['latitude']; desc = bool(lat[0] > lat[-1])
    sl = slice(la1 + MARGIN, la0 - MARGIN) if desc else slice(la0 - MARGIN, la1 + MARGIN)
    return ds['precipitation_surface'].sel(latitude=sl, longitude=slice(lo0 - MARGIN, lo1 + MARGIN))


def cmd_hours(a):
    N = needs(a.plan, set(a.storms.split(',')) if a.storms else None)
    for s, r in N.items(): print(s, len(r['hours']), r['hours'][0].isoformat(), r['hours'][-1].isoformat(), [round(v, 3) for v in r['bbox']])
    print(len(N), 'storms')


def cmd_stage(a):
    N = needs(a.plan, set(a.storms.split(',')) if a.storms else None); os.makedirs(a.out, exist_ok=True)
    ds = open_ds(); log('dataset', URL, dict(ds.sizes))
    rep = {}
    for s, r in N.items():
        da = cut(ds, *r['bbox']); T = [np.datetime64(h.strftime('%Y-%m-%dT%H:00')) for h in r['hours']]
        v = da.sel(time=T).compute()
        mm = (v.values.astype(np.float64) * 3600.0).astype(np.float32)                       # mean rate over the hour (mm/s) -> mm in the hour
        miss = [h.strftime('%Y-%m-%dT%H:%MZ') for h, f in zip(r['hours'], mm) if not np.isfinite(f).any()]
        np.savez_compressed(os.path.join(a.out, f'{s}.npz'), times=np.array([h.strftime('%Y-%m-%dT%H:%MZ') for h in r['hours']]),
                            lat=v['latitude'].values.astype(np.float64), lon=v['longitude'].values.astype(np.float64), mm=np.nan_to_num(mm, nan=-1.0),
                            source=np.array('dynamical.org noaa-mrms-conus-analysis-hourly precipitation_surface (GaugeCorr_QPE_01H before 2020-10-14), CC BY 4.0'))
        tot = np.nan_to_num(mm, nan=0).clip(0).sum(0)
        rep[s] = dict(hours=len(r['hours']), missing=miss, shape=list(mm.shape), box_max_total_mm=round(float(tot.max()), 1), box_mean_total_mm=round(float(tot.mean()), 1))
        log(s, rep[s])
    json.dump(rep, open(os.path.join(a.out, 'stage_report.json'), 'w'), indent=1); print(json.dumps(rep))


def cmd_verify(a):
    """dynamical precipitation_surface vs the AWS Pass2 grib for the same hours (post-2020): same time convention, units and grid."""
    import gzip, urllib.request, pygrib, tempfile
    ds = open_ds(); out = []
    for ts in ('2023-09-11T22:00', '2023-09-11T23:00', '2021-07-09T12:00'):
        t = dt.datetime.fromisoformat(ts); f = t.strftime('%Y%m%d-%H%M%S')
        u = f'https://noaa-mrms-pds.s3.amazonaws.com/CONUS/MultiSensor_QPE_01H_Pass2_00.00/{t:%Y%m%d}/MRMS_MultiSensor_QPE_01H_Pass2_00.00_{f}.grib2.gz'
        raw = gzip.decompress(urllib.request.urlopen(u, timeout=120).read()); tmp = tempfile.mktemp(suffix='.grib2'); open(tmp, 'wb').write(raw)
        m = pygrib.open(tmp)[1]; la, lo = m.latlons(); v = np.ma.filled(m.values, -3).astype(np.float32); lo = np.where(lo > 180, lo - 360, lo)
        la1, lo1 = la[:, 0], lo[0, :]
        i = (la1 > 42.0) & (la1 < 42.8); j = (lo1 > -72.3) & (lo1 < -71.2)
        G = v[np.ix_(i, j)]; GL, GO = la1[i], lo1[j]
        D = ds['precipitation_surface'].sel(time=np.datetime64(ts), latitude=xr_sel(GL), longitude=xr_sel(GO), method='nearest').values * 3600.0
        ok = (G >= 0) & np.isfinite(D)
        d = np.abs(G[ok] - D[ok])
        # the hour before / after, to show which time label matches
        Dm = ds['precipitation_surface'].sel(time=np.datetime64(ts) - np.timedelta64(1, 'h'), latitude=xr_sel(GL), longitude=xr_sel(GO), method='nearest').values * 3600.0
        Dp = ds['precipitation_surface'].sel(time=np.datetime64(ts) + np.timedelta64(1, 'h'), latitude=xr_sel(GL), longitude=xr_sel(GO), method='nearest').values * 3600.0
        out.append(dict(hour=ts, cells=int(ok.sum()), aws_mean=round(float(G[ok].mean()), 3), aws_max=round(float(G[ok].max()), 2), dyn_mean=round(float(D[ok].mean()), 3),
                        dyn_max=round(float(D[ok].max()), 2), max_abs_diff=round(float(d.max()), 3), mean_abs_diff=round(float(d.mean()), 4),
                        mean_abs_diff_label_minus_1h=round(float(np.abs(G[ok] - Dm[ok]).mean()), 4), mean_abs_diff_label_plus_1h=round(float(np.abs(G[ok] - Dp[ok]).mean()), 4)))
        log(out[-1])
    json.dump(out, open(a.out, 'w'), indent=1); print(json.dumps(out))


def xr_sel(a):
    import xarray as xr
    return xr.DataArray(a)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd')
    for n in ('hours', 'stage'):
        p = sp.add_parser(n); p.add_argument('--plan', required=True); p.add_argument('--storms', default='')
        if n == 'stage': p.add_argument('--out', required=True)
    p = sp.add_parser('verify'); p.add_argument('--out', required=True)
    a = ap.parse_args(); {'hours': cmd_hours, 'stage': cmd_stage, 'verify': cmd_verify}.get(a.cmd, lambda a: ap.print_help())(a)
