"""D10_RANK1 (26 Dec 2026): the ranking score of EVERY road in the whole-District run, not only a top-3 % list, so later scoring can use
similar-traffic groups and road-length budgets.  Score = forecast.onset_frame rule, as proto/top3pct_dec2026.py: peak depth from the
rain-onset frame on minus the depth at that frame (cm).  One row per segment in the run box (45,099); roads with no water in the run tie at 0
and are marked never_wet.  Reads model output only; no flood report or label is opened.  Run on Turing where the output sits.

    python proto/rank_dump.py turing rankdump_d10 rankdump_2026122406
      rankdump_d10          -> $LF_WORK/run_dec2026_24_proto_d10_dec2026_24_radar/out (radar run, Op note 77); prototype.py is run on it
                               first (settings as forecast_d3.slurm's post: results consistent, closures from rain start, --storm forecast)
      rankdump_<YYYYmmddHH> -> $LF_WORK/fcd3_forecast_d3_<cycle>/m0/proto (the District run's issue member, already post-processed)
    -> results/<name>/rank_all.json: columns + rows [segment, score_cm, p_close, h30_h, never_wet], sorted by (-score, segment), with the
       3 % budget, the cut score and how many roads tie at the cut.
"""
import glob, json, math, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import top3pct_dec2026 as T

D10_RUN = 'run_dec2026_24_proto_d10_dec2026_24_radar'


def dump(pdir, share=0.03):
    S = json.load(open(os.path.join(pdir, 'summary.json'))); g = json.load(open(os.path.join(pdir, 'segments.geojson')))
    N = int(S.get('segments_in_box') or 0)
    r = T.rank(pdir, share); wet = {}
    rain = S.get('rain_hourly_mean_mm') or []; i0 = r['onset_frame']
    for f in g['features']:
        q = f['properties']; d = [v if v is not None else 0 for v in (q.get('d') or [])]
        wet[int(q['segment'])] = dict(score=round(float((max(d[i0:]) - d[i0]) if len(d) > i0 else 0.0), 2), p=round(float(q.get('p_close') or 0), 4),
                                      h30=q.get('h30_h', q.get('h30')))
    # roster: the run box's road segments (ids are NOT 0..N-1: they run to 52,696); docs/proto/drains/drain_est_d3.csv lists exactly the
    # 45,099 segments of the District run box (26 Dec: the first dump used range(N) and lost every road with an id >= 45,099, D10's 45406 among them)
    import csv as _csv
    roster = [int(r['segment']) for r in _csv.DictReader(open(os.path.join(os.path.dirname(HERE), 'docs', 'proto', 'drains', 'drain_est_d3.csv')))]
    assert len(roster) == N, (len(roster), N)
    rows = [[s, wet[s]['score'] if s in wet else 0.0, wet[s]['p'] if s in wet else 0.0, wet[s]['h30'] if s in wet else None, 0 if s in wet else 1]
            for s in roster]
    out_of_roster = sorted(set(wet) - set(roster))
    rows.sort(key=lambda x: (-x[1], x[0]))
    budget = math.ceil(share * N); cut = rows[budget - 1][1] if N else None
    return dict(columns=['segment', 'score_cm', 'p_close', 'h30_h', 'never_wet'], segments_total=N, segments_with_water=len(wet),
                wet_not_in_roster=len(out_of_roster), wet_not_in_roster_ids=out_of_roster[:20], onset_frame=i0, rain_hours=len(rain), budget=budget,
                cut_score_cm=cut, above_cut=sum(x[1] > cut for x in rows) if N else None, tie_at_cut=sum(x[1] == cut for x in rows) if N else None,
                p_ge_50=sorted(x[0] for x in rows if x[2] >= 0.5), rows=rows)


def turing(names):
    W = os.environ.get('LF_WORK') or os.path.expanduser('~/scratch/lisflood')
    sha = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    for name in names:
        try: one(W, sha, name)
        except Exception as e: print(name, 'FAILED:', repr(e)[:300])      # one failed run does not stop the next


def one(W, sha, name):
    if True:
        tag = name.split('_', 1)[1]
        if tag == 'd10':
            out = os.path.join(W, D10_RUN, 'out'); pdir = os.path.join(W, D10_RUN, 'proto_rank')
            if not os.path.exists(os.path.join(pdir, 'segments.geojson')):
                env = dict(os.environ, PROTO_RES_CONSISTENT='1', PROTO_RC_START_H='rain', PROTO_FRAME_PNG='0')
                subprocess.run([sys.executable, os.path.join(HERE, 'prototype.py'), '--run-dir', out, '--out', pdir, '--storm', 'forecast'], env=env, check=True)
        else:
            pdir = (sorted(glob.glob(os.path.join(W, f'fcd3_forecast_d3_{tag}', 'm0', 'proto'))) or [None])[0]
            if not pdir: print(name, 'no m0 output'); return
        D = dict(name=name, pdir=pdir, commit=sha, rule='peak depth from the rain-onset frame on minus depth at onset (forecast.onset_frame)', **dump(pdir))
        os.makedirs(os.path.join('results', name), exist_ok=True)
        json.dump(D, open(os.path.join('results', name, 'rank_all.json'), 'w'), separators=(',', ':'))
        print(name, D['segments_total'], 'rows;', D['segments_with_water'], 'with water; cut', D['cut_score_cm'], 'cm;', D['tie_at_cut'],
              'tie at the cut; p>=0.5:', len(D['p_ge_50']))


if __name__ == '__main__':
    if sys.argv[1] == 'turing': turing(sys.argv[2:])
