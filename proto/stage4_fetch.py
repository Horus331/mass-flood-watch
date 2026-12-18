"""Fetch NCEP Stage IV hourly rain (IEM archive) for the storms in docs/proto/obs/catalog_hist.json, crop it to District 3, and save
data/rain/stage4_<storm>.npz for sim/colab/lf_stage4.py (docs/proto/depth/PREREG_HWM2010.md). Run on GitHub Actions.

    python proto/stage4_fetch.py [storm ...]
"""
import datetime as dt, gzip, io, json, os, re, subprocess, sys, tempfile, time
import numpy as np, requests
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASES = ['https://mesonet.agron.iastate.edu/archive/data/{:%Y/%m/%d}/stage4/', 'https://mtarchive.geol.iastate.edu/{:%Y/%m/%d}/stage4/']
BASE = BASES[0]
GUESS = ['.gz', '.Z', '', '.grb2', '.grib', '.grb']
CROP = (41.85, 42.75, -72.35, -71.05)     # lat min/max, lon min/max: District 3 with a margin
H = {'User-Agent': 'mass-flood-watch research script'}


def listing(day):
    """-> (base, names): the first archive whose day folder lists Stage IV 1-h files; else (None, []) and the fetch guesses names."""
    for b in BASES:
        try:
            r = requests.get(b.format(day), headers=H, timeout=60)
            if r.status_code != 200: print('  ', b.format(day), r.status_code); continue
            n = sorted(set(re.findall(r'href="(?:[^"]*/)?(ST4\.\d{10}\.01h[^"]*)"', r.text)))
            if n: return b, n
            print('  ', b.format(day), 'no 01h files listed; sample:', re.findall(r'href="([^"]+)"', r.text)[:8])
        except Exception as ex: print('  ', b.format(day), repr(ex)[:100])
    return None, []


def decode(raw, name):
    import pygrib
    if name.endswith('.gz'): raw = gzip.decompress(raw)
    elif name.endswith('.Z'):
        raw = subprocess.run(['gzip', '-dc'], input=raw, capture_output=True, check=True).stdout
    with tempfile.NamedTemporaryFile(suffix='.grb', delete=False) as f: f.write(raw); p = f.name
    g = pygrib.open(p); m = g[1]; la, lo = m.latlons(); v = np.ma.filled(m.values.astype(np.float32), np.nan); g.close(); os.remove(p)
    lo = np.where(lo > 180, lo - 360, lo)
    return la, lo, v


def fetch(e):
    t0 = dt.datetime.strptime(e['t0'], '%Y-%m-%dT%H:%MZ'); ends = [t0 + dt.timedelta(hours=h + 1) for h in range(int(e['hours']))]
    L = {}; rain = []; keys = []; miss = []; box = None; LA = LO = None
    for t in ends:
        day = t.date()
        if day not in L: L[day] = listing(day)
        base, lst = L[day]; want = f'ST4.{t:%Y%m%d%H}.01h'
        names = [(base, n) for n in lst if n.startswith(want)] or [(b_, want + g) for b_ in BASES for g in GUESS]
        v = None
        for b_, n in names:
            a = None
            for k in range(2 if lst else 1):
                try:
                    r = requests.get(b_.format(day) + n, headers=H, timeout=120)
                    if r.status_code == 404: break
                    r.raise_for_status()
                    la, lo, a = decode(r.content, n); break
                except Exception as ex: print('  ', n, repr(ex)[:100]); a = None; time.sleep(2)
            if a is None: continue
            if box is None:
                ok = (la >= CROP[0]) & (la <= CROP[1]) & (lo >= CROP[2]) & (lo <= CROP[3]); ii, jj = np.nonzero(ok)
                box = (ii.min(), ii.max() + 1, jj.min(), jj.max() + 1); LA, LO = la[box[0]:box[1], box[2]:box[3]], lo[box[0]:box[1], box[2]:box[3]]
            v = a[box[0]:box[1], box[2]:box[3]]; break
        k = f'{t:%Y-%m-%dT%H:%M}Z'; keys.append(k)
        if v is None: miss.append(k); rain.append(None)
        else: rain.append(v)
    if LA is None: raise SystemExit(f"{e['id']}: no Stage IV hour could be read")
    R = np.stack([np.zeros(LA.shape, np.float32) if v is None else np.nan_to_num(v) for v in rain]).astype(np.float32); R[R < 0] = 0
    os.makedirs(os.path.join(ROOT, 'data', 'rain'), exist_ok=True)
    np.savez_compressed(os.path.join(ROOT, 'data', 'rain', f"stage4_{e['id']}.npz"), lat=LA.astype(np.float32), lon=LO.astype(np.float32),
                        rain=R, hour_end=np.array(keys), missing=np.array(miss, dtype='<U17'))
    tot = R.sum(0)
    return dict(hours=len(keys), missing=len(miss), shape=list(LA.shape), total_mm_mean=round(float(tot.mean()), 1), total_mm_max=round(float(tot.max()), 1),
                wettest_hour=keys[int(R.mean((1, 2)).argmax())])


def main():
    C = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'obs', 'catalog_hist.json')))['events']
    only = sys.argv[1:]; log = {}
    for e in C:
        if only and e['id'] not in only: continue
        log[e['id']] = fetch(e); print(e['id'], log[e['id']])
    json.dump(dict(source=BASE.format(dt.date(2010, 3, 13)).replace('2010/03/13', 'YYYY/MM/DD'), fetched=dt.datetime.utcnow().strftime('%Y-%m-%dT%H:%MZ'), storms=log),
              open(os.path.join(ROOT, 'data', 'rain', 'stage4_fetch_log.json'), 'w'), indent=1)


if __name__ == '__main__':
    main()
