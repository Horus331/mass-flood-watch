"""Open event-database storms, baseline report (docs/proto/events_open/PREREG_OPEN1.md section 1): per storm and pooled,
official and crowd labels apart: red-line hits (P >= 0.5), sites, flagged segments in the box; the 3 % rate beside.
Amendment 2 reruns (a2_v1) are reported apart from the first runs (base_v1).  Nothing is tuned on these numbers.

    python proto/events_open_report.py     -> docs/proto/events_open/RESULT_BASE.json and RESULT_BASE.md
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'proto', 'runoff')); import g5_eval as G5
SETS = [('base_v1', 'first runs (Amendment 1: 69 storms from Oct 2014)'), ('a2_v1', 'Amendment 2 reruns (re-set windows)'),
        ('rcpeak_v1', 'base_v1 re-posted with PROTO_RC_PEAK=after_onset (PRERAIN_PEAK1, shadow; not the scoring default)'),
        ('bw0_v1', 'SCORE_START0: the 15 storms that start in rain, re-run with LF_BASEFLOW_WATER=0 (pin 45adfa29; only these 15)'),
        ('aq1_d_v1', 'AQUEDUCT1 step d: the same 15 with channels30_v3 (no buried aqueducts), LF_BASEFLOW_WATER=0 (pin 9f506ce3)'),
        ('aq1_d2_v1', 'AQUEDUCT1 step d2: the same 15 with channels30_v3 and start water on (pin 9f506ce3)'),
        ('cc_base_v1', 'BRIDGE_START1 mend arm: base_v1 re-posted with PROTO_CHAN_CREST=1 (shadow)'), ('cc_bw0_v1', 'BRIDGE_START1 mend arm: bw0_v1 re-posted with PROTO_CHAN_CREST=1'),
        ('cc_d2_v1', 'BRIDGE_START1 mend arm: aq1_d2_v1 re-posted with PROTO_CHAN_CREST=1')]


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


def cut_depth(dest):
    """CUT_DEPTH1 (30 Dec 2026, descriptive; printed beside every 3 % rate): from each storm's segpd.json (p_close, depth) and score_v2.json,
    the depth at the 3 % cut (the k-th segment by score_v2.rank_key, k = round(0.03 n)), the share of the 3 % list at 5 cm or more, the
    official 3 % hits whose own road holds 5 cm or more, and the official sites with under 1 cm on their own road.  Sites are read by their
    label id in segpd.json matches; a site without matched segments counts as under 1 cm."""
    import numpy as np
    sys.path.insert(0, os.path.join(ROOT, 'proto')); import score_v2 as SV
    D = os.path.join(ROOT, 'docs', 'proto', 'events_open', dest); cuts, lst, lst5, hit, hit5, off, off1 = [], 0, 0, 0, 0, 0, 0
    for t in sorted(os.listdir(D)) if os.path.isdir(D) else []:
        ps, pg = os.path.join(D, t, 'score_v2.json'), os.path.join(D, t, 'segpd.json')
        if not (os.path.exists(ps) and os.path.exists(pg)): continue
        d = json.load(open(ps)); g = json.load(open(pg)); n = d['domains']['box']['n_segments']; k = int(round(0.03 * n))
        dep = np.asarray(g['depth'], float); key = SV.rank_key(g['p'], dep); o = np.argsort(-key, kind='mergesort')
        top = dep[o[:k]] if k else dep[:0]; top = np.concatenate([top, np.zeros(max(0, k - len(top)))])
        cuts.append(float(top[-1]) if k else 0.0); lst += k; lst5 += int((top >= 0.05).sum())
        depth_of = dict(zip(g['segment'], g['depth'])); M = {}
        for k_, v_ in g.get('matches', {}).items(): M.setdefault(k_.split(':', 1)[-1], []).extend(v_)
        S, _, _ = G5.per_site(ps, d['storm'])
        for (cl, rh, h3), site in zip(S, d['domains']['box']['sites']):
            if cl != 'official': continue
            dd = max([depth_of.get(int(x), 0.0) for x in M.get(site['id'], [])] or [0.0]); off += 1; off1 += dd < 0.01
            hit += h3; hit5 += h3 * (dd >= 0.05)
    if not cuts: return None
    c = sorted(cuts); med = c[len(c) // 2] if len(c) % 2 else 0.5 * (c[len(c) // 2 - 1] + c[len(c) // 2])
    return dict(storms=len(cuts), median_cut_depth_cm=round(100 * med, 1), storms_cut_under_5cm=sum(x < 0.05 for x in cuts),
                list_share_5cm=round(lst5 / max(lst, 1), 3), official_hits=round(hit, 1), official_hits_5cm=round(hit5, 1),
                official_sites=off, official_sites_under_1cm=off1)


def main():
    R = {d: one(d) for d, _ in SETS}
    for d in R:
        if R[d]: R[d]['cut_depth'] = cut_depth(d)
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
              f"- Red-line flags {X['flags']} of {X['segments']} segments in the boxes ({X['flags'] / max(X['segments'], 1):.2%}).",
              (lambda C: f"- Beside the 3 % rate (CUT_DEPTH1): depth at the 3 % cut, median {C['median_cut_depth_cm']} cm over {C['storms']} storms (under 5 cm in {C['storms_cut_under_5cm']}); "
                         f"{C['list_share_5cm']:.0%} of the 3 % list at 5 cm or more; official 3 % hits with 5 cm or more on their road {C['official_hits_5cm']:.0f} of {C['official_hits']:.0f}; "
                         f"official sites with under 1 cm on their road {C['official_sites_under_1cm']} of {C['official_sites']}." if C else '- CUT_DEPTH1: no segpd.json files')(X.get('cut_depth')), '',
              '| storm | flags | official sites / red-line / 3 % | crowd sites / red-line / 3 % |', '|---|---|---|---|']
        L += [f"| {s} | {v['flags']} | {v['official'][0]} / {v['official'][1]:.0f} / {v['official'][2]:.0f} | {v['crowd'][0]} / {v['crowd'][1]:.0f} / {v['crowd'][2]:.0f} |"
              for s, v in sorted(X['per_storm'].items())]
        L.append('')
    json.dump(R, open(os.path.join(ROOT, 'docs', 'proto', 'events_open', 'RESULT_BASE.json'), 'w'), indent=1)
    open(os.path.join(ROOT, 'docs', 'proto', 'events_open', 'RESULT_BASE.md'), 'w').write('\n'.join(L) + '\n')
    print('\n'.join(L[:12]))


if __name__ == '__main__':
    main()
