"""Hourly 1 km rain, temperature and sunlight (AORC, 1979 to 2025) for listed storms with the 60 days before each. -> $RAIN/storms/<storm>.npz and $RAIN/before/<storm>.npz, as prep/storm_runoff.py reads them.
Windows: flood/truth/more_windows.json, {storm: [first hour, hours]}. python -m flood.prep.aorc_storm windows   (writes them)   |   python -m flood.prep.aorc_storm <part> <of>"""
import json, os, sys, numpy as np

W = os.environ.get('RAIN', 'work/rain'); LIST = os.environ.get('LIST', 'flood/truth/more_windows.json'); h = lambda t: np.datetime64(t, 'h'); H = lambda a, b: int((b - a) / np.timedelta64(1, 'h'))


def windows():
    """From 24 hours before the first report of the storm to 6 hours after the last, never more than 72 hours (then the last 72). The run itself goes 24 hours on."""
    import csv
    S = {r['id']: r for r in csv.DictReader(open('docs/proto/events/storms.csv'))}; out = {}
    for s in json.load(open('flood/truth/more.json'))['storms']:
        a, b = h(S[s]['start_utc'][:13]) - 24, h(S[s]['end_utc'][:13]) + 7; a = max(a, b - 72); out[s] = [str(a), H(a, b)]
    json.dump(out, open(LIST, 'w'), indent=0); print(len(out), sum(v[1] for v in out.values()))


def pull(s, first, n, fs, Z={}):
    import s3fs, zarr
    t1 = h(first); t0 = t1 - 1440; end = t1 + n; out = {}
    for v, name in (('APCP_surface', 'rain'), ('TMP_2maboveground', 'temp'), ('DSWRF_surface', 'sun')):
        P = []
        for y in range(int(str(t0)[:4]), int(str(end - 1)[:4]) + 1):
            if y not in Z: Z[y] = zarr.open_consolidated(s3fs.S3Map(f'noaa-nws-aorc-v1-1-1km/{y}.zarr', s3=fs), mode='r')
            z = Z[y]; la, lo = z['latitude'][:], z['longitude'][:]; i, j = np.searchsorted(la, [41.95, 42.8]), np.searchsorted(lo, [-72.35, -71.2]); q = z[v]; first_of = h(f'{y}-01-01')
            x = q[H(first_of, max(t0, first_of)):H(first_of, min(end, h(f'{y + 1}-01-01'))), i[0]:i[1], j[0]:j[1]].astype('f4'); x[x < -3e4] = 0; P.append(x * float(q.attrs.get('scale_factor', 1)) + float(q.attrs.get('add_offset', 0)))
        out[name] = np.concatenate(P)
    os.makedirs(f'{W}/storms', exist_ok=True); os.makedirs(f'{W}/before', exist_ok=True); assert len(out['rain']) == 1440 + n
    np.savez_compressed(f'{W}/before/{s}.npz', rain=out['rain'], temp=(out['temp'] - 273.15).astype('f2'), sun=out['sun'].astype('f2'), lead=1440); R = out['rain'][-n:]
    np.savez_compressed(f'{W}/storms/{s}.npz', mm=R, lat=la[i[0]:i[1]], lon=lo[j[0]:j[1]], t0=f'{str(t1)[:10]} {str(t1)[11:13]}:00:00', src='AORC'); print(s, R.shape, 'mean', R.sum(0).mean().round(1), 'most', R.sum(0).max().round(1), '60 days', out['rain'][:1440].sum(0).mean().round(), flush=True)


def main(a, of):
    import s3fs
    fs = s3fs.S3FileSystem(anon=True, config_kwargs=dict(max_pool_connections=40)); L = json.load(open(LIST))
    for s in sorted(L)[int(a)::int(of)]:
        if L[s][0] < '2026' and not os.path.exists(f'{W}/storms/{s}.npz'): pull(s, *L[s], fs)


if __name__ == '__main__': windows() if sys.argv[1] == 'windows' else main(*sys.argv[1:])
