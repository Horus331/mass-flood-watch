"""Hourly MRMS RadarOnly 1 h QPE over District 3 for the 14-15 Dec 2026 forward test (PREREG checks 1, 7, 10, 11).

Writes docs/proto/prospective/dec2026/radar_hourly.json: per hour the District max / mean, per-town max, and the
PREREG reading: issue hour (first hour > 2 mm anywhere), last hour > 2 mm, first hour the District mean reaches 1 mm/h,
and the largest 24 h total at any pixel over 14 Dec 12Z - 16 Dec 06Z (check 11). Read-only: no model setting is touched.
"""
import os, sys, json, datetime as dt, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import live_feeds as LF

# RADAR_T0/T1/W0/W1 (YYYYmmddHH) and RADAR_OUT (path under the repo) reuse this for later storms (24 Dec: rule 3 of
# docs/proto/prospective/dec2026_24/PREREG.md); unset = the 14-15 Dec test as committed.
_h = lambda k, d: dt.datetime.strptime(os.environ[k], '%Y%m%d%H') if os.environ.get(k) else d
T0, T1 = _h('RADAR_T0', dt.datetime(2026, 12, 14, 0)), _h('RADAR_T1', dt.datetime(2026, 12, 17, 6))
W0, W1 = _h('RADAR_W0', dt.datetime(2026, 12, 14, 12)), _h('RADAR_W1', dt.datetime(2026, 12, 16, 6))
OUT = os.path.join(HERE, '..', os.environ['RADAR_OUT']) if os.environ.get('RADAR_OUT') else os.path.join(HERE, '..', 'docs', 'proto', 'prospective', 'dec2026', 'radar_hourly.json')
CACHE = os.environ.get('RADAR_CACHE', '/tmp/radar')


def url(t):
    return ('https://noaa-mrms-pds.s3.amazonaws.com/CONUS/RadarOnly_QPE_01H_00.00/%s/MRMS_RadarOnly_QPE_01H_00.00_%s-%s.grib2.gz'
            % (t.strftime('%Y%m%d'), t.strftime('%Y%m%d'), t.strftime('%H%M%S')))


def get(t):
    p = os.path.join(CACHE, t.strftime('%Y%m%d%H') + '.npz')
    if os.path.exists(p):
        z = np.load(p); return z['v'], z['lat'], z['lon']
    v, lat, lon = LF.mrms_box(url(t)); np.savez_compressed(p, v=v, lat=lat, lon=lon); return v, lat, lon


def main():
    os.makedirs(CACHE, exist_ok=True)
    hours, grids, lat, lon = [], [], None, None
    t = T0
    while t <= T1:
        try: v, lat, lon = get(t)
        except Exception as e: print('miss', t, e, flush=True); v = None
        hours.append(t); grids.append(v); t += dt.timedelta(hours=1)
    T, U = LF.town_index(lat, lon)
    rows = []
    for t, v in zip(hours, grids):
        if v is None: rows.append(dict(end=LF.iso(t), missing=True)); continue
        f = v.ravel(); u = f[U]; u = u[np.isfinite(u)]
        tw = {n: round(float(np.nanmax(f[idx])), 1) for n, idx in T if np.isfinite(f[idx]).any()}
        rows.append(dict(end=LF.iso(t), d3_max=round(float(u.max()), 1), d3_mean=round(float(u.mean()), 2),
                         top_towns=sorted(tw.items(), key=lambda x: -x[1])[:5]))
    ok = [r for r in rows if not r.get('missing')]
    over2 = [r['end'] for r in ok if r['d3_max'] > 2.0]
    mean1 = [r['end'] for r in ok if r['d3_mean'] >= 1.0]
    # 24 h totals per pixel, window ends inside [W0+24h? no: any 24 h span fully inside W0..W1]
    S = np.stack([np.where(np.isfinite(g), g, 0) if g is not None else np.zeros_like(grids[0]) for g in grids])
    idx = [i for i, h in enumerate(hours) if W0 < h <= W1]
    best = (0, None, None)
    for k in idx:
        if hours[k] - dt.timedelta(hours=24) < W0: continue
        tot = S[k - 23:k + 1].sum(0).ravel()[U]
        if tot.max() > best[0]: best = (float(tot.max()), LF.iso(hours[k]), None)
    storm_tot = S[[i for i, h in enumerate(hours) if W0 < h <= _h('RADAR_TOT_END', dt.datetime(2026, 12, 17, 0))]].sum(0).ravel()
    tw_tot = {n: round(float(storm_tot[idx_].max()), 1) for n, idx_ in T}
    out = dict(made=LF.iso(LF.utcnow()), product='MRMS RadarOnly_QPE_01H_00.00 (hour ending)', box=[LF.LAT, LF.LON],
               first_over_2mm=over2[0] if over2 else None, last_over_2mm=over2[-1] if over2 else None,
               first_mean_1mmh=mean1[0] if mean1 else None,
               max_24h_in_window=dict(mm=round(best[0], 1), ending=best[1], window=[LF.iso(W0), LF.iso(W1)]),
               d3_total_14_12z_to_17_00z=dict(max=round(float(storm_tot[U].max()), 1), mean=round(float(storm_tot[U].mean()), 1),
                                              top_towns=sorted(tw_tot.items(), key=lambda x: -x[1])[:8]),
               missing=[r['end'] for r in rows if r.get('missing')], hours=rows)
    json.dump(out, open(OUT, 'w'), indent=1)
    print(json.dumps({k: out[k] for k in out if k != 'hours'}, indent=1))


if __name__ == '__main__':
    main()
