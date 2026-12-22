"""MRMS_FALLBACK1 check (a) (docs/proto/live/MRMS_FALLBACK1.md): for each MRMS product the live feeds read, the same file time from AWS and from
NCEP's realtime directory must give the same District values (max abs diff < 0.1).  Also runs the rain / nowcast / flash feeds with AWS
forced off (MRMS_FORCE_FALLBACK=1) into a temp folder.  Reads only; writes docs/proto/live/mrms_fallback_check.json.
"""
import os, sys, json, tempfile, datetime as dt
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import live_feeds as L
L.OUT = tempfile.mkdtemp()     # feeds write their files here, not into the site
PRODS = ['RadarOnly_QPE_01H_00.00', 'RadarOnly_QPE_03H_00.00', 'MultiSensor_QPE_01H_Pass1_00.00', 'MultiSensor_QPE_03H_Pass1_00.00', 'PrecipRate_00.00',
         'FLASH_CREST_MAXUNITSTREAMFLOW_00.00', 'FLASH_QPE_FFG01H_00.00', 'FLASH_QPE_FFG03H_00.00', 'FLASH_QPE_FFG06H_00.00']


def main():
    now = L.utcnow(); since = now - dt.timedelta(hours=3); R = dict(made=L.iso(now), products={})
    try:
        import re
        idx = L.http_get(L.MRMS_NCEP + '/', timeout=60).text; R['ncep_dirs_flash'] = sorted(set(re.findall(r'href="([^"]*(?:FLASH|CREST|FFG)[^"]*)"', idx, re.I)))[:60]
        print('NCEP FLASH-like dirs:', R['ncep_dirs_flash'], flush=True)
    except Exception as e: R['ncep_dirs_flash'] = repr(e)[:200]
    for p in PRODS:
        r = {}
        try: A = dict(L.mrms_recent_aws(p, since, now)); r['aws_files'] = len(A)
        except Exception as e: A = {}; r['aws_error'] = repr(e)[:200]
        try: N = dict(L.mrms_recent_ncep(p, since, now)); r['ncep_files'] = len(N)
        except Exception as e: N = {}; r['ncep_error'] = repr(e)[:200]
        common = sorted(set(A) & set(N))
        if common:
            t = common[-1]; BIG = ((25.0, 50.0), (-125.0, -66.0))     # all of CONUS, so the comparison sees rain somewhere
            Va = L.mrms_box(A[t], *BIG)[0]; Vn = L.mrms_box(N[t], *BIG)[0]
            both = np.isfinite(Va) & np.isfinite(Vn)
            r.update(time=L.iso(t), ncep_url=N[t][:200], max_abs_diff=float(np.max(np.abs(Va[both] - Vn[both]))) if both.any() else None,
                     nan_mismatch=int(np.sum(np.isfinite(Va) != np.isfinite(Vn))), shape_equal=Va.shape == Vn.shape, max_value=float(np.nanmax(Va)) if np.isfinite(Va).any() else None)
            r['pass'] = bool(r['shape_equal'] and r['nan_mismatch'] == 0 and (r['max_abs_diff'] is None or r['max_abs_diff'] < 0.1))
        else: r['pass'] = False; r['note'] = 'no common file time'
        R['products'][p] = r; print(p, json.dumps(r)[:300], flush=True)
    os.environ['MRMS_FORCE_FALLBACK'] = '1'; L.MRMS_SRC.clear(); feeds = {}
    for name in ('rain', 'nowcast', 'flash'):
        try:
            out = L.FN[name](now) if name != 'nowcast' else L.FN[name](now)
            feeds[name] = dict(ok=True, errors=(out[0] or {}).get('errors') if isinstance(out[0], dict) else None)
        except Exception as e: feeds[name] = dict(ok=False, error=repr(e)[:300])
    R['forced_fallback_feeds'] = feeds; R['forced_fallback_sources'] = dict(L.MRMS_SRC)
    R['check_a_pass'] = all(v.get('pass') for v in R['products'].values()) and all(v.get('ok') for v in feeds.values()) and set(L.MRMS_SRC.values()) <= {'ncep'}
    os.makedirs('docs/proto/live', exist_ok=True); json.dump(R, open('docs/proto/live/mrms_fallback_check.json', 'w'), indent=1)
    print(json.dumps({k: v for k, v in R.items() if k != 'products'}, indent=1))


if __name__ == '__main__':
    main()
