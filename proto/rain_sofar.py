"""RAIN_SOFAR1 (28 Dec PREREG Op notes 55, 56, 64; shadow only, no flood reports read).

Do the lagged forecast members whose rain so far matches measured rain pick the roads the model closes on measured rain better than 2 of 8?

    python proto/rain_sofar.py            # reads docs/proto/turing/rainsofar_<cycle>/kofn_dry.json and the D10 runs, writes
                                          # docs/proto/forecast/RAIN_SOFAR1.json and prints the table

Truth for a cycle: roads at P >= 0.5 in the measured-rain run of its storm (D10 for 24 Dec, D10_28 for 28 Dec) that first reach 30 cm after
the cycle's issue hour (first-30 times from each run's REPORT.md, matched to roads by road, town and hours over 30 cm).
Rules, all on the issue-hour replay (DRY_CYCLE1 / MID_STORM1 rule, proto/dry_cycle.py):
  A  likely = closed in >= 2 of the 8 members (as live);
  B  likely = >= 2 votes among members whose District mean rain from the first member's start to the issue hour is within 15 % of Pass2
     over the same hours (Pass2 = the measured-rain run's own hourly District mean, hours ending at or before the issue hour); A when fewer than
     3 members qualify, and A when Pass2 so far is under 10 mm (rain test skipped);
  C  the issue-cycle member alone (the newest member, which runs the whole remaining storm).
Scores per cycle: shared / union with truth, true closures kept, roads listed (and share of the 45,099). Counts are printed beside every share:
the truths are 10 and 12 roads, so one road moves a share by 8-10 points.
Pass (fixed in Op note 55 before any D10_28 result): B's shared / union beats A's by >= 0.05 in the median over cycles AND B keeps >= 90 % of
the true closures A finds, on BOTH storms. Otherwise not adopted. Likely / possible counts only; never claimed as a 3 % gain.
"""
import os, re, json, statistics as st
import datetime as dt
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
T = os.path.join(ROOT, 'docs', 'proto', 'turing')
STORM = {'24': ('d10_dec2026_24_radar', ['2026122406', '2026122412', '2026122418', '2026122500']),
         '28': ('d10_dec2026_28_radar', ['2026122812', '2026122818', '2026122900'])}
N_ROADS = 45099


def ts(s):
    s = s.replace('Z', '')
    for f in ('%Y-%m-%dT%H:%M', '%Y-%m-%dT%H'):
        try: return dt.datetime.strptime(s, f)
        except ValueError: pass
    raise ValueError(s)


def truth(run):
    """{segment id: first-30 time} for roads at P >= 0.5 in a measured-rain run."""
    import sys; sys.path.insert(0, HERE); import forward_score as F, csv
    ro = F.roster(); d = os.path.join(T, run)
    p = json.load(open(os.path.join(d, 'seg.json')))['p_depth']; h30 = json.load(open(os.path.join(d, 'h30.json')))
    S = json.load(open(os.path.join(d, 'summary.json'))); t0 = ts(S['storm_start'])
    info = {int(r['segment']): (r['road'] or '(unnamed)', r['town']) for r in csv.DictReader(open(F.FEAT))}
    ids = [ro[i] for i, v in enumerate(p) if v is not None and float(v) >= 0.5]
    rows = []
    for l in open(os.path.join(d, 'REPORT.md')):
        m = re.match(r'\| \d+ \| ([01]\.\d\d) \| (.*?) \| (.*?) \|(.*)', l)
        if not m: continue
        a = re.search(r'over 30 cm for ([\d.]+) h', m.group(4)); b = re.search(r'30 cm reached ([\d.]+) h', m.group(4))
        if a and b: rows.append((m.group(2).strip(), m.group(3).strip(), float(a.group(1)), float(b.group(1))))
    out = {}
    for s in ids:
        road, town = info.get(s, ('?', '?')); hh = round(float(h30.get(str(s), -1)), 1)
        hit = [r for r in rows if r[0] == road and r[1] == town and abs(r[2] - hh) < 0.05]
        if len(hit) != 1: raise SystemExit(f'{run}: cannot place road {s} ({road}, {town}, {hh} h over 30 cm) in REPORT.md: {hit}')
        out[s] = t0 + dt.timedelta(hours=hit[0][3])
    return out, S


def sofar(series, start, a, b):
    """Sum of the hourly values for the hours ending in (a, b]; series[i] is the hour ending start + i + 1."""
    return sum(v for i, v in enumerate(series) if a < start + dt.timedelta(hours=i + 1) <= b)


def score(rule, tr):
    sh = len(rule & tr); un = len(rule | tr)
    return dict(listed=len(rule), share_flagged=round(len(rule) / N_ROADS, 4), kept=sh, truth=len(tr), shared_over_union=round(sh / un, 3) if un else None)


def main():
    out = dict(rule='28 Dec PREREG Op note 55 (with Op note 56 wording)', storms={})
    for sk, (run, cycles) in STORM.items():
        TR, S10 = truth(run); s10 = ts(S10['storm_start']); p2 = S10.get('rain_hourly_mean_mm') or []
        res = []
        for c in cycles:
            f = os.path.join(T, f'rainsofar_{c}', 'kofn_dry.json')
            if not os.path.exists(f): res.append(dict(cycle=c, missing=True)); continue
            K = json.load(open(f)); issue = ts(K['issue']); mem = K['members']; MR = K['member_rain']
            first = min(ts(m) for m in mem)
            P2 = sofar(p2, s10, first, issue)
            ms = {}
            for m in mem:
                r = MR.get(m) or {}
                if r.get('rain_hourly_mean_mm') and r.get('storm_start'): ms[m] = sofar(r['rain_hourly_mean_mm'], ts(r['storm_start']), first, issue)
            votes = {e['segment']: set(e.get('members') or []) for e in K['segments']}
            A = {s for s, v in votes.items() if len(v) >= 2}
            q = [m for m, v in ms.items() if P2 > 0 and abs(v / P2 - 1) <= 0.15]
            if P2 < 10: B, how = A, 'A (Pass2 so far under 10 mm: rain test skipped)'
            elif len(q) < 3: B, how = A, f'A ({len(q)} members within 15 %, fewer than 3)'
            else: B, how = {s for s, v in votes.items() if len(v & set(q)) >= 2}, f'2 votes among {len(q)} members within 15 %'
            newest = max(mem, key=ts); C = {s for s, v in votes.items() if newest in v}
            tr = {s for s, t in TR.items() if t > issue}
            res.append(dict(cycle=c, issue=K['issue'], pass2_sofar_mm=round(P2, 1), member_sofar_mm={m: round(v, 1) for m, v in ms.items()},
                            qualifying=q, B_is=how, truth_after_issue=sorted(tr), A=score(A, tr), B=score(B, tr), C=score(C, tr), C_member=newest,
                            B_keeps_of_A=(f'{len(B & A & tr)}/{len(A & tr)}' if A & tr else 'A finds none')))
        ok = [r for r in res if not r.get('missing') and r['truth_after_issue']]
        if ok:
            dA = [r['A']['shared_over_union'] or 0 for r in ok]; dB = [r['B']['shared_over_union'] or 0 for r in ok]
            kA = sum(r['A']['kept'] for r in ok); kBA = sum(int(r['B_keeps_of_A'].split('/')[0]) for r in ok if '/' in r['B_keeps_of_A'])
            mark = dict(median_gain=round(st.median(dB) - st.median(dA), 3), gain_ok=st.median(dB) - st.median(dA) >= 0.05,
                        keeps=f'{kBA}/{kA}', keeps_ok=(kA == 0) or kBA >= 0.9 * kA)
        else: mark = dict(note='no cycle with truth after issue yet')
        out['storms'][sk] = dict(run=run, truth_roads=len(TR), cycles=res, mark=mark)
    m24, m28 = out['storms']['24']['mark'], out['storms']['28']['mark']
    out['adopted'] = bool(m24.get('gain_ok') and m24.get('keeps_ok') and m28.get('gain_ok') and m28.get('keeps_ok'))
    os.makedirs(os.path.join(ROOT, 'docs', 'proto', 'forecast'), exist_ok=True)
    json.dump(out, open(os.path.join(ROOT, 'docs', 'proto', 'forecast', 'RAIN_SOFAR1.json'), 'w'), indent=1, default=str)
    for sk, v in out['storms'].items():
        print(f"storm {sk}: truth {v['truth_roads']} roads; mark {v['mark']}")
        for r in v['cycles']:
            if r.get('missing'): print('  ', r['cycle'], 'replay missing'); continue
            print('  ', r['issue'], 'Pass2 so far', r['pass2_sofar_mm'], 'mm; truth after issue', len(r['truth_after_issue']), '|',
                  'A', r['A'], '| B', r['B'], r['B_is'], '| C', r['C'])
    print('adopted:', out['adopted'])


if __name__ == '__main__':
    main()
