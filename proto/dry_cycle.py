"""DRY_CYCLE1 replays (SWITCH_D3_PREREG.md Amendments 2-3): re-read a whole-District shadow run's members with the dry-cycle rule, off Turing
scratch, without solving anything. Reads only; writes results/<name>/kofn_dry.json (published to docs/proto/forecast/dry_cycle/ by the thread).
    python proto/dry_cycle.py turing dry_2026122600      # $LF_WORK/fcd3_forecast_d3_<cycle>/m<j>/proto, members from pack/kofn.json
Checks fixed before this ran: (a) 26 Dec 00Z gives 0 likely, 0 possible; (b) 25 Dec 18Z gives 0 likely; (c) every cycle issued from 23 Dec 12Z
to 24 Dec 06Z keeps the same likely and possible lists, segment for segment, as its committed k-of-n.
"""
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import forecast_kofn as FK


def turing(names):
    W = os.environ.get('LF_WORK') or os.path.expanduser('~/scratch/lisflood')
    sha = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    for name in names:
        cyc = name.split('_')[-1]; FC = os.path.join(W, f'fcd3_forecast_d3_{cyc}')
        kp = os.path.join(FC, 'pack', 'kofn.json')
        if not os.path.exists(kp): print(name, 'no kofn.json at', kp); continue
        K0 = json.load(open(kp)); mem = K0.get('members') or []
        issue = f'{cyc[:4]}-{cyc[4:6]}-{cyc[6:8]}T{cyc[8:10]}:00Z'
        M = [(m, 'b1', os.path.join(FC, f'm{j}', 'proto')) for j, m in enumerate(mem)]
        G = dict(boxes=[dict(id='b1', box=[128000.0, 856000.0, 206000.0, 946000.0])], ensemble=dict(members=mem))
        K = FK.ensemble(G, M, issue)
        cls = lambda KK: {c: sorted(e['segment'] for e in KK.get('segments') or [] if e.get('class') == c) for c in ('likely', 'possible')}
        before, after = cls(K0), cls(K)
        mi = {}
        for m, _, d in M:
            try:
                S = json.load(open(os.path.join(d, 'summary.json'))); mm, basis, off = FK.member_rain_after(d, S, FK._ts(issue))
                mi[m] = dict(rain_after_mm=round(mm, 1), basis=basis, issue_offset_h=round(off, 1))
            except Exception as e: mi[m] = dict(error=repr(e)[:120])
        out = dict(run=f'fcd3_forecast_d3_{cyc}', issue=issue, commit=sha, members=mem, member_rain=mi,
                   before=dict(likely=K0.get('likely'), possible=K0.get('possible')), after=dict(likely=K['likely'], possible=K['possible']),
                   same_lists=before == after, lists_before=before, lists_after=after,
                   left_over=[{k: e.get(k) for k in ('segment', 'road', 'town', 'members', 'hollow')} for e in K.get('left_over') or []],
                   under_water=[{k: e.get(k) for k in ('segment', 'road', 'town', 'members', 'k_all', 'class')} for e in K.get('under_water') or []],
                   under_water_n=K.get('under_water_n'),
                   # MID_STORM1 check (Amendment 4): every segment likely before is likely or 'under_water' after
                   likely_lost=sorted(set(before['likely']) - set(after['likely']) - {e['segment'] for e in K.get('under_water') or [] if e.get('class') == 'under_water'}),
                   segments=[{k: e.get(k) for k in ('segment', 'road', 'town', 'k', 'n', 'class', 'p_max', 'members')} for e in K['segments']])
        os.makedirs(os.path.join('results', name), exist_ok=True)
        json.dump(out, open(os.path.join('results', name, 'kofn_dry.json'), 'w'))
        print(name, 'before', out['before'], 'after', out['after'], 'same lists' if out['same_lists'] else 'lists differ', len(out['left_over']), 'left over;', out['under_water_n'], 'under water; likely lost', len(out['likely_lost']))


if __name__ == '__main__':
    if sys.argv[1] == 'turing': turing(sys.argv[2:])
