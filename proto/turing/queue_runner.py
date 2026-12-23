"""Turing job queue: lets work be started on Turing without anyone logging in (docs/proto/turing/QUEUE.md).

Turing has no scrontab, so a tiny Slurm job (proto/turing/queue_runner.slurm) re-submits itself every TICK minutes. Each tick:
  1. pulls main (the code) and the branch `turing-queue` (the requests: jobs.json),
  2. submits every new request whose kind is in proto/turing/queue_kinds.json, after checking every value against a strict pattern,
  3. polls Slurm for the jobs it submitted, and
  4. writes status.json + STATUS.md back to `turing-queue` (only when something changed; main is never touched, so the public site is not
     redeployed).
Only the whitelisted Slurm scripts in this repository can run. Requests cannot pass shell code: values may only contain [A-Za-z0-9_.,:=/@+%-].

    python proto/turing/queue_runner.py tick  [--qdir ~/scratch/queue] [--dry-run]
    python proto/turing/queue_runner.py selftest

jobs.json on `turing-queue`:
    {"jobs": [ {"id": "surr_gen_b1", "kind": "surrogate_gen", "env": {"PLAN": "~/scratch/surrogate/plan_b1.json", "PER_TASK": "8"},
                "sbatch": {"array": "0-23%4"}, "after": []},
               {"id": "surr_train_b1", "kind": "surrogate_train", "env": {"PLANS": "~/scratch/surrogate/plan_b1.json"},
                "after": ["surr_gen_b1", "surr_inputs"]} ],
     "paused": false}
A request is submitted once (its id is remembered); to rerun, add a new id.  "after" = Slurm afterok on those requests' jobs.
"cancel": [request ids] (top level) scancels those requests' Slurm jobs; only jobs this queue submitted can be cancelled.
"""
import os, re, sys, json, time, shlex, argparse, subprocess, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.normpath(os.path.join(HERE, '..', '..'))
VAL = re.compile(r'^[A-Za-z0-9_.,:=/@+%~-]{0,300}$')
KEY = re.compile(r'^[A-Z][A-Z0-9_]{0,40}$')
ID = re.compile(r'^[A-Za-z0-9_.-]{1,60}$')
BAD_KEYS = {'PATH', 'HOME', 'SHELL', 'BASH_ENV', 'ENV', 'IFS', 'PS4', 'PROMPT_COMMAND', 'PYTHONPATH', 'PYTHONSTARTUP', 'PYTHONHOME',
            'LD_PRELOAD', 'LD_LIBRARY_PATH', 'CONDA_PREFIX', 'GIT_SSH', 'GIT_SSH_COMMAND', 'GIT_DIR', 'SLURM_CONF'}
SBATCH_OK = {'array': re.compile(r'^[0-9][0-9,%-]{0,40}$'), 'partition': re.compile(r'^(short|long|quick|academic)$'),
             'time': re.compile(r'^[0-9]{1,2}(-[0-9]{1,2})?(:[0-9]{2}){0,2}$'), 'gres': re.compile(r'^gpu(:[A-Za-z0-9_]+)?:[1-4]$'),
             'mem': re.compile(r'^[0-9]{1,4}G$'), 'ntasks': re.compile(r'^[0-9]{1,2}$'),
             'constraint': re.compile(r'^[A-Za-z0-9_]{1,20}(\|[A-Za-z0-9_]{1,20}){0,5}$'),
             'exclude': re.compile(r'^[a-z]{2,10}-[0-9]{1,2}-[0-9]{1,2}(,[a-z]{2,10}-[0-9]{1,2}-[0-9]{1,2}){0,7}$')}   # nodes to avoid (10 Dec 2026: gpu-4-11 had no internet)   # node features, e.g. A100|H100|H200 (passed as one argv item, no shell)
DONE = {'COMPLETED'}; FAILED = {'FAILED', 'CANCELLED', 'TIMEOUT', 'OUT_OF_MEMORY', 'NODE_FAIL', 'PREEMPTED', 'BOOT_FAIL', 'DEADLINE'}


def now(): return dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def log(*a): print(now(), *a, flush=True)


def jload(p, d=None):
    try: return json.load(open(p))
    except Exception: return d


def validate(req, kinds):
    """-> (sbatch argv list, problems)."""
    bad = []
    if not ID.match(str(req.get('id', ''))): bad.append('bad id')
    K = kinds.get(req.get('kind'))
    if not K: return None, bad + [f"kind {req.get('kind')!r} not in queue_kinds.json"]
    env = {}
    for k, v in (req.get('env') or {}).items():
        v = str(v)
        if not KEY.match(k) or k in BAD_KEYS or k.startswith(('LD_', 'BASH_FUNC', 'SLURM_')): bad.append(f'env key {k!r} not allowed'); continue
        if K.get('env') is not None and k not in K['env']: bad.append(f'env key {k!r} not listed for kind'); continue
        if not VAL.match(v): bad.append(f'env value of {k} has characters outside [A-Za-z0-9_.,:=/@+%~-]'); continue
        env[k] = v.replace('~', os.path.expanduser('~'), 1) if v.startswith('~') else v
    for k in K.get('required', []):
        if k not in env: bad.append(f'missing env {k}')
    sb = ['sbatch', '--parsable', f"--job-name=q_{req['id']}"[:60]]
    for k, v in (req.get('sbatch') or {}).items():
        if k not in SBATCH_OK or k not in K.get('sbatch', list(SBATCH_OK)) or not SBATCH_OK[k].match(str(v)): bad.append(f'sbatch {k}={v!r} not allowed'); continue
        sb.append(f'--{k}={v}')
    # STAGE=post is the CPU half of a split GPU run: scripts such as run_storm.slurm carry '#SBATCH --gres=gpu:1' in their header, so a post
    # request without its own gres must clear it, or the post-processing holds an idle GPU (WPI HPC alert, 1 Nov 2026)
    if 'post' in (env.get('STAGE'), env.get('LF_STAGE')):
        if 'gres' in (req.get('sbatch') or {}): bad.append('a STAGE=post request must not ask for a GPU')
        else: sb.append('--gres=none')
    # a CPU solver run (LF_EXE_CUDA=0 with a CPU LF_EXE, or LF_FORCE_CPU=1, e.g. the inlet-sink check of PREREG Amendment 2) through a script
    # whose header asks for a GPU: clear it the same way, so the CPU run never holds a GPU
    elif env.get('LF_EXE_CUDA') == '0' or env.get('LF_FORCE_CPU') == '1':
        if 'gres' in (req.get('sbatch') or {}): bad.append('a CPU-solver request (LF_EXE_CUDA=0 / LF_FORCE_CPU=1) must not ask for a GPU')
        else: sb.append('--gres=none')
    # Slurm's --export splits on commas, so values with commas go through the environment of sbatch itself (--export=ALL picks them up)
    sb.append('--export=ALL')
    script = K['script']
    if not re.match(r'^proto/turing/[A-Za-z0-9_]+\.slurm$', script) or not os.path.exists(os.path.join(REPO, script)): bad.append(f'script {script} missing')
    if K.get('kind_args'): sb += list(K['kind_args'])
    return dict(argv=sb + [script], env=env), bad


def sh(cmd, env=None, timeout=300):
    try: r = subprocess.run(cmd, cwd=REPO, env=env, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as e: return 127, '', repr(e)[:200]
    return r.returncode, (r.stdout or '').strip(), (r.stderr or '').strip()


# The per-user submit cap (QOS MaxSubmitPU, 100 array tasks per partition on Turing) also refuses the runner's own resubmit when the queue
# fills, which ended the tick chain on 14 Dec 2026 (14:46Z). So requests stop at Q_CAP queued tasks per partition, leaving room for the
# runner and diagnostics.
Q_CAP = int(os.environ.get('Q_CAP', '90'))


def ntasks(arr):
    """Array tasks in an sbatch --array spec ('0-24%12' -> 25, '4-4' -> 1, '1,3,5-6' -> 4); 1 for a plain job."""
    if not arr: return 1
    n = 0
    for part in str(arr).split('%')[0].split(','):
        a, _, b = part.partition('-'); n += (int(b) - int(a) + 1) if b else 1
    return n


def queued(part):
    rc, out, _ = sh(['squeue', '-u', os.environ.get('USER', ''), '-r', '-h', '-p', part, '-o', '%i'])
    return len([x for x in out.splitlines() if x.strip()]) if rc == 0 else 0


SECRET = re.compile(r'(token|passw|secret|api[_-]?key|BEGIN [A-Z ]*PRIVATE)', re.I)


def log_tail(jid, n=25):
    """Last n lines of a failed job's Slurm output (#SBATCH -o <name>_%j.out, written in the repository), secrets-looking lines dropped."""
    import glob
    if not re.match(r'^[0-9]{1,12}$', str(jid or '')): return None
    fs = sorted(glob.glob(os.path.join(REPO, f'*_{jid}.out')) + glob.glob(os.path.join(REPO, f'*_{jid}_*.out')))
    if not fs: return None
    out = []
    for f in fs[:4]:
        try: L = open(f, errors='replace').read().splitlines()[-n:]
        except Exception: continue
        out += [f'== {os.path.basename(f)}'] + [('[line removed]' if SECRET.search(l) else l.replace(os.path.expanduser('~'), '~'))[:300] for l in L]
    return '\n'.join(out) or None


def slurm_state(jid):
    rc, out, _ = sh(['sacct', '-n', '-X', '-P', '-j', str(jid), '--format=JobID,State,ExitCode,Elapsed'])
    if rc != 0 or not out: return None
    states = [l.split('|') for l in out.splitlines() if l]
    S = [s[1].split()[0] for s in states]
    if any(s in ('RUNNING', 'PENDING', 'REQUEUED', 'SUSPENDED', 'CONFIGURING', 'COMPLETING') for s in S): st = 'RUNNING' if 'RUNNING' in S else 'PENDING'
    elif all(s in DONE for s in S): st = 'COMPLETED'
    elif any(s in FAILED for s in S): st = 'FAILED'
    else: st = S[0] if S else None
    return dict(state=st, tasks=len(S), done=sum(s in DONE for s in S), failed=sum(s in FAILED for s in S),
                elapsed=max((s[3] for s in states), default=''))


HRRR_AWS = 'https://noaa-hrrr-bdp-pds.s3.amazonaws.com'


def auto_d3(J, St, nowt=None, head=None):
    """LATENCY_D3.md fix 1: when jobs.json has "auto_d3": true, queue the whole-District shadow run for the newest 00/06/12/18Z HRRR 48 h
    cycle as soon as its last hour is on AWS (no wait for GitHub's late schedule).  Same request ids as proto/forecast_turing.py, so a
    later request from the GitHub workflow for the same cycle is a no-op.  Returns the requests added (in memory, front of the list)."""
    if not J.get('auto_d3'): return []
    import urllib.request
    sys.path.insert(0, os.path.join(REPO, 'proto')); import forecast_turing as FT
    nowt = nowt or dt.datetime.now(dt.timezone.utc)
    def exists(url):
        if head: return head(url)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, method='HEAD'), timeout=20) as r: return r.status == 200
        except Exception: return False
    t = nowt.replace(minute=0, second=0, microsecond=0); t -= dt.timedelta(hours=t.hour % 6)
    for back in (0, 6):
        T = t - dt.timedelta(hours=back)
        if (nowt - T).total_seconds() > 9 * 3600: break
        if not exists(f"{HRRR_AWS}/hrrr.{T:%Y%m%d}/conus/hrrr.t{T:%H}z.wrfsfcf48.grib2"): continue
        mem = [T] + [T - dt.timedelta(hours=h) for h in (6, 12, 18)] + [T - dt.timedelta(hours=h) for h in (1, 2, 3, 4)]
        G = dict(trigger=True, issued=f'{T:%Y-%m-%dT%H:00Z}', horizon_h=48, ensemble=dict(members=[f'{m:%Y-%m-%dT%H}Z' for m in mem]))
        req = FT.make_request(G, 'forecast_latest', force=True, now=nowt); posts = FT.make_posts(req)
        if req['id'] in St or any(j.get('id') == req['id'] for j in J.get('jobs', [])): return []
        J.setdefault('jobs', [])[0:0] = [req] + posts; log('auto_d3: queued', req['id']); return [req] + posts
    return []


def tick(qdir, dry=False, kinds_path=None, jobs_path=None, state_path=None):
    kinds = jload(kinds_path or os.path.join(HERE, 'queue_kinds.json'), {}).get('kinds', {})
    J = jload(jobs_path or os.path.join(qdir, 'repo', 'jobs.json'), {}) or {}
    sp = state_path or os.path.join(qdir, 'repo', 'status.json'); S = jload(sp, {}) or {}
    St = S.setdefault('jobs', {}); before = json.dumps(St, sort_keys=True)
    # 1. poll what is in flight
    for rid, s in St.items():
        if s.get('status') in ('submitted', 'pending', 'running') and s.get('slurm_id') and s['slurm_id'] != 'DRY':
            q = slurm_state(s['slurm_id'])
            if q and q['state']:
                s.update(slurm=q); s['status'] = {'PENDING': 'pending', 'RUNNING': 'running', 'COMPLETED': 'completed', 'FAILED': 'failed'}.get(q['state'], s['status'])
                if s['status'] in ('completed', 'failed'): s['finished'] = s.get('finished') or now()
    # 1a. a failed job's log tail goes to logs/<id>.txt on the queue branch, so a failure can be read without logging in to Turing
    for rid, s in St.items():
        if s.get('status') == 'failed' and s.get('slurm_id') and not s.get('log_checked') and ID.match(rid):
            s['log_checked'] = True; t = None if dry else log_tail(s['slurm_id'])
            if t:
                ld = os.path.join(os.path.dirname(state_path or os.path.join(qdir, 'repo', 'status.json')), 'logs'); os.makedirs(ld, exist_ok=True)
                open(os.path.join(ld, rid + '.txt'), 'w').write(t + '\n'); s['why'] = (s.get('why') or []) + [f'log: logs/{rid}.txt']
    # 1b. cancel: "cancel": [request ids] in jobs.json cancels those requests' own Slurm jobs (only jobs this queue submitted; nothing else)
    for rid in J.get('cancel') or []:
        m_ = re.match(r'^([A-Za-z0-9_.-]{1,60})@([0-9]{1,4}(-[0-9]{1,4})?)$', str(rid))
        if m_:   # "<id>@4-11": only those array tasks (e.g. pending ones), the request itself keeps running
            s = St.get(m_.group(1)); jid = str((s or {}).get('slurm_id') or '')
            if s and s.get('status') in ('submitted', 'pending', 'running') and re.match(r'^[0-9]{1,12}$', jid) and str(rid) not in (s.get('tasks_cancelled') or []):
                if not dry: sh(['scancel', f'{jid}_[{m_.group(2)}]'])
                s.setdefault('tasks_cancelled', []).append(str(rid)); s['why'] = [f'array tasks cancelled: {", ".join(s["tasks_cancelled"])}']; log('cancel tasks', rid, jid)
            continue
        s = St.get(str(rid))
        if s and s.get('status') in ('submitted', 'pending', 'running', 'deferred') and ID.match(str(rid)):
            jid = str(s.get('slurm_id') or '')
            if jid and jid != 'DRY' and re.match(r'^[0-9]{1,12}$', jid) and not dry: sh(['scancel', jid])
            s['status'] = 'cancelled'; s['finished'] = now(); s['why'] = ['cancelled through jobs.json "cancel"']; log('cancel', rid, jid)
    # 1c. Turing-side start of the whole-District shadow run (LATENCY_D3.md fix 1; off unless jobs.json \"auto_d3\": true)
    if not J.get('paused') and not dry:
        try: auto_d3(J, St)
        except Exception as e: log('auto_d3 skipped:', repr(e)[:200])
    # 2. submit new requests
    if not J.get('paused'):
        qn, full = {}, set()
        for req in J.get('jobs', []):
            rid = str(req.get('id', ''))
            if not rid or (rid in St and St[rid].get('status') != 'deferred'): continue    # 'deferred' = refused by the per-user job cap: retried
            spec, bad = validate(req, kinds)
            if bad: St[rid] = dict(status='rejected', why=bad[:5], at=now()); log('rejected', rid, bad); continue
            deps = []
            for a in req.get('after') or []:
                a, _, task = str(a).partition('@')          # 'id@0' = only array task 0 of that request (ISSUE_LATENCY1, 23 Dec 2026)
                d = St.get(a)
                if not d or d.get('status') in ('rejected', 'failed') or not d.get('slurm_id'): deps = None; break
                if task and not task.isdigit(): deps = None; break
                if d.get('status') != 'completed': deps.append(str(d['slurm_id']) + (f'_{task}' if task else ''))
            if deps is None:
                waiting = [a for a in (str(x).partition('@')[0] for x in req.get('after') or []) if a not in St or St[a].get('status') == 'deferred']
                if waiting: continue                                   # a dependency is not submitted yet: try next tick
                St[rid] = dict(status='rejected', why=['a dependency failed or was rejected'], at=now()); continue
            argv = list(spec['argv'])
            if deps: argv.insert(2, ('--dependency=aftercorr:' if req.get('after_each') is True else '--dependency=afterok:') + ':'.join(deps))
            if deps: argv.insert(3, '--kill-on-invalid-dep=yes')   # a failed dependency ends the job instead of leaving it PENDING and holding a submit slot (10 Dec 2026: 30 dead posts filled the QOS cap)   # after_each: array task i waits for task i only (30 Nov 2026, LATENCY_D3.md)
            env = dict(os.environ, **spec['env'])
            if dry: St[rid] = dict(status='submitted', slurm_id='DRY', argv=argv, env=spec['env'], at=now()); continue
            part = str((req.get('sbatch') or {}).get('partition') or 'short'); k = ntasks((req.get('sbatch') or {}).get('array'))
            if part not in qn: qn[part] = queued(part)
            if part in full or qn[part] + k > Q_CAP:     # keep headroom under the per-user cap (see Q_CAP)
                St[rid] = dict(status='deferred', kind=req['kind'], at=now(), tries=(St.get(rid) or {}).get('tries', 0) + 1,
                               error=f'{part}: {qn[part]} tasks queued, {k} more would pass {Q_CAP}: waiting')
                if qn[part] >= Q_CAP: full.add(part)   # 18 Dec: a big array that does not fit no longer holds back a 1-2 task smoke job behind it
                log('deferred (headroom)', rid, part, qn[part], k); continue   # 14 Dec: a full long partition no longer holds back short jobs
            rc, out, err = sh(argv, env=env)
            jid = out.split(';')[0] if rc == 0 else None
            if not jid and 'QOSMaxSubmitJobPerUserLimit' in (err or out):     # the cluster's cap on submitted jobs per user: not a failure,
                St[rid] = dict(status='deferred', kind=req['kind'], at=now(), tries=(St.get(rid) or {}).get('tries', 0) + 1,   # retry next tick,
                               error='QOSMaxSubmitJobPerUserLimit: waiting for a free submit slot')                          # in jobs.json order
                log('deferred', rid); break
            if jid: qn[part] += k
            St[rid] = dict(status='submitted' if jid else 'failed', slurm_id=jid, kind=req['kind'], env=spec['env'], sbatch=req.get('sbatch') or {},
                           after=req.get('after') or [], at=now(), error=None if jid else (err or out)[:300])
            log('submit', rid, jid, err[:200])
    S['updated'] = now(); S['paused'] = bool(J.get('paused'))
    changed = json.dumps(St, sort_keys=True) != before
    if changed or not os.path.exists(sp):
        json.dump(S, open(sp, 'w'), indent=1)
        lines = ['# Turing queue status', '', f"Updated {S['updated']} by `proto/turing/queue_runner.py` on Turing. Requests: `jobs.json` on this branch.", '',
                 '| request | kind | status | Slurm job | tasks done / failed | submitted | finished | note |', '|' + ' --- |' * 8]
        for rid, s in St.items():
            q = s.get('slurm') or {}
            lines.append(f"| {rid} | {s.get('kind', '')} | {s['status']} | {s.get('slurm_id') or ''} | {q.get('done', '')} / {q.get('failed', '')} | {s.get('at', '')} | "
                         f"{s.get('finished', '')} | {'; '.join(s.get('why') or []) or (s.get('error') or '')[:120]} |")
        open(os.path.join(os.path.dirname(sp), 'STATUS.md'), 'w').write('\n'.join(lines) + '\n')
    return changed


def selftest():
    import tempfile
    d = tempfile.mkdtemp()
    kinds = dict(kinds=dict(surrogate_gen=dict(script='proto/turing/surrogate_gen.slurm', env=['PLAN', 'PER_TASK'], required=['PLAN'], sbatch=['array', 'partition'])))
    kp, jp, sp = (os.path.join(d, n) for n in ('k.json', 'j.json', 's.json')); json.dump(kinds, open(kp, 'w'))
    jobs = dict(jobs=[dict(id='g1', kind='surrogate_gen', env=dict(PLAN='~/x.json', PER_TASK='8'), sbatch=dict(array='0-23%4')),
                      dict(id='evil', kind='surrogate_gen', env=dict(PLAN='x; rm -rf ~')),
                      dict(id='evil2', kind='surrogate_gen', env=dict(PLAN='x', LD_PRELOAD='/tmp/a.so')),
                      dict(id='evil3', kind='bash', env=dict(PLAN='x')),
                      dict(id='evil4', kind='surrogate_gen', env=dict(PLAN='x'), sbatch=dict(wrap='rm')),
                      dict(id='t1', kind='surrogate_gen', env=dict(PLAN='y'), after=['g1']),
                      dict(id='t2', kind='surrogate_gen', env=dict(PLAN='y'), after=['later']),
                      dict(id='t3', kind='surrogate_gen', env=dict(PLAN='y'), after=['g1'], after_each=True),
                      dict(id='t4', kind='surrogate_gen', env=dict(PLAN='z'), after=['g1@0'])])
    json.dump(jobs, open(jp, 'w'))
    tick(d, dry=True, kinds_path=kp, jobs_path=jp, state_path=sp); S = json.load(open(sp))['jobs']
    assert S['g1']['status'] == 'submitted' and '--array=0-23%4' in S['g1']['argv'] and S['g1']['env']['PLAN'].startswith('/'), S['g1']
    for e in ('evil', 'evil2', 'evil3', 'evil4'): assert S[e]['status'] == 'rejected', (e, S[e])
    assert S['t1']['status'] == 'submitted' and any(a.startswith('--dependency=afterok:DRY') for a in S['t1']['argv']), S['t1']
    assert 't2' not in S
    assert any(a.startswith('--dependency=aftercorr:DRY') for a in S['t3']['argv']), S['t3']
    assert any(a == '--dependency=afterok:DRY_0' for a in S['t4']['argv']), S['t4']
    assert not tick(d, dry=True, kinds_path=kp, jobs_path=jp, state_path=sp)          # nothing new -> unchanged
    # a CPU-solver run through a GPU-header script clears the GPU; asking for one is refused
    K4 = dict(run_storm=dict(script='proto/turing/run_storm.slurm', env=None, sbatch=['partition', 'gres', 'ntasks']))
    v4, b4 = validate(dict(id='c1', kind='run_storm', env=dict(LF_EXE='~/x/lisflood', LF_EXE_CUDA='0'), sbatch=dict(partition='long', ntasks='16')), K4)
    assert not b4 and '--gres=none' in v4['argv'] and '--ntasks=16' in v4['argv'], (v4, b4)
    v5, b5 = validate(dict(id='c2', kind='run_storm', env=dict(LF_EXE_CUDA='0'), sbatch=dict(gres='gpu:1')), K4); assert b5, v5
    v6, b6 = validate(dict(id='c3', kind='run_storm', env=dict(LF_EXE_CUDA='1'), sbatch=dict(gres='gpu:1')), K4)
    assert not b6 and '--gres=none' not in v6['argv'], v6
    # the per-user submit cap defers (and retries) instead of failing; dependants wait
    d2 = tempfile.mkdtemp(); kp2, jp2, sp2 = (os.path.join(d2, n) for n in ('k.json', 'j.json', 's.json')); json.dump(kinds, open(kp2, 'w'))
    json.dump(dict(jobs=[dict(id='a', kind='surrogate_gen', env=dict(PLAN='x')), dict(id='b', kind='surrogate_gen', env=dict(PLAN='y'), after=['a'])]), open(jp2, 'w'))
    global sh
    real = sh; cap = [True]
    sh = lambda argv, env=None, timeout=300: (1, '', 'sbatch: error: QOSMaxSubmitJobPerUserLimit') if cap[0] else (0, '123', '')
    try:
        tick(d2, kinds_path=kp2, jobs_path=jp2, state_path=sp2); S2 = json.load(open(sp2))['jobs']
        assert S2['a']['status'] == 'deferred' and 'b' not in S2, S2
        cap[0] = False; tick(d2, kinds_path=kp2, jobs_path=jp2, state_path=sp2); S2 = json.load(open(sp2))['jobs']
        assert S2['a']['status'] == 'submitted' and S2['b']['status'] == 'submitted', S2
    finally: sh = real
    J3 = dict(auto_d3=True, jobs=[]); t3 = dt.datetime(2026, 11, 30, 2, 10, tzinfo=dt.timezone.utc)
    r3 = auto_d3(J3, {}, nowt=t3, head=lambda u: 't00z' in u and '20261130' in u)
    assert [r['id'] for r in r3] == ['fcd3_forecast_d3_2026113000', 'fcd3_forecast_d3_2026113000_post0', 'fcd3_forecast_d3_2026113000_post'] and r3[2].get('after_each') is True and r3[1]['after'] == ['fcd3_forecast_d3_2026113000@0'], r3
    assert r3[0]['env']['MEMBERS'].split(',')[:2] == ['2026-11-30T00Z', '2026-11-29T18Z'] and len(r3[0]['env']['MEMBERS'].split(',')) == 8, r3[0]['env']
    assert auto_d3(J3, {}, nowt=t3, head=lambda u: True) == []                                  # already queued
    assert auto_d3(dict(jobs=[]), {}, nowt=t3, head=lambda u: True) == []                         # off unless auto_d3
    assert auto_d3(dict(auto_d3=True, jobs=[]), {}, nowt=t3, head=lambda u: False) == []          # cycle not on AWS yet
    print('queue_runner selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('tick'); p.add_argument('--qdir', default=os.path.expanduser('~/scratch/queue')); p.add_argument('--dry-run', action='store_true')
    sp.add_parser('selftest')
    a = ap.parse_args()
    if a.cmd == 'selftest': selftest()
    else: sys.exit(0 if tick(a.qdir, a.dry_run) is not None else 1)
