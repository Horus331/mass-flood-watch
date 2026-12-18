"""NCEP Stage IV hourly rain (4 km, radar plus gauges) for storms before the MRMS record (docs/proto/depth/PREREG_HWM2010.md).

The grids are fetched and cropped on GitHub Actions (proto/stage4_fetch.py) into data/rain/stage4_<storm>.npz:
  lat, lon (ny, nx) cell centres of the HRAP grid, rain (hours, ny, nx) mm per hour, hour_end (hours,) 'YYYY-mm-ddTHH:MMZ', missing (k,)
Here they are interpolated linearly (Delaunay on lon/lat) to the model's cell centres for each hour ending at the model's hours.

    python sim/colab/lf_stage4.py selftest
"""
import os, sys
import numpy as np
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'rain')


def load(storm, path=None):
    p = path or os.path.join(DIR, f'stage4_{storm}.npz')
    if not os.path.exists(p): raise SystemExit(f'no Stage IV rain for {storm}: {p} (run proto/stage4_fetch.py on Actions)')
    return np.load(p, allow_pickle=False)


def rain(storm, lat_c, lon_c, hour_ends, log=print, path=None):
    """-> list of float32 (len(lat_c), len(lon_c)) mm grids, one per hour ending in hour_ends (pandas Timestamps or iso strings)."""
    from scipy.interpolate import LinearNDInterpolator
    from scipy.spatial import Delaunay
    D = load(storm, path); keys = [str(h) for h in D['hour_end']]; idx = {k: i for i, k in enumerate(keys)}
    pts = np.c_[D['lon'].ravel(), D['lat'].ravel()]; tri = Delaunay(pts)
    LA, LO = np.meshgrid(np.asarray(lat_c, float), np.asarray(lon_c, float), indexing='ij'); q = np.c_[LO.ravel(), LA.ravel()]
    out, miss = [], []
    for h in hour_ends:
        k = h if isinstance(h, str) else h.strftime('%Y-%m-%dT%H:%MZ')
        if k not in idx: out.append(np.zeros(LA.shape, np.float32)); miss.append(k); continue
        v = np.nan_to_num(D['rain'][idx[k]].astype(np.float64).ravel()); v[v < 0] = 0
        out.append(LinearNDInterpolator(tri, v, fill_value=0.0)(q).reshape(LA.shape).astype(np.float32))
    tot = np.stack(out).sum(0)
    log(f'Stage IV {storm}: {len(hour_ends)} hours, {len(miss)} not in the file, storm total {tot.mean():.0f} mm mean / {tot.max():.0f} mm max on the box')
    return out


def selftest():
    import tempfile
    lat = np.linspace(42.0, 42.5, 6)[:, None] * np.ones((1, 7)); lon = np.ones((6, 1)) * np.linspace(-72.0, -71.4, 7)[None, :]
    r = np.zeros((2, 6, 7), np.float32); r[0] = 2.0; r[1] = lon - lon.min()        # hour 1: uniform 2 mm; hour 2: linear in lon
    p = os.path.join(tempfile.mkdtemp(), 's.npz')
    np.savez(p, lat=lat, lon=lon, rain=r, hour_end=np.array(['2010-03-13T01:00Z', '2010-03-13T02:00Z']), missing=np.array([], dtype='<U17'))
    g = rain('x', [42.1, 42.2, 42.3], [-71.9, -71.7], ['2010-03-13T01:00Z', '2010-03-13T02:00Z', '2010-03-13T03:00Z'], log=lambda *a: None, path=p)
    assert np.allclose(g[0], 2.0), g[0]
    assert np.allclose(g[1][:, 0], 0.1, atol=1e-5) and np.allclose(g[1][:, 1], 0.3, atol=1e-5), g[1]
    assert np.allclose(g[2], 0.0)
    print('lf_stage4 selftest OK: uniform hour, linear field, hour missing from the file -> 0')


if __name__ == '__main__':
    if 'selftest' in sys.argv: selftest()
