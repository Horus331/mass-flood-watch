"""Rain grid against volunteer daily gauges. Rules: flood/rules/rain.md. python -m flood.checks.rain_gauges <storm folder> <weather folder> <gauge folder> <out.csv>"""
import glob, os, sys, numpy as np, pandas as pd
S, B, Q, OUT = sys.argv[1:]; W = {l[:11]: (float(l[12:20]), float(l[21:30])) for l in open(Q + '/../stations.txt')}; rows = []; D = {}
for f in glob.glob(Q + '/*.csv'):
    d = pd.read_csv(f, dtype=str); d = d[(d.ELEMENT == 'PRCP') & d.Q_FLAG.isna()]; t = pd.to_numeric(d.OBS_TIME, errors='coerce'); d = d[t.between(500, 900) | t.isna()]; D[os.path.basename(f)[:11]] = dict(zip(pd.to_datetime(d.DATE), pd.to_numeric(d.DATA_VALUE) / 10))
for f in sorted(glob.glob(B + '/*.npz')):
    s = os.path.basename(f)[:-4]; z = np.load(f'{S}/{s}.npz'); t0 = pd.Timestamp(str(z['t0'])); H = len(z['mm']); lat, lon = z['lat'], z['lon']; r = np.load(f)['rain']; end = t0 + pd.to_timedelta(np.arange(len(r)) - 1440, 'h')      # each hour is named by its end
    days = [d for d in pd.date_range(t0.normalize(), (t0 + pd.Timedelta(hours=H + 24)).normalize()) if d + pd.Timedelta(hours=12) > t0 - pd.Timedelta(hours=1) and d - pd.Timedelta(hours=12) < t0 + pd.Timedelta(hours=H - 1)]; days = [d for d in days if d + pd.Timedelta(hours=12) <= end[-1]]
    if not days: continue
    k = (end > days[0] - pd.Timedelta(hours=12)) & (end <= days[-1] + pd.Timedelta(hours=12)); tot = np.nansum(r[k], 0)
    for g, v in D.items():
        if not all(d in v for d in days): continue
        la, lo = W[g]
        if not (lat.min() <= la <= lat.max() and lon.min() <= lo <= lon.max()): continue
        rows.append(dict(storm=s, gauge=g, days=len(days), mm=sum(v[d] for d in days), grid=float(tot[np.abs(lat - la).argmin(), np.abs(lon - lo).argmin()])))
e = pd.DataFrame(rows); e = e[(e.mm >= 20) | (e.grid >= 20)]; e.to_csv(OUT, index=False)
for n, x in (('all', e), ('50 mm or more', e[(e.mm >= 50) | (e.grid >= 50)])): q = (x.grid - x.mm).abs() / x.mm.clip(lower=5); print(f'{n}: {len(x)} gauge-storms, {x.storm.nunique()} storms, {x.gauge.nunique()} gauges; total grid/gauges {x.grid.sum() / x.mm.sum():.3f}; typical error {q.median():.1%}; 9 in 10 within {q.quantile(.9):.0%}')
b = e.groupby('storm').agg(n=('mm', 'size'), gauges=('mm', 'mean'), grid=('grid', 'mean')); b['ratio'] = b.grid / b.gauges; print(b.sort_values('ratio').iloc[[0, 1, 2, -3, -2, -1]].round(2)); print(b.loc[b.index.intersection(['aug2021', 'sep2023'])].round(2))
