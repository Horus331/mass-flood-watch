#!/usr/bin/env python3
"""Queue heartbeat (17 Dec 2026). Written by queue_runner.slurm on every tick to turing-queue/heartbeat.json, so the GitHub
check (.github/workflows/turing_watch.yml, proto/turing/turing_watch.py) can tell three cases apart without anyone signing in:
  - our runner chain is alive and Turing runs jobs           -> fresh heartbeat
  - Turing stopped starting jobs (maintenance, reservation)  -> heartbeat goes quiet, but the last one says the next tick was queued
  - our runner chain died (resubmit refused)                 -> last heartbeat says chained=false
It also copies Turing's reservations (scontrol show res), so a maintenance window shows up before it starts."""
import argparse, json, os, subprocess, datetime as dt

def sh(cmd, t=60):
    try:
        p = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=t)
        return p.stdout.strip()
    except Exception as e:
        return f'error: {e}'

def reservations(txt):
    out = []
    for line in (txt or '').splitlines():
        if not line.startswith('ReservationName='):
            continue
        kv = {}
        for tok in line.split():
            if '=' in tok:
                k, v = tok.split('=', 1); kv[k] = v
        # publish only maintenance windows, and never the name: other people's reservations are not ours to show
        if 'MAINT' in (kv.get('Flags') or '') or 'ALL_NODES' in (kv.get('Flags') or ''):
            out.append({k: kv.get(k) for k in ('StartTime', 'EndTime', 'Flags')})
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True); ap.add_argument('--job', default=os.environ.get('SLURM_JOB_ID', ''))
    ap.add_argument('--chained', default='0'); ap.add_argument('--next', default='')
    a = ap.parse_args()
    me = sh('squeue --me -h -o "%i|%j|%T|%r|%P|%S"')
    hb = {
        'updated': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
        'job': a.job, 'host': os.uname().nodename,
        'chained': a.chained == '1', 'next_tick': a.next or None,
        'cluster_tz': sh('date +%z'),
        'reservations': reservations(sh('scontrol show res -o')),
        'my_jobs': [dict(zip(('id', 'name', 'state', 'reason', 'partition', 'start'), l.split('|'))) for l in me.splitlines() if l.count('|') == 5],
        'short_pending': len([l for l in sh('squeue -h -p short -t PD -o %i', 120).splitlines() if l.strip()]),
        'short_running': len([l for l in sh('squeue -h -p short -t R -o %i', 120).splitlines() if l.strip()]),
    }
    with open(a.out, 'w') as f:
        json.dump(hb, f, indent=1)

if __name__ == '__main__':
    main()
