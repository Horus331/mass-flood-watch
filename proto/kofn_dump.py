"""Copy the whole-District shadow run's full k-of-n readout off Turing scratch (FREEZE24, 24 Dec PREREG Op note 34). Reads only.
The status file keeps 200 segments; this keeps all of them.
    python proto/kofn_dump.py turing kofn_2026122318      # $LF_WORK/fcd3_forecast_d3_<cycle>/pack/kofn.json -> results/<name>/kofn.json
"""
import os, sys, json, subprocess
def turing(names):
    W = os.environ.get('LF_WORK') or os.path.expanduser('~/scratch/lisflood')
    sha = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    for name in names:
        cyc = name.split('_')[-1]; p = os.path.join(W, f'fcd3_forecast_d3_{cyc}', 'pack', 'kofn.json')
        if not os.path.exists(p): print(name, 'no kofn.json at', p); continue
        K = json.load(open(p))
        out = dict(run=f'fcd3_forecast_d3_{cyc}', source=p, mtime=os.path.getmtime(p), commit=sha, n_members=K.get('n_members'),
                   finished={k: len(v) for k, v in (K.get('finished') or {}).items()}, likely=K.get('likely'), possible=K.get('possible'),
                   segments=[{k: e.get(k) for k in ('segment', 'road', 'town', 'k', 'n', 'class', 'p_max', 'members', 'x', 'y')} for e in K.get('segments') or []])
        os.makedirs(os.path.join('results', name), exist_ok=True)
        json.dump(out, open(os.path.join('results', name, 'kofn.json'), 'w'))
        print(name, len(out['segments']), 'segments;', out['likely'], 'likely;', out['possible'], 'possible')
if __name__ == '__main__':
    if sys.argv[1] == 'turing': turing(sys.argv[2:])
