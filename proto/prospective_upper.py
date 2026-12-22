"""Upper-case arm of the 24 Dec 2026 forward test (docs/proto/prospective/dec2026_24/PREREG.md item 18, as fixed by Amendment 3).

The outlook carries only ECMWF exceedance probabilities (P(24 h >= 25 / 50 mm), the 'ep' file), so the ensemble 75th percentile that
item 18 names is computed here from the members themselves:

  ec75: the ECMWF IFS ensemble members' total precipitation (open data 'ef' files, 50 perturbed members plus the control when the file
        has it) at the steps that bound each 24 h window (12 h apart) overlapping the local day (America/New_York) by 12 h or more,
        the same windows the outlook uses (proto/outlook.py ec_days). Per grid point and window: the 75th percentile across members of
        the 24 h total (numpy linear). Per town: the maximum over its points and the windows. 'town max' = the largest town value.
  scale: s = ec75 town max / m0's District 24 h maximum (the gate's district max24h_mm of the issue cycle, HRRR, running 24 h maximum
        over its horizon), rounded to 0.05 and held between 1.0 and 2.0.

    python proto/prospective_upper.py ec75  --run 2026-12-21T12Z --day 2026-12-24 --out ec75.json
    python proto/prospective_upper.py scale --ec75 ec75.json (--gate gate.json | --denom-mm 81.0 --denom-label 'NBM ...') --out s.json
    python proto/prospective_upper.py selftest
"""
import argparse, datetime as dt, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import outlook as OL

S_MIN, S_MAX, S_STEP = 1.0, 2.0, 0.05


def ef_base(t, step, mirror): return f'{mirror}/{t:%Y%m%d}/{t:%H}z/ifs/0p25/enfo/{t:%Y%m%d%H}0000-{step}h-enfo-ef'


def windows(run, day):
    """24 h windows (start, end hours after run), 12 h apart, that overlap the local day by >= 12 h (as proto/outlook.py ec_days)."""
    s, e = OL.local_midnight_utc(day), OL.local_midnight_utc(day + dt.timedelta(days=1))
    out = []
    for a in range(0, 360 - 23, 12):
        wa, wb = run + dt.timedelta(hours=a), run + dt.timedelta(hours=a + 24)
        if (min(wb, e) - max(wa, s)).total_seconds() >= 12 * 3600: out.append((a, a + 24))
    return out


def tp_members(run, step, mirrors=None, log=OL.log):
    """{member number: tp field (m) on the outlook's District points} at one step, and the Points object."""
    import pygrib
    if step == 0: return None, None
    errs = []
    for mirror in (mirrors or OL.EC_MIRRORS):
        base = ef_base(run, step, mirror); r = OL.http(base + '.index', timeout=60, tries=4)
        if r is None: errs.append(f'{mirror}: no index for step {step}'); continue
        sel = []
        for ln in r.text.splitlines():
            try: x = json.loads(ln)
            except ValueError: continue
            if x.get('param') == 'tp' and x.get('type') in ('pf', 'cf'): sel.append((int(x.get('number', 0) or 0), x['_offset'], x['_length']))
        if len(sel) < 40: errs.append(f'{mirror}: only {len(sel)} tp members at step {step}'); continue
        out, P = {}, None
        for num, o, n in sorted(sel):
            q = OL.http(base + '.grib2', headers={'Range': f'bytes={o}-{o + n - 1}'}, timeout=120, tries=4)
            if q is None or len(q.content) != n: continue
            m = pygrib.fromstring(q.content)
            if P is None: la, lo = m.latlons(); P = OL.Points(la, lo)
            out[num] = P.cut(np.ma.filled(m.values, np.nan))
        if len(out) >= 40: log(f'step {step}: {len(out)} members from {mirror.split("//")[1].split("/")[0]}'); return out, P
        errs.append(f'{mirror}: only {len(out)} members read at step {step}')
    raise RuntimeError('; '.join(errs))


def q75_from(fields, wins, P):
    """Amendment 3 (rev.): per member and window the District maximum of the town values (town = max over its points) of the 24 h
    total; q75 = 75th percentile across members, per window; the larger window wins. Also the member medians and the share of members
    whose District maximum reaches 50 mm (cross-check against the 'ep' file)."""
    best = None
    for a, b in wins:
        mem = sorted(set(fields[b]) & (set(fields[a]) if a else set(fields[b])))
        dmax, town = [], []
        for k in mem:
            tot = np.clip(np.nan_to_num((fields[b][k] - (fields[a][k] if a else 0.0)) * 1000.0, nan=0.0), 0, None)
            tv = P.town_max(tot); j = int(np.argmax(tv)); dmax.append(float(tv[j])); town.append(P.names[j])
        dmax = np.array(dmax); q = float(np.percentile(dmax, 75))
        rec = dict(window=(a, b), q75=q, median=float(np.median(dmax)), share_ge50=float(np.mean(dmax >= 50.0)), members=len(mem),
                   top_town=max(set(town), key=town.count), member_dmax=[round(x, 1) for x in dmax])
        if best is None or q > best['q75']: best = rec
    return best


def ec75_from(fields, wins, P):
    """First version (committed 22 Dec 03:50Z, replaced 03:55Z): per-point 75th percentile across members, max over points, towns, windows."""
    T = np.full(len(P.town_pts), -1.0); W = [None] * len(P.town_pts)
    for a, b in wins:
        mem = sorted(set(fields[b]) & (set(fields[a]) if a else set(fields[b])))
        tot = np.stack([(fields[b][k] - (fields[a][k] if a else 0.0)) * 1000.0 for k in mem])   # m -> mm
        p75 = np.percentile(np.clip(np.nan_to_num(tot, nan=0.0), 0, None), 75, axis=0)
        tv = P.town_max(p75)
        for i, v in enumerate(tv):
            if v > T[i]: T[i], W[i] = v, (a, b)
    return T, W, len(mem)


def cmd_ec75(a):
    run = OL.parse_utc(a.run); day = dt.date.fromisoformat(a.day)
    wins = windows(run, day); steps = sorted({s for w in wins for s in w if s})
    OL.log('run', run, 'windows', wins, 'steps', steps)
    F, P = {}, None
    for s in steps: F[s], P = tp_members(run, s)
    Q = q75_from(F, wins, P); T, W, n = ec75_from(F, wins, P); j = int(np.argmax(T))
    out = dict(run=run.strftime('%Y-%m-%dT%HZ'), day=a.day, member_count=Q['members'], windows=[[OL.iso(run + dt.timedelta(hours=x)), OL.iso(run + dt.timedelta(hours=y))] for x, y in wins],
               town_max_mm=round(Q['q75'], 1), town=Q['top_town'], town_window=[OL.iso(run + dt.timedelta(hours=h)) for h in Q['window']],
               member_median_mm=round(Q['median'], 1), share_members_ge50=round(Q['share_ge50'], 3), member_district_max_mm=Q['member_dmax'],
               first_version=dict(town_max_mm=round(float(T[j]), 1), town=P.names[j], note='per-point 75th percentile, max over towns (replaced 03:55Z, Amendment 3 rev.)'),
               method='ECMWF IFS ensemble open data (ef, tp): per member and 24 h window, the District maximum of town values (max over each '
                      'town\'s points); 75th percentile across members per window; the larger of the windows overlapping the local day by >= 12 h '
                      '(proto/prospective_upper.py, PREREG Amendment 3 rev.)')
    json.dump(out, open(a.out, 'w'), indent=1)
    print(json.dumps({k: out[k] for k in ('run', 'day', 'member_count', 'town_max_mm', 'town', 'town_window', 'member_median_mm', 'share_members_ge50', 'first_version')}))


def scale(ec_mm, denom_mm):
    """s = ec / denom, rounded to 0.05, held to [1.0, 2.0]; a zero or missing denominator gives the cap."""
    raw = ec_mm / denom_mm if denom_mm and denom_mm > 0 else float('inf')
    s = min(S_MAX, max(S_MIN, round(raw / S_STEP) * S_STEP)) if np.isfinite(raw) else S_MAX
    return round(s, 2), (round(raw, 3) if np.isfinite(raw) else None)


def cmd_scale(a):
    E = json.load(open(a.ec75))
    if a.gate:
        G = json.load(open(a.gate)); d = G.get('rain', {}).get('district') or G.get('district') or {}
        den, lab = float(d['max24h_mm']), f"gate district max24h_mm, HRRR {G.get('issued') or G.get('init')}"
    else: den, lab = float(a.denom_mm), a.denom_label or 'given'
    s, raw = scale(E['town_max_mm'], den)
    run_arm = s > 1.0   # Amendment 3 rev.: s = 1.0 after rounding repeats m0, so the arm is not run (recorded with the raw ratio)
    out = dict(s=s, raw_ratio=raw, run_arm=run_arm, note=None if run_arm else 'not run: s = 1.0 (raw %s)' % raw, numerator=dict(ec75_town_max_mm=E['town_max_mm'], town=E['town'], run=E['run'], day=E['day']),
               denominator=dict(mm=den, source=lab), held_to=[S_MIN, S_MAX], step=S_STEP)
    json.dump(out, open(a.out, 'w'), indent=1); print(json.dumps(out))


def selftest():
    run = dt.datetime(2026, 12, 21, 12)
    assert windows(run, dt.date(2026, 12, 24)) == [(60, 84), (72, 96)], windows(run, dt.date(2026, 12, 24))
    assert windows(dt.datetime(2026, 12, 22, 0), dt.date(2026, 12, 24)) == [(48, 72), (60, 84)]
    assert scale(100, 50) == (2.0, 2.0) and scale(300, 50)[0] == 2.0 and scale(40, 50)[0] == 1.0 and scale(62, 50) == (1.25, 1.24)
    assert scale(10, 0)[0] == 2.0
    class FakeP:   # two towns, three points
        town_pts = [np.array([0, 1]), np.array([2])]; names = ['A', 'B']
        def town_max(self, v): return np.array([float(v[i].max()) for i in self.town_pts])
    mem = range(4)
    F = {36: {k: np.zeros(3) for k in mem}, 60: {k: np.array([0.01, 0.02, 0.03]) * (k + 1) for k in mem},
         48: {k: np.zeros(3) for k in mem}, 72: {k: np.array([0.01, 0.01, 0.01]) * (k + 1) for k in mem}}
    T, W, n = ec75_from(F, [(36, 60), (48, 72)], FakeP())
    # point 1 window (36,60): members 20,40,60,80 mm -> p75 65; point 2: 30..120 -> 97.5
    Q = q75_from(F, [(36, 60), (48, 72)], FakeP())
    # window (36,60): District max per member = point 2 = 30,60,90,120 -> q75 97.5; window (48,72): 10..40 -> 32.5
    assert Q['window'] == (36, 60) and abs(Q['q75'] - 97.5) < 1e-6 and Q['members'] == 4 and abs(Q['share_ge50'] - 0.75) < 1e-9, Q
    assert n == 4 and abs(T[0] - 65.0) < 1e-6 and abs(T[1] - 97.5) < 1e-6 and W[1] == (36, 60), (T, W)
    print('selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd')
    p = sp.add_parser('ec75'); p.add_argument('--run', required=True); p.add_argument('--day', required=True); p.add_argument('--out', required=True)
    p = sp.add_parser('scale'); p.add_argument('--ec75', required=True); p.add_argument('--gate'); p.add_argument('--denom-mm', type=float)
    p.add_argument('--denom-label'); p.add_argument('--out', required=True)
    sp.add_parser('selftest'); a = ap.parse_args()
    {'ec75': cmd_ec75, 'scale': cmd_scale, 'selftest': lambda a: selftest()}.get(a.cmd, lambda a: ap.print_help())(a)
