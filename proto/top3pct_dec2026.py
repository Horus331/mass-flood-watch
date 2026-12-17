"""Dec 14-15 forward test, check 6 / 13(c) (docs/proto/prospective/dec2026/PREREG.md item 6): the top 3 % of District 3 road segments in the
frozen whole-District run, ranked by peak depth from the rain-onset frame on minus the depth at that frame (forecast.onset_frame, the
no-onset rule of CHANGE_2026-12-13). Reads only; run on Turing where the run output sits.

    python proto/top3pct_dec2026.py turing top3pct_2026121306      # $LF_WORK/fcd3_forecast_d3_2026121306/m0/proto -> results/<name>/top3pct.json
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
    n = math.ceil(share * len(rows))
    return dict(onset_frame=i0, frame_hours=fh, segments_total=len(rows), listed=n, positive_scores=sum(r['score_cm'] > 0 for r in rows),
                min_listed_score_cm=rows[n - 1]['score_cm'] if n else None, top=rows[:n])


def turing(names):
    W = os.environ.get('LF_WORK') or os.path.expanduser('~/scratch/lisflood')
    sha = subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
    for name in names:
        cyc = name.split('_')[-1]; run = f'fcd3_forecast_d3_{cyc}'
        pdirs = sorted(glob.glob(os.path.join(W, run, 'm0', 'proto')))
        if not pdirs: print(name, 'no m0 output under', os.path.join(W, run)); continue
        out = dict(run=run, member='m0', pdir=pdirs[0], commit=sha, share=SHARE, prereg='docs/proto/prospective/dec2026/PREREG.md item 6',
                   **rank(pdirs[0]))
        os.makedirs(os.path.join('results', name), exist_ok=True)
        json.dump(out, open(os.path.join('results', name, 'top3pct.json'), 'w'), indent=1)
        print(name, out['segments_total'], 'segments;', out['listed'], 'listed;', out['positive_scores'], 'with a rise; onset frame', out['onset_frame'])


if __name__ == '__main__':
    if sys.argv[1] == 'turing': turing(sys.argv[2:])
