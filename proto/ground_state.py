"""Ground state before the next storm, District 3 (docs/site/data/ground.json), refreshed with every forecast cycle.

Two standard, data-driven indices; nothing fitted to our storms:

1. Antecedent wetness: 5-day rain P5 (mm), MRMS MultiSensor QPE 24H Pass2 summed over the 120 h before now, District 3 box mean
   (sim/colab/lf_antecedent.py). Class by NRCS NEH-4 table 4.2 (Chow, Maidment & Mays 1988):
       growing season (May-Oct): P5 < 35 mm dry (AMC I), 35-53 mm normal (II), > 53 mm wet (III)
       dormant season (Nov-Apr):  P5 < 13 mm dry,         13-28 mm normal,      > 28 mm wet
2. Frozen ground: Continuous Frozen Ground Index (CFGI, Molnau & Bissell 1983; NWS; used operationally in LISFLOOD and GSSHA):
       CFGI_d = max(0, A * CFGI_(d-1) - T_d * exp(-0.4 * K * D_d)),  A = 0.97 /day, K = 0.5 /cm,
       T_d daily mean air temperature (deg C), D_d snow depth (cm). Frozen (impermeable) once CFGI >= 83 deg C-days, thawed again below 56.
   Temperature and snow depth: NWS daily climate report for Worcester (KORH, 300 m, the District 3 first-order station), via the Iowa
   Environmental Mesonet JSON service, the last 120 days.

3. Soil saturation ('soil' block, added 31 Oct 2026): NOAA National Water Model v3 operational analysis (analysis_assim, land, tm00),
   SOILSAT_TOP = fraction of saturation of the top 40 cm, 1 km cells, District 3 mean and percentiles across cells; its percentile
   among NWM v3.0 retrospective days within +-15 days of the date (docs/proto/runoff/nwm_soilsat_clim.json, when present); state
   dry < 25th percentile < normal < 75th < wet.  Context only: it does not enter 'ground'.

How the model uses it: it does NOT change the live forecast. The 5-day wetness rule was backtested on the held-out storms on 23 Oct 2026
and lowered skill (docs/proto/runoff/AMC.md), so runs stay at the calibrated 'normal' setting. Frozen ground has no backtest yet (the
catalogue is June-September). The state is published so a reader knows when the forecast is likely too low (wet or frozen ground), and the
Scenarios tab shows the same storm with that ground.

    python proto/ground_state.py run  --out docs/site/data/ground.json
    python proto/ground_state.py selftest
"""
import argparse, datetime as dt, json, math, os, sys, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
D3_LAT, D3_LON = (41.98, 42.75), (-72.25, -71.25)
CFGI_A, CFGI_K, FROZEN, THAWED = 0.97, 0.5, 83.0, 56.0
CLI = 'https://mesonet.agron.iastate.edu/json/cli.py?station={st}&year={y}'


def amc_class(p5, month):
    lo, hi = (35.0, 53.0) if 5 <= month <= 10 else (13.0, 28.0)
    return ('dry', 'I') if p5 < lo else (('wet', 'III') if p5 > hi else ('normal', 'II'))


def num(v):
    if v is None: return None
    if isinstance(v, (int, float)): return float(v)
    s = str(v).strip()
    if s in ('T', 'Trace'): return 0.0
    try: return float(s)
    except ValueError: return None


def cli_days(station='KORH', now=None, days=120):
    """[(date, mean T degC, snow depth cm)] from the NWS daily climate reports (IEM JSON), oldest first."""
    now = now or dt.datetime.now(dt.timezone.utc)
    rows = {}
    for y in sorted({now.year, (now - dt.timedelta(days=days)).year}):
        J = get_json(CLI.format(st=station, y=y))
        for x in J.get('results', []):
            d = x.get('valid'); hi, lo = num(x.get('high')), num(x.get('low'))
            sd = num(x.get('snowdepth', x.get('snowd', x.get('snow_depth'))))
            if d and hi is not None and lo is not None:
                rows[d] = ((hi + lo) / 2 - 32) * 5 / 9, (sd or 0.0) * 2.54
    start = (now - dt.timedelta(days=days)).date().isoformat()
    return [(d,) + rows[d] for d in sorted(rows) if d >= start]


def get_json(url, tries=3, wait=(10, 30), timeout=60):
    """JSON from url, 3 tries with a growing wait (GND_RESIL1, 22 Dec 2026: one 'Network is unreachable' blanked the frost state)."""
    import time
    for i in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=timeout) as r: return json.load(r)
        except Exception:
            if i == tries - 1: raise
            time.sleep(wait[min(i, len(wait) - 1)])


CARRY_H = 48.0   # a failed fetch keeps the last good frost state this long, marked with its age (GND_RESIL1)


def frost_block(now, prev=None, fetch=None):
    """The 'frost' block: CFGI from the KORH climate reports; if the fetch fails, the last good block (from the previous ground.json)
    with its time, when that is under CARRY_H old; else state 'unknown'."""
    try:
        S = (fetch or cli_days)('KORH', now); c, fr, per = cfgi(S)
        return dict(state='frozen' if fr else 'thawed', cfgi=round(c, 1), frozen_at=FROZEN, thawed_below=THAWED, snow_cm=per[-1][2] if per else None,
                    t_mean_c=per[-1][1] if per else None, last_day=per[-1][0] if per else None, last_30=per[-30:],
                    read_at=now.strftime('%Y-%m-%dT%H:%MZ'),
                    source='NWS daily climate report, Worcester (KORH), via Iowa Environmental Mesonet; CFGI after Molnau & Bissell (1983)')
    except Exception as e:
        err = repr(e)[:200]
        F = (prev or {}).get('frost') or {}
        at = F.get('read_at') or (prev or {}).get('made')
        if F.get('state') in ('frozen', 'thawed') and at:
            try: age = (now - dt.datetime.strptime(at, '%Y-%m-%dT%H:%MZ').replace(tzinfo=dt.timezone.utc)).total_seconds() / 3600
            except ValueError: age = None
            if age is not None and 0 <= age < CARRY_H:
                keep = {k: v for k, v in F.items() if k not in ('error', 'carried', 'age_h', 'snodas')}
                return dict(keep, read_at=at, carried=True, age_h=round(age, 1), error=err,
                            note='Fetch failed this cycle; this is the last good reading, %s.' % at)
        return dict(state='unknown', error=err)


def cfgi(series):
    """Run the index through [(date, T, D)]; returns (final CFGI, frozen flag with 83/56 hysteresis, per-day list)."""
    c, frozen, out = 0.0, False, []
    for d, T, D in series:
        c = max(0.0, CFGI_A * c - T * math.exp(-0.4 * CFGI_K * D))
        frozen = c >= FROZEN or (frozen and c >= THAWED)
        out.append([d, round(T, 1), round(D, 1), round(c, 1), frozen])
    return c, frozen, out


def p5_now(log=print):
    sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab')); import lf_antecedent, pandas as pd
    t0 = pd.Timestamp.now(tz='UTC').floor('D') + pd.Timedelta(hours=12)
    if t0 > pd.Timestamp.now(tz='UTC') - pd.Timedelta(hours=2): t0 -= pd.Timedelta(days=1)   # latest Pass2 24H grid that is surely out
    return lf_antecedent.antecedent(t0.tz_localize(None), D3_LAT, D3_LON, log=log)


def cmd_run(a):
    now = dt.datetime.now(dt.timezone.utc); out = dict(made=now.strftime('%Y-%m-%dT%H:%MZ'), made_by='proto/ground_state.py', area='MassDOT District 3')
    try:
        P = p5_now(); w, amc = amc_class(P['p_mm'], now.month)
        out['wetness'] = dict(state=w, amc=amc, p5_mm=round(P['p_mm'], 1), p5_max_mm=round(P['p_max_mm'], 1), window_utc=P['window_utc'],
                              season='growing' if 5 <= now.month <= 10 else 'dormant',
                              source='NOAA MRMS MultiSensor QPE 24H Pass2, District 3 mean; NRCS NEH-4 table 4.2 classes')
    except Exception as e: out['wetness'] = dict(state='unknown', error=repr(e)[:200])
    try: prev = json.load(open(a.out))
    except Exception: prev = None
    out['frost'] = frost_block(now, prev)
    try:   # extra field only: SNODAS district snow (proto/live_feeds.py snow -> docs/site/data/live/snow.json); the CFGI above still uses KORH
        S = json.load(open(os.path.join(ROOT, 'docs', 'site', 'data', 'live', 'snow.json')))
        out['frost']['snodas'] = dict(date=S.get('date'), depth_cm_mean=S['depth_cm'].get('district_mean'), depth_cm_max=S['depth_cm'].get('district_max'),
                                      swe_mm_mean=(S.get('swe_mm') or {}).get('district_mean'), source=S.get('source'))
    except Exception: pass
    try:     # extra block only: NWM soil saturation, context (does not change 'ground'): proto/runoff/nwm_soilsat.py live, docs/proto/runoff/NWM_AMC.md
        sys.path.insert(0, os.path.join(HERE, 'runoff')); import nwm_soilsat
        out['soil'] = nwm_soilsat.live(log=lambda *x: None)
    except Exception as e: out['soil'] = dict(state='unknown', error=repr(e)[:200])
    fz =out['frost'].get('state') == 'frozen'; wt = out['wetness'].get('state')
    out['ground'] = 'frozen' if fz else (wt if wt in ('dry', 'normal', 'wet') else 'unknown')
    out['model_use'] = ('Shown for context only. The live forecast runs at the calibrated normal ground; the 5-day wetness rule lowered skill '
                        'in the 23 Oct 2026 backtest (docs/proto/runoff/AMC.md) and frozen ground is not yet backtested. Wet or frozen ground '
                        'means the forecast is likely too low.')
    os.makedirs(os.path.dirname(a.out) or '.', exist_ok=True)
    json.dump(out, open(a.out, 'w'), indent=1); print(json.dumps({k: out[k] for k in ('ground',)}), out['wetness'].get('p5_mm'), out['frost'].get('cfgi'))


def selftest():
    assert amc_class(10, 7) == ('dry', 'I') and amc_class(40, 7) == ('normal', 'II') and amc_class(60, 7) == ('wet', 'III')
    assert amc_class(10, 1) == ('dry', 'I') and amc_class(20, 1) == ('normal', 'II') and amc_class(30, 1) == ('wet', 'III')
    cold = [('d%02d' % i, -8.0, 0.0) for i in range(20)]
    c, fr, _ = cfgi(cold); assert fr and c > 83, c                 # 20 bare days at -8 C: frozen
    c2, fr2, _ = cfgi([(d, T, 40.0) for d, T, _ in cold]); assert not fr2 and c2 < 30, c2   # 40 cm of snow insulates
    c3, fr3, _ = cfgi(cold + [('w%02d' % i, 6.0, 0.0) for i in range(12)]); assert not fr3, c3   # a thaw week brings it back below 56
    assert num('T') == 0.0 and num('M') is None and num(3) == 3.0
    # GND_RESIL1: a failed fetch keeps the last good state under 48 h old, with its time; older or none -> unknown
    def bad(*a): raise OSError(101, 'Network is unreachable')
    now = dt.datetime(2026, 12, 21, 19, 55, tzinfo=dt.timezone.utc)
    prev = dict(made='2026-12-21T14:42Z', frost=dict(state='thawed', cfgi=2.5, last_day='2026-12-20'), wetness=dict(state='dry'))
    F = frost_block(now, prev, bad); assert F['state'] == 'thawed' and F['carried'] and F['read_at'] == '2026-12-21T14:42Z' and F['age_h'] == 5.2, F
    F2 = frost_block(now + dt.timedelta(hours=10), dict(made='2026-12-21T19:55Z', frost=F), bad)   # carried again: keeps the original time
    assert F2['read_at'] == '2026-12-21T14:42Z' and F2['age_h'] == 15.2, F2
    assert frost_block(now + dt.timedelta(hours=50), prev, bad)['state'] == 'unknown'
    assert frost_block(now, None, bad)['state'] == 'unknown' and frost_block(now, dict(frost=dict(state='unknown')), bad)['state'] == 'unknown'
    assert frost_block(now, prev, lambda st, n: cold)['state'] == 'frozen'
    print('selftest ok', round(c, 1), round(c2, 1), round(c3, 1))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd')
    r = sp.add_parser('run'); r.add_argument('--out', default=os.path.join(ROOT, 'docs', 'site', 'data', 'ground.json'))
    sp.add_parser('selftest'); a = ap.parse_args()
    cmd_run(a) if a.cmd == 'run' else selftest()
