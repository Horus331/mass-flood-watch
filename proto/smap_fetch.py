"""SMAP Level-4 soil moisture (SPL4SMGP, 9 km, 3-hourly) around District 3 for the 9 District storms. Data only (work board card earthdata,
Mo 10 Dec 2026): no model reads it; any use needs a pre-registered test (P4 or the band), never live without Mo's yes.

    EARTHDATA_TOKEN=... python proto/smap_fetch.py check                 # one authenticated request; prints the HTTP status only
    EARTHDATA_TOKEN=... python proto/smap_fetch.py fetch [--storms a,b]   # -> docs/proto/obs/smap/<storm>.json (+ SUMMARY.json)

Per storm: the 3-hour granule starting nearest 12:00 UTC on each of the 3 days before the storm start and on the start day,
plus the granule holding the storm start. Kept: surface (0-5 cm) and root-zone (0-100 cm) volumetric soil moisture (m3/m3) on the
9 km cells whose centres lie in the District 3 box (lon -72.37..-71.43, lat 41.95..42.77), with the box mean, and the product version.
The token is read from the environment and never printed.
"""
import os, io, sys, json, argparse, datetime as dt
import numpy as np, requests

CMR = 'https://cmr.earthdata.nasa.gov/search/granules.json'
SHORT = 'SPL4SMGP'
BBOX = (-72.37, 41.95, -71.43, 42.77)
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = os.path.join(ROOT, 'docs', 'proto', 'obs', 'smap')
STORMS = {'sep2023': '2023-09-11T16:00Z', 'aug2021': '2021-08-19T09:00Z', 'aug2023b': '2023-08-18T05:00Z', 'jul2021': '2021-07-09T08:00Z',
          'sep2021': '2021-09-01T18:00Z', 'sep2022': '2022-09-05T06:00Z', 'jul2023': '2023-07-14T08:00Z', 'aug2023': '2023-08-08T07:00Z',
          'aug2026': '2026-08-03T04:00Z'}     # proto/gauge_rain.py


class AuthSession(requests.Session):
    def rebuild_auth(self, prep, resp):          # keep the token only on NASA hosts across redirects
        h = requests.utils.urlparse(prep.url).hostname or ''
        if not (h.endswith('nasa.gov') or h.endswith('earthdata.nasa.gov')): prep.headers.pop('Authorization', None)


def session():
    tok = os.environ.get('EARTHDATA_TOKEN', '').strip()
    if not tok: sys.exit('EARTHDATA_TOKEN not set')
    S = AuthSession(); S.headers['Authorization'] = 'Bearer ' + tok; return S


def granule(t):
    """(time_start, https url, version) of the SPL4SMGP granule covering time t (UTC), newest version first; None if none."""
    a = (t - dt.timedelta(minutes=89)).strftime('%Y-%m-%dT%H:%M:%SZ'); b = (t + dt.timedelta(minutes=89)).strftime('%Y-%m-%dT%H:%M:%SZ')
    r = requests.get(CMR, params=dict(short_name=SHORT, temporal=f'{a},{b}', page_size=50, sort_key='-revision_date'), timeout=60)
    r.raise_for_status(); out = []
    for e in r.json()['feed']['entry']:
        L = [l['href'] for l in e.get('links', []) if l['href'].startswith('https') and l['href'].endswith('.h5') and 'opendap' not in l['href']]
        if L: out.append((e['time_start'], L[0], e.get('title', '')))
    if not out: return None
    ts = lambda x: dt.datetime.strptime(x[0][:19], '%Y-%m-%dT%H:%M:%S')
    best = min(abs((ts(x) - t).total_seconds()) for x in out)          # the 3-hour granule whose start is nearest t
    out = [x for x in out if abs((ts(x) - t).total_seconds()) == best]
    out.sort(key=lambda x: x[2], reverse=True)       # titles carry the version (e.g. ..._Vv8012_001.h5): newest first
    return out[0]


def read_box(blob):
    import h5py
    with h5py.File(io.BytesIO(blob), 'r') as f:
        lat = f['cell_lat'][:]; lon = f['cell_lon'][:]
        m = (lon >= BBOX[0]) & (lon <= BBOX[2]) & (lat >= BBOX[1]) & (lat <= BBOX[3])
        r, c = np.nonzero(m); r0, r1, c0, c1 = r.min(), r.max() + 1, c.min(), c.max() + 1
        g = f['Geophysical_Data']
        sm = {k: g[k][r0:r1, c0:c1].astype(np.float32) for k in ('sm_surface', 'sm_rootzone')}
        mm = m[r0:r1, c0:c1]
    for k, v in sm.items(): v[(v < 0) | (v > 1)] = np.nan; v[~mm] = np.nan
    return sm, lat[r0:r1, c0:c1], lon[r0:r1, c0:c1]


def fetch_one(S, t):
    G = granule(t)
    if G is None: return dict(time=t.isoformat(), status='no granule')
    for tries in range(4):
        try:
            r = S.get(G[1], timeout=300)
            if r.status_code == 200 and r.content[:4] == b'\x89HDF': break
        except requests.RequestException: pass
    else: return dict(time=t.isoformat(), granule=G[2], status=f'download failed (HTTP {getattr(r, "status_code", "?")})')
    sm, la, lo = read_box(r.content)
    return dict(time=t.isoformat(), granule=G[2], granule_start=G[0], status='ok', cells=int(np.isfinite(sm['sm_surface']).sum()),
                surface_mean=round(float(np.nanmean(sm['sm_surface'])), 4), rootzone_mean=round(float(np.nanmean(sm['sm_rootzone'])), 4),
                surface=np.round(sm['sm_surface'], 4).tolist(), rootzone=np.round(sm['sm_rootzone'], 4).tolist(),
                lat=np.round(la, 4).tolist(), lon=np.round(lo, 4).tolist())


def check():
    S = session(); G = granule(dt.datetime(2023, 9, 11, 12))
    if G is None: sys.exit('CMR found no SPL4SMGP granule for 11 Sep 2023')
    r = S.get(G[1], timeout=120, stream=True); first = next(r.iter_content(8), b''); r.close()
    print('granule', G[2]); print('HTTP status', r.status_code, '| HDF5 file:', first[:4] == b'\x89HDF')
    if r.status_code != 200 or first[:4] != b'\x89HDF': sys.exit(1)


def fetch(storms):
    S = session(); os.makedirs(OUT, exist_ok=True); summ = {}
    for s in storms:
        t0 = dt.datetime.strptime(STORMS[s], '%Y-%m-%dT%H:%MZ')
        times = [dt.datetime(t0.year, t0.month, t0.day, 12) - dt.timedelta(days=d) for d in (3, 2, 1, 0)]
        times.append(t0)
        rec = [fetch_one(S, t) for t in sorted(set(times))]
        json.dump(dict(storm=s, storm_start_utc=STORMS[s], product=SHORT, bbox_lonlat=BBOX, records=rec,
                       note='data only; not read by the model (work board card earthdata)'), open(os.path.join(OUT, f'{s}.json'), 'w'))
        summ[s] = [{k: x.get(k) for k in ('time', 'status', 'cells', 'surface_mean', 'rootzone_mean', 'granule')} for x in rec]
        print(s, [(x['time'][:13], x.get('surface_mean'), x.get('rootzone_mean'), x['status']) for x in rec], flush=True)
    json.dump(summ, open(os.path.join(OUT, 'SUMMARY.json'), 'w'), indent=1)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['check', 'fetch']); ap.add_argument('--storms', default=','.join(STORMS))
    a = ap.parse_args()
    check() if a.cmd == 'check' else fetch([s for s in a.storms.split(',') if s in STORMS])
