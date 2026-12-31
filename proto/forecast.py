"""Road-closure FORECAST for MassDOT District 3: NOAA HRRR rain -> gate -> (LISFLOOD-FP + prototype.py on the boxes with heavy rain) -> status.

    python proto/forecast.py gate   [--init 2023-09-11T12Z] [--force] --out gate.json [--github-output $GITHUB_OUTPUT]
    python proto/forecast.py status --gate gate.json [--run key=<prototype out dir>[,<flood out dir>] ...] --out docs/site/data/forecast_status.json
    python proto/forecast.py calib  --out docs/proto/forecast/gate_calibration.json          # catalogue storms: HRRR (and MRMS) rain vs the gate
    python proto/forecast.py background --start 2023-06-01 --end 2023-09-30 --out ...      # one 12z cycle a day: how often the gate fires
    python proto/forecast.py selftest

Gate (the cheap step that runs every 6 h): the HRRR hourly rain buckets of one cycle (48 h for 00/06/12/18z) on the native 3 km grid, the
maximum 1 h / 6 h / 24 h running accumulation at every HRRR point, and per District 3 town the maximum over the points inside it (the nearest
point for towns smaller than a cell).  The flood model runs only when a town's 6 h maximum reaches GATE_6H_MM or its 24 h maximum
GATE_24H_MM (thresholds and their derivation: docs/proto/forecast/GATE.md, numbers in gate_calibration.json).  Then up to MAX_BOXES 20 x 20 km
boxes (the validated prototype set-up) are centred on the heaviest forecast rain, greedily, each removing the points it covers.
"""
import os, sys, re, json, math, argparse, time, datetime as dt
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
sys.path.insert(0, os.path.join(ROOT, 'sim', 'colab'))
import hrrr_rain  # noqa: E402

D3_BOX = (128000.0, 856000.0, 206000.0, 946000.0)      # EPSG:26986, as proto/turing/run_storm.slurm and sim/colab/lf_domain.py
# EAST_BOX1 (26 Dec 2026): public box centres may sit up to x = 224 km, so the towns east of D3_BOX (Natick, Wayland, Millis, Sherborn, and
# the east of Framingham, Franklin, Holliston, Medway, Sudbury, Westford) can be computed; D3_BOX itself (gate area, District run) is unchanged
BOX_PLACE = (D3_BOX[0], D3_BOX[1], float(os.environ.get('FORECAST_BOX_X1', '224000')), D3_BOX[3])
BOX_KM = 20; MAX_BOXES = int(os.environ.get('FORECAST_MAX_BOXES', '4'))
# Gate thresholds (mm of HRRR forecast rain, maximum over the HRRR points of one District 3 town).  Set from gate_calibration.json: every
# catalogue closure storm whose HRRR forecast was available before the first report must fire it (see GATE.md for the numbers).
GATE_6H_MM = float(os.environ.get('GATE_6H_MM', '25'))
GATE_24H_MM = float(os.environ.get('GATE_24H_MM', '40'))
WATER_MM = float(os.environ.get('WATER_MM', '8'))   # below the trigger, rain of >= WATER_MM somewhere in District 3 still runs the flood model on the wettest box
                                                    # (gate 'forced', never a warning, not scored): the Forecast map always shows where water collects
CLOSE_P = 0.5


def log(*a): print(*a, flush=True)


# ------------------------------------------------------------------ District 3 towns
def d3_towns():
    """[(name, label lon/lat, [rings lon/lat])] for the 77 District 3 towns (docs/towns.json polygons, district from docs/data.json; 73 until 29 Dec 2026, when Acton, Ayer, Medfield and Millbury were added to match MassDOT; the 24 and 28 Dec tests keep the 73, docs/proto/scoring/towns73.json)."""
    B = json.load(open(os.path.join(ROOT, 'docs', 'major.json')))['origin']; OX, OY, Q = B
    D = json.load(open(os.path.join(ROOT, 'docs', 'data.json')))
    names = {f['properties']['name'] for f in D['towns']['features'] if str(f['properties'].get('district')).split('.')[0] == '3'}
    out = []
    for t in json.load(open(os.path.join(ROOT, 'docs', 'towns.json')))['towns']:
        if t['n'] not in names: continue
        rings = []
        for poly in t['p']:
            for ring in poly:
                x = np.cumsum(ring[0::2]) / Q + OX; y = np.cumsum(ring[1::2]) / Q + OY; rings.append(np.c_[x, y])
        out.append((t['n'], t['l'], rings))
    return out


class Gate:
    """HRRR points over District 3 and which town each belongs to."""
    def __init__(self, msg, towns=None):
        from matplotlib.path import Path
        G = hrrr_rain.LccGrid(msg); self.G = G
        towns = towns or d3_towns(); self.towns = towns
        allx = np.concatenate([r[:, 0] for _, _, rr in towns for r in rr]); ally = np.concatenate([r[:, 1] for _, _, rr in towns for r in rr])
        m = (G.lat > ally.min() - 0.08) & (G.lat < ally.max() + 0.08) & (G.lon > allx.min() - 0.08) & (G.lon < allx.max() + 0.08)
        rr_, cc_ = np.nonzero(m); self.r0, self.r1, self.c0, self.c1 = rr_.min(), rr_.max() + 1, cc_.min(), cc_.max() + 1
        la = G.lat[self.r0:self.r1, self.c0:self.c1]; lo = G.lon[self.r0:self.r1, self.c0:self.c1]; self.lat, self.lon = la, lo
        P = np.c_[lo.ravel(), la.ravel()]; self.town_pts = []; inside = np.zeros(len(P), bool)
        for n, lab, rings in towns:
            k = np.zeros(len(P), bool)
            for r in rings: k |= Path(r).contains_points(P)
            idx = np.nonzero(k)[0]
            if not len(idx): idx = np.array([int(np.argmin((P[:, 0] - lab[0]) ** 2 + (P[:, 1] - lab[1]) ** 2))])
            self.town_pts.append(idx); inside[idx] = True
        self.inside = inside
        from pyproj import Transformer
        X, Y = Transformer.from_crs(4326, 26986, always_xy=True).transform(P[:, 0], P[:, 1]); self.X, self.Y = np.asarray(X), np.asarray(Y)

    def cut(self, v): return v[self.r0:self.r1, self.c0:self.c1].ravel()


def running_max(R, w):
    """R (H, n) hourly rain -> (max over windows of w hours (n,), start hour index of that window (n,))."""
    H = R.shape[0]; w = min(w, H)
    C = np.concatenate([np.zeros_like(R[:1]), np.cumsum(R, 0)]); S = C[w:] - C[:-w]
    return S.max(0), S.argmax(0)


def stats(R):
    m1, a1 = running_max(R, 1); m6, a6 = running_max(R, 6); m24, a24 = running_max(R, 24)
    return dict(max1h=m1, max6h=m6, max24h=m24, total=R.sum(0), t6=a6, t24=a24)


def evaluate(init, H, R, gate, force=False, fallen=None):
    """Gate decision + summary from hourly HRRR rain R (H, n points of the gate window).
    fallen (BOX_FALLEN1, opt-in, shadow only; default None): measured hourly rain of up to 24 h before the issue time on the same points.
    It is used ONLY to place the boxes (score on fallen + forecast rain); the gate decision, the number of boxes, the reported box and town
    figures and everything else are those of the forecast rain alone.  None or all zero -> exactly the live rule."""
    import pandas as pd
    nmax_ = None
    if fallen is not None and np.any(np.asarray(fallen) > 0):
        live_ = evaluate(init, H, R, gate, force); nmax_ = len(live_['boxes'])
        if not nmax_: return live_
        Sp = stats(np.concatenate([np.asarray(fallen, np.float32), R]))
    init = pd.Timestamp(init); S = stats(R); ins = gate.inside
    if nmax_ is None: Sp = S
    def iso(h): return (init + pd.Timedelta(hours=int(h))).strftime('%Y-%m-%dT%H:%MZ')
    towns = []; raw = {}
    for (n, lab, _), idx in zip(gate.towns, gate.town_pts):
        raw[n.title()] = (float(S['max6h'][idx].max()), float(S['max24h'][idx].max()))
        k = idx[int(np.argmax(S['max6h'][idx]))]; k24 = idx[int(np.argmax(S['max24h'][idx]))]
        towns.append(dict(town=n.title(), max1h_mm=round(float(S['max1h'][idx].max()), 1), max6h_mm=round(float(S['max6h'][k]), 1),
                          max6h_window=[iso(S['t6'][k]), iso(S['t6'][k] + min(6, H))], max24h_mm=round(float(S['max24h'][k24]), 1),
                          total_mm=round(float(S['total'][idx].max()), 1), mean_total_mm=round(float(S['total'][idx].mean()), 1)))
    towns.sort(key=lambda t: -t['max6h_mm'])
    # on the unrounded values (13 Nov 2026: a town at 24.96 mm rounded to 25.0, fired the trigger, and no box scored >= 1: no flood run)
    hit = [t for t in towns if raw[t['town']][0] >= GATE_6H_MM or raw[t['town']][1] >= GATE_24H_MM]
    water = (not hit) and float(S['total'][ins].max()) >= WATER_MM
    trig = bool(hit) or force or water
    # boxes: greedy on the exceedance score over points inside District 3
    score = np.where(ins, np.maximum(Sp['max6h'] / GATE_6H_MM, Sp['max24h'] / GATE_24H_MM), 0.0)
    boxes, left = [], score >= (1.0 if hit else 0.0)
    if trig:
        if not hit:      # forced with no exceedance: one box on the wettest point (forecast total)
            score = np.where(ins, Sp['total'] + 1e-3 * Sp['max6h'], -1.0); left = ins.copy()
        x0d, y0d, x1d, y1d = BOX_PLACE; half = BOX_KM * 500.0
        while left.any() and len(boxes) < (nmax_ if nmax_ is not None else (MAX_BOXES if hit else 1)):
            k = int(np.argmax(np.where(left, score, -1)))
            cx = min(max(round(gate.X[k] / 1000) * 1000, x0d + half), x1d - half); cy = min(max(round(gate.Y[k] / 1000) * 1000, y0d + half), y1d - half)
            b = [cx - half, cy - half, cx + half, cy + half]
            if any(x['box'] == [int(v) for v in b] for x in boxes):   # the peak lies outside the modelled area (towns east of D3_BOX, e.g.
                left &= ~(np.hypot(gate.X - gate.X[k], gate.Y - gate.Y[k]) < half + 5000); continue   # Natick, Wayland): same clamped box again
            inb = (gate.X >= b[0]) & (gate.X < b[2]) & (gate.Y >= b[1]) & (gate.Y < b[3])
            cov = (gate.X >= b[0] - 5000) & (gate.X < b[2] + 5000) & (gate.Y >= b[1] - 5000) & (gate.Y < b[3] + 5000)
            tw = sorted({t['town'] for t, idx in zip([dict(town=n.title()) for n, _, _ in gate.towns], gate.town_pts) if inb[idx].any()})
            boxes.append(dict(id=f'b{len(boxes) + 1}', box=[int(v) for v in b], center_lonlat=[round(float(gate.lon.ravel()[k]), 3), round(float(gate.lat.ravel()[k]), 3)],
                              max6h_mm=round(float(S['max6h'][inb & ins].max()), 1) if (inb & ins).any() else 0.0,
                              max24h_mm=round(float(S['max24h'][inb & ins].max()), 1) if (inb & ins).any() else 0.0,
                              max6h_window=[iso(S['t6'][k]), iso(S['t6'][k] + min(6, H))], towns=tw))
            left &= ~(cov | (np.hypot(gate.X - gate.X[k], gate.Y - gate.Y[k]) < half + 5000))   # always retire the peak itself, even when the box was clamped away from it
    if trig and not boxes:   # the trigger fired from points outside District 3 (a town's points reach past the district): one box on the wettest point inside
        k = int(np.argmax(np.where(ins, np.maximum(Sp['max6h'] / GATE_6H_MM, Sp['max24h'] / GATE_24H_MM), -1.0))); x0d, y0d, x1d, y1d = BOX_PLACE; half = BOX_KM * 500.0
        cx = min(max(round(gate.X[k] / 1000) * 1000, x0d + half), x1d - half); cy = min(max(round(gate.Y[k] / 1000) * 1000, y0d + half), y1d - half)
        b = [cx - half, cy - half, cx + half, cy + half]; inb = (gate.X >= b[0]) & (gate.X < b[2]) & (gate.Y >= b[1]) & (gate.Y < b[3])
        boxes.append(dict(id='b1', box=[int(v) for v in b], center_lonlat=[round(float(gate.lon.ravel()[k]), 3), round(float(gate.lat.ravel()[k]), 3)],
                          max6h_mm=round(float(S['max6h'][inb & ins].max()), 1) if (inb & ins).any() else 0.0,
                          max24h_mm=round(float(S['max24h'][inb & ins].max()), 1) if (inb & ins).any() else 0.0,
                          max6h_window=[iso(S['t6'][k]), iso(S['t6'][k] + min(6, H))],
                          towns=sorted({n.title() for (n, _, _), idx in zip(gate.towns, gate.town_pts) if inb[idx].any()}), fallback=True))
    if nmax_ is not None:
        for b_ in boxes: b_['placed_on'] = 'measured rain of the 24 h before issue + forecast (BOX_FALLEN1, shadow)'
    k6 = int(np.argmax(np.where(ins, S['max6h'], -1)))
    d3 = dict(max1h_mm=round(float(S['max1h'][ins].max()), 1), max6h_mm=round(float(S['max6h'][ins].max()), 1), max24h_mm=round(float(S['max24h'][ins].max()), 1),
              max_total_mm=round(float(S['total'][ins].max()), 1), mean_total_mm=round(float(S['total'][ins].mean()), 1),
              max6h_window=[iso(S['t6'][k6]), iso(S['t6'][k6] + min(6, H))], max6h_lonlat=[round(float(gate.lon.ravel()[k6]), 3), round(float(gate.lat.ravel()[k6]), 3)])
    hr = R[:, ins]
    return dict(issued=init.strftime('%Y-%m-%dT%H:%MZ'), horizon_h=int(H), valid=[iso(0), iso(H)], source='NOAA HRRR (3 km), hourly APCP buckets',
                thresholds=dict(max6h_mm=GATE_6H_MM, max24h_mm=GATE_24H_MM, rule='flood model runs when any District 3 town has a forecast 6 h maximum >= max6h_mm '
                                'or a 24 h maximum >= max24h_mm (maximum over the HRRR 3 km points in the town)', basis='docs/proto/forecast/GATE.md'),
                trigger=trig, forced=bool((force or water) and not hit), water_mode=bool(water and not force), towns_over=[t['town'] for t in hit], district=d3, boxes=boxes, towns=towns,
                hourly=dict(t0=iso(0), mean_mm=[round(float(v), 2) for v in hr.mean(1)], max_mm=[round(float(v), 1) for v in hr.max(1)]))


def fetch_gate(init, H):
    """Hourly HRRR rain on the gate window for forecast hours 1..H -> (R (H, n), gate, missing hours)."""
    m1 = hrrr_rain.apcp(init, 1)
    if m1 is None: raise SystemExit(f'HRRR {init} f01 not on AWS')
    g = Gate(m1)
    F = hrrr_rain.hourly(init, H, None, log=log)
    miss = [i + 1 for i, v in enumerate(F) if v is None]
    R = np.stack([g.cut(v) if v is not None else np.zeros(len(g.X), np.float32) for v in F]).astype(np.float32)
    return R, g, miss


def cmd_gate(a):
    if a.init: init = hrrr_rain.parse_init(a.init); H = hrrr_rain.horizon(init)
    else: init, H = hrrr_rain.latest_cycle()
    if init is None: raise SystemExit('no complete HRRR cycle found')
    if a.hours: H = min(H, a.hours)
    log(f'HRRR cycle {init:%Y-%m-%d %H}z, {H} forecast hours')
    t_ = time.time(); R, g, miss = fetch_gate(init, H)
    out = evaluate(init, H, R, g, a.force); out['missing_hours'] = miss; out['fetch_s'] = round(time.time() - t_)
    d = out['district']
    log(f"District 3: max 1 h {d['max1h_mm']} mm, 6 h {d['max6h_mm']} mm ({d['max6h_window'][0]}), 24 h {d['max24h_mm']} mm, total {d['max_total_mm']} mm; "
        f"trigger {out['trigger']} ({', '.join(out['towns_over'][:8]) or 'no town over'}); boxes {[b['box'] for b in out['boxes']]}; "
        f"missing forecast hours {miss or 'none'}; fetch {out['fetch_s']} s")
    if len(miss) > H // 4: raise SystemExit(f'{len(miss)} of {H} HRRR forecast hours missing: not publishing a forecast from them')
    for t in out['towns'][:8]: log(f"  {t['town']:<18} 6 h {t['max6h_mm']:5.1f}  24 h {t['max24h_mm']:5.1f}  total {t['total_mm']:5.1f}")
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True); json.dump(out, open(a.out, 'w'), indent=1)
    if a.github_output:
        with open(a.github_output, 'a') as f:
            f.write(f"trigger={'true' if out['trigger'] else 'false'}\n")
            f.write('boxes=' + json.dumps([dict(id=b['id'], box=','.join(str(v) for v in b['box'])) for b in out['boxes']]) + '\n')
            f.write(f"init={init:%Y-%m-%dT%H}Z\nhours={H}\n")


# ------------------------------------------------------------------ status for the viewer
RAIN_ONSET_MM = 1.0     # = proto/prototype.py RC_RAIN_ONSET_MM
RISE_CM = 30.0          # P1 rise rule (adopted 8 Nov 2026, docs/proto/prospective/CHANGE_2026-11-08.md): a closure needs >= 30 cm of water the storm added


def rises(d, i0, cm=RISE_CM):
    """True when the depth series d (cm, one value per frame) rises at least cm above its depth at rain onset (frame i0) at some later frame."""
    if not d: return False
    j = min(i0, len(d) - 1); b = d[j] or 0
    return max((v or 0) for v in d[j:]) - b >= cm


def onset_frame(rain, fh, hours=None):
    """Frame index at which the box-mean rain since the start of the run first reaches RAIN_ONSET_MM (0 when there is no rain series).
    hours: the frames' times in hours (summary.json frame_hours) when known, else frames are fh hours apart.
    13 Dec 2026 (CHANGE_2026-12-13.md): a rain series that never reaches the onset gives the LAST frame (no rain-driven closure can follow), not 0;
    before, a member whose 48 h window ended before the rain counted the start-up spill of the channels at t = 0 as forecast closures."""
    c = np.cumsum([v or 0 for v in rain]); k = np.nonzero(c >= RAIN_ONSET_MM)[0]
    if not len(k):
        if not any(v is not None for v in rain): return 0                    # no series (or all missing): as before
        if hours: return len(hours) - 1
        return int(round(len(rain) / fh)) if fh else 10 ** 6               # past the last frame: rises() and the start filter see the end state
    if hours: return next((i for i, h in enumerate(hours) if h >= float(k[0]) - 1e-6), len(hours) - 1)
    return int(round(float(k[0]) / fh)) if fh else 0


def run_summary(key, pdir, fdir=None, box=None):
    """Forecast closures from one prototype run.  Segments already at >= 30 cm when the rain begins (box-mean rain since the start reaches
    RAIN_ONSET_MM) are the model's start state (river / pond cells beside the road, channels start a third full), not forecast closures:
    counted apart.  The live runs also measure closure depth above that start state (PROTO_RC_START_H=rain, docs/proto/prospective/CHANGE_2026-11-05.md)."""
    S = json.load(open(os.path.join(pdir, 'summary.json'))); g = json.load(open(os.path.join(pdir, 'segments.geojson')))
    import pandas as pd
    T0 = pd.Timestamp(S['storm_start'].replace('Z', ''))
    def at(h): return (T0 + pd.Timedelta(hours=h)).strftime('%Y-%m-%dT%H:%MZ')
    rain = S.get('rain_hourly_mean_mm') or []
    fh = (S.get('frame_min') or S.get('out_min') or 0) / 60   # hours per output frame (forecast runs write 15-min frames; the old code assumed 30)
    if not fh:
        nd = max((len(f['properties'].get('d') or []) for f in g['features']), default=0)
        fh = len(rain) / (nd - 1) if rain and nd > 1 else 0.5
    i0 = onset_frame(rain, fh, S.get('frame_hours'))
    segs, standing, no_rise = [], 0, 0
    for f in g['features']:
        q = f['properties']; d = q.get('d') or []
        if len(d) > i0 and d[i0] >= 30: standing += 1; continue          # under 30 cm of water before the rain begins: start state, not a forecast
        if q['p_close'] < CLOSE_P: continue
        if not rises(d, i0): no_rise += 1; continue                       # P1: the storm adds under 30 cm here (water beside the road at onset)
        k = int(np.argmax(d)) if d else None; f30 = next((i for i, v in enumerate(d) if v >= 30), None)
        segs.append(dict(segment=q['segment'], road=q.get('road') or '', town=q.get('town') or '', road_class=q.get('road_class'), p=round(q['p_close'], 2),
                         peak_depth_m=q.get('peak_depth_m'), first30_h=None if f30 is None else f30 * fh, peak_h=None if k is None else k * fh,
                         first30=None if f30 is None else at(f30 * fh), peak=None if k is None else at(k * fh),
                         why=q.get('why') or ''))
    segs.sort(key=lambda s: (-s['p'], -(s['peak_depth_m'] or 0)))
    cls = {}
    for s in segs: cls[s['road_class'] or 'other'] = cls.get(s['road_class'] or 'other', 0) + 1
    towns = {}
    for s in segs: towns[s['town']] = towns.get(s['town'], 0) + 1
    out = dict(key=key, box=box or S.get('box_epsg26986'), viewer=f'data/{key}/', segments_in_box=S.get('segments_in_box'),
               likely_closed=len(segs), likely_closed_km=None, by_class=cls, by_town=dict(sorted(towns.items(), key=lambda kv: -kv[1])),
               standing_water_at_start=standing, under_30cm_rise=no_rise, may_close=S.get('segments_may_close'), culverts_overtopped=S.get('culverts_overtopped'),
               rain_max_total_mm=S.get('rain_max_total_mm'), rain_peak1h_max_mm=S.get('rain_peak1h_max_mm'),
               flood_model_runtime_s=S.get('flood_model_runtime_s'), solver=S.get('solver'), resolution_m=S.get('resolution_m'), top=segs[:25])
    ids = {s['segment'] for s in segs}
    out['likely_closed_km'] = round(sum((f['properties'].get('length_m') or 0) for f in g['features'] if f['properties']['segment'] in ids) / 1000, 1)
    return out



def watch_clause(out, sentinel):
    """HEADLINE_WATCH1 (22 Dec 2026, display only; docs/proto/forecast/HEADLINE_WATCH1.md): when the headline says no closures but an NWS
    Flood Watch / Warning for District 3 (from the sentinel, docs/site/data/status.json) overlaps or follows this forecast window, say so,
    and say when it runs past the window's end.  Returns the clause ('' when none applies).  Never changes state or counts."""
    import pandas as pd
    if not sentinel or out.get('likely_closed') or (out.get('possible') and not out.get('storm_tail')): return ''
    if not (str(out.get('headline', '')).startswith('No road closures expected') or out.get('storm_tail')): return ''
    try:
        v0, v1 = (pd.Timestamp(t) for t in out['valid'])
        nws = (sentinel.get('sources') or {}).get('nws') or {}
        al = [a for a in (nws.get('alerts') or []) + (nws.get('ahead') or [])      # RIVER_AHEAD1: warnings sent ahead of their onset too
              if a.get('event') in ('Flood Watch', 'Flash Flood Watch', 'Flood Warning', 'Flash Flood Warning') and a.get('start') and (a.get('end') or a.get('open_ended'))]
        # WARN_END1 (31 Dec 2026): an open-ended warning ('until further notice') has no end; it runs past any forecast window
        END = lambda a: pd.Timestamp(a['end']) if a.get('end') else pd.Timestamp.max.tz_localize('UTC')
        al = [a for a in al if END(a) > v0]
        if not al: return ''
        # STORM_TAIL2 addendum: warnings before watches; among those starting within 6 h of the forecast start, the one that ends last (a short
        # areal warning must not hide a river warning running two days); else, as before, the one that starts first
        pool = [a for a in al if 'Warning' in a['event']] or al
        near = [a for a in pool if pd.Timestamp(a['start']) <= v0 + pd.Timedelta(hours=6)]
        a = max(near, key=END) if near else min(pool, key=lambda a: pd.Timestamp(a['start']))
        t0 = pd.Timestamp(a['start']); opened = not a.get('end')
        t1 = pd.Timestamp(a.get('expires')) + pd.Timedelta(hours=6) if opened and a.get('expires') else (pd.Timestamp.max.tz_localize('UTC') if opened else pd.Timestamp(a['end']))
        if opened and a.get('expires'): t1 = t1.tz_localize('UTC') if t1.tzinfo is None else t1
        out['nws_clause_until'] = (t1.tz_convert('UTC').strftime('%Y-%m-%dT%H:%MZ') if t1.tzinfo else t1.strftime('%Y-%m-%dT%H:%MZ')) if not (opened and not a.get('expires')) else None   # HEADLINE_EXPIRE1
        if '.FL.W.' in str(a.get('vtec') or ''): a = dict(a, event='river Flood Warning' + (f" ({', '.join(a['towns'][:3])})" if a.get('towns') else ''))
        loc = lambda t: t.tz_convert('America/New_York').strftime('%a %-I:%M %p' if t.minute else '%a %-I %p').replace(' 0', ' ')   # WARN_END1: minutes when not :00
        if t0 >= v1: return f"; an NWS {a['event']} starts {loc(t0)}, after the end of this forecast ({loc(v1)})"
        if opened: return f"; an NWS {a['event']} is in force from {loc(t0)} until further notice"
        if t1 > v1: return f"; an NWS {a['event']} runs {loc(t0)} to {loc(t1)}, past the end of this forecast ({loc(v1)})"
        return f"; an NWS {a['event']} is in force {loc(t0)} to {loc(t1)}"
    except Exception as e:
        log('watch clause skipped:', repr(e)[:150]); return ''

def storm_tail_clause(out, prev):
    """STORM_TAIL1 (25 Dec 2026, display only): after a storm the gate counts only NEW forecast rain, so the cycle after a flood run can read
    "No road closures expected" while water from the storm is still on roads (25 Dec 12Z read that 3 h after a run with 11 likely).  When the
    gate is quiet and the previous published status (issued at most 12 h before this one) had likely or possible closures, the headline says
    so instead.  Returns (headline, info) or ('', None).  Never changes state, p, k or any count."""
    import pandas as pd
    try:
        # STORM_TAIL2 (29 Dec): water mode forces a run with 8-25 mm left; when that forced run closes nothing (0 likely, 0 possible) it reads
        # like a quiet cycle and gets the same clause, worded for a cycle that did run. state, boxes, p, k and every count stay as they are.
        # STORM_TAIL2 addendum (29 Dec 10Z): a forced run with no LIKELY road gets the clause whatever its possible count (06Z: 0 / 14 after
        # 00Z 87 / 38), and a cycle hands on the flood run named by the previous clause whenever the previous cycle had no likely road.
        forced00 = out.get('state') == 'run' and (out.get('gate') or {}).get('forced') and not out.get('likely_closed')
        if not prev or not (out.get('state') == 'quiet' or forced00): return '', None
        handed = False
        if prev.get('storm_tail') and not prev.get('likely_closed'):
            # a quiet cycle that already carried the clause hands on the flood run it named (same-cycle re-run or the next quiet cycle);
            # the 12 h limit below is then counted from that run, so 06Z run -> 12Z and 18Z show it, 26 Dec 00Z (18 h) does not
            i = prev['storm_tail']; i_issued = prev['issued']; prev = dict(issued=i['prev_issued'], likely_closed=i['prev_likely'], possible=i['prev_possible'])
            handed = pd.Timestamp(i_issued) != pd.Timestamp(out['issued'])      # STORM_TAIL3: a later cycle came in between, so the named run is not the last run
        pl, pp = int(prev.get('likely_closed') or 0), int(prev.get('possible') or 0)
        if not (pl or pp): return '', None
        t_prev, t_now = pd.Timestamp(prev['issued']), pd.Timestamp(out['issued'])
        if not (pd.Timedelta(0) < t_now - t_prev <= pd.Timedelta(hours=12)): return '', None
        loc = t_prev.tz_convert('America/New_York').strftime('%a %-I %p') if t_prev.tzinfo else t_prev.strftime('%a %H:%MZ')
        what = f"{pl} road segment{'s' if pl != 1 else ''} likely closed" + (f" and {pp} more possible" if pp else '') if pl else f"{pp} road segment{'s' if pp != 1 else ''} possibly closed"
        head = (f"Little new {'flooding ' if forced00 else ''}rain expected in District 3 in the next {out.get('horizon_h', 48)} h. Water from the storm may still be on roads: "
                f"the last {'run with likely closures' if handed and pl else 'run with possible closures' if handed else 'flood run'} (issued {loc}) had {what}")
        npos = int(out.get('possible') or 0) if forced00 else 0
        if npos: head += f"; this run has {npos} road segment{'s' if npos != 1 else ''} possibly closed"
        return head, dict(prev_issued=prev['issued'], prev_likely=pl, prev_possible=pp)
    except Exception as e:
        log('storm tail clause skipped:', repr(e)[:150]); return '', None

def likely_by_town(st):
    """{town: likely-closed segments} of a status: its own likely_by_town (full k-of-n, from 26 Dec 2026), else the runs' k-of-n lists
    (k >= 2; each run's list is cut at 150, so a large town can read a few short), else the single-run by_town counts."""
    if not st: return {}
    if st.get('likely_by_town') is not None: return dict(st['likely_by_town'])
    out = {}
    for r in st.get('runs') or []:
        if r.get('k_of_n') is not None:
            for e in r['k_of_n']:
                if (e.get('k') or 0) >= 2: out[e['town']] = out.get(e['town'], 0) + 1
        else:
            for t_, v in (r.get('by_town') or {}).items(): out[t_] = out.get(t_, 0) + v
    return out


def town_coverage(boxes, prev=None, towns=None, step=0.008):
    """FC_ALLBOXES1 (display only): which District 3 towns the cycle's flood-model boxes (EPSG:26986 [x0, y0, x1, y1]) cover.
    -> dict(outside=[towns with no part in a box], partial=[[town, % inside]] for 1-89 %, left=[[town, likely roads in the previous cycle]]
    for towns now outside every box that had likely roads in the previous status). Share from a ~0.8 km point grid inside each town."""
    from matplotlib.path import Path
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); towns = towns or d3_towns(); B = [b['box'] if isinstance(b, dict) else b for b in boxes or []]
    outside, partial, share = [], [], {}
    for name, _, rings in towns:
        allx = np.concatenate([r[:, 0] for r in rings]); ally = np.concatenate([r[:, 1] for r in rings])
        gx, gy = np.meshgrid(np.arange(allx.min(), allx.max(), step), np.arange(ally.min(), ally.max(), step * 0.74))
        P = np.c_[gx.ravel(), gy.ravel()]; m = np.zeros(len(P), bool)
        for r in rings: m ^= Path(r).contains_points(P)
        P = P[m]
        if not len(P): P = np.array([[allx.mean(), ally.mean()]])
        X, Y = tr.transform(P[:, 0], P[:, 1]); X, Y = np.asarray(X), np.asarray(Y)
        inb = np.zeros(len(X), bool)
        for b in B: inb |= (X >= b[0]) & (X < b[2]) & (Y >= b[1]) & (Y < b[3])
        nm = ' '.join(w.capitalize() for w in str(name).split()); sh = float(inb.mean()); share[nm.lower()] = sh
        if sh == 0: outside.append(nm)
        elif sh < 0.9: partial.append([nm, int(round(100 * sh))])
    # left: every likely road of the previous cycle (k >= 2, its x, y) that now lies in no box, counted under its town (per road, so partly
    # covered towns count too); from prev's uncut likely_roads, else its k-of-n list (cut at 200), else whole towns now outside (old files)
    inb_xy = lambda x, y: any(b[0] <= x < b[2] and b[1] <= y < b[3] for b in B)
    rows = (prev or {}).get('likely_roads')
    if rows is None: rows = [dict(segment=e.get('segment'), town=e.get('town'), x=e.get('x'), y=e.get('y')) for e in ((prev or {}).get('k_of_n') or {}).get('segments') or [] if (e.get('k') or 0) >= 2]
    cnt, basis = {}, 'roads'
    if rows and all(r_.get('x') is not None for r_ in rows):
        for r_ in rows:
            if not inb_xy(r_['x'], r_['y']): cnt[r_['town']] = cnt.get(r_['town'], 0) + 1
        if (prev or {}).get('likely_roads') is None and len(((prev or {}).get('k_of_n') or {}).get('segments') or []) >= 200: basis = 'roads (list cut at 200)'
    else:
        basis = 'towns'; pl = likely_by_town(prev)
        cnt = {t_: n_ for t_, n_ in pl.items() if n_ > 0 and share.get(str(t_).lower(), 1) == 0}
    left = sorted([[t_, n_] for t_, n_ in cnt.items()], key=lambda x: (-x[1], x[0]))
    return dict(outside=sorted(outside), partial=sorted(partial), left=left, left_n=sum(cnt.values()), left_basis=basis,
                left_from=(prev or {}).get('issued'))


def earlier_likely(issued, root=None, gap_h=24):
    """LEFT_ALL1 (28 Dec 2026): likely roads (k >= 2, with x, y) of every earlier archived cycle of the open storm. The open storm is the
    archive folder (docs/proto/archive/*_arc*/forecast/<cycle>/kofn.csv) holding the newest cycle before `issued`, if that cycle is at most
    gap_h hours before it; otherwise a new storm, and []. -> (rows, cycles)"""
    import csv as _csv, glob as _glob
    root = root or ROOT; tag = ''.join(c for c in str(issued or '') if c.isdigit())[:10]
    if len(tag) != 10: return [], []
    t0 = dt.datetime.strptime(tag, '%Y%m%d%H')
    best = None
    for d in _glob.glob(os.path.join(root, 'docs', 'proto', 'archive', '*_arc*', 'forecast')):
        cy = sorted(c for c in os.listdir(d) if c.isdigit() and len(c) == 10 and c < tag and os.path.exists(os.path.join(d, c, 'kofn.csv')))
        if cy and (best is None or cy[-1] > best[1][-1]): best = (d, cy)
    if not best or (t0 - dt.datetime.strptime(best[1][-1], '%Y%m%d%H')).total_seconds() > gap_h * 3600: return [], []
    rows = {}
    for c in best[1]:
        for r in _csv.DictReader(open(os.path.join(best[0], c, 'kofn.csv'))):
            try:
                if int(r.get('k') or 0) >= 2 and r.get('x') not in (None, ''):
                    rows[int(r['segment'])] = dict(segment=int(r['segment']), town=r.get('town') or '', x=float(r['x']), y=float(r['y']), cycle=c)
            except (ValueError, TypeError): continue
    return list(rows.values()), best[1]


def coverage_for(out, prev, towns=None, root=None):
    """town_coverage for a status; a re-publish of the same cycle (prev issued the same) keeps prev's 'left' note."""
    if prev and prev.get('issued') == out.get('issued') and prev.get('town_coverage'):
        tc = town_coverage(out['boxes'], None, towns=towns); pt = prev['town_coverage']
        tc.update({k: pt.get(k) for k in ('left', 'left_n', 'left_basis', 'left_from')}); return tc
    p = prev if prev and prev.get('state') == 'run' else None
    # LEFT_ALL1: 'left' looks back over every earlier cycle of the open storm (archive) and the previous status, not one cycle only, and
    # never names a road the present cycle lists as likely
    try: ear, cyc = earlier_likely(out.get('issued'), root=root)
    except Exception as e: ear, cyc = [], []; log('earlier likely roads failed:', repr(e)[:120])
    if ear or (p or {}).get('likely_roads') is not None:
        now = {r_.get('segment') for r_ in out.get('likely_roads') or []}
        rows = {r_['segment']: r_ for r_ in ear}
        for r_ in (p or {}).get('likely_roads') or []: rows[r_.get('segment')] = r_
        rows = [r_ for k_, r_ in rows.items() if k_ not in now and r_.get('x') is not None]
        tc = town_coverage(out['boxes'], dict(state='run', likely_roads=rows, issued=(p or {}).get('issued')), towns=towns)
        tc.update(left_scope='storm', left_cycles=sorted(set(cyc) | ({''.join(c for c in p['issued'] if c.isdigit())[:10]} if p and p.get('issued') else set())))
        return tc
    return town_coverage(out['boxes'], p, towns=towns)


def cmd_status(a):
    import pandas as pd
    G = json.load(open(a.gate)); runs = []
    for spec in a.run or []:
        key, _, dirs = spec.partition('='); pdir = dirs.split(',')[0]
        bid = key.rsplit('_', 1)[-1] if re.match(r'b\d+$', key.rsplit('_', 1)[-1]) else 'b1'
        box = next((b['box'] for b in G['boxes'] if b['id'] == bid), None)
        try: runs.append(run_summary(key, pdir, box=box))
        except Exception as e: log('run', key, 'unreadable:', repr(e)[:200]); runs.append(dict(key=key, box=box, error=repr(e)[:200]))
    ok = [r for r in runs if 'error' not in r]
    n = sum(r['likely_closed'] for r in ok)
    if not G['trigger']: state, head = 'quiet', f"No road closures expected in District 3 in the next {G['horizon_h']} h"
    elif not ok: state, head = 'error', 'Heavy rain forecast, but the flood model run failed; see the rain summary'
    elif n == 0 and G.get('forced'): state, head = 'run', f"No road closures expected in District 3 in the next {G['horizon_h']} h; the map shows where the rain collects"
    elif n == 0: state, head = 'run', f"Heavy rain forecast; the flood model expects no road closures in the next {G['horizon_h']} h"
    else: state, head = 'run', f"{n} road segment{'s' if n != 1 else ''} likely closed (P >= {CLOSE_P:.1f}) in the next {G['horizon_h']} h"
    d = G['district']
    out = dict(state=state, headline=head, issued=G['issued'], valid=G['valid'], horizon_h=G['horizon_h'], source=G['source'],
               built=pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%MZ'), gate=dict(thresholds=G['thresholds'], trigger=G['trigger'], forced=G.get('forced', False), towns_over=G['towns_over'],
                                                                                   missing_hours=G.get('missing_hours', [])),
               rain=dict(district=d, towns=[{k: t[k] for k in ('town', 'max1h_mm', 'max6h_mm', 'max24h_mm', 'total_mm', 'max6h_window')} for t in G['towns']], hourly=G['hourly']),
               boxes=G['boxes'], runs=runs, likely_closed=n,
               method=('Rain: NOAA HRRR forecast (latest 00/06/12/18z cycle, 48 h). Gate: flood model only when a town forecast 6 h / 24 h maximum reaches the '
                       'thresholds. Flood rain: each hour of HRRR rain replaced by the 90th percentile within 20 km (allows for displaced storm cores). '
                       'Flood: LISFLOOD-FP 8.2, 20 m, 20 x 20 km boxes on the heaviest rain, NRCS curve-number losses (calibrated on the Sept 2023 '
                       'Leominster storm). Closure: P = Phi((peak depth - 0.30 m) / 0.10 m) along the segment (proto/prototype.py). Hindcast skill: '
                       'docs/proto/forecast/HINDCAST.md.'))
    if getattr(a, 'kofn', None) and os.path.exists(a.kofn):      # time-lagged ensemble (proto/forecast_kofn.py ensemble; live default, ENSEMBLE.md)
        K = json.load(open(a.kofn)); segs = K['segments']
        out['k_of_n'] = {k: v for k, v in K.items() if k != 'segments'}; out['k_of_n']['segments'] = segs[:200]
        for r in runs:
            bid = r['key'].rsplit('_', 1)[-1] if re.match(r'b\d+$', r['key'].rsplit('_', 1)[-1]) else 'b1'
            mine = [e for e in segs if e.get('box') == bid]
            r['k_of_n'] = [dict(segment=e['segment'], road=e['road'], town=e['town'], k=e['k'], n=e['n']) for e in mine][:150]
            r['likely_closed_single'] = r.get('likely_closed'); r['likely_closed'] = sum(e['k'] >= 2 for e in mine); r['possible'] = sum(e['k'] == 1 for e in mine)
            kk = {e['segment']: e for e in mine}
            for t_ in r.get('top', []): t_['k'] = kk.get(t_['segment'], {}).get('k', 0)
        out['likely_closed'] = K['likely']; out['possible'] = K['possible']; N = K['n_members']; out['ensemble'] = G.get('ensemble')
        lt = {}
        for e in segs:
            if e['k'] >= 2: lt[e['town']] = lt.get(e['town'], 0) + 1
        out['likely_by_town'] = lt
        out['likely_roads'] = [dict(segment=e['segment'], town=e['town'], x=e['x'], y=e['y']) for e in segs if e['k'] >= 2]   # KOFN_CAP1 (likely only)
        if out['state'] == 'run':
            out['headline'] = (f"{K['likely']} road segment{'s' if K['likely'] != 1 else ''} likely closed in the next {G['horizon_h']} h, "
                               f"{K['possible']} more possible") if K['likely'] or K['possible'] else \
                              (f"No road closures expected in District 3 in the next {G['horizon_h']} h; the map shows where the rain collects" if G.get('forced') else
                               f"Heavy rain forecast; none of the {N} forecast runs closes a road in the next {G['horizon_h']} h")
        out['method'] += (f' Ensemble: the flood model is run on {N} time-lagged HRRR cycles (this one, the 3 previous 6-hourly cycles and the 4 hourly '
                          f'cycles before it); likely closed = closed in >= 2 of {N} (validated out of sample on 7 storms, docs/proto/forecast/ENSEMBLE.md).')
    if a.extra: out.update(json.load(open(a.extra)))
    try: prev = json.load(open(a.out)) if os.path.exists(a.out) else None
    except Exception: prev = None
    if out['state'] == 'run' and out.get('boxes'):      # FC_ALLBOXES1: towns the boxes leave out, and towns that left them since the last cycle
        try: out['town_coverage'] = coverage_for(out, prev)
        except Exception as e: log('town coverage failed:', repr(e)[:150])
    th, ti = storm_tail_clause(out, prev)
    if th: out['headline'] = th; out['storm_tail'] = ti; head = th
    SN = getattr(a, 'sentinel', None) or os.path.join(ROOT, 'docs', 'site', 'data', 'status.json')
    try: wc = watch_clause(out, json.load(open(SN))) if os.path.exists(SN) else ''
    except Exception as e: wc = ''; log('sentinel unreadable:', repr(e)[:150])
    if wc: out['headline'] += wc; out['nws_beyond_window'] = wc[2:]; head = out['headline']
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True); json.dump(out, open(a.out, 'w'), separators=(',', ':'))
    log(f"status {state}: {head}; {len(runs)} run(s)")


# ------------------------------------------------------------------ calibration on the storm catalogue
def cycles_before(t_report, n=3, lag_h=3):
    """The n latest 00/06/12/18z cycles whose 48 h run would have been on the web lag_h hours after issue, before t_report."""
    import pandas as pd
    t = pd.Timestamp(t_report).tz_localize(None) if pd.Timestamp(t_report).tzinfo is None else pd.Timestamp(t_report).tz_convert('UTC').tz_localize(None)
    t = (t - pd.Timedelta(hours=lag_h)).floor('6h'); return [t - pd.Timedelta(hours=6 * k) for k in range(n)]


def mrms_box_stats(ev):
    """MRMS Pass2 hourly (AWS) over the event box, max 1/6/24 h at any 1 km point, and the same for its District 3 window."""
    import pandas as pd, requests, gzip, tempfile, pygrib
    lo0, la0, lo1, la1 = ev['bbox_lonlat']; t0 = pd.Timestamp(ev['t0']).tz_localize(None); R = []
    for h in range(ev['hours']):
        ts = t0 + pd.Timedelta(hours=h + 1)
        u = (f'https://noaa-mrms-pds.s3.amazonaws.com/CONUS/MultiSensor_QPE_01H_Pass2_00.00/{ts:%Y%m%d}/'
             f'MRMS_MultiSensor_QPE_01H_Pass2_00.00_{ts:%Y%m%d-%H%M%S}.grib2.gz')
        r = hrrr_rain._get(u, timeout=120)
        if r is None: continue
        with tempfile.NamedTemporaryFile(suffix='.grib2') as f:
            f.write(gzip.decompress(r.content)); f.flush(); g = pygrib.open(f.name); m = g[1]
            v, la, lo = m.data(lat1=la0, lat2=la1, lon1=lo0 + 360, lon2=lo1 + 360); g.close()
        R.append(np.maximum(np.ma.filled(v, 0), 0).ravel().astype(np.float32))
    if not R: return None
    R = np.stack(R); S = stats(R)
    return dict(hours=len(R), max1h_mm=round(float(S['max1h'].max()), 1), max6h_mm=round(float(S['max6h'].max()), 1), max24h_mm=round(float(S['max24h'].max()), 1),
                max_total_mm=round(float(S['total'].max()), 1))


def cmd_calib(a):
    import pandas as pd
    C = json.load(open(os.path.join(ROOT, 'docs', 'proto', 'obs', 'catalog.json')))['events']
    if a.only: C = [e for e in C if e['id'] in a.only.split(',')]
    gate = None; rows = []
    for ev in C:
        first = ev.get('first_report_utc') or ev['t0']; r = dict(id=ev['id'], area=ev['area'], first_report_utc=first, reports=ev['counts'].get('road_reports_dedup'), cycles=[])
        for init in cycles_before(first, n=a.cycles):
            H = hrrr_rain.horizon(init)
            if init < pd.Timestamp('2014-09-30'): continue
            try:
                m1 = hrrr_rain.apcp(init, 1)
                if m1 is None: r['cycles'].append(dict(init=f'{init:%Y-%m-%dT%H}Z', missing=True)); continue
                if gate is None: gate = Gate(m1)
                F = hrrr_rain.hourly(init, H, None, log=log); miss = sum(v is None for v in F)
                R = np.stack([gate.cut(v) if v is not None else np.zeros(len(gate.X), np.float32) for v in F])
                E = evaluate(init, H, R, gate); d = E['district']
                # the event box alone (HRRR points inside the catalogue box)
                bx = ev['box_26986']; inb = (gate.X >= bx[0]) & (gate.X < bx[2]) & (gate.Y >= bx[1]) & (gate.Y < bx[3]); S = stats(R)
                r['cycles'].append(dict(init=f'{init:%Y-%m-%dT%H}Z', horizon_h=H, lead_h=round((pd.Timestamp(first).tz_localize(None) - init).total_seconds() / 3600, 1) if pd.Timestamp(first).tzinfo is None else round((pd.Timestamp(first).tz_convert('UTC').tz_localize(None) - init).total_seconds() / 3600, 1),
                                        missing_hours=miss, d3_max1h_mm=d['max1h_mm'], d3_max6h_mm=d['max6h_mm'], d3_max24h_mm=d['max24h_mm'], d3_max_total_mm=d['max_total_mm'],
                                        box_max6h_mm=round(float(S['max6h'][inb].max()), 1) if inb.any() else None, box_max24h_mm=round(float(S['max24h'][inb].max()), 1) if inb.any() else None,
                                        top_towns=[(t['town'], t['max6h_mm'], t['max24h_mm']) for t in E['towns'][:5]], fires=E['trigger'], boxes=[b['box'] for b in E['boxes']]))
                log(ev['id'], r['cycles'][-1])
            except Exception as e:
                log(ev['id'], init, 'failed', repr(e)[:200]); r['cycles'].append(dict(init=f'{init:%Y-%m-%dT%H}Z', error=repr(e)[:200]))
        if ev.get('era') == 'aws' and not a.no_mrms:
            try: r['mrms_box'] = mrms_box_stats(ev); log(ev['id'], 'MRMS', r['mrms_box'])
            except Exception as e: r['mrms_box'] = dict(error=repr(e)[:200])
        rows.append(r)
    out = dict(made=pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%MZ'), gate_6h_mm=GATE_6H_MM, gate_24h_mm=GATE_24H_MM,
               note='cycles: the latest 00/06/12/18z HRRR cycles that were on the web (issue + 3 h) before the first flood report; d3_* = maximum over the HRRR '
                    'points inside District 3 towns of the running 1/6/24 h forecast accumulation over the cycle horizon; box_* = the same inside the catalogue '
                    'storm box; mrms_box = observed MRMS Pass2 maxima (1 km) inside the storm box over the catalogue run window', events=rows)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True); json.dump(out, open(a.out, 'w'), indent=1)


def cmd_background(a):
    """One cycle a day (12z, 24 h): District 3 forecast maxima, and whether a storm report fell in District 3 that local day or the next morning."""
    import pandas as pd
    from concurrent.futures import ThreadPoolExecutor
    days = pd.date_range(a.start, a.end, freq='D'); gate = None; rows = []
    FR = json.load(open(os.path.join(ROOT, 'docs', 'prone', 'flood_reports.json')))['rows']
    from pyproj import Transformer
    tr = Transformer.from_crs(4326, 26986, always_xy=True); rep = {}
    for lon, lat, date, src in FR:
        if src == 'crash': continue
        x, y = tr.transform(lon, lat)
        if D3_BOX[0] <= x < D3_BOX[2] and D3_BOX[1] <= y < D3_BOX[3]: rep[date] = rep.get(date, 0) + 1
    for day in days:
        init = day + pd.Timedelta(hours=a.hour)
        try:
            m1 = hrrr_rain.apcp(init, 1)
            if m1 is None: continue
            if gate is None: gate = Gate(m1)
            F = hrrr_rain.hourly(init, 24, None, workers=16, log=log)
            if sum(v is None for v in F) > 2: continue
            R = np.stack([gate.cut(v) if v is not None else np.zeros(len(gate.X), np.float32) for v in F])
            E = evaluate(init, 24, R, gate); d = E['district']; t6 = max(t['max6h_mm'] for t in E['towns']); t24 = max(t['max24h_mm'] for t in E['towns'])
            loc = (init - pd.Timedelta(hours=4)).strftime('%Y-%m-%d'); nxt = (init + pd.Timedelta(hours=20)).strftime('%Y-%m-%d')
            rows.append(dict(init=f'{init:%Y-%m-%dT%H}Z', d3_max1h_mm=d['max1h_mm'], town_max6h_mm=t6, town_max24h_mm=t24, d3_mean_mm=d['mean_total_mm'],
                             reports=rep.get(loc, 0) + (rep.get(nxt, 0) if nxt != loc else 0)))
            log(rows[-1])
        except Exception as e: log(init, 'failed', repr(e)[:160])
    out = dict(made=pd.Timestamp.now(tz='UTC').strftime('%Y-%m-%dT%H:%MZ'), cycle_hour=a.hour, hours=24,
               note='reports = NWS storm reports + MassDOT D3 reports (docs/prone/flood_reports.json, no crash records) inside the District 3 box on the local day of issue or the next day',
               rows=rows)
    sweep = []
    for t6 in (15, 20, 25, 30, 35, 40, 50):
        for t24 in (30, 40, 50, 60, 80, 999):
            f = [r for r in rows if r['town_max6h_mm'] >= t6 or r['town_max24h_mm'] >= t24]
            ev = [r for r in rows if r['reports'] > 0]
            sweep.append(dict(t6=t6, t24=t24, fires=len(f), fire_share=round(len(f) / max(len(rows), 1), 3),
                              report_days_caught=sum(1 for r in ev if r in f), report_days=len(ev),
                              fires_with_report=sum(1 for r in f if r['reports'] > 0)))
    out['sweep'] = sweep
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True); json.dump(out, open(a.out, 'w'), indent=1)


# ------------------------------------------------------------------ hindcast report
def metrics(d):
    """Rain, closures and skill of one run folder (summary.json + points.json + score.json, as written by the hindcast workflow / Turing)."""
    S = json.load(open(os.path.join(d, 'summary.json'))); ck = S.get('checks', {}); L = ck.get('labels_segments', {})
    st = L.get('depth_rule', {}).get('all', {}); lo = L.get('loose', {}).get('depth_rule', {}).get('all', {})
    pts = json.load(open(os.path.join(d, 'points.json')))['summary'] if os.path.exists(os.path.join(d, 'points.json')) else {}
    sc = json.load(open(os.path.join(d, 'score.json'))) if os.path.exists(os.path.join(d, 'score.json')) else {}
    fm = os.path.join(d, 'flood_meta.json'); M = json.load(open(fm)) if os.path.exists(fm) else {}
    return dict(t0=S.get('storm_start'), rain_max_mm=S.get('rain_max_total_mm'), rain_peak1h_mm=S.get('rain_peak1h_max_mm'), segments=S.get('segments_in_box'),
                flagged=S.get('segments_p_ge_50'), flagged_share=L.get('depth_rule', {}).get('flagged_share'), sites=st.get('n'), recall=st.get('recall'),
                random_recall=st.get('random_recall'), lift=st.get('lift'), lift_naive=st.get('lift_naive'), loose_recall=lo.get('recall'), loose_lift=lo.get('lift'),
                report_lift=ck.get('reports', {}).get('lift'), pts_hit30={k: (v.get('hit_30'), v.get('n')) for k, v in pts.items()},
                gauge_rise_err_m=sc.get('mean_abs_rise_error_m'), gauge_rise_bias_m=sc.get('mean_rise_bias_m'), gauge_timing_err_h=sc.get('mean_abs_timing_error_h'),
                runtime_s=S.get('flood_model_runtime_s'), solver=(S.get('solver') or '')[-12:], rain_src=(M.get('inputs', {}).get('rain') or '')[:60])


def cmd_report(a):
    import glob
    H = os.path.join(ROOT, 'docs', 'proto', 'forecast', 'hindcast'); rows = []; tables = []
    LEAD = {'sep2023': '2023-09-11T21:10Z', 'aug2021': '2021-08-19T15:38Z'}       # first flood report (catalog.json)
    for st, name, ref in (('sep2023', 'Sept 11, 2023, Leominster-Fitchburg (20 x 20 km box, 20 m)', 'docs/proto/turing/leominster_sep2023_gpu'),
                          ('aug2021', 'Aug 19, 2021, Worcester (Fred; 20 x 20 km box, 20 m)', 'docs/proto/turing/worcester_aug2021_gpu')):
        cases = [('MRMS radar, GPU (published reference)', os.path.join(ROOT, ref))]
        for d in sorted(glob.glob(os.path.join(H, st + '_*')), key=lambda d: (('mrms' not in d), d)):
            n = os.path.basename(d)[len(st) + 1:]
            if n == 'mrms': lab = 'MRMS radar, CPU (control: same code and solver as the HRRR runs)'
            else:
                cyc = n.split('_')[0].replace('hrrr', ''); import pandas as pd
                init = pd.Timestamp(f"{LEAD[st][:10]}T{cyc[:2]}:00"); lead = (pd.Timestamp(LEAD[st].replace('Z', '')) - init).total_seconds() / 3600
                nb = n.split('_')[1] if '_' in n else ''
                nbl = {'nb20p90': ', neighbourhood 20 km / 90th pct', 'nb30max': ', neighbourhood 30 km / max'}.get(nb, (', ' + nb) if nb else '')
                lab = f"HRRR {cyc} ({(init - pd.Timedelta(hours=4)):%H:%M} EDT, {lead:.1f} h before the first report){nbl}"
            cases.append((lab, d))
        T = [f'### {name}', '', '| rain | box max / mean rain (mm) | peak hour (mm) | segments P >= 0.5 | flagged share | label recall (strict) | random recall | lift | loose recall | '
             'reports with >= 30 cm (LSR / StormEvents / labels) | random road points | gauge rise error (m) |', '|' + ' --- |' * 12]
        for lab, d in cases:
            if not os.path.exists(os.path.join(d, 'summary.json')): continue
            m = metrics(d); fm = os.path.join(d, 'flood_meta.json'); mean = json.load(open(fm)).get('rain_total_mean_mm') if os.path.exists(fm) else None
            rows.append(dict(storm=st, case=lab, dir=os.path.relpath(d, ROOT), rain_mean_mm=mean, **m)); p = m['pts_hit30']
            f = lambda k: f"{p[k][0]:.2f}" if k in p and p[k][0] is not None else '-'
            T.append(f"| {lab} | {m['rain_max_mm']} / {mean} | {m['rain_peak1h_mm']} | {m['flagged']} | {100 * (m['flagged_share'] or 0):.1f} % | {m['recall']} ({m['sites']} sites) | "
                     f"{m['random_recall']} | {m['lift']} | {m['loose_recall']} | {f('LSR')} / {f('StormEvents')} / {f('labels')} | {f('random_road_points')} | {m['gauge_rise_err_m']} |")
        print('\n'.join(T)); print(); tables.append('\n'.join(T))
    if a.md:
        txt = open(a.md).read(); b0, b1 = '<!-- tables -->', '<!-- /tables -->'
        txt = txt[:txt.index(b0) + len(b0)] + '\n' + '\n\n'.join(tables) + '\n' + txt[txt.index(b1):]; open(a.md, 'w').write(txt)
    json.dump(rows, open(os.path.join(ROOT, 'docs', 'proto', 'forecast', 'hindcast.json'), 'w'), indent=1)

def selftest():
    """Synthetic HRRR-like grid: town masks, running maxima, gate decision and boxes."""
    # HEADLINE_WATCH1: clause only when no closures and a Flood Watch overlaps / follows the window
    SNT = dict(sources=dict(nws=dict(alerts=[dict(event='Flood Watch', start='2026-12-24T06:00Z', end='2026-12-25T15:00Z')])))
    O = dict(headline='No road closures expected in District 3 in the next 48 h; the map shows where the rain collects', valid=['2026-12-22T12:00Z', '2026-12-24T12:00Z'], likely_closed=0, possible=0)
    c = watch_clause(O, SNT); assert c == '; an NWS Flood Watch runs Thu 1 AM to Fri 10 AM, past the end of this forecast (Thu 7 AM)', c
    assert watch_clause(dict(O, valid=['2026-12-21T12:00Z', '2026-12-23T12:00Z']), SNT) == '; an NWS Flood Watch starts Thu 1 AM, after the end of this forecast (Wed 7 AM)'
    assert watch_clause(dict(O, valid=['2026-12-24T00:00Z', '2026-12-26T00:00Z']), SNT) == '; an NWS Flood Watch is in force Thu 1 AM to Fri 10 AM'
    assert watch_clause(dict(O, possible=2), SNT) == '' and watch_clause(dict(O, headline='3 road segments likely closed'), SNT) == ''
    assert watch_clause(dict(O, valid=['2026-12-25T18:00Z', '2026-12-27T18:00Z']), SNT) == '' and watch_clause(O, {}) == ''
    assert watch_clause(O, dict(sources=dict(nws=dict(alerts=[dict(event='Winter Storm Watch', start='2026-12-24T06:00Z', end='2026-12-25T15:00Z')])))) == ''
    class FakeG:
        pass
    towns = [('WORCESTER', [-71.81, 42.27], [np.array([[-71.9, 42.2], [-71.7, 42.2], [-71.7, 42.35], [-71.9, 42.35]])]),
             ('TINY', [-71.5, 42.5], [np.array([[-71.501, 42.499], [-71.499, 42.499], [-71.499, 42.501], [-71.501, 42.501]])])]
    g = Gate.__new__(Gate); g.towns = towns
    lo, la = np.meshgrid(np.arange(-72.0, -71.4, 0.03), np.arange(42.1, 42.6, 0.027)); g.lon, g.lat = lo, la
    from matplotlib.path import Path
    from pyproj import Transformer
    P = np.c_[lo.ravel(), la.ravel()]; g.town_pts = []; g.inside = np.zeros(len(P), bool)
    for n, lab, rings in towns:
        k = np.zeros(len(P), bool)
        for r in rings: k |= Path(r).contains_points(P)
        idx = np.nonzero(k)[0]
        if not len(idx): idx = np.array([int(np.argmin((P[:, 0] - lab[0]) ** 2 + (P[:, 1] - lab[1]) ** 2))])
        g.town_pts.append(idx); g.inside[idx] = True
    X, Y = Transformer.from_crs(4326, 26986, always_xy=True).transform(P[:, 0], P[:, 1]); g.X, g.Y = np.asarray(X), np.asarray(Y)
    H = 48; R = np.zeros((H, len(P)), np.float32)
    assert not evaluate('2026-10-22T12', H, R, g)['trigger'], 'dry must be quiet'
    w = g.town_pts[0][len(g.town_pts[0]) // 2]; R[20:26, w] = 6.0      # 36 mm in 6 h at one Worcester point
    E = evaluate('2026-10-22T12', H, R, g)
    assert E['trigger'] and E['towns'][0]['town'] == 'Worcester' and abs(E['towns'][0]['max6h_mm'] - 36) < 1e-3, E['towns'][0]
    assert E['towns'][0]['max6h_window'] == ['2026-10-23T08:00Z', '2026-10-23T14:00Z'], E['towns'][0]['max6h_window']
    b = E['boxes'][0]['box']; assert b[2] - b[0] == 20000 and b[0] >= BOX_PLACE[0] and b[2] <= BOX_PLACE[2] and b[0] <= g.X[w] < b[2] and b[1] <= g.Y[w] < b[3], b
    assert len(g.town_pts[1]) == 1, 'tiny town gets its nearest point'
    # EAST_BOX1: a peak in Wayland (x ~ 211 km, east of D3_BOX) gets a box that contains it; it used to be clamped to x <= 206 km
    g2 = Gate.__new__(Gate); g2.towns = [('WAYLAND', [-71.36, 42.36], [np.array([[-71.40, 42.33], [-71.32, 42.33], [-71.32, 42.39], [-71.40, 42.39]])])]
    lo2, la2 = np.meshgrid(np.arange(-71.46, -71.28, 0.01), np.arange(42.30, 42.42, 0.01)); g2.lon, g2.lat = lo2, la2
    P2 = np.c_[lo2.ravel(), la2.ravel()]; k2 = Path(g2.towns[0][2][0]).contains_points(P2); g2.town_pts = [np.nonzero(k2)[0]]; g2.inside = k2.copy()
    X2, Y2 = Transformer.from_crs(4326, 26986, always_xy=True).transform(P2[:, 0], P2[:, 1]); g2.X, g2.Y = np.asarray(X2), np.asarray(Y2)
    R2 = np.zeros((H, len(P2)), np.float32); w2 = int(np.argmin((P2[:, 0] + 71.36) ** 2 + (P2[:, 1] - 42.36) ** 2)); R2[20:26, w2] = 6.0
    b2 = evaluate('2026-10-22T12', H, R2, g2)['boxes'][0]['box']; assert g2.X[w2] > D3_BOX[2] and b2[0] <= g2.X[w2] < b2[2] and b2[2] <= BOX_PLACE[2], (b2, g2.X[w2])
    # BOX_FALLEN1 (shadow): no or zero measured rain -> the live result exactly; measured rain elsewhere moves the box, not the gate or the count
    import json as _j
    E0 = evaluate('2026-10-22T12', H, R, g); assert _j.dumps(evaluate('2026-10-22T12', H, R, g, fallen=None)) == _j.dumps(E0)
    assert _j.dumps(evaluate('2026-10-22T12', H, R, g, fallen=np.zeros((24, len(P)), np.float32))) == _j.dumps(E0)
    v = g.town_pts[0][0]; Fm = np.zeros((24, len(P)), np.float32); Fm[:, v] = 3.0                 # 72 mm already fell at another point
    E1 = evaluate('2026-10-22T12', H, R, g, fallen=Fm)
    assert E1['trigger'] == E0['trigger'] and E1['towns'] == E0['towns'] and len(E1['boxes']) == len(E0['boxes']) and E1['district'] == E0['district']
    b1 = E1['boxes'][0]['box']; assert b1[0] <= g.X[v] < b1[2] and b1[1] <= g.Y[v] < b1[3] and 'placed_on' in E1['boxes'][0], (b1, g.X[v], g.Y[v])
    assert not evaluate('2026-10-22T12', H, np.zeros_like(R), g, fallen=Fm)['trigger']            # rain that already fell never fires the gate
    m, i = running_max(np.array([[1.0], [5.0], [5.0], [0.0]]), 2); assert m[0] == 10 and i[0] == 1
    # onset: reached -> that frame (unchanged); never reached with a series -> last frame, so start-up spill is not a forecast closure
    assert onset_frame([0, 0.6, 0.6, 2], 0.5) == 4 and onset_frame([], 0.5) == 0 and onset_frame([None, None], 0.5) == 0
    assert onset_frame([0.1] * 8, None, [0, 1, 2, 3, 4, 5, 6, 7, 8]) == 8 and onset_frame([0.1] * 8, 0.5) == 16 and onset_frame([0.1] * 8, None) == 10 ** 6
    assert not rises([0, 40, 35], onset_frame([0.0, 0.1, 0.1], None, [0, 1, 2])) and rises([0, 40, 35], onset_frame([2.0, 0, 0], None, [0, 1, 2]))
    sn = dict(sources=dict(nws=dict(alerts=[], ahead=[dict(event='Flood Warning', start='2026-12-27T00:00Z', end='2026-12-27T06:00Z', towns=['Maynard'],
                                                            vtec='/O.EXT.KBOX.FL.W.0031.261227T0000Z-261227T0600Z/')])))
    wc = watch_clause(dict(headline='No road closures expected in District 3 in the next 48 h', valid=['2026-12-25T12:00Z', '2026-12-27T12:00Z']), sn)
    assert 'river Flood Warning (Maynard)' in wc and 'Sat 7 PM' in wc, wc
    q = dict(state='quiet', issued='2026-12-25T12:00Z', horizon_h=48, headline='No road closures expected in District 3 in the next 48 h')
    h, i = storm_tail_clause(q, dict(issued='2026-12-25T06:00Z', likely_closed=11, possible=78))
    assert h.startswith('Little new rain expected') and '11 road segments likely closed and 78 more possible' in h and i['prev_likely'] == 11, h
    assert storm_tail_clause(q, dict(issued='2026-12-24T18:00Z', likely_closed=11, possible=0))[0] == '', 'older than 12 h'
    assert storm_tail_clause(q, dict(issued='2026-12-25T06:00Z', likely_closed=0, possible=0))[0] == '', 'dry before'
    assert storm_tail_clause(dict(q, state='run'), dict(issued='2026-12-25T06:00Z', likely_closed=11))[0] == '', 'run cycles unchanged'
    assert storm_tail_clause(q, None)[0] == ''
    # FC_ALLBOXES1: a town outside every box that had likely roads in the previous cycle is named with that count
    import numpy as _np
    TT = [('LEOMINSTER', None, [_np.array([[-71.80, 42.50], [-71.70, 42.50], [-71.70, 42.56], [-71.80, 42.56]])]),
          ('WORCESTER', None, [_np.array([[-71.86, 42.23], [-71.76, 42.23], [-71.76, 42.30], [-71.86, 42.30]])])]
    from pyproj import Transformer as _T
    x0, y0 = _T.from_crs(4326, 26986, always_xy=True).transform(-71.87, 42.22); x1, y1 = _T.from_crs(4326, 26986, always_xy=True).transform(-71.75, 42.31)
    tc = town_coverage([[x0, y0, x1, y1]], dict(state='run', likely_by_town={'Leominster': 5, 'Worcester': 9}), towns=TT)
    assert tc['outside'] == ['Leominster'] and tc['left'] == [['Leominster', 5]] and not tc['partial'] and tc['left_basis'] == 'towns', tc
    # per road: a partly covered town counts its likely roads that fall outside the box; roads inside are not counted
    xm, _ = _T.from_crs(4326, 26986, always_xy=True).transform(-71.81, 42.26)
    tc2 = town_coverage([[xm, y0, x1, y1]], dict(state='run', likely_roads=[dict(segment=1, town='Worcester', x=xm - 500, y=y0 + 5000),
                        dict(segment=2, town='Worcester', x=xm + 500, y=y0 + 5000), dict(segment=3, town='Leominster', x=0, y=0)]), towns=TT)
    assert tc2['left'] == [['Leominster', 1], ['Worcester', 1]] and tc2['left_n'] == 2 and [p_[0] for p_ in tc2['partial']] == ['Worcester'], tc2
    o1 = dict(issued='2026-12-24T18:00Z', boxes=[[xm, y0, x1, y1]], state='run', town_coverage=tc2)
    assert coverage_for(dict(o1), o1, towns=TT)['left'] == tc2['left'], 'a same-cycle re-publish keeps the left note'
    assert likely_by_town(dict(runs=[dict(k_of_n=[dict(town='A', k=2), dict(town='A', k=1)])])) == {'A': 1}
    # LEFT_ALL1: earlier cycles of the open storm count too; a road likely now is never 'left'; a new storm (> 24 h gap) starts empty
    import tempfile as _tf
    with _tf.TemporaryDirectory() as R_:
        for c_, rows_ in (('2026122700', [(1, 'Leominster', xm - 800), (2, 'Worcester', xm + 600)]), ('2026122706', [(3, 'Worcester', xm - 600)])):
            d_ = os.path.join(R_, 'docs', 'proto', 'archive', '20261228_arc20261228', 'forecast', c_); os.makedirs(d_)
            with open(os.path.join(d_, 'kofn.csv'), 'w') as f_:
                f_.write('segment,road,town,box,k,n,n_members,p_max,cls,x,y\n')
                for sg, tw, xx in rows_: f_.write(f'{sg},R,{tw},b1,2,8,8,1.0,likely,{xx},{y0 + 5000}\n')
        ear, cy = earlier_likely('2026-12-27T12:00Z', root=R_); assert sorted(r_['segment'] for r_ in ear) == [1, 2, 3] and cy == ['2026122700', '2026122706'], (ear, cy)
        assert earlier_likely('2026-12-29T12:00Z', root=R_) == ([], []), 'a new storm starts empty'
        assert earlier_likely('2026-12-27T00:00Z', root=R_) == ([], []), 'nothing before the first cycle'
        o2 = dict(issued='2026-12-27T12:00Z', boxes=[[xm, y0, x1, y1]], state='run', likely_roads=[dict(segment=3, town='Worcester', x=xm - 600, y=y0 + 5000)])
        tc3 = coverage_for(o2, dict(state='run', issued='2026-12-27T06:00Z', likely_roads=[]), towns=TT, root=R_)
        assert tc3['left'] == [['Leominster', 1]] and tc3['left_n'] == 1 and tc3['left_scope'] == 'storm', tc3
        assert coverage_for(dict(o2), dict(o2, town_coverage=tc3), towns=TT, root=R_)['left'] == tc3['left'], 'same-cycle re-publish'
    assert storm_tail_clause(q, dict(issued='2026-12-25T12:00Z', storm_tail=i))[0] == h, 'same-cycle re-run keeps it'
    q18 = dict(q, issued='2026-12-25T18:00Z'); p12 = dict(issued='2026-12-25T12:00Z', likely_closed=0, possible=0, storm_tail=i)
    h18 = storm_tail_clause(q18, p12)[0]; assert h18 == h.replace('the last flood run', 'the last run with likely closures'), ('18Z still names the 06Z run (12 h), as the last run with likely closures', h18)
    assert storm_tail_clause(dict(q, issued='2026-12-26T00:00Z'), dict(issued='2026-12-25T18:00Z', likely_closed=0, possible=0, storm_tail=i))[0] == '', '18 h: gone'
    assert storm_tail_clause(dict(q, state='run'), p12)[0] == '', 'a new run cycle clears it'
    # STORM_TAIL2: a forced run (water mode) that closes nothing gets the clause; any other run does not
    p18 = dict(issued='2026-12-28T18:00Z', likely_closed=140, possible=12); f6 = dict(q, state='run', issued='2026-12-29T06:00Z', gate=dict(forced=True), likely_closed=0, possible=0)
    h6, i6 = storm_tail_clause(f6, p18); assert h6.startswith('Little new flooding rain expected') and '140 road segments likely closed and 12 more possible' in h6, h6
    assert storm_tail_clause(dict(f6, likely_closed=3), p18)[0] == '', 'forced run with likely roads: unchanged'
    hp = storm_tail_clause(dict(f6, possible=14), p18)[0]; assert '140 road segments likely closed' in hp and hp.endswith('this run has 14 road segments possibly closed'), hp
    assert storm_tail_clause(dict(f6, possible=14, gate=dict(forced=False)), p18)[0] == '', 'unforced 0 / 14: unchanged'
    # hand-on after a forced 0 / 14 cycle that carried the clause: a quiet 12Z names the 00Z flood run, not the 14
    _, i14 = storm_tail_clause(dict(f6, possible=14), dict(p18, issued='2026-12-29T00:00Z', likely_closed=87, possible=38))
    h12 = storm_tail_clause(dict(q, issued='2026-12-29T12:00Z'), dict(f6, possible=14, storm_tail=i14))[0]; assert '87 road segments likely closed and 38 more possible' in h12, h12
    assert storm_tail_clause(dict(f6, gate=dict(forced=False)), p18)[0] == '', 'unforced run with 0/0: unchanged'
    assert storm_tail_clause(dict(f6, issued='2026-12-29T07:00Z'), p18)[0] == '', 'more than 12 h after the last flood run: none'
    q12 = dict(q, issued='2026-12-29T12:00Z'); assert storm_tail_clause(q12, dict(f6, storm_tail=i6))[0] == '', '12Z is 18 h after 18Z: silent by the 12 h rule'
    print('forecast selftest ok:', E['district'], E['boxes'][0]['box'])


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); sp = ap.add_subparsers(dest='cmd')
    p = sp.add_parser('gate'); p.add_argument('--init'); p.add_argument('--hours', type=int); p.add_argument('--force', action='store_true')
    p.add_argument('--out', default='gate.json'); p.add_argument('--github-output')
    p = sp.add_parser('status'); p.add_argument('--gate', required=True); p.add_argument('--run', action='append'); p.add_argument('--extra'); p.add_argument('--kofn'); p.add_argument('--sentinel'); p.add_argument('--out', required=True)
    p = sp.add_parser('calib'); p.add_argument('--out', required=True); p.add_argument('--only'); p.add_argument('--cycles', type=int, default=3); p.add_argument('--no-mrms', action='store_true')
    p = sp.add_parser('background'); p.add_argument('--start', required=True); p.add_argument('--end', required=True); p.add_argument('--hour', type=int, default=12); p.add_argument('--out', required=True)
    sp.add_parser('selftest'); p = sp.add_parser('report'); p.add_argument('--md', help='rewrite the tables between <!-- tables --> markers')
    a = ap.parse_args()
    {'gate': cmd_gate, 'status': cmd_status, 'calib': cmd_calib, 'background': cmd_background, 'report': cmd_report, 'selftest': lambda a: selftest()}.get(a.cmd, lambda a: ap.print_help())(a)
