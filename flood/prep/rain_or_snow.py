"""Rain or snow, hour by hour, as HRRR says (one-hour forecast, 3 km), on the 1 km rain grid, for the hours of a storm file and the 24 after. Rule: rules/ground.md, "Rain or snow".
-> flood/data/phase/<storm>.npz: phase [hour, y, x] 0 nothing falls, 1 rain (also freezing rain), 2 snow (also ice pellets). Run: python -m flood.prep.rain_or_snow <storm> ..."""
import http.client, os, sys, urllib.request, numpy as np
from concurrent.futures import ThreadPoolExecutor

HOST = 'https://noaa-hrrr-bdp-pds.s3.amazonaws.com/'; WANT = ('CSNOW', 'CICEP', 'CFRZR', 'CRAIN'); OUT = 'flood/data/phase'


def get(url, span=None):
    for n in range(4):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'Range': span} if span else {}), timeout=40).read()
        except urllib.error.HTTPError as e:
            if e.code in (403, 404): return None
        except (OSError, http.client.HTTPException): pass


def hour(t, at={}):
    """The four yes-or-no fields valid at hour t, HRRR grid."""
    from rasterio.io import MemoryFile
    c = t - np.timedelta64(1, 'h'); d, h = str(c)[:10].replace('-', ''), str(c)[11:13]; u = f'{HOST}hrrr.{d}/conus/hrrr.t{h}z.wrfsfcf01.grib2'; i = get(u + '.idx')
    if not i: return None
    L = [l.split(':') for l in i.decode().splitlines()]; out = {}
    for a, b in zip(L, L[1:]):
        if a[3] in WANT and a[5].startswith('1 hour fcst'):
            raw = get(u, f'bytes={a[1]}-{int(b[1]) - 1}')
            if not raw: return None
            with MemoryFile(raw) as m, m.open() as r: out[a[3]] = r.read(1) > .5; at.setdefault('grid', (r.crs, r.transform))
    return (out, at['grid']) if len(out) == 4 else None


def main(storms):
    from pyproj import Transformer
    os.makedirs(OUT, exist_ok=True)
    for s in storms:
        z = np.load(f'flood/data/storms/{s}.npz'); a = f'flood/data/after/{s}.npz'; H = len(z['rain']) + (len(np.load(a)['rain']) if os.path.exists(a) else 0); t0 = np.datetime64(str(z['t0'])[:13]); la, lo = z['lat'], z['lon']
        LA, LO = np.meshgrid(la, lo, indexing='ij') if la.ndim == 1 else (la, lo); P = np.zeros((H, *LA.shape), 'u1'); miss = 0
        for h, g in enumerate(ThreadPoolExecutor(12).map(lambda h: hour(t0 + np.timedelta64(h, 'h')), range(H))):
            if g is None: miss += 1; continue
            f, (crs, T) = g; x, y = Transformer.from_crs(4326, crs, always_xy=True).transform(LO, LA); c, r = ~T * (x, y); p = {k: v[r.astype(int), c.astype(int)] for k, v in f.items()}; wet = p['CRAIN'] | p['CFRZR']; P[h] = np.where(wet, 1, np.where(p['CSNOW'] | p['CICEP'], 2, 0))
        np.savez_compressed(f'{OUT}/{s}.npz', phase=P, missing=miss); print(s, H, 'hours, missing', miss, 'rain', round(float((P == 1).mean()), 2), 'snow', round(float((P == 2).mean()), 2), flush=True)


if __name__ == '__main__': main(sys.argv[1:])
