"""Live time-lagged HRRR ensemble for the road-closure forecast (docs/proto/forecast/ENSEMBLE.md): 'closed in k of 8 forecasts'.

LIVE (forecast.yml, default on; repository variable FORECAST_ENSEMBLE=0 or the workflow input ensemble=0 falls back to the single cycle):
    python proto/forecast_kofn.py members  --gate gate.json [--single] --github-output $GITHUB_OUTPUT
        when the gate of the issue cycle T fires: the 8 validated members (T, T-6, T-12, T-18 h synoptic + T-1..T-4 h hourly), each member's
        own gate on the hours after T, and the boxes = issue-cycle boxes first, then the members' boxes, overlaps > 25 % dropped, at most
        FORECAST_MAX_BOXES; writes the box list back into gate.json and the member x box job matrix ('jobs').
    python proto/forecast_kofn.py ensemble --gate gate.json --member <init>:<box id>=<prototype dir> ... --out kofn.json [--viewers v.txt --prefix forecast_latest]
        per segment k = members that close it (P(close) >= 0.5 in a run whose box holds it), n = members with a finished run covering it;
        likely = k >= 2 (the rule validated out of sample), possible = k = 1.  v.txt: one 'key dir box' line per box for the viewer replay
        (the issue cycle's run, else the newest member that finished).
    python proto/forecast_kofn.py pack --kofn kofn.json --key forecast_latest --box b1
        adds k / kn to docs/site/data/<key>/roads.json (and the segments only other members close, geometry from docs/graph_segments.json)
        and a 'kofn' summary to its meta.json, for the viewer's agreement colouring.

Cross-cycle variant (not used by forecast.yml any more):

    python proto/forecast_kofn.py record  --gate gate.json [--run key=<prototype out dir> ...] --store docs/proto/forecast/live_cycles
    python proto/forecast_kofn.py combine --gate gate.json --store docs/proto/forecast/live_cycles [--n 4] --out kofn.json
    python proto/forecast_kofn.py selftest

record: one small file per 00/06/12/18z cycle (<store>/<YYYYmmddHH>.json): gate decision, boxes, and every segment at P(close) >= 0.5 (the
        same rule and start-state filter as forecast.py status) with its centre in EPSG:26986.
combine: for the current cycle and the n - 1 synoptic cycles before it, k = how many flag the segment and n = how many could have flagged it:
        a quiet cycle (gate not fired) counts as a forecast of no closure everywhere; a cycle that ran covers its boxes only; a missing cycle
        or a failed run is left out of n.  proto/forecast.py status --kofn kofn.json writes it to forecast_status.json (k_of_n and runs[].k_of_n).
Hindcast (ENSEMBLE.md section 4, 9 storms, rules fixed before the 7 out-of-sample storms): k >= 2 of 8 (n=4 --hourly 4) beat the single cycle on
every storm; with the synoptic cycles only, k >= 1 of 4 raises recall at about twice the flagged share and k >= 2 of 4 is mixed.
"""
import os, sys, json, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sim', 'colab'))
import numpy as np

CLOSE_P = 0.5


def log(*a): print(*a, flush=True)


def _ts(s):
    import pandas as pd
    t = pd.Timestamp(s.replace('Z', '') if isinstance(s, str) else s)
    return t.tz_convert('UTC').tz_localize(None) if t.tzinfo is not None else t


DRY_MM = 2.0     # DRY_CYCLE1 (SWITCH_D3_PREREG.md Amendments 2-3): a member's closure counts only with >= 2 mm after the issue time


def member_rain_after(pdir, S, issue):
    """(mm, basis): sum over the hours ending after `issue` of the member's District hourly maximum (rainstats.npz hourly_max, found through
    <pdir>/../OUTDIR), an upper bound on any town's total after the issue time; basis 'hourly_max', else 'hourly_mean' from summary.json."""
    t0 = _ts(S['storm_start']); off = (issue - t0).total_seconds() / 3600.0; k0 = max(0, int(np.ceil(off - 1e-6)))
    try:
        od = open(os.path.join(os.path.dirname(os.path.abspath(pdir)), 'OUTDIR')).read().strip()
        hm = np.load(os.path.join(od, 'rainstats.npz'))['hourly_max']; return float(np.sum(hm[k0:])), 'hourly_max', off
    except Exception:
        return float(np.sum((S.get('rain_hourly_mean_mm') or [])[k0:])), 'hourly_mean', off


def closures(pdir, issue=None):
    """Segments at P >= 0.5 in one prototype run (segments.geojson), minus water already standing at the start and segments where the storm adds
    under 30 cm (P1 rise rule), as forecast.run_summary.
    issue (DRY_CYCLE1, opt-in): the cycle's issue time; each closure gets left_over=True when the member has under DRY_MM of rain after it
    (member_rain_after) or the segment first reaches 30 cm before it."""
    from pyproj import Transformer
    S = json.load(open(os.path.join(pdir, 'summary.json'))); g = json.load(open(os.path.join(pdir, 'segments.geojson')))
    from forecast import onset_frame, rises
    rain = S.get('rain_hourly_mean_mm') or []; fh = (S.get('frame_min') or 0) / 60
    if not fh:
        nd = max((len(f['properties'].get('d') or []) for f in g['features']), default=0)
        fh = len(rain) / (nd - 1) if rain and nd > 1 else 0.5
    i0 = onset_frame(rain, fh, S.get('frame_hours'))
    FHs = S.get('frame_hours') or []
    if issue is not None: after_mm, basis, off = member_rain_after(pdir, S, _ts(issue))
    tr = Transformer.from_crs(4326, 26986, always_xy=True); out = []
    for f in g['features']:
        q = f['properties']
        if q.get('p_close', 0) < CLOSE_P: continue
        d = q.get('d') or []
        if len(d) > i0 and d[i0] >= 30: continue
        if not rises(d, i0): continue                                     # P1 rise rule (CHANGE_2026-11-08.md)
        c = np.array(_coords(f['geometry']), float)
        if not len(c): continue
        x, y = tr.transform(float(c[:, 0].mean()), float(c[:, 1].mean()))
        e = dict(segment=int(q['segment']), p=round(float(q['p_close']), 2), x=round(x), y=round(y), road=q.get('road') or '', town=q.get('town') or '')
        if issue is not None:
            k30 = next((k for k, v in enumerate(d) if v is not None and v >= 30), None)
            t30 = (FHs[k30] if k30 is not None and k30 < len(FHs) else (k30 * fh if k30 is not None else None))
            ki = next((k for k, h in enumerate(FHs) if h >= off), None) if FHs else (int(np.ceil(off / fh)) if fh else None)
            at_issue = d[ki] if ki is not None and ki < len(d) and d[ki] is not None else 0
            pre = t30 is not None and t30 <= off
            tt = lambda k: FHs[k] if k < len(FHs) else k * fh
            # Amendment 5 (i): any upward crossing of 30 cm after the issue hour is a new closure (flood, drain, flood again)
            again = any(tt(k) > off and (d[k] or 0) >= 30 and (d[k - 1] or 0) < 30 for k in range(1, len(d)))
            wet = after_mm >= DRY_MM
            e['left_over'] = bool(not wet or (pre and not again))
            # MID_STORM1 (Amendment 4): rain still coming and the road already at 30 cm at the issue hour; Amendment 5 (iii): closed before the
            # issue, drained below 30 cm by it, rain still coming and no new crossing -> 'drained' (shown as may be under water, possible)
            e['under_water'] = bool(wet and pre and not again and at_issue >= 30)
            e['drained'] = bool(wet and pre and not again and at_issue < 30)
            e['rain_after_mm'] = round(after_mm, 1); e['rain_basis'] = basis
        out.append(e)
    return out


def _coords(geom):
    t, c = geom.get('type'), geom.get('coordinates') or []
    if t == 'LineString': return c
    if t == 'MultiLineString': return [p for part in c for p in part]
    if t == 'Point': return [c]
    return []


def cmd_record(a):
    G = json.load(open(a.gate)); init = _ts(G['issued']); runs = []
    for spec in a.run or []:
        key, _, pdir = spec.partition('='); pdir = pdir.split(',')[0]
        bid = key.rsplit('_', 1)[-1] if key.rsplit('_', 1)[-1].startswith('b') else 'b1'      # forecast.yml: forecast_latest = b1, forecast_latest_bN
        box = next((b['box'] for b in G['boxes'] if b['id'] == bid), None)
        try: runs.append(dict(key=key, box=box, ok=True, segments=closures(pdir)))
        except Exception as e: runs.append(dict(key=key, box=box, ok=False, error=repr(e)[:200]))
    if G['trigger'] and not runs: runs = [dict(key=b['id'], box=b['box'], ok=False, error='no run output') for b in G['boxes']]
    rec = dict(issued=G['issued'], trigger=bool(G['trigger']), boxes=[b['box'] for b in G['boxes']], runs=runs)
    os.makedirs(a.store, exist_ok=True); p = os.path.join(a.store, f'{init:%Y%m%d%H}.json'); json.dump(rec, open(p, 'w'), separators=(',', ':'))
    log('recorded', p, 'trigger', rec['trigger'], 'closures', sum(len(r.get('segments', [])) for r in runs))


def combine(store, issued, n=4, hourly=0):
    """Members: this cycle and the n - 1 synoptic cycles 6, 12, ... h before it, plus (hourly > 0) the hourly cycles 1..hourly h before it if
    they were recorded (forecast.yml run on those cycles by hand / a separate schedule); the 2-of-8 hindcast rule is n=4, hourly=4."""
    import pandas as pd
    T = _ts(issued); cyc = []
    for t in [T - pd.Timedelta(hours=6 * j) for j in range(n)] + [T - pd.Timedelta(hours=h) for h in range(1, hourly + 1)]:
        p = os.path.join(store, f'{t:%Y%m%d%H}.json')
        cyc.append(dict(issued=f'{t:%Y-%m-%dT%H:%M}Z', rec=json.load(open(p)) if os.path.exists(p) else None))
    seg = {}
    for c in cyc:
        r = c['rec']
        if not r: continue
        for run in r['runs']:
            for s in run.get('segments', []):
                e = seg.setdefault(s['segment'], dict(segment=s['segment'], road=s['road'], town=s['town'], x=s['x'], y=s['y'], cycles=[], p_max=0.0))
                if c['issued'] not in e['cycles']: e['cycles'].append(c['issued'])
                e['p_max'] = max(e['p_max'], s['p'])
    def covers(r, x, y):
        if r is None: return None                       # cycle missing: unknown
        if not r['trigger']: return True                # quiet: forecast of no closure everywhere
        ok = [run for run in r['runs'] if run.get('ok') and run.get('box')]
        return any(b[0] <= x < b[2] and b[1] <= y < b[3] for b in (run['box'] for run in ok)) or None
    out = []
    for e in seg.values():
        cov = [covers(c['rec'], e['x'], e['y']) for c in cyc]
        e['k'] = len(e['cycles']); e['n'] = sum(1 for v in cov if v); out.append(e)
    out.sort(key=lambda e: (-e['k'], -e['p_max']))
    n = len(cyc)
    return dict(n_cycles=n, issued=issued, cycles=[dict(issued=c['issued'], available=c['rec'] is not None, trigger=(c['rec'] or {}).get('trigger'),
                                                        boxes=(c['rec'] or {}).get('boxes')) for c in cyc],
                counts={f'k>={k}': sum(1 for e in out if e['k'] >= k) for k in range(1, n + 1)},
                note=(f'k = how many of the last {n} HRRR cycles (00/06/12/18z, this one included) put the segment at P(close) >= 0.5; n = how many of them '
                      'could have (a quiet cycle counts as a forecast of no closure; a cycle that ran covers its boxes only; missing cycles are left out). '
                      'Hindcast skill of the rule: docs/proto/forecast/ENSEMBLE.md.'),
                segments=out)


def cmd_combine(a):
    G = json.load(open(a.gate)); K = combine(a.store, G['issued'], a.n, a.hourly)
    json.dump(K, open(a.out, 'w'), separators=(',', ':')); log('k of n:', K['counts'], [(c['issued'], c['available'], c['trigger']) for c in K['cycles']])


# ------------------------------------------------------------------ live 8-member ensemble
HOURLY_LAGS = (1, 2, 3, 4); SYN_LAGS = (6, 12, 18)


def member_inits(T, single=False):
    import pandas as pd
    T = _ts(T)
    if single: return [T]
    return [T] + [T - pd.Timedelta(hours=h) for h in SYN_LAGS] + [T - pd.Timedelta(hours=h) for h in HOURLY_LAGS]


def _overlap(a, b):
    w = max(0, min(a[2], b[2]) - max(a[0], b[0])); h = max(0, min(a[3], b[3]) - max(a[1], b[1]))
    return w * h / float((a[2] - a[0]) * (a[3] - a[1]))


def cmd_members(a):
    import forecast as FC, hrrr_rain
    G = json.load(open(a.gate)); T = _ts(G['issued']); mem = member_inits(T, a.single)
    boxes = [dict(b, member=f'{T:%Y-%m-%dT%H}Z') for b in G['boxes']]
    if G['trigger'] and not a.single and len(boxes) < FC.MAX_BOXES:
        for m in mem[1:]:
            try:
                H = hrrr_rain.horizon(m); R, g, miss = FC.fetch_gate(m, H)
                lag = int((T - m).total_seconds() // 3600); R = R[lag:]          # only the hours after the issue time
                if len(R) < 3: continue
                E = FC.evaluate(T, len(R), R, g)
                log(f'member {m:%d %H}z: towns over {E["towns_over"][:5]}, boxes {[b["box"] for b in E["boxes"]]}')
                for b in E['boxes'] if E['towns_over'] else []:
                    if len(boxes) >= FC.MAX_BOXES: break
                    if all(_overlap(b['box'], c['box']) <= 0.25 for c in boxes): boxes.append(dict(b, member=f'{m:%Y-%m-%dT%H}Z'))
            except (Exception, SystemExit) as e: log(f'member {m} gate failed: {e!r}'[:200])
    for i, b in enumerate(boxes): b['id'] = f'b{i + 1}'
    G['boxes_issue'] = G['boxes']; G['boxes'] = boxes
    G['ensemble'] = dict(members=[f'{m:%Y-%m-%dT%H}Z' for m in mem], rule='likely closed: >= 2 of the 8 members; possible: 1 of 8' if len(mem) > 1 else 'single cycle',
                         basis='docs/proto/forecast/ENSEMBLE.md')
    json.dump(G, open(a.gate, 'w'), indent=1)
    jobs = [dict(id=b['id'], box=','.join(str(int(v)) for v in b['box']), init=f'{m:%Y-%m-%dT%H}Z', m=f'{m:%d%H}') for m in mem for b in boxes] if G['trigger'] else []
    # dry/wet ground band (docs/proto/forecast/BAND_RESULT.md, test passed 3 Dec 2026; live on Mo's yes 4 Dec 2026): the issue cycle's member again
    # with the ground at ARC I (dry) and ARC III (wet). Kept out of the k-of-8 count; summarised by `band` into <prefix>_band.json.
    if G['trigger'] and not a.single and os.environ.get('FORECAST_BAND', '1') == '1':
        jobs += [dict(id=b['id'], box=','.join(str(int(v)) for v in b['box']), init=f'{T:%Y-%m-%dT%H}Z', m=f'{T:%d%H}{tag}', band=amc)
                 for tag, amc in (('wet', 'III'), ('dry', 'I')) for b in boxes]
        G['band'] = dict(runs=['wet: ARC III', 'dry: ARC I'], member=f'{T:%Y-%m-%dT%H}Z', basis='docs/proto/forecast/BAND_RESULT.md')
        json.dump(G, open(a.gate, 'w'), indent=1)
    log(f'{len(mem)} member(s), {len(boxes)} box(es), {len(jobs)} flood job(s)')
    if a.github_output:
        with open(a.github_output, 'a') as f: f.write('jobs=' + json.dumps(jobs) + '\n')


def _box_of(key, G):
    bid = key.rsplit('_', 1)[-1]
    return next((b for b in G['boxes'] if b['id'] == bid), None)


def ensemble(G, members, issue=None):
    """members: list of (init str, box id, prototype dir or None).  -> kofn dict.
    issue (DRY_CYCLE1, opt-in, District run only): closures marked left_over by closures() do not count toward k; they are listed under
    'left_over' (segment, road, town, members) for their own label, never in likely, possible or the headline."""
    mem = G.get('ensemble', {}).get('members') or sorted({m for m, _, _ in members}, reverse=True)
    B = {b['id']: b['box'] for b in G['boxes']}
    runs = {}
    for m, bid, d in members:
        try: runs[(m, bid)] = closures(d, issue) if d and os.path.exists(os.path.join(d, 'summary.json')) else None
        except Exception as e: log('member', m, bid, 'unreadable', repr(e)[:120]); runs[(m, bid)] = None
    seg, left, uw = {}, {}, {}
    for (m, bid), cl in runs.items():
        for s_ in cl or []:
            if s_.get('under_water') or s_.get('drained'):
                e = uw.setdefault(s_['segment'], dict(segment=s_['segment'], road=s_['road'], town=s_['town'], x=s_['x'], y=s_['y'], members=[], drained=[]))
                L_ = e['members'] if s_.get('under_water') else e['drained']
                if m not in L_: L_.append(m)
                continue
            if s_.get('left_over'):
                e = left.setdefault(s_['segment'], dict(segment=s_['segment'], road=s_['road'], town=s_['town'], x=s_['x'], y=s_['y'], members=[]))
                if m not in e['members']: e['members'].append(m)
                continue
            e = seg.setdefault(s_['segment'], dict(segment=s_['segment'], road=s_['road'], town=s_['town'], x=s_['x'], y=s_['y'], members=[], p_max=0.0))
            if m not in e['members']: e['members'].append(m)
            e['p_max'] = max(e['p_max'], s_['p'])
    out = []
    for e in seg.values():
        inb = [bid for bid, b in B.items() if b[0] <= e['x'] < b[2] and b[1] <= e['y'] < b[3]]
        e['n'] = sum(1 for m in mem if any(runs.get((m, bid)) is not None for bid in inb)); e['k'] = len(e['members'])
        e['box'] = inb[0] if inb else None; e['members'].sort(reverse=True)
        e['class'] = 'likely' if e['k'] >= 2 else 'possible'; out.append(e)
    out.sort(key=lambda e: (-e['k'], -e['p_max']))
    done = {bid: [m for m in mem if runs.get((m, bid)) is not None] for bid in B}
    K = dict(rule='likely closed = closed (P >= 0.5) in >= 2 of the 8 time-lagged HRRR members; possible = 1 of 8 (ENSEMBLE.md, validated on 9 storms)',
             members=mem, n_members=len(mem), finished=done, likely=sum(e['k'] >= 2 for e in out), possible=sum(e['k'] == 1 for e in out),
             counts={f'k>={k}': sum(1 for e in out if e['k'] >= k) for k in range(1, len(mem) + 1)}, segments=out)
    if issue is not None:
        K['dry_rule'] = dict(issue=str(issue), dry_mm=DRY_MM, note='DRY_CYCLE1: a closure counts only with >= dry_mm of District rain after the issue '
                             'time in that member and a first 30 cm after it; the rest is water from the last storm (SWITCH_D3_PREREG.md Amendment 3)')
        H = hollow_segments()
        K['left_over'] = sorted(left.values(), key=lambda e: (-len(e['members']), e['segment']))
        for e in K['left_over']: e['members'].sort(reverse=True); e['hollow'] = e['segment'] in H   # closed hollows are not shown (Amendment 2)
        # MID_STORM1: members that close a road after the issue and members in which it is already under water at the issue hour, counted
        # together; a segment that reaches 2 that way without being likely is "may already be under water"
        newk = {e['segment']: set(e['members']) for e in out}
        U = []
        for sg, e in uw.items():
            allm = newk.get(sg, set()) | set(e['members'])
            if len(newk.get(sg, ())) >= 2: continue
            e['members'].sort(reverse=True); e['drained'].sort(reverse=True); e['k_all'] = len(allm)
            e['class'] = 'under_water' if len(allm) >= 2 else 'under_water_possible'
            if e['class'] == 'under_water_possible' and e['drained'] and len(allm | set(e['drained'])) >= 2:
                e['reason'] = 'closed earlier in this storm and drained below 30 cm by the issue hour in a member with rain still to come'
            e['hollow'] = sg in H; U.append(e)
        K['under_water'] = sorted(U, key=lambda e: (-e['k_all'], e['segment']))
        K['under_water_n'] = sum(e['class'] == 'under_water' for e in U)
        # Amendment 5 (iv)-(v), display only (lists, k, p unchanged): hollows tagged; a segment shown as under water is not shown again as possible
        shown_uw = {e['segment'] for e in U}
        for e in out:
            e['hollow'] = e['segment'] in H
            if e['segment'] in shown_uw: e['shown_as'] = 'under_water'
    return K


def hollow_segments():
    """HOLLOW1 closed hollows (docs/proto/hollow/HOLLOW1.csv), empty when the file is missing."""
    import csv
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'docs', 'proto', 'hollow', 'HOLLOW1.csv')
    try: return {int(r['segment']) for r in csv.DictReader(open(f))}
    except Exception: return set()


def cmd_ensemble(a):
    G = json.load(open(a.gate)); M = []
    for spec in a.member or []:
        mb, _, d = spec.partition('='); m, _, bid = mb.partition(':'); M.append((m, bid, d or None))
    K = ensemble(G, M, getattr(a, 'issue', None))
    rk = {}                                     # each member's 1 km rain (rain_km.json, written by forecast.yml) -> kofn_meta.json in the storm archive
    for m, bid, d in M:
        f = os.path.join(d or '', 'rain_km.json')
        if d and os.path.exists(f):
            try: rk[f'{m}:{bid}'] = json.load(open(f))
            except Exception: pass
    if rk: K['rain_km'] = rk
    log('ensemble: 1 km rain kept for', len(rk), 'of', len(M), 'member runs')
    # calibrated flooding probability (docs/proto/latent/PREREG_LIVE_PI.md): each member's pi.json (proto/latent_live.py), mean over the members
    # that ran in the segment's box. Stored only: the site shows it after check 4 (forced no-rain cycles) passes.
    PI = {}
    for m, bid, d in M:
        f = os.path.join(d or '', 'pi.json')
        if d and os.path.exists(f):
            try: PI.setdefault(bid, []).append({int(k): v for k, v in json.load(open(f))['segments'].items()})
            except Exception as e: log('pi unreadable', m, bid, repr(e)[:80])
    if PI:
        mean = {}
        for bid, L in PI.items():
            for sg in set().union(*L): mean[sg] = round(sum(x.get(sg, 0.0) for x in L) / len(L), 4)
        for e in K['segments']: e['pi'] = mean.get(int(e['segment']))
        top = sorted(mean.items(), key=lambda kv: -kv[1])[:10]
        K['pi_seg'] = {str(k): v for k, v in mean.items() if v >= 0.01}   # every segment at 1 % or more, for the packs
        K['pi'] = dict(note='mean flooding score pi over the members (latent model); orders the road list (scoring/PI_RANK_v3.md); not shown as a percentage (latent/PI_HELDOUT.md)',
                       members_with_pi={b: len(L) for b, L in PI.items()}, top10=[[k, v] for k, v in top],
                       top10_mean=round(sum(v for _, v in top) / max(1, len(top)), 4), over_50pct=sum(v >= 0.5 for v in mean.values()))
        log('ensemble: pi from', sum(len(L) for L in PI.values()), 'member runs; top-10 mean', K['pi']['top10_mean'])
    json.dump(K, open(a.out, 'w'), separators=(',', ':'))
    log('ensemble:', K['likely'], 'likely,', K['possible'], 'possible; finished', {k: len(v) for k, v in K['finished'].items()})
    if a.viewers:
        mem = K['members']; lines = []
        for b in G['boxes']:
            have = {m: d for m, bid, d in M if bid == b['id'] and d and os.path.exists(os.path.join(d, 'summary.json'))}
            m = next((m for m in mem if m in have), None)        # the issue cycle first, then the members in order
            if m: lines.append(f"{a.prefix if b['id'] == 'b1' else a.prefix + '_' + b['id']} {have[m]} {b['id']} {m}")
        open(a.viewers, 'w').write('\n'.join(lines) + ('\n' if lines else ''))


def band(G, K, arts):
    """Dry/wet ground band for the issue cycle: per box, the segments the wet (ARC III) and dry (ARC I) runs close (closures(): P >= 0.5, P1 rise
    rule), joined to the ensemble classes. 'wet_only' = closed in the wet run but neither likely nor possible in the 8-member ensemble: the roads the
    band adds (the added sites of BAND_RESULT.md)."""
    T = _ts(G['issued']); cls = {int(e['segment']): e['class'] for e in (K or {}).get('segments', [])}
    out = dict(rule='wet = issue member with the ground at ARC III (wet), dry = ARC I (dry); closed = P >= 0.5 and the P1 rise rule, as the ensemble; '
                    'wet_only = closed in the wet run, not likely or possible in the 8-member ensemble',
               basis='docs/proto/forecast/BAND_RESULT.md (23 held-out storms, 3 Dec 2026)', member=f'{T:%Y-%m-%dT%H}Z', boxes={}, wet_only=[], dry_closed=[], wet_closed=0)
    seen_w, seen_d = set(), set()
    for b in G['boxes']:
        st = {}
        for tag in ('wet', 'dry'):
            n = f"proto_{T:%d%H}{tag}_{b['id']}"; d = os.path.join(arts, n, n)
            if not os.path.exists(os.path.join(d, 'summary.json')): st[tag] = 'missing'; continue
            try: cl = closures(d)
            except Exception as e: log('band', n, 'unreadable', repr(e)[:120]); st[tag] = 'unreadable'; continue
            st[tag] = len(cl)
            for c in cl:
                sg = int(c['segment'])
                if tag == 'wet' and sg not in seen_w:
                    seen_w.add(sg); out['wet_closed'] += 1
                    if sg not in cls: out['wet_only'].append(dict(c, box=b['id']))
                if tag == 'dry' and sg not in seen_d:
                    seen_d.add(sg); out['dry_closed'].append(dict(segment=sg, cls=cls.get(sg)))
        out['boxes'][b['id']] = st
    out['wet_only'].sort(key=lambda e: -e['p']); out['n_wet_only'] = len(out['wet_only']); out['n_dry_closed'] = len(out['dry_closed'])
    return out


def cmd_band(a):
    G = json.load(open(a.gate)); K = json.load(open(a.kofn)) if a.kofn and os.path.exists(a.kofn) else None
    B = band(G, K, a.arts); json.dump(B, open(a.out, 'w'), separators=(',', ':'))
    if K is not None:   # the packs read it from kofn.json (cmd_pack: bw = closes only if the ground is wet, bd = still closes if dry)
        K['band'] = dict(wet_only=[e['segment'] for e in B['wet_only']], wet_only_box={str(e['segment']): e['box'] for e in B['wet_only']},
                         dry_closed=[e['segment'] for e in B['dry_closed']], boxes=B['boxes'])
        json.dump(K, open(a.kofn, 'w'), separators=(',', ':'))
    log(f"band: wet closes {B['wet_closed']} segments ({B['n_wet_only']} not in the ensemble), dry closes {B['n_dry_closed']}; boxes {B['boxes']}")


def cmd_memberargs(a):
    G = json.load(open(a.gate)); out = []
    for m in G.get('ensemble', {}).get('members', []) if G.get('trigger') else []:
        t = _ts(m)
        for b in G['boxes']:
            n = f"proto_{t:%d%H}_{b['id']}"; out.append(f"--member {m}:{b['id']}={os.path.join(a.arts, n, n)}")
    print(' '.join(out))


def _seg_lines(S, i):
    return [[[round(float(x), 5), round(float(y), 5)] for x, y in zip(np.cumsum(d[0::2]) / 1e5, np.cumsum(d[1::2]) / 1e5)] for d in S['geo'][i]]


def cmd_pack(a):
    root = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    od = a.dir or os.path.join(root, 'docs', 'site', 'data', a.key)
    K = json.load(open(a.kofn)); mine = {e['segment']: e for e in K['segments'] if e.get('box') == a.box}
    R = json.load(open(os.path.join(od, 'roads.json'))); have = set()
    PS = K.get('pi_seg') or {}
    for f in R['features']:
        e = mine.get(int(f['id']))
        if e: f['properties']['k'] = e['k']; f['properties']['kn'] = e['n']; have.add(int(f['id']))
        if str(int(f['id'])) in PS: f['properties']['pi'] = PS[str(int(f['id']))]   # calibrated chance of flooding (latent model; LIVE_PI.md)
    BD = K.get('band') or {}; dry = set(BD.get('dry_closed') or []); wet = {int(sg) for sg, bid in (BD.get('wet_only_box') or {}).items() if bid == a.box}
    for f in R['features']:
        sid = int(f['id'])
        if sid in wet: f['properties']['bw'] = 1; wet.discard(sid)      # what is left in wet has no feature yet
        if sid in dry and sid in mine: f['properties']['bd'] = 1
    miss = [e for sid, e in mine.items() if sid not in have]
    if miss:
        S = json.load(open(a.segments or os.path.join(root, 'docs', 'graph_segments.json'))); P = S['props']
        cls = {'interstate': 1, 'arterial': 2}
        for e in miss:
            i = e['segment']
            R['features'].append(dict(type='Feature', id=i, geometry=dict(type='MultiLineString', coordinates=_seg_lines(S, i)),
                                      properties=dict(n=P['road'][i] or e['road'] or '', t=P['town'][i] or e['town'] or '', c=0, p=0, m=0, k=e['k'], kn=e['n'],
                                                      w=f"closed in {e['k']} of the {K['n_members']} forecast runs (not in the run shown)", **({'pi': PS[str(e['segment'])]} if str(e['segment']) in PS else {}))))
    if wet:   # wet-ground closures with no feature in this pack: drawn from the road inventory
        S = json.load(open(a.segments or os.path.join(root, 'docs', 'graph_segments.json'))); P = S['props']
        for i in sorted(wet):
            R['features'].append(dict(type='Feature', id=i, geometry=dict(type='MultiLineString', coordinates=_seg_lines(S, i)),
                                      properties=dict(n=P['road'][i] or '', t=P['town'][i] or '', c=0, p=0, m=0, bw=1, w='closes only if the ground is wet (wet-ground run)')))
    json.dump(R, open(os.path.join(od, 'roads.json'), 'w'), separators=(',', ':'))
    M = json.load(open(os.path.join(od, 'meta.json')))
    M['kofn'] = dict(n=K['n_members'], finished=len(K['finished'].get(a.box, [])), likely=sum(e['k'] >= 2 for e in mine.values()),
                     possible=sum(e['k'] == 1 for e in mine.values()), rule='likely closed: >= 2 of 8 forecast runs agree; possible: 1 of 8')
    if BD and a.box in (BD.get('boxes') or {}) and isinstance(BD['boxes'][a.box].get('wet'), int):
        M['kofn']['band'] = dict(wet_only=sum(1 for bid in (BD.get('wet_only_box') or {}).values() if bid == a.box),
                                 rule='wet-ground run (ARC III) of this forecast: roads it closes that no forecast run closes at normal ground')
    json.dump(M, open(os.path.join(od, 'meta.json'), 'w'), separators=(',', ':'))
    log('pack', od, M['kofn'], 'added', len(miss), 'segments')


def selftest_ensemble():
    import tempfile
    d = tempfile.mkdtemp()
    def mk(name, segs):
        p = os.path.join(d, name); os.makedirs(p)
        json.dump(dict(storm_start='2026-10-23T12:00Z', rain_hourly_mean_mm=[5]), open(os.path.join(p, 'summary.json'), 'w'))
        json.dump(dict(type='FeatureCollection', features=[dict(type='Feature', geometry=dict(type='LineString', coordinates=[[-73.3, 41.6], [-73.299, 41.6]]),
                                                               properties=dict(segment=s_, p_close=0.9, d=[0, 40], road='A', town='T')) for s_ in segs]), open(os.path.join(p, 'segments.geojson'), 'w'))
        return p
    G = dict(boxes=[dict(id='b1', box=[40000, 810000, 60000, 830000])], ensemble=dict(members=['2026-10-23T12Z', '2026-10-23T06Z', '2026-10-23T11Z']))
    K = ensemble(G, [('2026-10-23T12Z', 'b1', mk('a', [1])), ('2026-10-23T06Z', 'b1', mk('b', [1, 2])), ('2026-10-23T11Z', 'b1', None)])
    S = {e['segment']: e for e in K['segments']}
    assert S[1]['k'] == 2 and S[1]['n'] == 2 and S[1]['class'] == 'likely' and S[2]['k'] == 1 and K['likely'] == 1 and K['possible'] == 1, S
    assert len(member_inits('2026-10-23T12:00Z')) == 8 and abs(_overlap([0, 0, 2, 2], [1, 0, 3, 2]) - 0.5) < 1e-9
    # DRY_CYCLE1: an old member that still holds past rain (closure first at 30 cm before the issue, little rain after) is left over;
    # a member with rain after the issue whose road closes after it still counts; with no issue given nothing changes (checked above)
    def mk2(name, segs, rain, d30, fh, outdir_max=None):
        p = os.path.join(d, name, 'proto'); os.makedirs(p)
        json.dump(dict(storm_start='2026-12-25T00:00Z', rain_hourly_mean_mm=rain, frame_hours=fh, frame_min=60), open(os.path.join(p, 'summary.json'), 'w'))
        json.dump(dict(type='FeatureCollection', features=[dict(type='Feature', geometry=dict(type='LineString', coordinates=[[-71.7, 42.3], [-71.699, 42.3]]),
                                                               properties=dict(segment=s_, p_close=0.9, d=d30, road='A', town='T')) for s_ in segs]), open(os.path.join(p, 'segments.geojson'), 'w'))
        if outdir_max is not None:
            od = os.path.join(d, name, 'out'); os.makedirs(od); np.savez(os.path.join(od, 'rainstats.npz'), hourly_max=np.array(outdir_max, float))
            open(os.path.join(d, name, 'OUTDIR'), 'w').write(od)
        return p
    fh = [float(h) for h in range(13)]
    old_m = mk2('old', [7], [5, 5, 5, 5, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40, 40], fh, [9, 9, 9, 9, 0.2, 0.2, 0, 0, 0, 0, 0, 0])
    new_m = mk2('new', [7, 8], [0] * 6 + [4] * 6, [0] * 8 + [40] * 5, fh, [0] * 6 + [6] * 6)
    G2 = dict(boxes=[dict(id='b1', box=[128000, 856000, 206000, 946000])], ensemble=dict(members=['2026-12-25T06Z', '2026-12-25T00Z']))
    K2 = ensemble(G2, [('2026-12-25T06Z', 'b1', new_m), ('2026-12-25T00Z', 'b1', old_m)], issue='2026-12-25T06:00Z')
    S2 = {e['segment']: e for e in K2['segments']}; L2 = {e['segment']: e for e in K2['left_over']}
    assert S2[7]['k'] == 1 and S2[7]['members'] == ['2026-12-25T06Z'] and S2[8]['k'] == 1 and K2['likely'] == 0 and K2['possible'] == 2, (S2, L2)
    assert L2[7]['members'] == ['2026-12-25T00Z'] and K2['dry_rule']['dry_mm'] == 2.0
    K3 = ensemble(G2, [('2026-12-25T06Z', 'b1', new_m), ('2026-12-25T00Z', 'b1', old_m)])
    assert {e['segment']: e['k'] for e in K3['segments']} == {7: 2, 8: 1} and 'left_over' not in K3
    # MID_STORM1: two members with rain still to come in which road 9 is already at 30 cm at the issue hour -> 'under_water', not left over
    mid = [mk2(f'mid{i}', [9], [5] * 12, [0, 0, 40] + [40] * 10, fh, [9] * 12) for i in range(2)]
    K4 = ensemble(G2, [('2026-12-25T06Z', 'b1', mid[0]), ('2026-12-25T00Z', 'b1', mid[1])], issue='2026-12-25T06:00Z')
    assert K4['likely'] == 0 and K4['under_water_n'] == 1 and K4['under_water'][0]['segment'] == 9 and not K4['left_over'], K4
    # Amendment 5: flood (before issue), drain, flood again after it -> a new closure in both members -> likely
    fdf = [mk2(f'fdf{i}', [10], [5] * 12, [0, 40, 40, 10, 10, 10, 10, 10, 40, 40, 40, 40, 40], fh, [9] * 12) for i in range(2)]
    K5 = ensemble(G2, [('2026-12-25T06Z', 'b1', fdf[0]), ('2026-12-25T00Z', 'b1', fdf[1])], issue='2026-12-25T06:00Z')
    assert K5['likely'] == 1 and not K5['under_water'] and not K5['left_over'], K5
    # drained, not flooding again, rain still to come -> under_water_possible with the drained reason
    dr = [mk2(f'dr{i}', [11], [5] * 12, [0, 40, 40, 10] + [10] * 9, fh, [9] * 12) for i in range(2)]
    K6 = ensemble(G2, [('2026-12-25T06Z', 'b1', dr[0]), ('2026-12-25T00Z', 'b1', dr[1])], issue='2026-12-25T06:00Z')
    assert K6['likely'] == 0 and K6['under_water'][0]['class'] == 'under_water_possible' and K6['under_water'][0].get('reason'), K6


def selftest():
    import tempfile
    d = tempfile.mkdtemp(); B = [100000, 800000, 120000, 820000]
    def w(name, rec): json.dump(rec, open(os.path.join(d, name), 'w'))
    w('2026102312.json', dict(issued='2026-10-23T12:00Z', trigger=True, boxes=[B], runs=[dict(key='b1', box=B, ok=True, segments=[dict(segment=1, p=0.9, x=110000, y=810000, road='A', town='T'), dict(segment=2, p=0.6, x=110500, y=810000, road='B', town='T')])]))
    w('2026102306.json', dict(issued='2026-10-23T06:00Z', trigger=True, boxes=[B], runs=[dict(key='b1', box=B, ok=True, segments=[dict(segment=1, p=0.7, x=110000, y=810000, road='A', town='T')])]))
    w('2026102300.json', dict(issued='2026-10-23T00:00Z', trigger=False, boxes=[], runs=[]))
    # 2026-10-22T18 missing
    K = combine(d, '2026-10-23T12:00Z', 4); S = {e['segment']: e for e in K['segments']}
    assert S[1]['k'] == 2 and S[1]['n'] == 3 and S[2]['k'] == 1 and S[2]['n'] == 3, S
    w('2026102318.json', dict(issued='2026-10-23T18:00Z', trigger=True, boxes=[[0, 0, 1, 1]], runs=[dict(key='b1', box=[0, 0, 1, 1], ok=True, segments=[])]))
    K = combine(d, '2026-10-23T18:00Z', 4); S = {e['segment']: e for e in K['segments']}
    assert S[1]['k'] == 2 and S[1]['n'] == 3, S[1]           # the 18z box is elsewhere: not counted in n; the 18z of the 22nd is now out of range
    assert K['counts'] == {'k>=1': 2, 'k>=2': 1, 'k>=3': 0, 'k>=4': 0}, K['counts']
    w('2026102317.json', dict(issued='2026-10-23T17:00Z', trigger=True, boxes=[B], runs=[dict(key='b1', box=B, ok=True, segments=[dict(segment=1, p=0.8, x=110000, y=810000, road='A', town='T')])]))
    K = combine(d, '2026-10-23T18:00Z', 4, hourly=4); S = {e['segment']: e for e in K['segments']}
    assert K['n_cycles'] == 8 and S[1]['k'] == 3 and S[1]['n'] == 4, S[1]      # + 17z (covers); 16z-14z missing
    selftest_ensemble()
    print('kofn selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('record'); p.add_argument('--gate', required=True); p.add_argument('--run', action='append'); p.add_argument('--store', required=True)
    p = sp.add_parser('combine'); p.add_argument('--gate', required=True); p.add_argument('--store', required=True); p.add_argument('--n', type=int, default=4); p.add_argument('--hourly', type=int, default=0); p.add_argument('--out', required=True)
    p = sp.add_parser('members'); p.add_argument('--gate', required=True); p.add_argument('--single', action='store_true'); p.add_argument('--github-output')
    p = sp.add_parser('ensemble'); p.add_argument('--gate', required=True); p.add_argument('--member', action='append'); p.add_argument('--out', required=True)
    p.add_argument('--viewers'); p.add_argument('--prefix', default='forecast_latest')
    p.add_argument('--issue', help='DRY_CYCLE1 (District run only, opt-in): issue time; closures without rain after it are listed as left_over')
    p = sp.add_parser('memberargs'); p.add_argument('--gate', required=True); p.add_argument('--arts', default='arts')
    p = sp.add_parser('pack'); p.add_argument('--kofn', required=True); p.add_argument('--key', required=True); p.add_argument('--box', required=True); p.add_argument('--dir'); p.add_argument('--segments')
    p = sp.add_parser('band'); p.add_argument('--gate', required=True); p.add_argument('--kofn'); p.add_argument('--arts', default='arts'); p.add_argument('--out', required=True)
    sp.add_parser('selftest')
    a = ap.parse_args()
    {'record': cmd_record, 'combine': cmd_combine, 'members': cmd_members, 'ensemble': cmd_ensemble, 'pack': cmd_pack, 'memberargs': cmd_memberargs, 'band': cmd_band, 'selftest': lambda a: selftest()}[a.cmd](a)
