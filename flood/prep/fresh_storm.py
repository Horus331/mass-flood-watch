"""Rain (MRMS, gauge-corrected radar) and air temperature (HRRR) for a storm too new for AORC, with the 60 days before it, in the form that prep/storm_runoff.py reads.
Sunlight comes from the same days of an earlier year (it only dries the soil, and little in winter). -> $RAIN/storms/<name>.npz and $RAIN/before/<name>.npz
python -m flood.prep.fresh_storm hours <from> <to>      mean rain of every hour, to see where a storm begins and ends
python -m flood.prep.fresh_storm make <name> <first hour> <hours> <earlier storm for its sunlight>"""
import gzip, os, sys, numpy as np
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from flood.prep.rain_or_snow import HOST, get

W = os.environ.get('RAIN', 'work/rain'); LAT = 42.8 - .005 - np.arange(85)[::-1] * .01; LON = -72.35 + .005 + np.arange(115) * .01; hrs = lambda a, n: [np.datetime64(a, 'h') + np.timedelta64(h, 'h') for h in range(n)]


def rain(t):
    """mm in the hour that ends at t, and nan where the file is missing"""
    from rasterio.io import MemoryFile
    d, h = str(t)[:10].replace('-', ''), str(t)[11:13]
    for p in ('Pass2', 'Pass1'):
        b = get(f'https://noaa-mrms-pds.s3.amazonaws.com/CONUS/MultiSensor_QPE_01H_{p}_00.00/{d}/MRMS_MultiSensor_QPE_01H_{p}_00.00_{d}-{h}0000.grib2.gz')
        if b:
            with MemoryFile(gzip.decompress(b)) as m, m.open() as r: r0, c0 = int(round((r.bounds.top - 42.8) / .01)), int(round((-72.35 - r.bounds.left) / .01)); return np.maximum(r.read(1, window=((r0, r0 + 85), (c0, c0 + 115))), 0)[::-1].astype('f4')
    return np.full((85, 115), np.nan, 'f4')


def temp(t):
    from pyproj import Transformer; from rasterio.io import MemoryFile
    c = t - np.timedelta64(1, 'h'); u = f"{HOST}hrrr.{str(c)[:10].replace('-', '')}/conus/hrrr.t{str(c)[11:13]}z.wrfsfcf01.grib2"; i = get(u + '.idx')
    if not i: return np.full((85, 115), np.nan, 'f4')
    L = [l.split(':') for l in i.decode().splitlines()]; k = next(n for n, a in enumerate(L) if a[3] == 'TMP' and a[4] == '2 m above ground')
    with MemoryFile(get(u, f'bytes={L[k][1]}-{int(L[k + 1][1]) - 1}')) as m, m.open() as r:
        x, y = Transformer.from_crs(4326, r.crs, always_xy=True).transform(*np.meshgrid(LON, LAT)); c, q = ~r.transform * (x, y); v = r.read(1)[q.astype(int), c.astype(int)]; return (v - 273.15 if v.mean() > 100 else v).astype('f4')


def many(f, T):
    with ProcessPoolExecutor(4) as X: return np.stack(list(X.map(f, T, chunksize=8)))


def main(what, *a):
    if what == 'hours':
        T = hrs(a[0], int((np.datetime64(a[1], 'h') - np.datetime64(a[0], 'h')) / np.timedelta64(1, 'h'))); R = many(rain, T); [print(t, round(float(r.mean()), 2), round(float(r.max()), 1)) for t, r in zip(T, R)]; return
    name, first, n, like = a[0], np.datetime64(a[1], 'h'), int(a[2]), a[3]; os.makedirs(f'{W}/storms', exist_ok=True); T = hrs(first - np.timedelta64(1440, 'h'), 1440 + n); kept = f'{W}/fresh_{name}.npy'; R = np.load(kept) if os.path.exists(kept) else many(rain, T); np.save(kept, R); bad = int(np.isnan(R[:, 0, 0]).sum()); R = np.nan_to_num(R)
    six = many(temp, T[::6]); at = np.arange(len(T)) / 6; ok = np.isfinite(six[:, 0, 0]); K = np.nonzero(ok)[0]; C = np.stack([np.interp(at, K, six[K, y, x]) for y in range(85) for x in range(115)], 1).reshape(len(T), 85, 115)
    z = np.load(f'{W}/before/{like}.npz'); s = z['sun'].astype(float).mean((1, 2)); day = np.datetime64(str(np.load(f'{W}/storms/{like}.npz')['t0']), 'h') - np.timedelta64(1440, 'h'); s = np.roll(s, -int((T[0].astype(object).hour - day.astype(object).hour) % 24)); s = np.resize(s, len(T))
    np.savez_compressed(f'{W}/storms/{name}.npz', mm=R[-n:], lat=LAT, lon=LON, t0=str(first), src='MRMS'); np.savez_compressed(f'{W}/before/{name}.npz', rain=R, temp=C.astype('f2'), sun=np.broadcast_to(s[:, None, None], R.shape).astype('f2'), lead=1440); print(name, 'storm', R[-n:].sum(0).mean().round(1), 'mm, 60 days before', R[:1440].sum(0).mean().round(0), 'mm, hours without rain data', bad, 'without temperature', int((~ok).sum()) * 6)


if __name__ == '__main__': main(*sys.argv[1:])
