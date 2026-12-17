#!/usr/bin/env python3
"""Turing watch (17 Dec 2026). Run hourly on GitHub (.github/workflows/turing_watch.yml); needs no Turing sign-in.
Reads the `turing-queue` branch (status.json, jobs.json, heartbeat.json written by queue_runner.slurm every 30 min) and writes
docs/site/data/turing_health.json with one plain-words line on whether Turing work is running, and whether anything needs Mo.
Why: on 16-17 Dec 2026 Turing stopped starting anyone's jobs (834 waiting, nodes reserved) and Mo was asked to sign in, though our
runner was fine and still queued. This tells "Turing is down on WPI's side" apart from "our runner died".
  python proto/turing/turing_watch.py --queue DIR --out docs/site/data/turing_health.json [--now 2026-12-17T12:00:00Z]"""
import argparse, json, os, datetime as dt

UTC = dt.timezone.utc
ET = dt.timezone(dt.timedelta(hours=-5))  # Eastern standard time; the line below says ET

def jl(p, d=None):
    try:
        with open(p) as f: return json.load(f)
    except Exception: return d

def ts(s):
    return dt.datetime.fromisoformat(s.replace('Z', '+00:00')) if s else None

def et(t):
    return t.astimezone(ET).strftime('%b %-d %-I:%M %p ET')

def res_times(r, tz):
    """Slurm prints reservation times in the cluster's local time without an offset; heartbeat.json records that offset."""
    try:
        sign = -1 if tz.startswith('-') else 1; h, m = int(tz[1:3]), int(tz[3:5])
        z = dt.timezone(sign * dt.timedelta(hours=h, minutes=m))
        return (dt.datetime.fromisoformat(r['StartTime']).replace(tzinfo=z), dt.datetime.fromisoformat(r['EndTime']).replace(tzinfo=z))
    except Exception:
        return None, None

def assess(S, J, H, now):
    last = max([t for t in (ts((S or {}).get('updated')), ts((H or {}).get('updated'))) if t] or [None], key=lambda t: t or now)
    quiet_h = (now - last).total_seconds() / 3600 if last else None
    cancel = set((J or {}).get('cancel') or [])
    waiting = [j['id'] for j in (J or {}).get('jobs', []) if j.get('id') not in (S or {}).get('jobs', {}) and j.get('id') not in cancel]
    maint_now, maint_next = None, None
    for r in (H or {}).get('reservations', []):
        a, b = res_times(r, (H or {}).get('cluster_tz') or '-0500')
        if not a: continue
        big = 'MAINT' in (r.get('Flags') or '') or 'ALL_NODES' in (r.get('Flags') or '')
        if not big: continue
        if a <= now <= b: maint_now = (a, b)
        elif now < a <= now + dt.timedelta(hours=72) and (not maint_next or a < maint_next[0]): maint_next = (a, b)
    chained = (H or {}).get('chained')
    needs_mo = False
    if quiet_h is None:
        state, line = 'unknown', 'No status from Turing yet.'
    elif quiet_h <= 1.5:
        state, line = 'running', f'Turing jobs are running; the runner last checked in {quiet_h * 60:.0f} min ago.'
    elif maint_now:
        state, line = 'maintenance', (f'Turing is in a WPI maintenance window until {et(maint_now[1])}. Our runner is queued and resumes by itself. '
                                      'Nothing needs Mo.')
    elif H and chained is False and quiet_h <= 4:
        state, line = 'recovering', 'The runner could not queue its next turn; the guard job restarts it within about 3 hours. Nothing needs Mo yet.'
    elif H and chained is False:
        state, needs_mo = 'runner_down', True
        line = (f'The runner stopped {quiet_h:.0f} h ago and the automatic restart did not bring it back. '
                'One Turing sign-in is needed to restart it.')
    elif quiet_h <= 48:
        state, line = 'turing_stalled', (f'Turing has not started our queued jobs for {quiet_h:.0f} h (since {et(last)}). '
                                         + ('This is on WPI\'s side: ' if chained else 'Most likely this is on WPI\'s side: ') +
                                         'our runner is still in line and resumes by itself. Nothing needs Mo.')
    else:
        state = 'turing_stalled_long'
        line = (f'Turing has been quiet for {quiet_h:.0f} h (since {et(last)}). Most likely still WPI\'s side; a sign-in would only confirm '
                'it, so it can wait unless Turing results are needed now.')
    if maint_next and state != 'maintenance':
        line += f' WPI has a Turing maintenance window from {et(maint_next[0])} to {et(maint_next[1])}.'
    return {
        'checked': now.strftime('%Y-%m-%dT%H:%M:%SZ'), 'state': state, 'line': line, 'needs_mo': needs_mo,
        'last_seen': last.strftime('%Y-%m-%dT%H:%M:%SZ') if last else None,
        'hours_quiet': round(quiet_h, 1) if quiet_h is not None else None,
        'next_tick_queued': chained, 'waiting_requests': len(waiting), 'waiting_ids': waiting[-10:],
        'maintenance_now': [t.strftime('%Y-%m-%dT%H:%M:%SZ') for t in maint_now] if maint_now else None,
        'maintenance_next': [t.strftime('%Y-%m-%dT%H:%M:%SZ') for t in maint_next] if maint_next else None,
        'public_forecast': 'The public District 3 forecast runs on GitHub Actions and does not depend on Turing.',
        # changes only when something worth a commit changes (state, last check-in, waiting count, 6 h steps of quiet time)
        'key': f"{state}|{last}|{len(waiting)}|{int((quiet_h or 0) // 6)}|{maint_now}|{maint_next}",
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--queue', required=True); ap.add_argument('--out', required=True); ap.add_argument('--now')
    a = ap.parse_args()
    now = ts(a.now) if a.now else dt.datetime.now(UTC)
    q = lambda n: jl(os.path.join(a.queue, n))
    R = assess(q('status.json'), q('jobs.json'), q('heartbeat.json'), now)
    old = jl(a.out, {}) or {}
    changed = old.get('key') != R['key']
    if changed:
        os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True)
        with open(a.out, 'w') as f: json.dump(R, f, indent=1)
    print(R['line']); print('changed' if changed else 'unchanged')
    if 'GITHUB_OUTPUT' in os.environ:
        with open(os.environ['GITHUB_OUTPUT'], 'a') as f: f.write(f"changed={'true' if changed else 'false'}\nstate={R['state']}\n")

if __name__ == '__main__':
    main()
