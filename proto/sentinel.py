"""Sentinel: storm state QUIET / WATCH / ACTIVE for District 3, and when every live source last updated (docs/proto/live/SENTINEL.md).

    python proto/sentinel.py run [--github-output $GITHUB_OUTPUT]     # every ~10 min on GitHub Actions (sentinel.yml)
    python proto/sentinel.py selftest

Light by design (< 1 min): it reads NWS alerts (api.weather.gov), the newest MRMS radar 1 h rain over the District 3 box, the newest HRRR
cycle on AWS, and the freshness of the files the other workflows write (forecast, live feeds, USGS gauges).  It writes
docs/site/data/status.json.  It does not start any model run; what each state should start is wired in a later phase.

States (fixed 11 Nov 2026 before the first run; SENTINEL.md):
  ACTIVE  a Flash Flood Warning or Flood Warning in force touching District 3, or radar 1 h rain >= 25 mm anywhere in the District 3 box
  WATCH   a Flood Watch / Flash Flood Watch / Flood Advisory in force touching District 3, or radar 1 h rain >= 10 mm, or the newest forecast's
          rain gate triggered (not forced) with its window still open
  QUIET   otherwise
  Hysteresis: a lower state is entered only after 60 min with no condition of the higher one.
Commit rule (sentinel.yml): when the state changes, else when status.json is older than 60 min (QUIET) or 15 min (WATCH/ACTIVE).
"""
import argparse, datetime as dt, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
DATA = os.path.join(ROOT, 'docs', 'site', 'data'); OUT = os.path.join(DATA, 'status.json')
WARN = ('Flash Flood Warning', 'Flood Warning'); WATCHEV = ('Flood Watch', 'Flash Flood Watch', 'Flood Advisory')
AHEAD = ('Flood Watch', 'Flash Flood Watch')   # SENTINEL_WATCH1 (22 Dec 2026): a watch counts from the time NWS sends it, not from its onset
RAIN_ACTIVE, RAIN_WATCH = 25.0, 10.0; HOLD_MIN = 60; ORDER = ('QUIET', 'WATCH', 'ACTIVE')
HRRR = 'https://noaa-hrrr-bdp-pds.s3.amazonaws.com'


def utcnow(): return dt.datetime.now(dt.timezone.utc).replace(tzinfo=None, second=0, microsecond=0)


def iso(t): return t.strftime('%Y-%m-%dT%H:%MZ') if t else None


def pt(s):
    if not s: return None
    s = str(s).replace('Z', '').replace('+00:00', '')
    for f in ('%Y-%m-%dT%H:%M:%S', '%Y-%m-%dT%H:%M'):
        try: return dt.datetime.strptime(s[:19 if f.endswith('%S') else 16], f)
        except ValueError: pass
    return None


def jload(p):
    try: return json.load(open(p))
    except Exception: return None


def src_nws(now):
    os.environ['ARCHIVE_ALERT_EVENTS'] = ','.join(WARN + WATCHEV)
    import storm_archive as SA
    A = SA.alerts_live(48.0, now)     # SENTINEL_WATCH1: look back 48 h so a watch sent ahead of its onset is fetched (in_force decides what counts)
    if A.get('query') is None and not A.get('alerts'): raise RuntimeError('api.weather.gov unreachable')
    return dict(last=iso(now), next='real time (checked every run)', alerts=[dict(event=a['event'], sent=a.get('sent'), start=a['start'], end=None if a.get('open_ended') else a['end'],
                                                                                  towns=a['towns'][:12], **open_fields(a)) for a in in_force(A['alerts'], now)],
                ahead=[dict(event=a['event'], sent=a.get('sent'), start=a['start'], end=None if a.get('open_ended') else a['end'], towns=a['towns'][:12], vtec=a.get('vtec', ''),
                            **({'open_ended': True, 'expires': a.get('expires') or a.get('end')} if a.get('open_ended') else {}))
                       for a in warnings_ahead(A['alerts'], now)])


def vtec_action(v):
    """'/O.CON.KBOX.FL.W.0012.../' -> 'CON' ('' when there is no VTEC)."""
    p = str(v or '').strip('/').split('.')
    return p[1] if len(p) > 1 else ''



def supersede(alerts):
    """WARN_AHEAD2 (1 Jan 2027): per VTEC warning and town, only the newest sent message counts, BEFORE any skip, so a cancel (CAN / EXP)
    or an update that moves the onset (EXT) retires the older message for the towns it names.  A tie in sent time keeps both rows (the
    CAN / EXP skip then removes only the cancelled one); alerts without VTEC pass unchanged; a message left with no town is dropped."""
    newest = {}
    for a in alerts:
        k = vtec_key(a)
        if not k: continue
        for t in (a.get('towns') or []) or ['']:
            newest[(k, t)] = max(newest.get((k, t), ''), a.get('sent') or '')
    out = []
    for a in alerts:
        k = vtec_key(a)
        if not k: out.append(a); continue
        tw = [t for t in (a.get('towns') or []) if (a.get('sent') or '') >= newest[(k, t)]]
        if a.get('towns') and not tw: continue
        if not a.get('towns') and (a.get('sent') or '') < newest[(k, '')]: continue
        out.append(dict(a, towns=tw) if a.get('towns') else a)
    return out

def warnings_ahead(alerts, now):
    """RIVER_AHEAD1 (25 Dec 2026): Flood / Flash Flood Warnings already sent whose onset is still in the future (river warnings are often
    sent a day ahead).  They never count as ACTIVE before onset; decide() makes them WATCH and names them.  Cancelled or expired ones
    (VTEC CAN / EXP) are left out; per event and onset the newest is kept, with all towns."""
    out = {}
    for a in supersede(alerts):
        if a.get('event') not in WARN or vtec_action(a.get('vtec')) in ('CAN', 'EXP'): continue
        s0, e0, se = pt(a.get('start')), pt(a.get('end')), pt(a.get('sent'))
        if not s0 or s0 <= now + dt.timedelta(minutes=5) or (e0 and e0 < now) or (se and se > now + dt.timedelta(minutes=5)): continue
        k = vtec_key(a) or (a.get('event'), a.get('start'))       # WARN_END1: an update that moves the onset (EXT) is the same warning
        if k not in out: out[k] = dict(a, towns=list(a.get('towns') or []))
        else:
            b = out[k]; tw = b['towns'] + [t for t in (a.get('towns') or []) if t not in b['towns']]
            if (a.get('sent') or '') > (b.get('sent') or ''): b.update(a)
            b['towns'] = tw
    return list(out.values())


HOLD_OPEN_H = 6       # WARN_END1: an open-ended warning is kept this long after its message expires, so a late re-issue leaves no gap


def open_fields(a):
    """WARN_END1: the fields that mark an alert NWS gave with no end ('until further notice')."""
    return dict(open_ended=True, expires=a.get('expires') or a.get('end'), vtec=a.get('vtec', '')) if a.get('open_ended') else ({'vtec': a['vtec']} if a.get('vtec') else {})


def end_eff(a):
    """WARN_END1: when an alert stops counting: its end; for an open-ended one, its message's expiry plus HOLD_OPEN_H (None: no end known)."""
    if a.get('open_ended'):
        e = pt(a.get('expires') or a.get('end'))
        return e + dt.timedelta(hours=HOLD_OPEN_H) if e else None
    return pt(a.get('end'))


def vtec_key(a):
    """WARN_END1: one key per NWS warning across its updates: office, phenomenon, significance and event number from the VTEC string."""
    p = str(a.get('vtec') or '').strip('/').split('.')
    return ('vtec',) + tuple(p[2:6]) if len(p) >= 6 else None


def in_force(alerts, now):
    """Alerts that count now: not ended, and started (warnings, advisories) or, for a watch, sent (SENTINEL_WATCH1: a watch is issued ahead
    of its onset so the ensemble can be pre-staged; counting it only from onset hid it until the rain began)."""
    out = []
    for a in supersede(alerts):
        if vtec_action(a.get('vtec')) in ('CAN', 'EXP'): continue           # WARN_END1: a cancelled or expired warning goes at once
        if (end_eff(a) or now) < now: continue
        started = (pt(a.get('start')) or now) <= now + dt.timedelta(minutes=5)
        sent_ok = a.get('event') in AHEAD and (pt(a.get('sent')) or pt(a.get('start')) or now) <= now + dt.timedelta(minutes=5)
        if started or sent_ok: out.append(a)
    # an updated watch comes as a new alert beside the old one: per event and onset keep the newest (its end), with all towns
    best = {}
    for a in out:
        k = vtec_key(a) or (a.get('event'), a.get('start'))        # WARN_END1 / WARN_TWO_TIMES1: updates of one VTEC warning are one alert
        if k not in best: best[k] = dict(a, towns=list(a.get('towns') or []))
        else:
            b = best[k]; tw = b['towns'] + [t for t in (a.get('towns') or []) if t not in b['towns']]
            if (a.get('sent') or '') > (b.get('sent') or ''): b.update(a)
            b['towns'] = tw
    return list(best.values())


def src_radar(now):
    import live_feeds as LF
    t, u = LF.mrms_latest('RadarOnly_QPE_01H_00.00', 30, now); V, _, _ = LF.mrms_box(u)
    import numpy as np
    return dict(last=iso(t), next=iso(t + dt.timedelta(minutes=2)), product='MRMS RadarOnly QPE 1 h', max_1h_mm=round(float(np.nanmax(V)) if np.isfinite(V).any() else 0.0, 1))


def src_hrrr(now):
    import requests
    for h in range(0, 6):
        c = now.replace(minute=0) - dt.timedelta(hours=h)
        u = f'{HRRR}/hrrr.{c:%Y%m%d}/conus/hrrr.t{c:%H}z.wrfsfcf18.grib2.idx'
        if requests.head(u, timeout=20).status_code == 200:
            return dict(last=iso(c), next=iso(c + dt.timedelta(hours=1, minutes=50)), cycle=f'{c:%Y-%m-%d %H}Z', note='newest cycle with 18 h out on AWS')
    raise RuntimeError('no HRRR cycle in the last 6 h on AWS')


def src_files(now):
    """Freshness of what the other workflows write (no fetching)."""
    out = {}
    F = jload(os.path.join(DATA, 'forecast_status.json')) or {}
    out['forecast'] = dict(last=F.get('built'), issued=F.get('issued'), next='every 6 h (HRRR 00/06/12/18Z cycles, ~4 h later)', state=F.get('state'),
                           headline=F.get('headline'), gate=bool((F.get('gate') or {}).get('trigger')) and not (F.get('gate') or {}).get('forced'),
                           valid=F.get('valid'))
    L = jload(os.path.join(DATA, 'live', 'status.json')) or {}
    mk = pt(L.get('made'))
    out['live_feeds'] = dict(last=L.get('made'), next=iso(mk + dt.timedelta(hours=1)) if mk else None,
                             feeds={k: v.get('state') for k, v in (L.get('feeds') or {}).items()})
    G = jload(os.path.join(DATA, 'live', 'gauges.json')) or {}
    gt = pt(G.get('generated'))
    out['usgs_gauges'] = dict(last=iso(gt) if gt else None, next=iso(gt + dt.timedelta(hours=1)) if gt else None, gauges=G.get('n'),
                              note='USGS updates every ~15 min; this site reads them hourly (live feeds)')
    return out


def decide(S, now):
    """-> (raw state, [reasons])"""
    R = {'ACTIVE': [], 'WATCH': []}
    for a in (S.get('nws') or {}).get('alerts', []):
        ahead = a['event'] in AHEAD and (pt(a.get('start')) or now) > now
        (R['ACTIVE'] if a['event'] in WARN else R['WATCH']).append(f"{a['event']} {'from ' + str(a['start']) + ' ' if ahead else ''}{'until ' + str(a['end']) if a.get('end') else 'until further notice'} ({', '.join(a['towns'][:4])}{', ...' if len(a['towns']) > 4 else ''})")
    for a in (S.get('nws') or {}).get('ahead', []):   # RIVER_AHEAD1: a warning sent ahead of its onset is a WATCH until it starts
        kind = ' (river)' if '.FL.W.' in str(a.get('vtec') or '') else ''
        R['WATCH'].append(f"{a['event']}{kind} from {a['start']} {'until ' + str(a['end']) if a.get('end') else 'until further notice'} ({', '.join(a['towns'][:4])}{', ...' if len(a['towns']) > 4 else ''})")
    m = (S.get('radar') or {}).get('max_1h_mm')
    if m is not None:
        if m >= RAIN_ACTIVE: R['ACTIVE'].append(f'radar 1 h rain {m:g} mm >= {RAIN_ACTIVE:g}')
        elif m >= RAIN_WATCH: R['WATCH'].append(f'radar 1 h rain {m:g} mm >= {RAIN_WATCH:g}')
    f = S.get('forecast') or {}
    v1 = pt((f.get('valid') or [None, None])[1])
    if f.get('gate') and v1 and v1 >= now: R['WATCH'].append(f"forecast rain over the flood-model trigger (issued {f.get('issued')})")
    st = 'ACTIVE' if R['ACTIVE'] else 'WATCH' if R['WATCH'] else 'QUIET'
    return st, R['ACTIVE'] + R['WATCH']


def hysteresis(raw, prev, now):
    """-> (state, since, last_condition).  Up (or same) at once; down only after HOLD_MIN minutes without the current state's condition.
    last_condition = when the current state's own condition was last seen."""
    N = iso(now)
    if not prev or prev.get('state') not in ORDER: return raw, N, N
    ps = prev['state']; lc = pt(prev.get('last_condition')) or now
    if ORDER.index(raw) >= ORDER.index(ps): return raw, (prev.get('since') or N) if raw == ps else N, N
    if (now - lc).total_seconds() >= HOLD_MIN * 60: return raw, N, N
    return ps, prev.get('since') or N, iso(lc)


def nws_hold(prev, now, hold_h=12):
    """NWS_HOLD1 (28 Dec 2026): when api.weather.gov cannot be read, carry the last good read's alerts (in force and ahead) for up to
    hold_h hours, re-judged at `now` with in_force() and warnings_ahead(), so a warning sent before the outage still turns the site ACTIVE at
    its onset. -> dict(last, held_from, alerts, ahead) or None (no good read within hold_h)."""
    P = ((prev or {}).get('sources') or {}).get('nws') or {}
    t0 = pt(P.get('held_from') or (P.get('last') if not P.get('error') else None))
    if not t0 or (now - t0).total_seconds() > hold_h * 3600: return None
    allA = list(P.get('alerts') or []) + list(P.get('ahead') or [])
    if not allA and P.get('error'): return None
    keep = lambda L: [dict(event=x['event'], sent=x.get('sent'), start=x['start'], end=x['end'], towns=(x.get('towns') or [])[:12], **({'vtec': x['vtec']} if x.get('vtec') else {}), **({'open_ended': True, 'expires': x.get('expires')} if x.get('open_ended') else {})) for x in L]
    return dict(last=P.get('last'), held_from=iso(t0), alerts=keep(in_force(allA, now)), ahead=keep(warnings_ahead(allA, now)))


def run(a):
    now = utcnow(); prev = jload(OUT); S = {}; errors = {}
    for name, fn in (('nws', src_nws), ('radar', src_radar), ('hrrr', src_hrrr)):
        try: S[name] = fn(now)
        except Exception as e: errors[name] = repr(e)[:300]; S[name] = dict(error=errors[name], last=((prev or {}).get('sources', {}).get(name) or {}).get('last'))
    S.update(src_files(now))
    hold = None
    if 'nws' in errors:      # NWS_HOLD1: keep the last good warnings (up to 12 h) instead of dropping them, and say so
        try: hold = nws_hold(prev, now)
        except Exception as e: hold = None; print('nws hold failed:', repr(e)[:150], flush=True)
        if hold: S['nws'] = dict(S['nws'], **hold)
    raw, reasons = decide(S, now); state, since, lastc = hysteresis(raw, prev, now)
    if 'nws' in errors:
        reasons = reasons + ([f"NWS alerts unreachable: warnings shown are from {hold['held_from']}"] if hold else
                             ['NWS alerts unreachable: warnings may be missing here, check weather.gov'])
    blind = 'nws' in errors and 'radar' in errors
    if blind:   # cannot see warnings or rain: keep the previous state, say so, and fail the job so an Issue is opened
        state, since, lastc = ((prev or {}).get('state') or 'QUIET'), ((prev or {}).get('since') or iso(now)), (prev or {}).get('last_condition')
        reasons = reasons + ['NWS alerts and radar both unreachable: state held from the last good check']
    out = dict(made=iso(now), made_by='proto/sentinel.py', doc='docs/proto/live/SENTINEL.md', state=state, blind=blind, since=since, raw_state=raw,
               last_condition=lastc, reasons=reasons or ['no warning, watch or heavy rain in District 3'], sources=S, errors=errors,
               rules=dict(ACTIVE=f'Flash Flood / Flood Warning in District 3, or radar 1 h rain >= {RAIN_ACTIVE:g} mm',
                          WATCH=f'Flood Watch / Flash Flood Watch / Flood Advisory in District 3, radar 1 h rain >= {RAIN_WATCH:g} mm, or forecast rain over the model trigger',
                          QUIET='otherwise', hold_min=HOLD_MIN))
    json.dump(out, open(OUT, 'w'), indent=1)
    changed = not prev or prev.get('state') != state
    age = (now - (pt((prev or {}).get('made')) or now - dt.timedelta(days=1))).total_seconds() / 60
    commit = changed or age >= (60 if state == 'QUIET' else 15) - 3
    print(f"state {state} (raw {raw}, since {since}); {'; '.join(reasons) or 'quiet'}; errors {list(errors)}; commit {commit}", flush=True)
    if a.github_output:
        with open(a.github_output, 'a') as f: f.write(f"state={state}\nchanged={'true' if changed else 'false'}\ncommit={'true' if commit else 'false'}\nerrors={','.join(errors)}\n")
    return 1 if blind else 0


def selftest():
    now = dt.datetime(2026, 11, 11, 12, 0)
    S = dict(nws=dict(alerts=[]), radar=dict(max_1h_mm=3.0), forecast=dict(gate=False))
    assert decide(S, now)[0] == 'QUIET'
    S['radar']['max_1h_mm'] = 12; assert decide(S, now)[0] == 'WATCH'
    S['nws']['alerts'] = [dict(event='Flash Flood Warning', end='2026-11-11T14:00Z', towns=['Worcester'])]; assert decide(S, now)[0] == 'ACTIVE'
    S = dict(nws=dict(alerts=[]), radar=dict(max_1h_mm=0), forecast=dict(gate=True, valid=['2026-11-11T06:00Z', '2026-11-13T06:00Z'], issued='x'))
    assert decide(S, now)[0] == 'WATCH'
    # hysteresis: up at once, down only after 60 min
    st, since, lc = hysteresis('ACTIVE', dict(state='QUIET', since='2026-11-11T10:00Z'), now); assert st == 'ACTIVE' and since == '2026-11-11T12:00Z'
    p = dict(state='ACTIVE', since='2026-11-11T11:00Z', last_condition='2026-11-11T11:30Z')
    assert hysteresis('QUIET', p, now)[0] == 'ACTIVE'
    assert hysteresis('QUIET', p, now + dt.timedelta(minutes=31))[0] == 'QUIET'
    assert hysteresis('WATCH', p, now + dt.timedelta(minutes=31))[0] == 'WATCH'
    # SENTINEL_WATCH1: a Flood Watch sent before its onset counts (WATCH, onset named); a warning with a future onset does not
    W = dict(event='Flood Watch', sent='2026-11-11T05:00Z', start='2026-11-13T06:00Z', end='2026-11-14T15:00Z', towns=['Worcester', 'Milford'])
    F = dict(event='Flood Warning', sent='2026-11-11T05:00Z', start='2026-11-13T06:00Z', end='2026-11-14T15:00Z', towns=['Worcester'])
    A = dict(event='Flood Advisory', sent='2026-11-11T05:00Z', start='2026-11-13T06:00Z', end='2026-11-14T15:00Z', towns=['Worcester'])
    L = in_force([W, F, A], now); assert [a['event'] for a in L] == ['Flood Watch'], L
    S = dict(nws=dict(alerts=L), radar=dict(max_1h_mm=0), forecast=dict(gate=False)); st, rs = decide(S, now)
    assert st == 'WATCH' and 'from 2026-11-13T06:00Z' in rs[0], rs
    assert in_force([dict(W, sent='2026-11-12T05:00Z')], now) == []                       # not yet sent
    U = in_force([W, dict(W, sent='2026-11-11T09:00Z', end='2026-11-14T18:00Z', towns=['Ashby'])], now)
    assert len(U) == 1 and U[0]['end'] == '2026-11-14T18:00Z' and set(U[0]['towns']) == {'Worcester', 'Milford', 'Ashby'}, U
    assert in_force([dict(W, end='2026-11-11T11:00Z')], now) == []                        # over
    # RIVER_AHEAD1: the 25 Dec 16:32Z Assabet warning (sent ahead of a 27 Dec 00Z onset) is WATCH before onset, ACTIVE from onset
    RW = dict(event='Flood Warning', sent='2026-12-25T16:32Z', start='2026-12-27T00:00Z', end='2026-12-27T06:00Z', towns=['Maynard', 'Stow'],
              vtec='/O.EXT.KBOX.FL.W.0031.261227T0000Z-261227T0600Z/')
    t1 = dt.datetime(2026, 12, 25, 16, 46)
    Ah = warnings_ahead([RW], t1); assert len(Ah) == 1 and in_force([RW], t1) == [], Ah
    st, rs = decide(dict(nws=dict(alerts=[], ahead=Ah), radar=dict(max_1h_mm=0), forecast=dict(gate=False)), t1)
    assert st == 'WATCH' and 'Flood Warning (river) from 2026-12-27T00:00Z' in rs[0] and 'Maynard' in rs[0], rs
    t2 = dt.datetime(2026, 12, 27, 0, 0)
    assert warnings_ahead([RW], t2) == [] and decide(dict(nws=dict(alerts=in_force([RW], t2)), radar=dict(max_1h_mm=0), forecast=dict(gate=False)), t2)[0] == 'ACTIVE'
    assert warnings_ahead([dict(RW, vtec='/O.CAN.KBOX.FL.W.0031.261227T0000Z-261227T0600Z/')], t1) == []        # cancelled
    assert warnings_ahead([dict(RW, end='2026-12-25T10:00Z')], t1) == []                                     # over
    assert warnings_ahead([dict(RW, event='Flood Watch')], t1) == []                                         # watches stay in in_force
    # WARN_END1 (31 Dec): an EXT update that moves the onset of the same VTEC warning is one warning ahead, newest sent, all towns
    U1 = dict(RW, vtec='/O.NEW.KBOX.FL.W.0049.270101T1200Z-000000T0000Z/', sent='2026-12-24T14:47Z', towns=['Acton'])
    U2 = dict(U1, vtec='/O.EXT.KBOX.FL.W.0049.270101T0000Z-000000T0000Z/', sent='2026-12-24T16:11Z', start=RW['start'], towns=['Acton', 'Concord'])
    Ah2 = warnings_ahead([U1, U2], t1); assert len(Ah2) == 1 and Ah2[0]['sent'] == U2['sent'] and Ah2[0]['towns'] == ['Acton', 'Concord'], Ah2
    # WARN_AHEAD2 (1 Jan 2027): newest message per VTEC warning and town counts, before any skip
    tA = dt.datetime(2027, 1, 1, 0, 40)
    N1 = dict(event='Flood Warning', sent='2026-12-31T14:47Z', start='2027-01-01T12:00Z', end='2027-01-02T12:00Z', towns=['Acton'], vtec='/O.NEW.KBOX.FL.W.0049.270101T1200Z-000000T0000Z/')
    E1 = dict(N1, sent='2026-12-31T16:11Z', start='2027-01-01T00:00Z', vtec='/O.EXT.KBOX.FL.W.0049.270101T0000Z-000000T0000Z/')
    assert warnings_ahead([N1, E1], tA) == [] and [a['sent'] for a in in_force([N1, E1], tA)] == [E1['sent']]          # onset moved earlier, now passed
    P1 = dict(N1, start='2026-12-31T20:00Z', towns=['Acton', 'Stow'], vtec='/O.NEW.KBOX.FL.W.0050.261231T2000Z-270102T1200Z/')
    C1 = dict(P1, sent='2026-12-31T22:00Z', towns=['Acton'], vtec='/O.CAN.KBOX.FL.W.0050.000000T0000Z-270102T1200Z/')
    assert [a['towns'] for a in in_force([P1, C1], tA)] == [['Stow']]                                                 # partial cancel
    C2 = dict(C1, towns=['Acton', 'Stow']); assert in_force([P1, C2], tA) == [] and warnings_ahead([P1, C2], tA) == []  # full cancel
    L1 = dict(P1, sent='2026-12-31T23:00Z', start='2027-01-02T00:00Z', vtec='/O.EXT.KBOX.FL.W.0050.270102T0000Z-270102T1200Z/')
    assert in_force([P1, L1], tA) == [] and len(warnings_ahead([P1, L1], tA)) == 1                                  # onset moved later: ahead only
    T1 = dict(P1, sent=C1['sent'], towns=['Acton'], vtec='/O.CON.KBOX.FL.W.0050.000000T0000Z-270102T1200Z/')
    assert [a['vtec'] for a in in_force([C1, T1], tA)] == [T1['vtec']]                                              # tie CAN / CON keeps CON
    assert len(in_force([dict(event='Flash Flood Warning', start='2026-12-31T20:00Z', end='2027-01-01T06:00Z', towns=['Worcester'])], tA)) == 1   # no VTEC: unchanged
    # WARN_END1 (31 Dec 2026): an open-ended warning stays until its message expires + 6 h; a CAN drops it at once; one VTEC warning = one alert
    OE = dict(event='Flood Warning', sent='2026-12-31T03:25Z', start='2026-12-31T03:25Z', end='2026-12-31T18:00Z', expires='2026-12-31T18:00Z', open_ended=True,
              towns=['Framingham'], vtec='/O.EXT.KBOX.FL.W.0044.000000T0000Z-000000T0000Z/')
    assert len(in_force([OE], dt.datetime(2026, 12, 31, 19, 0))) == 1 and in_force([OE], dt.datetime(2027, 1, 1, 0, 30)) == []
    assert in_force([dict(OE, vtec='/O.CAN.KBOX.FL.W.0044.000000T0000Z-000000T0000Z/')], dt.datetime(2026, 12, 31, 9, 0)) == []
    OW = dict(event='Flood Watch', sent='2026-12-31T02:00Z', start='2027-01-01T12:00Z', end='2026-12-31T18:00Z', expires='2026-12-31T18:00Z', open_ended=True, towns=['Acton'])
    assert len(in_force([OW], dt.datetime(2026, 12, 31, 19, 0))) == 1                                   # (2) still counted at 31 Dec 19:00Z
    old_ = dict(OE, sent='2026-12-30T20:38Z', start='2026-12-30T20:38Z', end='2026-12-31T08:45Z', expires='2026-12-31T08:45Z')
    U2 = in_force([old_, OE], dt.datetime(2026, 12, 31, 8, 0)); assert len(U2) == 1 and U2[0]['sent'] == '2026-12-31T03:25Z', U2
    st_, rs_ = decide(dict(nws=dict(alerts=[dict(OE, end=None)]), radar=dict(max_1h_mm=0), forecast=dict(gate=False)), dt.datetime(2026, 12, 31, 9, 0))
    assert st_ == 'ACTIVE' and 'until further notice' in rs_[0], rs_
    # NWS_HOLD1: an outage keeps the last good read's warnings for 12 h, re-judged at the new time
    FR = dict(event='Flood Warning', sent='2026-12-28T03:01Z', start='2026-12-29T02:43Z', end='2026-12-30T00:00Z', towns=['Fitchburg'], vtec='/O.NEW.KBOX.FL.W.0039.x/')
    FW = dict(event='Flood Watch', sent='2026-12-27T20:00Z', start='2026-12-28T11:00Z', end='2026-12-29T12:00Z', towns=['Worcester'])
    good = dict(sources=dict(nws=dict(last='2026-12-28T16:14Z', alerts=[FW], ahead=[FR])))
    h = nws_hold(good, dt.datetime(2026, 12, 28, 16, 40)); assert h and h['held_from'] == '2026-12-28T16:14Z' and len(h['alerts']) == 1 and len(h['ahead']) == 1, h
    h2 = nws_hold(dict(sources=dict(nws=dict(h, error='x'))), dt.datetime(2026, 12, 29, 3, 0))
    assert h2 and [x['event'] for x in h2['alerts']] == ['Flood Watch', 'Flood Warning'] and h2['ahead'] == [], h2
    assert decide(dict(nws=h2, radar=dict(max_1h_mm=0), forecast=dict(gate=False)), dt.datetime(2026, 12, 29, 3, 0))[0] == 'ACTIVE'
    assert nws_hold(dict(sources=dict(nws=dict(h, error='x'))), dt.datetime(2026, 12, 29, 4, 30)) is None, 'hold ends after 12 h'
    assert nws_hold(None, dt.datetime(2026, 12, 28, 16, 40)) is None and nws_hold(dict(sources=dict(nws=dict(error='x', last='2026-12-28T16:14Z'))), dt.datetime(2026, 12, 28, 16, 40)) is None
    print('sentinel selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd'); ap.add_argument('--github-output'); a = ap.parse_args()
    sys.exit(selftest() or 0 if a.cmd == 'selftest' else run(a))
