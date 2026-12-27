"""Dec 14-15 forward test, check 6 / 13(c) (docs/proto/prospective/dec2026/PREREG.md item 6): the top 3 % of District 3 road segments in the
frozen whole-District run, ranked by peak depth from the rain-onset frame on minus the depth at that frame (forecast.onset_frame, the
no-onset rule of CHANGE_2026-12-13). Reads only; run on Turing where the run output sits.

    python proto/top3pct_dec2026.py turing top3pct_2026121306      # $LF_WORK/fcd3_forecast_d3_2026121306/m0/proto -> results/<name>/top3pct.json
    python proto/top3pct_dec2026.py turing top3pct_spreadoff_2026122712   # shadow run fcd3_spreadoff_2026122712 (SPREAD_ARM1)
"""
import glob, json, math, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import forecast as FC

SHARE = 0.03


def rank(pdir, share=SHARE):
    S = json.load(open(os.path.join(pdir, 'summary.json'))); g = json.load(open(os.path.join(pdir, 'segments.geojson')))
    rain = S.get('rain_hourly_mean_mm') or []; fh = (S.get('frame_min') or 0) / 60
    if not fh:
        nd = max((len(f['properties'].get('d') or []) for f in g['features']), default=0)
        fh = len(rain) / (nd - 1) if rain and nd > 1 else 0.5
    i0 = FC.onset_frame(rain, fh, S.get('frame_hours'))
    rows = []
    for f in g['features']:
        q = f['properties']; d = [v if v is not None else 0 for v in (q.get('d') or [])]
        score = (max(d[i0:]) - d[i0]) if len(d) > i0 else 0.0
        rows.append(dict(segment=int(q['segment']), score_cm=round(float(score), 2), road=q.get('road') or '', town=q.get('town') or '',
                         p_close=round(float(q.get('p_close') or 0), 3)))
    rows.sort(key=lambda r: (-r['score_cm'], r['segment']))
    # the share is of the District's road segments (summary segments_in_box), not of the segments the run wrote: segments.geojson holds
    # only segments that got water (924 of 45,099 on 13 Dec 06Z; the first list of 18 Dec took 3 % of 924 by mistake).  Segments with no
    # rise all tie at 0 and are not listed, so when fewer than the budget rose, the list is every segment that rose.
    N = int(S.get('segments_in_box') or 0) or len(rows); budget = math.ceil(share * N)
    pos = sum(r['score_cm'] > 0 for r in rows); n = min(budget, pos)
    return dict(onset_frame=i0, frame_hours=fh, segments_total=N, segments_with_water=len(rows), budget=budget, listed=n, positive_scores=pos,
                listed_share=n / N if N else None, min_listed_score_cm=rows[n - 1]['score_cm'] if n else None, top=rows[:n])


def run_for(name):
    """top3pct_<cycle> -> the live District run fcd3_forecast_d3_<cycle> (as before); top3pct_<prefix>_<cycle> -> the shadow run
    fcd3_<prefix>_<cycle> (27 Dec, SPREAD_ARM1 check iii: e.g. top3pct_spreadoff_2026122712 -> fcd3_spreadoff_2026122712)."""
    parts = name.split('_'); cyc = parts[-1]
    pfx = '_'.join(parts[1:-1]) if len(parts) > 2 and parts[0] == 'top3pct' else 'forecast_d3'
    return f'fcd3_{pfx}_{cyc}'


def turing(names):
    W = os.environ.get('LF_WORK') or os.path.expanduser('~/scratch/lisflood')
    sha = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    for name in names:
        run = run_for(name); cyc = name.split('_')[-1]
        pdirs = sorted(glob.glob(os.path.join(W, run, 'm0', 'proto')))
        if not pdirs: print(name, 'no m0 output under', os.path.join(W, run)); continue
        out = dict(run=run, member='m0', pdir=pdirs[0], commit=sha, share=SHARE, prereg='docs/proto/prospective/dec2026/PREREG.md item 6',
                   **rank(pdirs[0]))
        os.makedirs(os.path.join('results', name), exist_ok=True)
        json.dump(out, open(os.path.join('results', name, 'top3pct.json'), 'w'), indent=1)
        print(name, out['segments_total'], 'segments;', out['listed'], 'listed;', out['positive_scores'], 'with a rise; onset frame', out['onset_frame'])


if __name__ == '__main__':
    if sys.argv[1] == 'selftest':
        assert run_for('top3pct_2026122712') == 'fcd3_forecast_d3_2026122712'
        assert run_for('top3pct_spreadoff_2026122712') == 'fcd3_spreadoff_2026122712'
        assert run_for('top3pct_wet_raw_2026122718') == 'fcd3_wet_raw_2026122718'
        print('top3pct selftest ok')
    if sys.argv[1] == 'turing': turing(sys.argv[2:])
