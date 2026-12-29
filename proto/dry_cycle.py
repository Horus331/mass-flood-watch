"""DRY_CYCLE1 replays (SWITCH_D3_PREREG.md Amendments 2-3): re-read a whole-District shadow run's members with the dry-cycle rule, off Turing
scratch, without solving anything. Reads only; writes results/<name>/kofn_dry.json (published to docs/proto/forecast/dry_cycle/ by the thread).
    python proto/dry_cycle.py turing dry_2026122600      # $LF_WORK/fcd3_forecast_d3_<cycle>/m<j>/proto, members from pack/kofn.json
Checks fixed before this ran: (a) 26 Dec 00Z gives 0 likely, 0 possible; (b) 25 Dec 18Z gives 0 likely; (c) every cycle issued from 23 Dec 12Z
to 24 Dec 06Z keeps the same likely and possible lists, segment for segment, as its committed k-of-n.
"""
import os, sys, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import forecast_kofn as FK


def _missing(d, S):
    """SPIN_ZERO1: hours the solver filled with zero rain (spin-up MRMS hour not on AWS yet, or a missing HRRR bucket): summary.json, else the
    run's meta.json found through <member>/OUTDIR, else the w9 solve log's 'spin-up: no MRMS' lines."""
    if S.get('rain_missing_hours') is not None: return S['rain_missing_hours']
    base = os.path.dirname(os.path.abspath(d))
    try:
        od = open(os.path.join(base, 'OUTDIR')).read().strip(); M = json.load(open(os.path.join(od, 'meta.json')))
        if 'rain_missing_hours' in M: return M['rain_missing_hours']
    except Exception: pass
    try: return ['log: ' + l.strip()[:120] for l in open(os.path.join(base, 'w9_solve.txt')) if 'no MRMS' in l or 'spin-up:' in l]
    except Exception: return None


def _products(d):
    """MRMS product per spin-up hour (inputs.rain_products by hour in the run's meta.json): a hour filled from RadarOnly is not 'missing'."""
    try:
        od = open(os.path.join(os.path.dirname(os.path.abspath(d)), 'OUTDIR')).read().strip(); M = json.load(open(os.path.join(od, 'meta.json')))
        rp = (M.get('inputs') or {}).get('rain_products') or M.get('rain_products')
        return (rp.get('by_hour') if isinstance(rp, dict) and 'by_hour' in rp else rp)
    except Exception: return None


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
                mi[m] = dict(rain_after_mm=round(mm, 1), basis=basis, issue_offset_h=round(off, 1), rain_missing_hours=_missing(d, S), rain_products=_products(d),
                             storm_start=S.get('storm_start'), rain_hourly_mean_mm=[round(float(x), 3) for x in (S.get('rain_hourly_mean_mm') or [])])   # RAIN_SOFAR1: member rain so far   # SPIN_ZERO1: spin-up hours not on AWS yet were solved as zero rain
            except Exception as e: mi[m] = dict(error=repr(e)[:120])
        out = dict(run=f'fcd3_forecast_d3_{cyc}', issue=issue, commit=sha, members=mem, member_rain=mi,
                   before=dict(likely=K0.get('likely'), possible=K0.get('possible')), after=dict(likely=K['likely'], possible=K['possible']),
                   same_lists=before == after, lists_before=before, lists_after=after,
                   left_over=[{k: e.get(k) for k in ('segment', 'road', 'town', 'members', 'hollow')} for e in K.get('left_over') or []],
                   under_water=[{k: e.get(k) for k in ('segment', 'road', 'town', 'members', 'drained', 'k_all', 'class', 'reason', 'hollow')} for e in K.get('under_water') or []],
                   hollow_likely=sorted(e['segment'] for e in K['segments'] if e.get('hollow') and e.get('class') == 'likely'),
                   possible_shown_as_under_water=sorted(e['segment'] for e in K['segments'] if e.get('shown_as') == 'under_water' and e.get('class') == 'possible' and False),
                   under_water_n=K.get('under_water_n'),
                   # MID_STORM1 check (Amendment 4): every segment likely before is likely or 'under_water' after
                   likely_lost=sorted(set(before['likely']) - set(after['likely']) - {e['segment'] for e in K.get('under_water') or [] if e.get('class') == 'under_water'}),
                   segments=[{k: e.get(k) for k in ('segment', 'road', 'town', 'k', 'n', 'class', 'p_max', 'members')} for e in K['segments']])
        uwc = {e['segment']: e for e in K.get('under_water') or []}
        out['likely_lost_strict'] = out['likely_lost']
        out['likely_lost_after_drained'] = [sg for sg in out['likely_lost'] if not (uwc.get(sg) or {}).get('reason')]
        # Amendment 5 (ii): depth (cm) from the issue hour on, every member, for each likely-before road not likely or under water now
        dep = {}
        for sg in out['likely_lost']:
            for m, _, d in M:
                try:
                    S = json.load(open(os.path.join(d, 'summary.json'))); g = json.load(open(os.path.join(d, 'segments.geojson')))
                    FH = S.get('frame_hours') or []; off = (FK._ts(issue) - FK._ts(S['storm_start'])).total_seconds() / 3600
                    q = next((f['properties'] for f in g['features'] if int(f['properties'].get('segment', -1)) == sg), None)
                    if not q: continue
                    dd = q.get('d') or []; ks = [k for k in range(len(dd)) if k < len(FH) and FH[k] >= off - 6]
                    dep.setdefault(str(sg), {})[m] = dict(p=q.get('p_close'), from_h=round(off - 6, 1), hours=[round(FH[k], 2) for k in ks][::max(1, len(ks) // 60)],
                                                          d_cm=[dd[k] for k in ks][::max(1, len(ks) // 60)])
                except Exception as e_: dep.setdefault(str(sg), {})[m] = dict(error=repr(e_)[:100])
        out['lost_depths'] = dep
        os.makedirs(os.path.join('results', name), exist_ok=True)
        json.dump(out, open(os.path.join('results', name, 'kofn_dry.json'), 'w'))
        print(name, 'before', out['before'], 'after', out['after'], 'same lists' if out['same_lists'] else 'lists differ', len(out['left_over']), 'left over;', out['under_water_n'], 'under water; likely lost', len(out['likely_lost']))


if __name__ == '__main__':
    if sys.argv[1] == 'turing': turing(sys.argv[2:])
