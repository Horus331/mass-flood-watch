"""PRERAIN_PEAK1 (28 Dec PREREG Op note 67): closure depth with the snapshot peak taken from the rain onset on (PROTO_RC_PEAK=after_onset in
proto/prototype.py res_consistent_depth), on the kept open_base_v1 runs re-posted without a new solve (proto/turing/repost_plan.slurm,
plan open_base_v1_rcpeak).  Diagnosis and a guarded switch only: default off, no live change, no gain claimed.

    python proto/prerain_peak1.py selftest
    python proto/prerain_peak1.py eval      -> docs/proto/events_open/PRERAIN_PEAK1.json and .md (needs docs/proto/events_open/rcpeak_v1/)
Checks (fixed before reading): (a) ordinary storms (SMALL_RAIN1 storm table: box 90th-percentile rain 35 mm or less, peak hour 10 mm or less)
go from 10 deployed closures (depth 30 cm or more in segpd.json) to 1 or fewer; (b) no road's depth rises by more than 1 cm (cells whose
highest snapshot is after the onset are unchanged by construction, selftest); falls reported; (c) open-storm official 3 % rate
(proto/events_open_report.py, the scorer of RESULT_BASE) falls by less than 5 points against base_v1 (11/40 = 27.5 %); red-line rate and
flagged share beside.
"""
import glob, json, os, sys, tempfile
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EO = os.path.join(ROOT, 'docs', 'proto', 'events_open')


def selftest():
    sys.path.insert(0, os.path.join(ROOT, 'proto')); import prototype as PT
    d = tempfile.mkdtemp(); hours = np.arange(0, 6, 0.5); DC = np.zeros((len(hours), 1, 3), np.uint16)
    DC[1, 0, 0] = 60; DC[2, 0, 0] = 10            # cell 0: start-up pulse before the onset (2 h), drained
    DC[5:, 0, 1] = 50; DC[5, 0, 1] = 70           # cell 1: storm peak after the onset
    DC[:, 0, 2] = 20                              # cell 2: standing water
    np.savez(os.path.join(d, 'frames_cm.npz'), depth_cm=DC, hours=hours)
    np.savez(os.path.join(d, 'rainstats.npz'), hourly_mean=np.array([0, 0.5, 1, 5, 5, 1.]))
    np.save(os.path.join(d, 'hsnap.npy'), np.array([[0.65, 0.72, 0.2]], np.float32)); H = np.array([[0.66, 0.75, 0.2]], np.float32)
    env0 = {k: os.environ.get(k) for k in ('PROTO_RC_START_H', 'PROTO_RC_PEAK')}; os.environ['PROTO_RC_START_H'] = 'rain'
    try:
        os.environ['PROTO_RC_PEAK'] = 'all'; A, _ = PT.res_consistent_depth(H, d)
        os.environ['PROTO_RC_PEAK'] = 'after_onset'; B, info = PT.res_consistent_depth(H, d)
        os.environ.pop('PROTO_RC_PEAK'); C, _ = PT.res_consistent_depth(H, d)
    finally:
        for k, v in env0.items():
            if v is None: os.environ.pop(k, None)
            else: os.environ[k] = v
    assert abs(A[0, 0] - 0.66) < 1e-6 and B[0, 0] == 0.0, (A, B)          # the hole and its fix
    assert abs(A[0, 1] - B[0, 1]) < 1e-6 and A[0, 2] == B[0, 2] == 0.0      # after-onset peak and standing water unchanged
    assert np.array_equal(A, C) and info['cells_peak_before_onset'] == 1     # default off = old behaviour
    print('prerain_peak1 selftest ok')


def load(dest):
    out = {}
    for f in glob.glob(os.path.join(EO, dest, '*', 'segpd.json')):
        d = json.load(open(f)); out[d['storm']] = {s: dp for s, dp in zip(d['segment'], d['depth'])}
    return out


def evaluate():
    sys.path.insert(0, os.path.join(ROOT, 'proto')); import events_open_report as R
    sr = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'turing', 'small_rain1', 'small_rain1.json')))
    ordinary = {s['storm'] for s in sr['storms'] if s.get('ordinary')}
    A, B = load('base_v1'), load('rcpeak_v1'); both = sorted(set(A) & set(B))
    closed = lambda D, st: sum(1 for st_ in st for v in D[st_].values() if v >= 0.30)
    rises, falls = [], 0
    for st in both:
        for s in set(A[st]) | set(B[st]):
            a, b = A[st].get(s, 0.0), B[st].get(s, 0.0)
            if b > a + 0.01: rises.append((st, s, a, b))
            elif b < a - 0.01: falls += 1
    ra, rb = R.one('base_v1'), R.one('rcpeak_v1')
    out = dict(storms_both=len(both), ordinary_closed_before=closed(A, [s for s in both if s in ordinary]),
               ordinary_closed_after=closed(B, [s for s in both if s in ordinary]), closed_before=closed(A, both), closed_after=closed(B, both),
               rises_over_1cm=len(rises), rises_examples=rises[:10], falls_over_1cm=falls, report_base=ra, report_rcpeak=rb)
    json.dump(out, open(os.path.join(EO, 'PRERAIN_PEAK1.json'), 'w'), indent=1, default=str); print(json.dumps(out, default=str)[:3000])


if __name__ == '__main__':
    a = sys.argv[1:] or ['selftest']
    evaluate() if a[0] == 'eval' else selftest()
