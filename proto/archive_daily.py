"""Daily archive of District 3 forecast data that the providers delete after a few days (replaces the Colab 'daily saver' that needed
Google Drive). Runs on GitHub Actions (.github/workflows/archive_daily.yml); the Hugging Face dataset is the archive and the state, so a
re-run only adds what is missing.
  ecmwf  ECMWF open data, IFS and AIFS precipitation forecasts (0.25 deg), the two latest 00Z/12Z cycles, cropped to New England
         -> archive/ecmwf/<model>_<YYYYMMDDHH>_tp_NE.nc ; plus the IFS ensemble heavy-rain probabilities -> archive/ecmwf/ifs_ep_<..>.grib2
  nwm    National Water Model short-range streamflow (f001-f018) at the culvert crossings' reaches (docs/proto/live/crossing_comids.json),
         every 00Z/06Z/12Z/18Z cycle of the last 3 days (AWS, else NOAA's Google Cloud copy) -> archive/nwm/<YYYYMMDD>_t<HH>z_short_range_crossings.csv.gz
  nwm_mr NWM medium-range blend streamflow (every 3 h to +240 h) at the same reaches, 00Z cycle of the last 2 days
         -> archive/nwm_mr/<YYYYMMDD>_t00z_medium_range_blend_crossings.csv.gz (for the days-ahead river heads-up test; not in the health counts yet)
  backfill --since YYYY-MM-DD   the same for older days, as far as the providers still hold them (resumable, time budget)
  health   per-day coverage in the dataset -> docs/proto/live/archive_health.json (plan and checks: docs/proto/live/ARCHIVE_HEALTH.md)
The MassDOT roadway-events log (events_log.yml) and REFS / SPoRT-LIS (archive_feeds.yml) already run on GitHub; the REFS check of the old
saver is covered there.
"""
import argparse, datetime as dt, gzip, io, json, os, sys, tempfile, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from archive_feeds import log, hf_ls, hf_put, hf, REPO   # same dataset and helpers as the other archive
import live_feeds as LF

NE = dict(lat=(43.5, 41.0), lon=(-74.0, -69.5))
CYCLES = (0, 6, 12, 18)
MODELS = (('ifs', list(range(0, 75, 3))), ('aifs-single', list(range(0, 78, 6))))
NWM_GCS = 'https://storage.googleapis.com/national-water-model'
START = dt.date(2026, 10, 30)      # health counts from here: the GitHub archive began 2 Nov; 30 Oct - 1 Nov is the gap after the Colab saver (13-16, 20-21, 28-29 Oct on Drive)
HEALTH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'docs', 'proto', 'live', 'archive_health.json')


def utcnow():
    return dt.datetime.now(dt.timezone.utc).replace(tzinfo=None)


def cycles(since, until):
    """00/06/12/18Z cycle times from the start of day `since` to `until` (datetime), oldest first."""
    t = dt.datetime.combine(since, dt.time()); out = []
    while t <= until:
        out.append(t); t += dt.timedelta(hours=6)
    return out


def hf_names(path):
    """File names directly under path; raises when the listing fails (unlike hf_ls), so a failed listing is never read as 'missing'."""
    return {os.path.basename(e.path) for e in hf().list_repo_tree(REPO, path_in_repo=path, repo_type='dataset')}


def ecmwf(dry=False, since=None, budget_s=1800):
    """Every IFS / AIFS cycle from `since` (default: 4 days back) that is not in the dataset yet. C2 checks before upload."""
    from ecmwf.opendata import Client
    import xarray as xr
    have = hf_names('archive/ecmwf'); t_end = time.time() + budget_s
    since = since or (utcnow() - dt.timedelta(days=4)).date(); now = utcnow()
    put, msgs, fails = {}, [], []
    tmpd = tempfile.mkdtemp()
    for model, steps in MODELS:
        c = Client(source='aws', model=model)
        for d0 in cycles(since, now - dt.timedelta(hours=8)):
            name = f'{model}_{d0:%Y%m%d%H}_tp_NE.nc'
            if name in have: continue
            if time.time() > t_end: log('time budget reached'); break
            g = os.path.join(tmpd, f'{model}_{d0:%Y%m%d%H}.grib2')
            try:
                c.retrieve(date=d0.strftime('%Y%m%d'), time=d0.hour, type='fc', step=steps, param='tp', target=g)
                ds = xr.open_dataset(g, engine='cfgrib').sel(latitude=slice(*NE['lat']), longitude=slice(*NE['lon']))
                tp = ds['tp'].values; ns = ds.sizes.get('step', 1)                                      # C2
                if ns < 10 or tp.size == 0 or float(np.nanmin(tp)) < -1e-6 or not np.isfinite(tp).any():
                    raise ValueError(f'C2 failed: steps {ns}, size {tp.size}, min {np.nanmin(tp) if tp.size else None}')
                out = os.path.join(tmpd, name); ds.to_netcdf(out); os.remove(g)
                put[f'archive/ecmwf/{name}'] = out; msgs.append(name); log('saved', name, f'{os.path.getsize(out) / 1e6:.2f} MB, {ns} steps')
            except Exception as e:
                fails.append(name); log(f'{name}: {repr(e)[:200]}')
            if len(put) >= 12: hf_put(put, 'ECMWF open data: ' + ', '.join(msgs), dry=dry); put, msgs = {}, []
    try:   # ensemble heavy-rain probabilities (10/25/50 mm in 24 h), latest cycle only, when offered
        c = Client(source='aws', model='ifs'); d0 = c.latest(type='ep', step='0-24', param='tpg25')
        name = f'ifs_ep_{d0:%Y%m%d%H}.grib2'
        if name not in have:
            g = os.path.join(tmpd, name)
            c.retrieve(date=d0.strftime('%Y%m%d'), time=d0.hour, type='ep', step=['0-24', '24-48'], param=['tpg10', 'tpg25', 'tpg50'], target=g)
            put[f'archive/ecmwf/{name}'] = g; msgs.append(name); log('saved', name)
    except Exception as e: log(f'ECMWF probabilities skipped: {repr(e)[:150]}')
    hf_put(put, 'ECMWF open data: ' + ', '.join(msgs), dry=dry)
    return len(msgs), fails


def nwm_keys(c):
    """(base url, 18 keys) for a short-range cycle: AWS first, NOAA's Google Cloud copy when AWS no longer has it."""
    pre = f'nwm.{c:%Y%m%d}/short_range/nwm.t{c.hour:02d}z.short_range.channel_rt.f'
    K = sorted(k for k in LF.s3_list(LF.NWM_S3, pre) if k.endswith('.conus.nc'))[:18]
    if len(K) == 18: return LF.NWM_S3, K
    K = [f'{pre}{h:03d}.conus.nc' for h in range(1, 19)]
    r = LF.http_get(f'{NWM_GCS}/{K[0]}', timeout=60, tries=2, ok404=True)
    if r is not None and getattr(r, 'status_code', 200) == 200 and len(r.content) > 1000: return NWM_GCS, K
    return None, []


def nwm_comids():
    M = json.load(open(LF.COMID_MAP))['map']
    return np.array(sorted({int(v['comid']) if isinstance(v, dict) else int(v) for v in M.values() if (v.get('comid') if isinstance(v, dict) else v)}), np.int64)


def nwm(dry=False, since=None, budget_s=2400):
    comids = nwm_comids()
    have = hf_names('archive/nwm'); now = utcnow(); t_end = time.time() + budget_s
    since = since or (now - dt.timedelta(days=3)).date()
    put, msgs, fails, gcs_checked = {}, [], [], False
    for c in cycles(since, now - dt.timedelta(hours=3)):
        name = f'{c:%Y%m%d}_t{c.hour:02d}z_short_range_crossings.csv.gz'
        if name in have: continue
        if time.time() > t_end: log('time budget reached'); break
        base, K = nwm_keys(c)
        if not K: fails.append(name); log(f'{name}: on neither AWS nor Google Cloud'); continue
        if base == NWM_GCS and not gcs_checked: gcs_checked = c4_gcs_equals_aws(comids)
        if base == NWM_GCS and gcs_checked is not True: fails.append(name); log(f'{name}: C4 not passed, Google Cloud copy not used'); continue
        cols, rows = [], []
        try:
            for k in K:
                raw = LF.http_get(f'{base}/{k}', timeout=180, tries=3).content
                tv, v, _ = LF.nwm_read(raw, comids); cols.append(tv.strftime('%Y-%m-%dT%H:%MZ')); rows.append(v)
            Q = np.array(rows).T   # reaches x hours
            fin = np.isfinite(Q)                                                                    # C3
            if Q.shape != (len(comids), 18) or fin.mean() < 0.95 or (Q[fin] < 0).any():
                raise ValueError(f'C3 failed: shape {Q.shape}, finite {fin.mean():.3f}, min {np.nanmin(Q):.3f}')
        except Exception as e: fails.append(name); log(f'{name}: {repr(e)[:200]}'); continue
        buf = io.StringIO(); buf.write('feature_id,' + ','.join(cols) + '\n')
        for fid, r in zip(comids, Q): buf.write(f'{fid},' + ','.join('' if np.isnan(x) else f'{x:.3f}' for x in r) + '\n')
        put[f'archive/nwm/{name}'] = gzip.compress(buf.getvalue().encode()); msgs.append(name)
        log('saved', name, len(comids), 'reaches', 'from Google Cloud' if base == NWM_GCS else 'from AWS')
        if len(put) >= 12: hf_put(put, 'NWM short range at the crossings: ' + ', '.join(msgs), dry=dry); put, msgs = {}, []
    hf_put(put, 'NWM short range at the crossings: ' + ', '.join(msgs), dry=dry)
    return len(msgs), fails


def nwm_mr(dry=False, since=None, budget_s=1800, cycles_=(0,), step=3, fmax=240):
    """NWM medium-range blend (NBM-forced) streamflow at the crossings' reaches, every 3 h to +240 h, of each day's 00Z cycle in the last
    2 days -> archive/nwm_mr/<YYYYMMDD>_t00z_medium_range_blend_crossings.csv.gz. Recorded to test a days-ahead river heads-up
    (docs/proto/forecast/OUTLOOK.md, 'NWM medium range') before anything is shown on the site."""
    comids = nwm_comids()
    try: have = set(hf_names('archive/nwm_mr'))
    except Exception: have = set()                     # a new folder: nothing there yet
    now = utcnow(); t_end = time.time() + budget_s; since = since or (now - dt.timedelta(days=2)).date()
    put, msgs, fails = {}, [], []
    for c in [c for c in cycles(since, now - dt.timedelta(hours=8)) if c.hour in cycles_]:
        name = f'{c:%Y%m%d}_t{c.hour:02d}z_medium_range_blend_crossings.csv.gz'
        if name in have: continue
        if time.time() > t_end: log('time budget reached'); break
        pre = f'nwm.{c:%Y%m%d}/medium_range_blend/nwm.t{c.hour:02d}z.medium_range_blend.channel_rt.f'
        want = {f'{pre}{h:03d}.conus.nc' for h in range(step, fmax + 1, step)}
        K = sorted(k for k in LF.s3_list(LF.NWM_S3, pre) if k in want)
        if len(K) < len(want): fails.append(name); log(f'{name}: {len(K)} of {len(want)} files on AWS'); continue
        cols, rows = [], []
        try:
            for k in K:
                if time.time() > t_end + 600: raise TimeoutError('time budget')
                tv, v, _ = LF.nwm_read(LF.http_get(f'{LF.NWM_S3}/{k}', timeout=180, tries=3).content, comids)
                cols.append(tv.strftime('%Y-%m-%dT%H:%MZ')); rows.append(v)
            Q = np.array(rows).T; fin = np.isfinite(Q)
            if Q.shape != (len(comids), len(want)) or fin.mean() < 0.95 or (Q[fin] < 0).any():
                raise ValueError(f'C3 failed: shape {Q.shape}, finite {fin.mean():.3f}')
        except Exception as e: fails.append(name); log(f'{name}: {repr(e)[:200]}'); continue
        buf = io.StringIO(); buf.write('feature_id,' + ','.join(cols) + '\n')
        for fid, r in zip(comids, Q): buf.write(f'{fid},' + ','.join('' if np.isnan(x) else f'{x:.3f}' for x in r) + '\n')
        put[f'archive/nwm_mr/{name}'] = gzip.compress(buf.getvalue().encode()); msgs.append(name)
        log('saved', name, len(comids), 'reaches x', len(K), 'times')
    hf_put(put, 'NWM medium range (blend) at the crossings: ' + ', '.join(msgs), dry=dry)
    return len(msgs), fails


def c4_gcs_equals_aws(comids):
    """C4: one recent cycle read from both copies must give identical flows at the crossings' reaches."""
    try:
        c = (utcnow() - dt.timedelta(hours=8)).replace(minute=0, second=0, microsecond=0); c = c.replace(hour=c.hour - c.hour % 6)
        k = f'nwm.{c:%Y%m%d}/short_range/nwm.t{c.hour:02d}z.short_range.channel_rt.f001.conus.nc'
        a = LF.nwm_read(LF.http_get(f'{LF.NWM_S3}/{k}', timeout=180).content, comids)[1]
        g = LF.nwm_read(LF.http_get(f'{NWM_GCS}/{k}', timeout=180).content, comids)[1]
        d = float(np.nanmax(np.abs(a - g))); ok = d == 0 and np.isfinite(a).sum() == np.isfinite(g).sum()
        log(f'C4 Google Cloud vs AWS, {k}: max abs diff {d}, {"pass" if ok else "FAIL"}'); return ok
    except Exception as e:
        log(f'C4 could not run: {repr(e)[:200]}'); return False


PENDING_H = 10   # autopilot 14 Dec 02:44Z: a cycle younger than this is pending, not missing


def health(fails=None):
    """Per-day coverage since START -> docs/proto/live/archive_health.json; GitHub warning when yesterday is incomplete."""
    now = utcnow(); today = now.date(); out = dict(made=now.strftime('%Y-%m-%dT%H:%MZ'), made_by='proto/archive_daily.py health',
        dataset=REPO, plan='docs/proto/live/ARCHIVE_HEALTH.md', expected_per_day=dict(ecmwf=len(MODELS) * len(CYCLES), nwm=len(CYCLES)),
        earlier='Colab saver on Google Drive (flood_atlas_d3/archive): 13-16, 20-21, 28-29 Oct 2026; nothing for 30 Oct - 1 Nov')
    try:
        E = hf_names('archive/ecmwf'); N = hf_names('archive/nwm')
    except Exception as e:
        out['error'] = 'dataset listing failed: ' + repr(e)[:200]; print(f'::error title=archive health::{out["error"]}')
        json.dump(out, open(HEALTH, 'w'), indent=1); return out
    days, missing, pending = [], [], []
    d = START
    while d < today:
        want_e = [f'{m}_{d:%Y%m%d}{h:02d}_tp_NE.nc' for m, _ in MODELS for h in CYCLES]
        want_n = [f'{d:%Y%m%d}_t{h:02d}z_short_range_crossings.csv.gz' for h in CYCLES]
        me = [x for x in want_e if x not in E]; mn = [x for x in want_n if x not in N]
        days.append(dict(day=d.isoformat(), ecmwf=len(want_e) - len(me), nwm=len(want_n) - len(mn)))
        if (today - d).days <= 14:
            for x in me + mn:   # a cycle issued less than PENDING_H ago may not be published yet: pending, not missing
                h = int(x.split('_t')[1][:2]) if x.endswith('.csv.gz') else int(x.split('_')[-3][-2:])
                age = (now.replace(tzinfo=None) - dt.datetime(d.year, d.month, d.day, h)).total_seconds() / 3600
                (pending if age < PENDING_H else missing).append(x)
        d += dt.timedelta(days=1)
    y = days[-1] if days else None
    out.update(days=days, missing_last_14_days=missing, pending=pending, pending_rule=f'cycles issued less than {PENDING_H} h ago',
               failed_this_run=fails or [],
               full_days=sum(1 for x in days if x['ecmwf'] == out['expected_per_day']['ecmwf'] and x['nwm'] == out['expected_per_day']['nwm']),
               n_days=len(days), yesterday=y, yesterday_complete=bool(y and y['ecmwf'] == out['expected_per_day']['ecmwf'] and y['nwm'] == out['expected_per_day']['nwm']),
               files=dict(ecmwf=len([x for x in E if x.endswith('_tp_NE.nc')]), nwm=len(N)))
    json.dump(out, open(HEALTH, 'w'), indent=1)
    log(f"health: {out['full_days']}/{out['n_days']} full days since {START}; yesterday {y}; missing in last 14 days: {len(missing)}")
    if not out['yesterday_complete'] and missing:
        print(f"::warning title=archive health::yesterday incomplete: {y}; missing (14 d): {len(missing)}; pending: {len(pending)}")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); ap.add_argument('what', choices=['ecmwf', 'nwm', 'nwm_mr', 'all', 'backfill', 'health'])
    ap.add_argument('--dry', action='store_true'); ap.add_argument('--since', default='', help='backfill: first day YYYY-MM-DD')
    ap.add_argument('--budget-min', type=float, default=70.0); a = ap.parse_args()
    since = dt.date.fromisoformat(a.since) if a.since else None
    n, fails = 0, []
    if a.what == 'backfill' and not since: ap.error('backfill needs --since')
    if a.what in ('ecmwf', 'all', 'backfill'):
        k, f = ecmwf(a.dry, since, budget_s=60 * a.budget_min * 0.35); n += k; fails += f
    if a.what in ('nwm', 'all', 'backfill'):
        k, f = nwm(a.dry, since, budget_s=60 * a.budget_min * 0.55); n += k; fails += f
    if a.what in ('nwm_mr', 'all'):
        try: k, f = nwm_mr(a.dry, budget_s=60 * a.budget_min * 0.3); n += k; log('nwm medium range: added', k, 'failed', f)   # not counted in health yet
        except Exception as e: log('nwm medium range failed:', repr(e)[:200])
    log('files added:', n, 'failed:', len(fails))
    health(fails)


if __name__ == '__main__':
    main()
