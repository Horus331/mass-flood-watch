"""Rain check across finished runs of one storm (reporting only; 9 Dec 2026).

Several Turing jobs shared one $LF_WORK/q.grib2 while sampling MRMS hours, so a job could read another job's hour.  This reads each
run's rainstats.npz (hourly box-mean and box-max rain, mm, as w9 wrote it) and compares every run with the per-hour median of the runs
given.  Runs of the same box should agree to sampling noise (grid size changes the cell centres only).

    python proto/finegrid_raincheck.py --storm aug2023b --names fg_M1_5m_bi,fg_M1_2m_bi,fg_M1_1m_bi,... --out results/finegrid/M1_raincheck.json
    python proto/finegrid_raincheck.py --source nc ...   (runs still solving: hourly box mean of the solver's rain.nc, i.e. effective rain;
                                                          compare only runs with the same loss settings)
    python proto/finegrid_raincheck.py selftest
"""
import argparse, json, os, sys
import numpy as np

TOL_MM, TOL_REL = 0.2, 0.05     # an hour differs when |mean - median of runs| > max(0.2 mm, 5 % of the median)



def newest(W, storm, n, rel):
    """The run's file, newest first among the folders a run can live in: run_storm.slurm ($LF_WORK/run_<storm>_proto_<name>) and the plan
    jobs (run_plan_display / run_plan_gpu: $LF_WORK/<results_root>/work_<name>/runs/<storm>_proto_<name>).  A plan rerun writes the second,
    so the first may hold the old run (10 Dec 2026: the H2 rerun check read the 3 Dec files)."""
    import glob
    c = [os.path.join(W, f'run_{storm}_proto_{n}', rel)] + glob.glob(os.path.join(W, '*', f'work_{n}', 'runs', f'{storm}_proto_{n}', rel)) + \
        glob.glob(os.path.join(W, '*', f'work_{n}', f'run_{storm}_proto_{n}', rel))
    c = [x for x in c if os.path.exists(x)]
    return max(c, key=os.path.getmtime) if c else None

def compare(series):
    """series: {name: hourly box-mean array} (same length) -> per-run report against the per-hour median of all runs."""
    names = sorted(series); H = np.stack([np.asarray(series[n], float) for n in names]); med = np.median(H, axis=0)
    tol = np.maximum(TOL_MM, TOL_REL * med); out = {}
    for i, n in enumerate(names):
        d = H[i] - med; bad = np.nonzero(np.abs(d) > tol)[0]
        cum = np.cumsum(H[i]); onset = int(np.nonzero(cum >= 1.0)[0][0]) if (cum >= 1.0).any() else None
        out[n] = dict(total_mm=round(float(H[i].sum()), 2), median_total_mm=round(float(med.sum()), 2), onset_h_1mm=onset,
                      hours_differing=[int(k) for k in bad], max_abs_diff_mm=round(float(np.abs(d).max()), 3), agrees=len(bad) == 0)
    return dict(median_hourly_mm=[round(float(v), 3) for v in med], runs=out)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--storm', required=True); ap.add_argument('--names', required=True); ap.add_argument('--out', required=True); ap.add_argument('--source', default='stats', choices=['stats', 'nc'])
    a = ap.parse_args(); W = os.environ.get('LF_WORK', os.path.expanduser('~/scratch/lisflood'))
    series, info, missing = {}, {}, []
    for n in a.names.split(','):
        if a.source == 'nc':
            p = newest(W, a.storm, n, 'rain.nc')
            if not p: missing.append(n); continue
            import netCDF4
            f = netCDF4.Dataset(p); v = f.variables['rainfall_depth']; v.set_auto_mask(False)
            m = [float(np.where(v[k] < 0, 0, v[k]).mean()) for k in range(v.shape[0])]; f.close()
            series[n] = np.asarray(m); info[n] = dict(record_mean_mm=[round(x, 3) for x in m], mtime_utc=os.path.getmtime(p), path=p)
            continue
        p = newest(W, a.storm, n, os.path.join('out', 'rainstats.npz'))
        if not p: missing.append(n); continue
        R = np.load(p); series[n] = np.asarray(R['hourly_mean'], float)
        info[n] = dict(hourly_mean_mm=[round(float(v), 3) for v in R['hourly_mean']], hourly_max_mm=[round(float(v), 2) for v in R['hourly_max']],
                       mtime_utc=os.path.getmtime(p), path=p)
    rep = dict(storm=a.storm, source=a.source, tol=dict(mm=TOL_MM, rel=TOL_REL), missing=missing, note='reporting only; median = per-hour median of the runs listed (runs grouped by their number of hours)')
    groups = {}
    for n, v in series.items(): groups.setdefault(len(v), {})[n] = v
    rep['runs'], rep['median_hourly_mm'], alone = {}, {}, []
    for L_, g in sorted(groups.items()):
        if len(g) < 2: alone += list(g); continue
        c = compare(g); rep['runs'].update(c['runs']); rep['median_hourly_mm'][str(L_)] = c['median_hourly_mm']
    if alone: rep['not_compared'] = alone
    for n in info: rep.setdefault('runs', {}).setdefault(n, {}).update(info[n])
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True); json.dump(rep, open(a.out, 'w'), indent=1)
    print(json.dumps({k: (v.get('agrees'), v.get('total_mm'), v.get('onset_h_1mm'), v.get('hours_differing')) for k, v in rep.get('runs', {}).items()}, indent=1))


def selftest():
    base = np.array([0, 0, 0.5, 3, 10, 6, 1, 0], float)
    r = compare({'a': base, 'b': base + 0.01, 'c': np.r_[base[4:], base[:4]]})
    assert r['runs']['a']['agrees'] and r['runs']['b']['agrees'] and not r['runs']['c']['agrees'], r
    assert r['runs']['a']['onset_h_1mm'] == 3 and r['runs']['c']['onset_h_1mm'] == 0, r
    print('selftest ok')


if __name__ == '__main__':
    selftest() if sys.argv[1:] == ['selftest'] else main()
