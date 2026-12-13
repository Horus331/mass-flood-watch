"""No-rain-onset check (docs/proto/prospective/CHANGE_2026-12-13.md): for stored District forecast members, the hour the District-mean rain
reaches the onset, and the k-of-n closures with the old onset rule (0 when never reached) and the new one (last frame).  Reads only.

    python proto/noonset_check.py turing noonset_2026121300 [...]     # Turing: $LF_WORK/fcd3_forecast_d3_<cycle>/m*/proto -> results/<name>/noonset.json
"""
import glob, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import forecast as FC
import forecast_kofn as FK


def old_onset(rain, fh, hours=None):
    c = np.cumsum([v or 0 for v in rain]); k = np.nonzero(c >= FC.RAIN_ONSET_MM)[0]
    if not len(k): return 0
    if hours: return next((i for i, h in enumerate(hours) if h >= float(k[0]) - 1e-6), len(hours) - 1)
    return int(round(float(k[0]) / fh)) if fh else 0


def new_onset(rain, fh, hours=None):
    """The new rule (proto/forecast.py onset_frame from 13 Dec 2026), copied here so the check runs whichever forecast.py is on main."""
    c = np.cumsum([v or 0 for v in rain]); k = np.nonzero(c >= FC.RAIN_ONSET_MM)[0]
    if not len(k):
        if not any(v is not None for v in rain): return 0
        if hours: return len(hours) - 1
        return int(round(len(rain) / fh)) if fh else 10 ** 6
    return old_onset(rain, fh, hours)


def member(pdir):
    S = json.load(open(os.path.join(pdir, 'summary.json')))
    rain = S.get('rain_hourly_mean_mm') or []; c = np.cumsum([v or 0 for v in rain]); k = np.nonzero(c >= FC.RAIN_ONSET_MM)[0]
    real = FC.onset_frame
    try:
        FC.onset_frame = new_onset; new = sorted(s['segment'] for s in FK.closures(pdir))
        FC.onset_frame = old_onset; old = sorted(s['segment'] for s in FK.closures(pdir))
    finally: FC.onset_frame = real
    return dict(run=pdir, onset_hour=int(k[0]) if len(k) else None, rain_total_mean_mm=round(float(c[-1]), 2) if len(c) else None,
                hours=len(rain), closures_old=old, closures_new=new, same=old == new)


def turing(names):
    W = os.environ.get('LF_WORK') or os.path.expanduser('~/scratch/lisflood')
    for name in names:
        tag = name.split('_')[-1]; R = {}
        for pdir in sorted(glob.glob(os.path.join(W, f'fcd3_forecast_d3_{tag}', 'm*', 'proto'))):
            try: R[pdir.split(os.sep)[-2]] = member(pdir)
            except Exception as e: R[pdir.split(os.sep)[-2]] = dict(run=pdir, error=repr(e)[:300])
        ok = [r for r in R.values() if 'error' not in r]
        kof = lambda key: {s: sum(s in r[key] for r in ok) for s in sorted({s for r in ok for s in r[key]})}
        out = dict(cycle=tag, members=R, likely_old=sorted(s for s, n in kof('closures_old').items() if n >= 2),
                   likely_new=sorted(s for s, n in kof('closures_new').items() if n >= 2),
                   onset_members_unchanged=all(r['same'] for r in ok if r['onset_hour'] is not None))
        os.makedirs(os.path.join('results', name), exist_ok=True)
        json.dump(out, open(os.path.join('results', name, 'noonset.json'), 'w'), indent=1)
        print(name, len(R), 'members; likely old', len(out['likely_old']), 'new', len(out['likely_new']), 'onset members unchanged', out['onset_members_unchanged'])


if __name__ == '__main__':
    if sys.argv[1] == 'turing': turing(sys.argv[2:])
