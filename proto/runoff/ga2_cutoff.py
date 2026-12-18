"""Green-Ampt soak-in, second step GA2 (docs/proto/runoff/PREREG_GA2.md): the Turing half.  No new runs.

For every Green-Ampt run of the GA1 plan (proto/turing/plans/ga_v1.json, arm 'ga') this
  1. reads the per-segment closure chance p_close of the run's box (the same universe score_v2 counts) and writes it, sparse, to segp.json
     beside the run's score_v2.json,
  2. sets the new cut-off on the development storms only (sep2023, aug2021): the p_close value at which the pooled development flags under
     Green-Ampt come closest to the deployed model's pooled development flags (rule k of docs/proto/inflow/inflow_v1/inf1_<cat>_base);
     ties go to the higher cut-off (fewer flags).  No held-out label or held-out p is looked at to choose it,
  3. re-scores every Green-Ampt run with that cut-off (SCORE_RULE_P) -> score_v2_ga2.json, and with written records too (SCORE_AUDIT=1)
     -> score_v2_ga2_audit1.json.
The local half is proto/runoff/ga2_eval.py (checks 1-4).

    python proto/runoff/ga2_cutoff.py                 (on Turing, through proto/turing/ga2_cutoff.slurm)
    python proto/runoff/ga2_cutoff.py --selftest
"""
import argparse, json, os, subprocess, sys
import numpy as np
ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
PLAN = os.path.join(ROOT, 'proto', 'turing', 'plans', 'ga_v1.json')
DEP_DIR = os.path.join(ROOT, 'docs', 'proto', 'inflow', 'inflow_v1')
DEV = ('sep2023', 'aug2021')
STEP = os.environ.get('GA_STEP', 'ga2')                # ga2 (PREREG_GA2) | ga3 (PREREG_GA3: practice-storm target x GA_TARGET_FACTOR)
FACTOR = {'ga2': 1.0, 'ga3': 0.90}[STEP]
GRID = np.round(np.arange(1, 1001) / 1000.0, 3)      # p_close is stored to 3 decimals


def cat(name): return name[len('ga1_'):-len('_ga')]


def choose(p_dev, target):
    """-> (cut-off, flags at it): closest pooled count to target, ties to the higher cut-off."""
    p = np.sort(np.asarray(p_dev, float)); n = len(p)
    cnt = n - np.searchsorted(p, GRID - 1e-9, side='left')           # count(p >= t) for each t
    gap = np.abs(cnt - target); best = gap.min()
    i = int(np.nonzero(gap == best)[0].max())
    return float(GRID[i]), int(cnt[i])


def selftest():
    t, k = choose([0.1, 0.2, 0.3, 0.6, 0.7], 2); assert (t, k) == (0.6, 2), (t, k)
    t, k = choose([0.1, 0.2, 0.3, 0.6, 0.7], 3); assert (t, k) == (0.3, 3), (t, k)
    t, k = choose([0.5, 0.5, 0.5], 1); assert k == 0 and t > 0.5, (t, k)     # cannot hit 1 exactly: 0 and 3 tie at gap 1 -> higher cut-off
    print('ga2_cutoff selftest ok')


def main():
    sys.path.insert(0, os.path.join(ROOT, 'proto')); import score_v2 as S
    P = json.load(open(PLAN)); root = os.path.join(os.environ['LF_WORK'], P['results_root'])
    ga = [t for t in P['tasks'] if t['arm'] == 'ga' and os.path.exists(os.path.join(root, t['name'], 'full', 'segments.geojson'))]
    dep = sum(int(json.load(open(os.path.join(DEP_DIR, f"inf1_{cat(t['name'])}_base", 'score_v2.json')))['domains']['box']['rule']['k'])
              for t in ga if t['storm'] in DEV)
    target = int(round(FACTOR * dep))
    pdev, segp = [], {}
    for t in ga:
        R = S.load_run(os.path.join(root, t['name'], 'full'), t['storm']); p = np.round(R['p'], 3)
        segp[t['name']] = (R['seg'], p)
        if t['storm'] in DEV: pdev += list(p)
    dev_storms = sorted({t['storm'] for t in ga if t['storm'] in DEV})
    assert dev_storms == sorted(DEV), f'development runs missing: {dev_storms}'
    cut, k = choose(pdev, target)
    info = dict(prereg=f'docs/proto/runoff/PREREG_{STEP.upper()}.md', step=STEP, rule_p=cut, dev_flags_at_cut=k, dev_flags_deployed=dep, dev_target=target,
                dev_flags_ga_at_0_5=int(sum(1 for v in pdev if v >= 0.5)), dev_storms=dev_storms, runs=len(ga))
    print(info)
    json.dump(info, open(os.path.join(root, f'{STEP}_cutoff.json'), 'w'), indent=1)
    for t in ga if STEP == 'ga2' else []:          # segp.json is GA2's record; GA3 reads the same p and leaves it alone
        seg, p = segp[t['name']]; nz = p > 0
        json.dump(dict(info, run=t['name'], storm=t['storm'], segments_total=int(len(seg)),
                       segment=[int(s) for s in seg[nz]], p_close=[float(v) for v in p[nz]]),
                  open(os.path.join(root, t['name'], 'segp.json'), 'w'), separators=(',', ':'))
    env0 = dict(os.environ, SCORE_RULE_P=f'{cut:.3f}')
    for t in ga:
        R = os.path.join(root, t['name'])
        for out, extra in ((f'score_v2_{STEP}.json', {}), (f'score_v2_{STEP}_audit1.json', {'SCORE_AUDIT': '1'})):
            r = subprocess.run([sys.executable, os.path.join(ROOT, 'proto', 'score_v2.py'), '--run', os.path.join(R, 'full'), '--storm', t['storm'],
                                '--out', os.path.join(R, out)], env=dict(env0, **extra), capture_output=True, text=True)
            print(t['name'], out, 'ok' if r.returncode == 0 else 'FAILED ' + (r.stderr or r.stdout)[-300:], flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--selftest', action='store_true'); a = ap.parse_args()
    selftest() if a.selftest else main()
