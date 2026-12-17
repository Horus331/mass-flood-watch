"""Score the 14-15 Dec 2026 forward test (docs/proto/prospective/dec2026/PREREG.md) with what the repo and public radar hold.

Inputs (all read-only): radar_hourly.json (proto/prospective_dec2026_radar.py), the storm archive
docs/proto/archive/20261214_arc20261214/ (storm.json, forecast/<cycle>/kofn.csv, CRITICAL.csv), the live report archive
docs/site/data/live/validation.json, and the git history of docs/site/data/live/gauges.json (hourly USGS stage).
Output: docs/proto/prospective/dec2026/score_prelim.json. No model setting, archive file or label file is changed.
"""
import os, sys, csv, json, math, subprocess, datetime as dt
from pyproj import Transformer
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
D = os.path.join(ROOT, 'docs', 'proto', 'prospective', 'dec2026')
ARC = os.path.join(ROOT, 'docs', 'proto', 'archive', '20261214_arc20261214')
TF = Transformer.from_crs(4326, 26986, always_xy=True)
CAP = '2026-12-16T12:00Z'
STUCK = ('WARE RIVER NEAR BARRE', 'EAST BRANCH TULLY')
REGULATED = ('WESTVILLE', 'EAST BRIMFIELD', 'WEST HILL', 'EAST PEPPERELL')
RISE_FROM = '2026-12-14T22:00Z'


def utc(s):
    s = s.replace('Z', '+00:00'); t = dt.datetime.fromisoformat(s)
    return t.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')


def flagged_segments():
    S = json.load(open(os.path.join(ARC, 'storm.json'))); out = []
    for c in S['cycles']:
        p = os.path.join(ARC, c['dir'], 'kofn.csv')
        for r in (csv.DictReader(open(p)) if os.path.exists(p) else []):
            out.append(dict(cycle=c['cycle'], seg=int(r['segment']), road=r['road'], town=r['town'], cls=r['cls'], k=int(r['k']),
                            p_max=float(r['p_max']), x=float(r['x']), y=float(r['y'])))
    return S, out


def gauge_rises():
    log = subprocess.run(['git', '-C', ROOT, 'log', '--format=%H', '--since=2026-12-14T00:00Z', '--', 'docs/site/data/live/gauges.json'],
                         capture_output=True, text=True).stdout.split()
    st, meta = {}, {}
    for h in log:
        try: G = json.loads(subprocess.run(['git', '-C', ROOT, 'show', f'{h}:docs/site/data/live/gauges.json'], capture_output=True, text=True).stdout)
        except Exception: continue
        for g in G.get('gauges', []):
            s = g['site']; meta[s] = dict(name=g['name'], action_ft=((g.get('nwps') or {}).get('action_ft')))
            for t, v in ((g.get('stage_ft') or {}).get('hourly_max') or []):
                if v is not None: st.setdefault(s, {})[t] = max(v, st.get(s, {}).get(t, -1e9))
    rows = []
    for s, H in st.items():
        ts = sorted(H)
        base = [H[t] for t in ts if t <= RISE_FROM]
        if not base: continue
        b = base[-1]; after = [(H[t], t) for t in ts if t > RISE_FROM]
        if not after: continue
        pk, pt = max(after); n = meta[s]['name']
        tag = 'stuck' if any(k in n for k in STUCK) else 'regulated' if any(k in n for k in REGULATED) else ''
        rows.append(dict(site=s, name=n, stage_at_start_ft=b, peak_ft=pk, peak_t=pt, rise_m=round((pk - b) * 0.3048, 2), tag=tag,
                         action_ft=meta[s]['action_ft'], hours=len(ts)))
    return sorted(rows, key=lambda r: -r['rise_m'])


def main():
    R = json.load(open(os.path.join(D, 'radar_hourly.json')))
    S, F = flagged_segments()
    cyc = [c['cycle'] for c in S['cycles']]
    first2 = R['first_over_2mm']                       # hour ENDING; rain over 2 mm fell in the hour before it
    rain_start = (dt.datetime.strptime(first2, '%Y-%m-%dT%H:%MZ') - dt.timedelta(hours=1)).strftime('%Y-%m-%dT%H:%MZ')
    issue = max([c for c in cyc if c.replace(':00Z', ':00Z') <= rain_start])
    m1 = (dt.datetime.strptime(R['first_mean_1mmh'], '%Y-%m-%dT%H:%MZ') - dt.timedelta(hours=1)).strftime('%Y-%m-%dT%H:%MZ')
    issue2 = max([c for c in cyc if c <= m1])
    ic = next(c for c in S['cycles'] if c['cycle'] == issue)
    # reports (check 2 sources: LSR, Storm Events, MassDOT events log; SeeClickFix is shown apart, descriptively)
    V = json.load(open(os.path.join(ROOT, 'docs', 'site', 'data', 'live', 'validation.json')))
    rep = []
    for r in V.get('recent_48h', []):
        t = utc(r['t']); x, y = TF.transform(r['lon'], r['lat'])
        near = sorted(((math.hypot(f['x'] - x, f['y'] - y), f) for f in F), key=lambda z: z[0])
        crit = list(csv.DictReader(open(os.path.join(ARC, 'forecast', 'CRITICAL.csv'))))
        cd = sorted(((math.hypot(*(a - b for a, b in zip(TF.transform(float(c['lon']), float(c['lat'])), (x, y)))), c) for c in crit),
                    key=lambda z: z[0])
        rep.append(dict(id=r['id'], src=r['src'], town=r['town'], t=t, category=r.get('category'), in_rule_window=t <= CAP,
                        nearest_flagged_m=round(near[0][0]) if near else None,
                        nearest_flagged=(dict(seg=near[0][1]['seg'], road=near[0][1]['road'], cycle=near[0][1]['cycle'], cls=near[0][1]['cls'])
                                         if near else None),
                        nearest_critical_m=round(cd[0][0]), nearest_critical=dict(source=cd[0][1]['source'], id=cd[0][1]['id'], road=cd[0][1]['road']),
                        within_30m_critical=[c['source'] for d_, c in cd if d_ <= 30],
                        east_park_terrace_150m=any(f['seg'] == 24147 and d_ <= 150 for d_, f in near)))
    check2_reports = [r for r in rep if r['src'] in ('lsr', 'stormevents', 'massdot')]
    out = dict(
        made=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), status='preliminary',
        issue_cycle=issue, issue_rule=f'last cycle at or before {rain_start} (radar first over 2 mm in the hour ending {first2})',
        issue_cycle_result=dict(likely=ic['likely_closed'], possible=ic['possible'],
                                segments=[f for f in F if f['cycle'] == issue]),
        second_reading_cycle=issue2,
        check1=dict(max_24h_mm=R['max_24h_in_window']['mm'], ending=R['max_24h_in_window']['ending'], threshold_mm=25,
                    applies=R['max_24h_in_window']['mm'] < 25,
                    note='24 h radar maximum over 25 mm, so the false-alarm-only rule does not apply; check 2 decides'),
        check11=dict(report_cap=CAP, last_hour_over_2mm=R['last_over_2mm'], first_mean_1mmh_hour_ending=R['first_mean_1mmh']),
        storm_total=R['d3_total_14_12z_to_17_00z'],
        check2=dict(located_reports_from_check2_sources=len(check2_reports),
                    note='LSR and Storm Events are collected by archive_followup.yml once the evidence window is 24 h old; '
                         'this session cannot reach IEM. MassDOT events log: no flood event 14-17 Dec.'),
        seeclickfix_descriptive=rep,
        all_flagged_by_cycle={c: [f for f in F if f['cycle'] == c] for c in cyc},
        check3_gauges=gauge_rises(),
        pending=['check 2/6/13: LSR and Storm Events from archive_followup.yml',
                 'check 6 and 13(c): top3pct.csv was never written (needs a Turing collect job on the 13 Dec 06Z District run)',
                 'check 3: modelled rises of the issue run and bands I/III', 'check 8: per-member maxima (kofn_meta.json)'])
    json.dump(out, open(os.path.join(D, 'score_prelim.json'), 'w'), indent=1)
    print(json.dumps({k: out[k] for k in ('issue_cycle', 'issue_rule', 'second_reading_cycle', 'check1', 'check11', 'check2')}, indent=1))
    print(json.dumps(out['issue_cycle_result'], indent=1))
    for r in rep: print(r)
    for g in out['check3_gauges'][:14]: print(g)


if __name__ == '__main__':
    main()
