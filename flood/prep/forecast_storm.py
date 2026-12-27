"""A storm that has not come yet: radar rain up to now, then the HRRR forecast (3 km, hourly, 48 hours, cycles 00, 06, 12, 18 UTC), in the same files that prep/fresh_storm.py makes for a past storm.
python -m flood.prep.forecast_storm hours <cycle>            mean rain of every forecast hour
python -m flood.prep.forecast_storm make <name> <cycle> <earlier storm for its sunlight>      e.g. make fc2026122712 2026-12-27T12 ev20231218"""
import os, sys, numpy as np
from concurrent.futures import ProcessPoolExecutor
from flood.prep.fresh_storm import LAT, LON, W, hrs, many, rain, temp
from flood.prep.rain_or_snow import HOST, get

N = 48; WANT = {('APCP', 'surface'): 'rain', ('TMP', '2 m above ground'): 'temp', ('CSNOW', 'surface'): 'snow', ('CICEP', 'surface'): 'ice', ('CFRZR', 'surface'): 'freezing', ('CRAIN', 'surface'): 'liquid'}


def ahead(cycle, h):
    """rain (mm in the hour), temperature (C), rain or snow (0, 1, 2) at hour h of the forecast, on the 1 km grid"""
    from pyproj import Transformer; from rasterio.io import MemoryFile
    d, c = str(cycle)[:10].replace('-', ''), str(cycle)[11:13]; u = f'{HOST}hrrr.{d}/conus/hrrr.t{c}z.wrfsfcf{h:02d}.grib2'; i = get(u + '.idx')
    if not i: raise SystemExit(f'{cycle} hour {h} is not there yet')
    L = [l.split(':') for l in i.decode().splitlines()]; o = {}
    for a, b in zip(L, L[1:]):
        n = WANT.get((a[3], a[4]))
        if n and (n == 'rain') == (' acc ' in a[5]) and (n != 'rain' or h == 1 or a[5].startswith(f'{h - 1}-{h} hour')):
            with MemoryFile(get(u, f'bytes={a[1]}-{int(b[1]) - 1}')) as m, m.open() as r: x, y = Transformer.from_crs(4326, r.crs, always_xy=True).transform(*np.meshgrid(LON, LAT)); q, p = ~r.transform * (x, y); o[n] = r.read(1)[p.astype(int), q.astype(int)].astype('f4')
    t = o['temp']; wet = (o['liquid'] > .5) | (o['freezing'] > .5); return np.maximum(o['rain'], 0), t - 273.15 if t.mean() > 100 else t, np.where(wet, 1, np.where((o['snow'] > .5) | (o['ice'] > .5), 2, 0)).astype('u1')


def forecast(cycle):
    with ProcessPoolExecutor(4) as X: return [np.stack(q) for q in zip(*X.map(ahead, [cycle] * N, range(1, N + 1)))]


def main(what, *a):
    cycle = np.datetime64(a[-1] if what == 'hours' else a[1], 'h'); R, C, P = forecast(cycle); T = hrs(cycle + np.timedelta64(1, 'h'), N)
    if what == 'hours': [print(t, round(float(r.mean()), 2), round(float(r.max()), 1), round(float(c.mean()), 1), 'snow' if (p == 2).mean() > .5 else '') for t, r, c, p in zip(T, R, C, P)]; print('total', R.sum(0).mean().round(1), 'most', R.sum(0).max().round(1), 'most in one hour', R.max().round(1)); return
    name, like = a[0], a[2]; past = hrs(T[0] - np.timedelta64(1440, 'h'), 1440); f = f'{W}/radar_{name}.npy'; r = np.load(f) if os.path.exists(f) else many(rain, past); np.save(f, r); bad = int(np.isnan(r[:, 0, 0]).sum()); r = np.nan_to_num(r)
    six = many(temp, past[::6]); ok = np.isfinite(six[:, 0, 0]); K = np.nonzero(ok)[0]; at = np.arange(1440) / 6; c = np.stack([np.interp(at, K, six[K, y, x]) for y in range(85) for x in range(115)], 1).reshape(1440, 85, 115)
    s = np.load(f'{W}/before/{like}.npz')['sun'].astype(float).mean((1, 2)); day = np.datetime64(str(np.load(f'{W}/storms/{like}.npz')['t0']), 'h') - np.timedelta64(1440, 'h'); s = np.resize(np.roll(s, -int((past[0].astype(object).hour - day.astype(object).hour) % 24)), 1440 + N)
    all_ = np.concatenate([r, R]); np.savez_compressed(f'{W}/storms/{name}.npz', mm=R, lat=LAT, lon=LON, t0=str(T[0]), src='HRRR ' + str(cycle)); np.savez_compressed(f'{W}/before/{name}.npz', rain=all_, temp=np.concatenate([c, C]).astype('f2'), sun=np.broadcast_to(s[:, None, None], all_.shape).astype('f2'), lead=1440)
    np.savez_compressed(f'flood/data/phase/{name}.npz', phase=P, missing=0); print(name, 'forecast', R.sum(0).mean().round(1), 'mm, 60 days before', r.sum(0).mean().round(0), 'mm, hours without radar', bad, 'without temperature', int((~ok).sum()) * 6)


if __name__ == '__main__': main(*sys.argv[1:])
