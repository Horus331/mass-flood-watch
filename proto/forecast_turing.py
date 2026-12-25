"""Live forecast: the whole-district SHADOW run on Turing beside the public GitHub box forecast (docs/proto/forecast/GATE.md).

    python proto/forecast_turing.py request --gate gate/gate.json --prefix forecast_latest [--force] [--hours 48] [--repo .]
        (forecast.yml gate job, when the gate fires) queue one whole-District-3 array job on Turing: a request at the FRONT of jobs.json on
        the turing-queue branch (the queue runner submits in jobs.json order and stops at the first refusal of the per-user submit cap, so
        a storm cycle is never stuck behind research requests). Kind forecast_d3 (proto/turing/forecast_d3.slurm), one array task per
        ensemble member, same HRRR members and hours as the box jobs.
    python proto/forecast_turing.py prefer --status docs/site/data/forecast_status.json --turing docs/site/data/forecast_d3_status.json
        (forecast.yml publish job, after forecast.py status) the boxes' status was just written and stays the public forecast (SHADOW mode:
        forecast/DISTRICT.md, the district run over-flags ~3x); it is labelled in words and, if Turing already published the same cycle,
        gets a 'shadow' pointer to the whole-district run (never another cycle's).
    python proto/forecast_turing.py selftest
"""
import argparse, datetime as dt, json, os, re, subprocess, sys, tempfile, time

D3_BOX = [128000.0, 856000.0, 206000.0, 946000.0]


def turing_prefix(prefix):
    return 'forecast_d3' if prefix == 'forecast_latest' else re.sub(r'[^a-z0-9_]', '', prefix.lower())[:36] + '_d3'


def make_request(G, prefix, force=False, hours=None, now=None):
    mem = (G.get('ensemble') or {}).get('members') or [G['issued'][:13] + 'Z']
    mem = [m if re.match(r'^\d{4}-\d\d-\d\dT\d\dZ$', m) else m[:13] + 'Z' for m in mem]
    cyc = mem[0]; tag = re.sub(r'\D', '', cyc); pfx = turing_prefix(prefix)
    env = dict(CYCLE=cyc, MEMBERS=','.join(mem), HOURS=str(int(hours or G.get('horizon_h') or 48)), PFX=pfx,
               REQ_AT=(now or dt.datetime.now(dt.timezone.utc)).strftime('%Y-%m-%dT%H:%M:%SZ'))
    if force: env['FORCE'] = '1'
    return dict(id=f'fcd3_{pfx}_{tag}'[:55], kind='forecast_d3', env=dict(env, STAGE='solve'),
                sbatch=dict(array=f'0-{len(mem) - 1}', partition='short', gres='gpu:1', constraint='A100|H100|H200', time='03:00:00'))   # strong FP64 GPUs; solver only


def make_post(req):
    """The CPU half of a district forecast (forecast_d3.slurm STAGE=post) for members 1..N-1: each member's post right after its own solve
    (aftercorr, LATENCY_D3.md fix 2).  None when there is only the issue member.  The issue member's post is make_post0."""
    n = int(req['sbatch']['array'].split('-')[-1]) + 1
    if n <= 1: return None
    return dict(id=req['id'] + '_post', kind='forecast_d3', env=dict(req['env'], STAGE='post'), after=[req['id']], after_each=True,
                sbatch=dict(array=f'1-{n - 1}', partition='short', mem='112G', time='02:30:00'))   # ISSUE_LATENCY1 (22 Dec): was 160G / 8 h; peak use 60G, longest post 44 min


def make_post0(req):
    """ISSUE_LATENCY1 (23 Dec 2026): the issue member's post as its own job on solve task 0 only (afterok:<solve>_0).  As a task of the
    aftercorr post array it waited 53 min (22 Dec 12Z) and 2 h 33 min (22 Dec 18Z) after its solve while other members' posts started."""
    return dict(id=req['id'] + '_post0', kind='forecast_d3', env=dict(req['env'], STAGE='post'), after=[req['id'] + '@0'],
                sbatch=dict(array='0', partition='short', mem='112G', time='02:30:00'))


def make_posts(req):
    return [p for p in (make_post0(req), make_post(req)) if p]


def insert_front(J, req):
    ids = {j.get('id') for j in J.get('jobs', [])}
    if req['id'] in ids: return False
    J.setdefault('jobs', []).insert(0, req); return True


def git(*a, cwd=None):
    r = subprocess.run(['git', *a], cwd=cwd, capture_output=True, text=True)
    if r.returncode: raise RuntimeError(f"git {' '.join(a)}: {r.stderr.strip()[:300]}")
    return r.stdout.strip()


def cmd_request(a):
    G = json.load(open(a.gate))
    if not G.get('trigger'): print('gate quiet: no Turing request'); return
    req = make_request(G, a.prefix, a.force, a.hours)
    d = tempfile.mkdtemp()
    for i in range(5):
        try:
            git('fetch', '-q', 'origin', '+refs/heads/turing-queue:refs/remotes/origin/turing-queue', cwd=a.repo)
            wt = os.path.join(d, f'tq{i}'); git('worktree', 'add', '-q', '--detach', wt, 'origin/turing-queue', cwd=a.repo)
            p = os.path.join(wt, 'jobs.json'); J = json.load(open(p))
            if any(j.get('id') == req['id'] for j in J.get('jobs', [])): print('already queued:', req['id']); return
            for q in reversed([req] + make_posts(req)): insert_front(J, q)     # solve first, the issue member's post, then the others' posts
            open(p, 'w').write(json.dumps(J, indent=1) + '\n')
            git('add', 'jobs.json', cwd=wt)
            git('-c', 'user.name=flood-watch-bot', '-c', 'user.email=41898282+github-actions[bot]@users.noreply.github.com', 'commit', '-qm',
                f"Queue: forecast {req['env']['CYCLE']} whole District 3 on Turing ({len(req['env']['MEMBERS'].split(','))} members, {req['env']['PFX']})", cwd=wt)
            git('push', '-q', 'origin', 'HEAD:refs/heads/turing-queue', cwd=wt)
            print('queued', json.dumps(req)); return
        except Exception as e:
            print('retry:', repr(e)[:300]); time.sleep(5 + 5 * i)
    raise SystemExit('could not queue the Turing request')


def shadow_of(turing):
    """the pointer the public status carries to a whole-district shadow run of the same cycle"""
    return dict(dir=turing.get('dir'), issued=turing.get('issued'), likely_closed=turing.get('likely_closed'), possible=turing.get('possible'),
                state=turing.get('state'), published=(turing.get('turing') or {}).get('published'), label=turing.get('coverage'),
                note='Not the forecast yet: not scored against flood reports; inside the same boxes it flags 20-60 % more than the box forecast (24 Dec, preliminary, SWITCH_D3), and in the Sep 2023 hindcast about 3x the radar run (docs/proto/forecast/DISTRICT.md).')


def attach_shadow(status, turing):
    """-> the public status with a 'shadow' pointer, or None when the cycles differ (a shadow never touches another cycle's status)"""
    if not turing or turing.get('issued') != status.get('issued'): return None
    return dict(status, shadow=shadow_of(turing))


def prefer(status, turing):
    """SHADOW mode (DISTRICT.md over-forecast): the boxes stay the public forecast. -> (status to publish, None). Labels the boxes in words
    and points to the whole-district shadow run when Turing already published the same cycle."""
    s = dict(status)
    if s.get('state') == 'run':
        nb = len(s.get('runs') or s.get('boxes') or [])
        s['display'] = 'boxes'
        s['coverage'] = f"Flood model: {nb} box{'es' if nb != 1 else ''} of 20 \u00d7 20 km on the heaviest forecast rain"
        s['kind'] = ("The flood model ran in these boxes only (GitHub Actions); roads outside them were not modelled. The rain gate covers all of District 3.")
    t = attach_shadow(s, turing)
    return (t or s), None


def cmd_prefer(a):
    S = json.load(open(a.status)); T = json.load(open(a.turing)) if a.turing and os.path.exists(a.turing) else None
    out, aside = prefer(S, T)
    if aside is not None: json.dump(aside, open(re.sub(r'\.json$', '_boxes.json', a.status), 'w'), separators=(',', ':'))
    json.dump(out, open(a.status, 'w'), separators=(',', ':'))
    print('status:', out.get('display'), out.get('issued'), out.get('coverage', ''))


def selftest():
    G = dict(trigger=True, issued='2026-11-01T12:00Z', horizon_h=48, ensemble=dict(members=['2026-11-01T12Z', '2026-11-01T06Z', '2026-11-01T11Z']))
    r = make_request(G, 'forecast_latest', now=dt.datetime(2026, 11, 1, 13, 50, tzinfo=dt.timezone.utc))
    assert r['id'] == 'fcd3_forecast_d3_2026110112' and r['sbatch']['array'] == '0-2' and r['env']['PFX'] == 'forecast_d3', r
    assert make_request(G, 'test1')['env']['PFX'] == 'test1_d3'
    V = re.compile(r'^[A-Za-z0-9_.,:=/@+%~-]{0,300}$'); assert all(V.match(v) for v in r['env'].values()), r
    J = dict(jobs=[dict(id='research')]); assert insert_front(J, r) and J['jobs'][0]['id'] == r['id'] and not insert_front(J, r)
    q = make_post(r); assert q['after'] == [r['id']] and 'gres' not in q['sbatch'] and q['env']['STAGE'] == 'post' and r['env']['STAGE'] == 'solve' and r['sbatch']['gres'] == 'gpu:1'
    assert q['sbatch']['array'] == f"1-{int(r['sbatch']['array'].split('-')[-1])}" or r['sbatch']['array'] == '0-0'
    q0 = make_post0(r); assert q0['after'] == [r['id'] + '@0'] and q0['sbatch']['array'] == '0' and q0['env']['STAGE'] == 'post'
    assert all(V.match(v) for v in q['env'].values()) and len(q['id']) <= 60
    B = dict(state='run', issued='2026-11-01T12:00Z', runs=[1, 2])
    s, x = prefer(B, None); assert s['display'] == 'boxes' and '2 boxes' in s['coverage'] and 'shadow' not in s
    T = dict(state='run', issued='2026-11-01T12:00Z', display='turing', dir='data/forecast_d3/', likely_closed=9, coverage='Shadow run')
    s, x = prefer(B, T); assert s['display'] == 'boxes' and s['shadow']['dir'] == 'data/forecast_d3/' and s['shadow']['likely_closed'] == 9
    s, x = prefer(dict(B, issued='2026-11-01T18:00Z'), T); assert 'shadow' not in s                  # never another cycle's shadow
    s, x = prefer(dict(state='quiet', issued='2026-11-01T18:00Z'), T); assert s['state'] == 'quiet' and 'shadow' not in s
    assert attach_shadow(dict(issued='2026-11-01T06:00Z'), T) is None
    print('selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); sp = ap.add_subparsers(dest='cmd')
    p = sp.add_parser('request'); p.add_argument('--gate', required=True); p.add_argument('--prefix', default='forecast_latest')
    p.add_argument('--force', action='store_true'); p.add_argument('--hours', type=int); p.add_argument('--repo', default='.')
    p = sp.add_parser('prefer'); p.add_argument('--status', required=True); p.add_argument('--turing')
    sp.add_parser('selftest')
    a = ap.parse_args()
    {'request': cmd_request, 'prefer': cmd_prefer, 'selftest': lambda a: selftest()}.get(a.cmd, lambda a: ap.print_help())(a)
