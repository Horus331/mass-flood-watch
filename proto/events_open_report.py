"""Open event-database storms, baseline report (docs/proto/events_open/PREREG_OPEN1.md section 1): per storm and pooled,
official and crowd labels apart: red-line hits (P >= 0.5), sites, flagged segments in the box; the 3 % rate beside.
Amendment 2 reruns (a2_v1) are reported apart from the first runs (base_v1).  Nothing is tuned on these numbers.

    python proto/events_open_report.py     -> docs/proto/events_open/RESULT_BASE.json and RESULT_BASE.md
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'proto', 'runoff')); import g5_eval as G5
SETS = [('base_v1', 'first runs (Amendment 1: 69 storms from Oct 2014)'), ('a2_v1', 'Amendment 2 reruns (re-set windows)')]


def one(dest):
    D = os.path.join(ROOT, 'docs', 'proto', 'events_open', dest)
    if not os.path.isdir(D): return None
    man = json.load(open(os.path.join(D, 'manifest.json'))) if os.path.exists(os.path.join(D, 'manifest.json')) else {}
    per, rows, flags, segs = {}, [], 0, 0
    for t in sorted(os.listdir(D)):
        p = os.path.join(D, t, 'score_v2.json')
        if not os.path.exists(p): continue
        d = json.load(open(p)); S, k, _ = G5.per_site(p, d['storm']); n = d['domains']['box']['n_segments']
        flags += k; segs += n
        o = [s for s in S if s[0] == 'official']; c = [s for s in S if s[0] == 'crowd']
        per[d['storm']] = dict(flags=k, segments=n, official=[len(o), sum(s[1] for s in o), sum(s[2] for s in o)],
                               crowd=[len(c), sum(s[1] for s in c), sum(s[2] for s in c)])
        rows += [dict(storm=d['storm'], cls=s[0], b_rh=s[1], g_rh=s[1], b_h3=s[2], g_h3=s[2]) for s in S]
    A = G5.pool(rows)
    return dict(dest=dest, collected=man.get('collected_utc'), storms=len(per), flags=flags, segments=segs,
                official={k: A['official'][k] for k in ('sites', 'base_rule_hits', 'base_h3')},
                crowd={k: A['crowd'][k] for k in ('sites', 'base_rule_hits', 'base_h3')}, per_storm=per)


def main():
    R = {d: one(d) for d, _ in SETS}
    L = ['# Open storms: baseline at the deployed settings (proto/events_open_report.py)', '',
         'Red-line = P >= 0.5. Official = NWS, NOAA Storm Events, news or town record, curated; crowd = SeeClickFix 311 or MassDOT wet-road crash.',
         'Nothing is tuned on these numbers. Changes under 5 points are possible noise.', '']
    for d, about in SETS:
        X = R[d]
        if not X: L.append(f'## {d}: not collected yet'); L.append(''); continue
        f = lambda Y, k: f"{Y[k]:.0f}/{Y['sites']} = {Y[k] / max(Y['sites'], 1):.1%}"
        L += [f'## {d}: {about}', '', f"- {X['storms']} storms with a score (collected {X['collected']}).",
              f"- Official: {X['official']['sites']} sites; red-line {f(X['official'], 'base_rule_hits')}; 3 % rate {f(X['official'], 'base_h3')}.",
              f"- Crowd: {X['crowd']['sites']} sites; red-line {f(X['crowd'], 'base_rule_hits')}; 3 % rate {f(X['crowd'], 'base_h3')}.",
              f"- Red-line flags {X['flags']} of {X['segments']} segments in the boxes ({X['flags'] / max(X['segments'], 1):.2%}).", '',
              '| storm | flags | official sites / red-line / 3 % | crowd sites / red-line / 3 % |', '|---|---|---|---|']
        L += [f"| {s} | {v['flags']} | {v['official'][0]} / {v['official'][1]:.0f} / {v['official'][2]:.0f} | {v['crowd'][0]} / {v['crowd'][1]:.0f} / {v['crowd'][2]:.0f} |"
              for s, v in sorted(X['per_storm'].items())]
        L.append('')
    json.dump(R, open(os.path.join(ROOT, 'docs', 'proto', 'events_open', 'RESULT_BASE.json'), 'w'), indent=1)
    open(os.path.join(ROOT, 'docs', 'proto', 'events_open', 'RESULT_BASE.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:12]))


if __name__ == '__main__':
    main()
