"""Does NASA's root-zone wetness (NASA POWER, MERRA-2, daily) tell what the soil piece misses? rules/ground.md. python nasa_wetness.py fetch <file.npz> | read <file.npz> <storms with their miss.pkl> ..."""
import sys, warnings, numpy as np; warnings.filterwarnings('ignore')

V = ('GWETROOT', 'GWETTOP', 'GWETPROF')
if sys.argv[1] == 'fetch':
    import s3fs, zarr
    z = zarr.open_consolidated(s3fs.S3Map('nasa-power/merra2/temporal/power_merra2_daily_temporal_utc.zarr', s3=s3fs.S3FileSystem(anon=True)), mode='r'); la, lo = z['lat'][:], z['lon'][:]; i, j = np.nonzero((la >= 42) & (la <= 42.5))[0], np.nonzero((lo >= -72.5) & (lo <= -71.25))[0]; d = np.datetime64('1980-12-31') + z['time'][:].astype('timedelta64[D]'); k = int(np.argmax(d >= np.datetime64('2007-01-01'))); o = {}
    for v in V: a = z[v][k:, i[0]:i[-1] + 1, j[0]:j[-1] + 1].astype(float); a[(a < 0) | (a > 1)] = np.nan; o[v] = a
    np.savez_compressed(sys.argv[2], t=d[k:].astype(int), **o)
else:
    import pandas as pd
    from scipy.stats import spearmanr
    z = np.load(sys.argv[2]); t = z['t']; mon = np.array(t, 'datetime64[D]').astype('datetime64[M]').astype(int) % 12; late = np.array(t, 'datetime64[D]') >= np.datetime64('2008-01-01'); W = {}; c = lambda a, b: round(float(spearmanr(a, b, nan_policy='omit')[0]), 2)
    for v in V: a = np.nanmean(z[v].reshape(len(t), -1), 1); W[v] = a - np.array([np.nanmedian(a[(mon == m) & late]) for m in range(12)])[mon]
    for f in sys.argv[3:]:      # one row a storm and river: when (unix s), month, flow before it, miss = ln((model + 1) / (river + 1))
        E = pd.read_pickle(f); E = E[E.ok]; k = (E.when // 86400).astype(int).to_numpy() - t[0] - 1; cold = E.month.isin([11, 12, 1, 2, 3, 4, 5]).to_numpy(); print(f, len(E), 'flow', c(np.log(E.flow), E.miss), {v: (c(w[k], E.miss), 'cold', c(w[k][cold], E.miss[cold]), 'warm', c(w[k][~cold], E.miss[~cold])) for v, w in W.items()})
