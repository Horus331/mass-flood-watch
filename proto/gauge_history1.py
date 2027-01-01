"""GAUGE_HISTORY1 (1 Jan 2027): rebuild one gauge's hourly record from the git history of docs/site/data/live/gauges.json (each copy holds
~24 h of hourly maxima of flow and stage). Later copies win for an hour seen twice. Repository data only; USGS provisional values.

    python proto/gauge_history1.py 01096500 [--since 2026-12-20]  -> docs/proto/obs/gauge_history/<site>.csv (utc, q_cfs, stage_ft)
"""
import argparse, csv, json, os, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = 'docs/site/data/live/gauges.json'


def main(a):
    revs = subprocess.run(['git', 'log', '--reverse', f'--since={a.since}', '--format=%H', '--', P], capture_output=True, text=True, cwd=ROOT).stdout.split()
    Q, H = {}, {}
    for r in revs:
        try: d = json.loads(subprocess.run(['git', 'show', f'{r}:{P}'], capture_output=True, text=True, cwd=ROOT).stdout)
        except ValueError: continue
        for g in d.get('gauges') or []:
            if g.get('site') != a.site: continue
            for t, v in ((g.get('q_cfs') or {}).get('hourly_max') or []): Q[t] = v
            for t, v in ((g.get('stage_ft') or {}).get('hourly_max') or []): H[t] = v
    out = os.path.join(ROOT, 'docs', 'proto', 'obs', 'gauge_history', f'{a.site}.csv')
    with open(out, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['utc', 'q_cfs', 'stage_ft'])
        for t in sorted(set(Q) | set(H)): w.writerow([t, Q.get(t, ''), H.get(t, '')])
    print(a.site, len(revs), 'copies;', len(set(Q) | set(H)), 'hours ->', os.path.relpath(out, ROOT))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('site'); ap.add_argument('--since', default='2026-12-01'); main(ap.parse_args())
