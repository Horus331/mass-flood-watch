"""RERUN_GATE1 (23 Dec 2026, docs/proto/forecast/RERUN_GATE1.md): stop an older forecast run from overwriting a newer or fuller publish.

On 23 Dec a re-run of failed jobs in an older run (started 01:45Z, re-run ~03:55Z) published at 09:06Z with its old commit and its
01:46Z data, over the full 00Z cycle that a newer run had published at 06:58Z.  A re-run keeps GitHub's run id, so the run id orders runs
by when they started (and fetched their data).

    python proto/publish_guard.py check --gate arts/gate/gate.json --arts arts --main-status main_status.json --run-id ID [--github-output F]
    python proto/publish_guard.py stamp --status ST --gate arts/gate/gate.json --arts arts --run-id ID --attempt N --sha SHA
    python proto/publish_guard.py selftest

check, against the status file now on main for the same prefix:
  - main holds a newer cycle                                   -> refuse
  - same cycle, main stamped by a run with a higher run id      -> refuse (a newer run already published it)
  - same cycle, main has more finished box runs than this run   -> refuse
  - same cycle, main not stamped (published before this guard)  -> refuse unless this run has more finished box runs
  - otherwise (older cycle on main, nothing on main, or the same run / an older run with fewer finished runs on main) -> publish
"""
import os, sys, json, argparse


def finished_ours(G, arts):
    if not G.get('trigger'): return 0
    n = 0
    for m in (G.get('ensemble') or {}).get('members') or [G['issued']]:
        t = ''.join(c for c in m if c.isdigit())[6:10]          # DDHH
        for b in G.get('boxes') or []:
            d = os.path.join(arts, f"proto_{t}_{b['id']}", f"proto_{t}_{b['id']}")
            n += os.path.exists(os.path.join(d, 'summary.json'))
    return n


def finished_status(S):
    K = (S or {}).get('k_of_n') or {}
    return sum(len(v) for v in (K.get('finished') or {}).values())


def decide(ours_issued, ours_finished, run_id, M):
    """-> (ok, reason)."""
    if not M or not M.get('issued'): return True, 'nothing published on main'
    if M['issued'] > ours_issued: return False, f"already published: main holds the newer cycle {M['issued']}"
    if M['issued'] < ours_issued: return True, f"newer cycle than main ({M['issued']})"
    mf, P = finished_status(M), M.get('publish')
    if P:
        if int(P.get('run_id') or 0) > int(run_id): return False, f"already published by a newer run ({P.get('run_id')}, {mf} finished box runs)"
        if mf > ours_finished: return False, f"already published with more finished box runs ({mf} > {ours_finished})"
        return True, f"same cycle, this run has {ours_finished} finished box runs (main {mf}, run {P.get('run_id')})"
    if ours_finished > mf: return True, f"same cycle, unstamped on main with {mf} finished box runs; this run has {ours_finished}"
    return False, f"already published (unstamped, {mf} finished box runs; this run {ours_finished})"


def cmd_check(a):
    G = json.load(open(a.gate)); of = finished_ours(G, a.arts)
    try: M = json.load(open(a.main_status))
    except Exception: M = None
    ok, why = decide(G['issued'], of, a.run_id, M)
    print(('publish: ' if ok else 'skip publish: ') + why)
    if a.github_output:
        with open(a.github_output, 'a') as f: f.write(f"ok={'true' if ok else 'false'}\nwhy={why}\n")


def cmd_stamp(a):
    S = json.load(open(a.status)); G = json.load(open(a.gate))
    S['publish'] = dict(run_id=int(a.run_id), attempt=int(a.attempt), sha=a.sha, finished=finished_ours(G, a.arts))
    json.dump(S, open(a.status, 'w'), indent=1)
    print('stamped', S['publish'])


def selftest():
    import tempfile
    d = tempfile.mkdtemp()
    G = dict(issued='2026-12-23T00:00Z', trigger=True, ensemble=dict(members=['2026-12-23T00Z', '2026-12-22T18Z']), boxes=[dict(id='b1'), dict(id='b2')])
    for t, b in (('2300', 'b1'), ('2300', 'b2'), ('2218', 'b1')):
        p = os.path.join(d, f'proto_{t}_{b}', f'proto_{t}_{b}'); os.makedirs(p); open(os.path.join(p, 'summary.json'), 'w').write('{}')
    assert finished_ours(G, d) == 3
    full = dict(issued='2026-12-23T00:00Z', k_of_n=dict(finished=dict(b1=['a'] * 8, b2=['a'] * 8, b3=['a'] * 8, b4=['a'] * 8)))
    part = dict(issued='2026-12-23T00:00Z', k_of_n=dict(finished=dict(b1=['a'] * 6, b2=['a'] * 5, b3=['a'] * 4, b4=['a'] * 3)))
    # (a) 23 Dec: an older run's re-run of a cycle a newer run published in full -> refused, stamped or not
    assert not decide('2026-12-23T00:00Z', 32, 51221379807, dict(full, publish=dict(run_id=51239889033)))[0]
    assert not decide('2026-12-23T00:00Z', 32, 51221379807, full)[0]
    assert not decide('2026-12-23T00:00Z', 32, 51221379807, dict(issued='2026-12-23T06:00Z'))[0]          # newer cycle on main
    # (b) a newer run with more finished box runs replaces a partial; a re-attempt of the same run that finishes more replaces its own partial
    assert decide('2026-12-23T00:00Z', 32, 51239889033, dict(part, publish=dict(run_id=51221379807)))[0]
    assert decide('2026-12-23T00:00Z', 32, 51221379807, dict(part, publish=dict(run_id=51221379807)))[0]
    assert decide('2026-12-23T00:00Z', 32, 51239889033, part)[0]                                           # unstamped partial
    assert not decide('2026-12-23T00:00Z', 18, 51239889033, dict(full, publish=dict(run_id=51221379807)))[0]   # newer but less finished
    # (c) each new cycle publishes once: a new cycle goes through, the same run again with nothing new does not lose anything
    assert decide('2026-12-24T06:00Z', 0, 1, full)[0] and decide('2026-12-24T06:00Z', 0, 1, None)[0]
    assert decide('2026-12-24T06:00Z', 32, 9, dict(issued='2026-12-24T06:00Z', publish=dict(run_id=9), k_of_n=full['k_of_n']))[0]
    q = dict(issued='2026-12-24T06:00Z', state='quiet')
    assert not decide('2026-12-24T06:00Z', 0, 5, dict(q, publish=dict(run_id=9)))[0] and decide('2026-12-24T06:00Z', 0, 9, dict(q, publish=dict(run_id=9)))[0]
    # stamp
    st = os.path.join(d, 's.json'); json.dump(dict(issued=G['issued']), open(st, 'w')); gp = os.path.join(d, 'g.json'); json.dump(G, open(gp, 'w'))
    cmd_stamp(argparse.Namespace(status=st, gate=gp, arts=d, run_id='7', attempt='2', sha='abc'))
    assert json.load(open(st))['publish'] == dict(run_id=7, attempt=2, sha='abc', finished=3)
    print('publish_guard selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('check'); p.add_argument('--gate', required=True); p.add_argument('--arts', required=True)
    p.add_argument('--main-status', required=True); p.add_argument('--run-id', required=True); p.add_argument('--github-output')
    p = sp.add_parser('stamp'); p.add_argument('--status', required=True); p.add_argument('--gate', required=True); p.add_argument('--arts', required=True)
    p.add_argument('--run-id', required=True); p.add_argument('--attempt', required=True); p.add_argument('--sha', required=True)
    sp.add_parser('selftest')
    a = ap.parse_args()
    {'check': cmd_check, 'stamp': cmd_stamp, 'selftest': lambda a: selftest()}[a.cmd](a)
