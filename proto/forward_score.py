"""Forward-test scorer for the 24 Dec and 28 Dec 2026 storms (FWD_SCORER1; docs/proto/prospective/dec2026_24/PREREG.md rules 6-8 and
dec2026_28/PREREG.md rule 1 with their operations notes). Read-only: no model setting, archive file or frozen list is changed.

    python proto/forward_score.py selftest
    python proto/forward_score.py score --storm 28 --reports <reports.csv> --t0 <ISO> --t1 <ISO> --out <json>

reports.csv columns: source,id,t,lon,lat (source in lsr / stormevents / massdot / crowd; crowd is descriptive only, rule 7).
Collecting the reports is a separate step (archive follow-up); this file only scores what it is given.

Per list, at a 30 m match to the run's own road geometry (docs/site/data/forecast_d3/network.json):
  - per report hits (rule 8) and per place hits (reports within 150 m, single link, are one place; 28 Dec Op note 46 / 24 Dec Op note 84);
  - the same at a 3 % length budget (LEN_BUDGET1, 28 Dec Op note 47: frozen order, last road keeping the running length <= 3 %);
  - the same on similar-traffic lists (fixed traffic cuts, docs/proto/scoring/traffic_groups.json, round(0.03 n) per group, ties by
    lowest id; 28 Dec Op notes 45-46), where a full ranking exists;
  - each list's own chance rate (reports spread evenly along road length) beside the rule-8 matched-random 0.066;
  - under 5 located places: counts only (no rate is called skill).
A report whose 30 m set holds no roster road (outside the run box, or only on the 49 unranked ids) is a miss for every list (24 Dec Op note 79).
"""
import os, sys, csv, json, math, argparse, hashlib, datetime as dt
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, '..'))
NET = os.path.join(ROOT, 'docs', 'site', 'data', 'forecast_d3', 'network.json')
FEAT = os.path.join(ROOT, 'docs', 'proto', 'turing', 'd3_sep2023_t2', 'features_sep2023.csv')
ROSTER = os.path.join(ROOT, 'docs', 'proto', 'drains', 'drain_est_d3.csv')
TG = os.path.join(ROOT, 'docs', 'proto', 'scoring', 'traffic_groups.json')
TG_SHA = 'a90f2d98bfdefce1'
MATCH_M, PLACE_M, SHARE, CELL = 30.0, 150.0, 0.03, 200.0
F28 = 'docs/proto/archive/dec2026_28_freeze'
A24 = 'docs/proto/archive/20261224_arc20261224/forecast'
STORMS = {
    '28': dict(lists={'c': f'{F28}/2026122806/top3pct.csv', 'c_sens_00z': f'{F28}/2026122800/top3pct.csv',
                      'd': 'docs/proto/prospective/dec2026_24/STATIC_TOP3.csv', 'e': f'{F28}/controls/list_e_map10_top3.csv',
                      'f': f'{F28}/controls/list_f_dec24_06z_top3.csv', 'a': f'{F28}/list_a_upto_2026122800.csv',
                      'b': (f'{F28}/2026122806/CRITICAL.csv', 'b')},
               full={'c': 'docs/proto/turing/rankdump_2026122806/rank_all.json', 'c_sens_00z': 'docs/proto/turing/rankdump_2026122800/rank_all.json',
                     'd': 'docs/proto/prospective/dec2026_28/STATIC_FULL_RANK.csv', 'f': 'docs/proto/turing/rankdump_2026122406/rank_all.json'}),
    '24': dict(lists={'c': f'{A24}/top3pct.csv', 'd': 'docs/proto/prospective/dec2026_24/STATIC_TOP3.csv',
                      'e': f'{F28}/controls/list_e_map10_top3.csv',      # FWD_SCORER1 (30 Dec): 24 Dec Op note 82, the same file as 28 Dec
                      'a': f'{A24}/freeze/list_a_upto_2026122400.csv', 'b': (f'{A24}/CRITICAL.csv', 'b')},
               cut=820,                                                   # 24 Dec Op notes 80 / 81: D10's positive count, the common list size
               full_cut={'c': 'docs/proto/turing/rankdump_2026122400/rank_all.json', 'd': 'docs/proto/prospective/dec2026_28/STATIC_FULL_RANK.csv',
                         'e': ('map10', 'docs/proto/design/roads_10yr.csv'), 'D10': 'docs/proto/turing/rankdump_d10/rank_all.json'},
               # the 24 Dec ranking run is 2026122400 (FREEZE_USED.json); its full dump is queued (RANKDUMP24); until it lands, no c_traffic
               full={'c': 'docs/proto/turing/rankdump_2026122400/rank_all.json', 'd': 'docs/proto/prospective/dec2026_28/STATIC_FULL_RANK.csv'}),
}


def ll2xy():
    from pyproj import Transformer
    return Transformer.from_crs(4326, 26986, always_xy=True)


class Net:
    """Road lines in EPSG:26986 with a grid index of line pieces."""
    def __init__(self, path=NET):
        N = json.load(open(path)); tr = ll2xy(); self.seg, self.ax, self.ay, self.bx, self.by = [], [], [], [], []
        for sid, g in zip(N['id'], N['g']):
            v = np.asarray(g, dtype=np.int64)
            if len(v) < 4: continue
            lo = np.cumsum(v[0::2]) / 1e5; la = np.cumsum(v[1::2]) / 1e5
            x, y = tr.transform(lo, la); x, y = np.asarray(x), np.asarray(y)
            if len(x) == 1: x, y = np.r_[x, x], np.r_[y, y]
            for i in range(len(x) - 1):
                self.seg.append(int(sid)); self.ax.append(x[i]); self.ay.append(y[i]); self.bx.append(x[i + 1]); self.by.append(y[i + 1])
        for k in ('seg', 'ax', 'ay', 'bx', 'by'): setattr(self, k, np.asarray(getattr(self, k)))
        self.ids = set(self.seg.tolist()); self.grid = {}
        x0 = np.minimum(self.ax, self.bx); x1 = np.maximum(self.ax, self.bx); y0 = np.minimum(self.ay, self.by); y1 = np.maximum(self.ay, self.by)
        for i in range(len(self.seg)):
            for gx in range(int((x0[i] - PLACE_M) // CELL), int((x1[i] + PLACE_M) // CELL) + 1):     # GRID150 (30 Dec): pad by the largest radius
                for gy in range(int((y0[i] - PLACE_M) // CELL), int((y1[i] + PLACE_M) // CELL) + 1):    # used (PLACE_M), not MATCH_M
                    self.grid.setdefault((gx, gy), []).append(i)

    def near(self, x, y, r=MATCH_M):
        """Segment ids with a line within r metres of (x, y); r up to PLACE_M (the grid is padded by PLACE_M)."""
        assert r <= PLACE_M, r
        I = self.grid.get((int(x // CELL), int(y // CELL)))
        if not I: return set()
        I = np.asarray(I); ax, ay, bx, by = self.ax[I], self.ay[I], self.bx[I], self.by[I]
        dx, dy = bx - ax, by - ay; L2 = dx * dx + dy * dy
        t = np.where(L2 > 0, ((x - ax) * dx + (y - ay) * dy) / np.where(L2 > 0, L2, 1), 0).clip(0, 1)
        d = np.hypot(ax + t * dx - x, ay + t * dy - y)
        return set(self.seg[I[d <= r]].tolist())


class Pts(list):
    """A list of site points (x, y): a report or a chance point hits it within MATCH_M metres."""
    def hit(self, x, y, r=MATCH_M): return any(math.hypot(x - a, y - b) <= r for a, b in self)


def classes():
    """Road class per segment (features_sep2023.csv road_class): highway / arterial / local / collector."""
    return {int(r['segment']): r['road_class'] for r in csv.DictReader(open(FEAT))}


def name_class(road):
    """SRC_CHANCE1: the class a MassDOT RoadwayName gives: I- = highway; RT / US / MA / SR / Route = arterial (other numbered routes); else None."""
    import re
    t = (road or '').upper().strip()
    if re.match(r'^(I|INTERSTATE)[\s\-]*\d', t): return 'highway'
    if re.match(r'^(RT|RTE|ROUTE|US|MA|SR)[\s\-]*\d', t): return 'arterial'
    return None


def roster():
    return [int(r['segment']) for r in csv.DictReader(open(ROSTER))] if os.path.exists(ROSTER) else None


def lengths():
    return {int(r['segment']): float(r['length_m'] or 0) for r in csv.DictReader(open(FEAT))}


def read_list(spec):
    """Ordered segment ids of a frozen list (a csv with a 'segment' column, or CRITICAL.csv rows of one source letter)."""
    if isinstance(spec, tuple):      # list (b): MassDOT repeat-flood SITES (points, not road ids): matched by 30 m to the site point
        p, letter = spec; tr = ll2xy()
        return Pts([tr.transform(float(r['lon']), float(r['lat'])) for r in csv.DictReader(open(os.path.join(ROOT, p))) if r['source'].split('_')[0] == letter])
    R = list(csv.DictReader(open(os.path.join(ROOT, spec))))
    k = 'segment' if 'segment' in R[0] else 'id'
    if 'rank' in R[0]: R.sort(key=lambda r: int(r['rank']))
    return [int(r[k]) for r in R]


def read_full(path):
    """Full ranking (45,099 ids, best first) from a rank dump (rows [segment, score, ...], sorted) or a full static csv (rank column)."""
    p = os.path.join(ROOT, path)
    if p.endswith('.json'):
        D = json.load(open(p)); rows = sorted(D['rows'], key=lambda r: (-(r[1] or 0), r[0])); return [int(r[0]) for r in rows]
    return read_list(path)


def length_budget(order, L, share=SHARE):
    """LEN_BUDGET1: keep roads in order while the running length stays <= share of the total road length."""
    tot = sum(L.values()); run, out = 0.0, []
    for s in order:
        if run + L.get(s, 0) > share * tot: break
        run += L.get(s, 0); out.append(s)
    return out


def traffic_list(full, groups, share=SHARE):
    """Similar-traffic list: in each fixed traffic group, the round(share x n) best roads of the full ranking (ties already by lowest id)."""
    pos = {s: i for i, s in enumerate(full)}; out = []
    for g in groups:
        k = int(round(share * len(g))); out += sorted(g, key=lambda s: (pos.get(s, 10 ** 9), s))[:k]
    return out


def places(pts, r=PLACE_M):
    """Single-link clusters of points closer than r metres -> list of index lists."""
    n = len(pts); par = list(range(n))
    def f(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for i in range(n):
        for j in range(i + 1, n):
            if math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]) <= r: par[f(i)] = f(j)
    C = {}
    for i in range(n): C.setdefault(f(i), []).append(i)
    return list(C.values())


def road_points(net, keep, n, seed=1):
    """n points spread evenly along the length of the roads in `keep` (EPSG:26986)."""
    rng = np.random.default_rng(seed); m = np.isin(net.seg, list(keep))
    L = np.hypot(net.bx - net.ax, net.by - net.ay) * m; p = L / L.sum(); I = rng.choice(len(L), n, p=p); t = rng.random(n)
    return net.ax[I] + t * (net.bx[I] - net.ax[I]), net.ay[I] + t * (net.by[I] - net.ay[I])


def round_xy(X, Y, decimals):
    """LSR_ROUND1: put points through lon/lat rounded to `decimals` places, as a 2- or 3-decimal source would give them."""
    if decimals is None: return X, Y
    from pyproj import Transformer
    inv = Transformer.from_crs(26986, 4326, always_xy=True); lo, la = inv.transform(X, Y)
    return ll2xy().transform(np.round(lo, decimals), np.round(la, decimals))


def chance(net, keep, sets, n=20000, seed=1, decimals=None, cls=None, C=None, r_m=MATCH_M):
    """Share of points spread evenly along the length of the roads in `keep` whose r_m set meets each list; with `decimals`, after rounding the
    points' lon/lat as a source with that many decimals would (LSR_ROUND1); with `cls`, only listed roads of that class count (SRC_CHANCE1)."""
    X, Y = round_xy(*road_points(net, keep, n, seed), decimals)
    hit = {k: 0 for k in sets}
    for x, y in zip(X, Y):
        nb = net.near(x, y, r_m)
        if cls: nb = {i for i in nb if C.get(i) == cls}
        for k, S in sets.items(): hit[k] += S.hit(x, y, r_m) if isinstance(S, Pts) else bool(nb & S)
    return {k: round(v / n, 4) for k, v in hit.items()}


def score(net, reports, lists, roster_ids, chance_n=20000, include_town=False, min_dec=4):
    """LSR_ROUND1 (29 Dec; 24 Dec Op note 90 / 28 Dec Op note 53): the located count and the 'under 5 places' rule use only reports whose
    source point has >= 4 decimals; 2- and 3-decimal reports get their own descriptive line with a chance rate after the same rounding."""
    for r in reports:
        if r.get('source') != 'crowd' and str(r.get('src_decimals', '')).strip() == '': raise ValueError(f"report {r.get('id')} has no src_decimals (old reports file?)")
    hi = [r for r in reports if r.get('source') == 'crowd' or int(r['src_decimals']) >= min_dec]
    lo = [r for r in reports if r.get('source') != 'crowd' and int(r['src_decimals']) < min_dec]
    out = _score(net, hi, lists, roster_ids, 0, include_town)
    out['note'] = 'counts only across sources; rates are per source (SRC_CHANCE1), never one mixed rate'
    # SRC_CHANCE1 (29 Dec; 24 Dec Op note 91 / 28 Dec Op note 54): one line per source, each with a chance rate drawn on its own yardstick
    C = classes(); out['by_source'] = {}
    for src in sorted({r['source'] for r in hi if r.get('source') != 'crowd'}):
        Rs = [r for r in hi if r['source'] == src]
        if src == 'massdot':
            o = _score(net, Rs, lists, roster_ids, 0, include_town)
            for cl in ('highway', 'arterial', None):
                Rc = [r for r in Rs if name_class(r.get('road')) == cl]
                if not Rc: continue
                keep = {i for i in roster_ids if C.get(i) == cl} if cl else set(roster_ids)
                oc = _score(net, Rc, lists, roster_ids, 0, include_town, cls=cl, C=C)
                if chance_n:
                    for k, v in chance(net, keep, {k: (v_ if isinstance(v_, Pts) else set(v_)) for k, v_ in lists.items()}, chance_n, cls=cl, C=C).items():
                        oc['lists'][k]['chance'] = v
                for k, v_ in lists.items():
                    oc['lists'][k]['list_holds_class'] = (not cl) or isinstance(v_, Pts) or any(C.get(i) == cl for i in v_)
                o.setdefault('by_class', {})[cl or 'unnamed / local'] = oc
            out['by_source'][src] = o
        else:
            o = _score(net, Rs, lists, roster_ids, chance_n, include_town)
            if src == 'stormevents':
                o['sens_150m'] = _score(net, Rs, lists, roster_ids, chance_n, include_town, r_m=PLACE_M)
            out['by_source'][src] = o
    out['coarse'] = {}
    for d in sorted({int(r['src_decimals']) for r in lo}):
        R_ = [r for r in lo if int(r['src_decimals']) == d]; o = _score(net, R_, lists, roster_ids, 0, include_town)
        if chance_n:
            for k, v in chance(net, set(roster_ids), {k: (v_ if isinstance(v_, Pts) else set(v_)) for k, v_ in lists.items()}, chance_n, decimals=d).items(): o['lists'][k]['chance'] = v
        o['note'] = f'{d}-decimal source points: descriptive only, no rate quoted (LSR_ROUND1)'; out['coarse'][str(d)] = o
    return out


def _score(net, reports, lists, roster_ids, chance_n=20000, include_town=False, cls=None, C=None, r_m=MATCH_M):
    """cls: SRC_CHANCE1 class reading (a report on a road of that class is a hit only if a LISTED road of that class is within r_m);
    the plain reading is kept beside it as report_hits_plain / place_hits_plain. r_m: match distance (150 m sensitivity for Storm Events)."""
    tr = ll2xy(); R = set(roster_ids); loc = []; town_only = []; road_only = []
    for r in reports:
        if r.get('source') == 'crowd': continue
        if r.get('cq') == 'town' and not include_town: town_only.append(r['id']); continue      # placed only at a town point, no road: not a located report
        if r.get('cq') == 'road_only': road_only.append(r['id']); continue      # ROW_MIX1 (24 Dec Op note 95): place not trusted, listed only
        x, y = tr.transform(float(r['lon']), float(r['lat'])); nb = net.near(x, y, r_m) & R
        loc.append(dict(r, x=x, y=y, near=sorted(nb), on_roster=bool(nb)))
    P = places([(q['x'], q['y']) for q in loc]); sets = {k: (v if isinstance(v, Pts) else set(v)) for k, v in lists.items()}
    out = dict(reports=len(loc), places=len(P), off_roster=sum(not q['on_roster'] for q in loc), town_only=town_only, road_only=road_only, match_m=r_m, lists={})
    for k, S in sets.items():
        hp = [S.hit(q['x'], q['y'], r_m) if isinstance(S, Pts) else bool(set(q['near']) & S) for q in loc]
        hr = hp if (cls is None or isinstance(S, Pts)) else [bool({i for i in q['near'] if C.get(i) == cls} & S) for q in loc]
        out['lists'][k] = dict(n=len(S), report_hits=sum(hr), place_hits=sum(any(hr[i] for i in c) for c in P))
        if cls: out['lists'][k].update(report_hits_plain=sum(hp), place_hits_plain=sum(any(hp[i] for i in c) for c in P))
    if chance_n:
        for k, v in chance(net, R, sets, chance_n, r_m=r_m).items(): out['lists'][k]['chance'] = v
    out['counts_only'] = len(P) < 5
    out['rule8_matched_random'] = 0.066
    return out


def build_lists(storm, L):
    C = STORMS[storm]; lists = {k: read_list(v) for k, v in C['lists'].items()}; extra = {}
    for k in ('c', 'c_sens_00z', 'd', 'e', 'f'):
        if k in lists and k not in ('a', 'b'): extra[k + '_len'] = length_budget(lists[k], L)
    if os.path.exists(TG):
        assert hashlib.sha256(open(TG, 'rb').read()).hexdigest()[:16] == TG_SHA, 'traffic_groups.json changed'
        G = json.load(open(TG))['groups']
        for k, p in C['full'].items():
            if os.path.exists(os.path.join(ROOT, p)): extra[k + '_traffic'] = traffic_list(read_full(p), G)
    # FWD_SCORER1 (30 Dec; 24 Dec Op notes 80 / 81): every list also cut at one common size (D10's roads scoring above 0)
    if C.get('cut'):
        ro = set(roster() or L)
        for k, p in C.get('full_cut', {}).items():
            if isinstance(p, tuple):     # list (e)'s full order: roads_10yr.csv by peak_depth_m inside the roster, ties by lowest id (Op note 82)
                R_ = [r for r in csv.DictReader(open(os.path.join(ROOT, p[1]))) if int(r['segment']) in ro]
                order = [int(r['segment']) for r in sorted(R_, key=lambda r: (-float(r['peak_depth_m'] or 0), int(r['segment'])))]
            elif os.path.exists(os.path.join(ROOT, p)): order = read_full(p)
            else: continue
            if k == 'D10' and p.endswith('.json'):      # D10: only roads scoring above 0 (the 820), no tie fill
                D = json.load(open(os.path.join(ROOT, p))); pos = {int(r[0]) for r in D['rows'] if (r[1] or 0) > 0}; order = [s_ for s_ in order if s_ in pos]
            extra[f"{k}_cut{C['cut']}"] = order[:C['cut']]
    lists.update(extra); return lists


def len_shares(lists, L, roster_ids):
    """LEN_BUDGET1 / FWD_SCORER1: share of the roster's road length each list flags (Pts lists: None)."""
    tot = sum(L.get(i, 0) for i in roster_ids) or 1.0
    return {k: (None if isinstance(v, Pts) else round(sum(L.get(i, 0) for i in set(v)) / tot, 4)) for k, v in lists.items()}


SRC = dict(LSR='lsr', StormEvents='stormevents', MassDOT='massdot', SeeClickFix='crowd')


def collect(labels_csv, t0, t1):
    """The archive follow-up's labels file (proto/data/labels_<storm>_auto.csv, written by storm_archive.py labels: LSR, Storm Events,
    MassDOT events log, SeeClickFix, already flood-filtered and inside District 3 towns) -> scorer rows source,id,t,lon,lat,cq,town,quality
    for reports whose time falls in [t0, t1] (UTC ISO). time_local is US/Eastern wall clock. SeeClickFix becomes 'crowd' (descriptive).
    The follow-up collects only inside the archive's own window, so that window must cover [t0, t1] (ARCH_WIN1)."""
    from zoneinfo import ZoneInfo
    out = []
    for r in csv.DictReader(open(labels_csv)):
        t = dt.datetime.fromisoformat(r['time_local']).replace(tzinfo=ZoneInfo('America/New_York')).astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
        if not (t0 <= t <= t1): continue
        out.append(dict(source=SRC.get(r['source'], r['source'].lower()), id=r['id'], t=t, lon=r['lon'], lat=r['lat'], cq=r.get('coord_quality', ''),
                        town=r.get('town', ''), quality=r.get('quality', ''), road=r.get('road', '')))
    return out


def _dec(v):
    v = str(v or ''); return len(v.split('.')[-1]) if '.' in v else 0


_T73 = None


def in_t73(town):
    """TOWNS73_FROZEN (29 Dec 2026): the 24 Dec and 28 Dec tests were registered on the 73 towns docs/data.json then marked as District 3; reports
    in Acton, Ayer, Medfield and Millbury (added to District 3 on 29 Dec, MassDOT's list of 77) stay out of these two tests."""
    global _T73
    if _T73 is None: _T73 = {t.upper() for t in json.load(open(os.path.join(ROOT, 'docs', 'proto', 'scoring', 'towns73.json')))['towns']}
    return bool(town) and town.upper() in _T73


def collect_src(raw_lsr, labels, t0, t1, raw_se=()):
    """SNAP_SCORE1 (29 Dec; 24 Dec Op note 67, 28 Dec rule 1): reports at the point their SOURCE gives, never moved to a road vertex.
    LSR from the raw IEM rows (archive obs/lsr.csv and any side file of raw rows), same filters as storm_archive.lab_lsr, at LAT/LON;
    Storm Events from the raw rows (obs/stormevents.csv), one report per EVENT_ID at its begin point; MassDOT events-log points and
    SeeClickFix (crowd) from the labels file(s). Each row keeps src_decimals; moved_m says how far storm_archive.snap() would have moved it."""
    import storm_archive as SA
    from zoneinfo import ZoneInfo
    tr = ll2xy(); out, seen = [], set()
    for p in raw_lsr:
        if not p or not os.path.exists(p): continue
        for x in csv.DictReader(open(p)):
            tt = (x.get('TYPETEXT') or '').upper(); rem = x.get('REMARK') or ''
            if not ('FLOOD' in tt or 'HEAVY RAIN' in tt) or ('HEAVY RAIN' in tt and not SA.FLOOD_RE.search(rem)): continue
            try: lon, lat = float(x['LON']), float(x['LAT'])
            except Exception: continue
            if not in_t73(SA.town_of(lon, lat)): continue
            t = SA.iso(SA.utc(x['VALID']))
            if not (t0 <= t <= t1): continue
            k = (x.get('VALID'), x.get('LAT'), x.get('LON'), tt, rem)
            if k in seen: continue
            seen.add(k); lo2, la2, cq, _ = SA.snap(lon, lat, rem); a_, b_ = tr.transform(lon, lat); c_, d_ = tr.transform(lo2, la2)
            out.append(dict(source='lsr', id=f"LSR-{x.get('VALID')}-{x.get('LAT')}-{x.get('LON')}", t=t, lon=lon, lat=lat, cq='source',
                            src_decimals=min(_dec(x['LAT']), _dec(x['LON'])), moved_m=round(math.hypot(a_ - c_, b_ - d_)), town=SA.town_of(lon, lat)))
    for p in raw_se:
        if not p or not os.path.exists(p): continue
        ev = set()
        for x in csv.DictReader(open(p)):
            if x.get('EVENT_ID') in ev: continue
            try:
                lon, lat = float(x['BEGIN_LON']), float(x['BEGIN_LAT'])
                t = SA.iso(dt.datetime.strptime(x['BEGIN_DATE_TIME'], '%d-%b-%y %H:%M:%S').replace(tzinfo=ZoneInfo('America/New_York')).astimezone(dt.timezone.utc))
            except Exception: continue
            if not (t0 <= t <= t1) or not in_t73(SA.town_of(lon, lat)): continue
            ev.add(x.get('EVENT_ID'))
            out.append(dict(source='stormevents', id=f"SE-{x['EVENT_ID']}", t=t, lon=lon, lat=lat, cq='source',
                            src_decimals=max(_dec(x['BEGIN_LAT']), _dec(x['BEGIN_LON'])), moved_m=0, town=SA.town_of(lon, lat)))
    for p in labels:
        if not p or not os.path.exists(p): continue
        for r in collect(p, t0, t1):
            if not in_t73(r.get('town')): continue
            if r['source'] in ('massdot', 'crowd'): out.append(dict(r, cq='source' if r['source'] == 'massdot' else r['cq'], src_decimals=max(_dec(r['lon']), _dec(r['lat'])), moved_m=0))
    return out


def cmd_collect(a):
    if a.raw_lsr or a.raw_se:
        R = collect_src(a.raw_lsr.split(',') if a.raw_lsr else [], a.labels.split(',') if a.labels else [], a.t0, a.t1, a.raw_se.split(',') if a.raw_se else [])
        with open(a.out, 'w', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['source', 'id', 't', 'lon', 'lat', 'cq', 'town', 'quality', 'src_decimals', 'moved_m', 'road'], extrasaction='ignore')
            w.writeheader(); w.writerows(R)
        print(len(R), 'rows ->', a.out); return
    R = collect(a.labels, a.t0, a.t1)
    with open(a.out, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=['source', 'id', 't', 'lon', 'lat', 'cq', 'town', 'quality']); w.writeheader(); w.writerows(R)
    from collections import Counter
    print(len(R), 'rows ->', a.out, dict(Counter(r['source'] for r in R)), dict(Counter(r['cq'] for r in R)))


def cmd_score(a):
    net = Net(); L = lengths(); lists = build_lists(a.storm, L); ro = roster() or sorted(L)
    t0, t1 = a.t0, a.t1
    rep = [r for r in csv.DictReader(open(a.reports)) if t0 <= r['t'] <= t1]
    out = dict(made=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ'), storm=a.storm, window=[t0, t1], reports_file=a.reports,
               **score(net, rep, lists, ro))
    out['sensitivity_with_town_points'] = score(net, rep, lists, ro, chance_n=0, include_town=True)    # town-level points scored where reported
    out['length_share'] = len_shares(lists, L, ro)
    json.dump(out, open(a.out, 'w'), indent=1); print(json.dumps({k: v for k, v in out.items() if k != 'lists'}, indent=1))
    for k, v in out['lists'].items(): print(k, v)


def selftest():
    net = Net(); L = lengths(); ro = roster() or sorted(L); R = set(ro); tr = ll2xy(); inv = __import__('pyproj').Transformer.from_crs(26986, 4326, always_xy=True)
    assert len(net.ids) == 45148 and R <= net.ids and len(net.ids - R) == 49, (len(net.ids), len(R), len(net.ids - R))
    # GRID150 (30 Dec): near() equals a brute-force search over every piece at 30 and 150 m, 1,000 points up to 100 m off a road
    def brute(x, y, r):
        dx, dy = net.bx - net.ax, net.by - net.ay; L2 = dx * dx + dy * dy
        t = np.where(L2 > 0, ((x - net.ax) * dx + (y - net.ay) * dy) / np.where(L2 > 0, L2, 1), 0).clip(0, 1)
        return set(net.seg[np.hypot(net.ax + t * dx - x, net.ay + t * dy - y) <= r].tolist())
    rb = np.random.default_rng(11); nb = 0
    for i in rb.choice(len(net.seg), 1000, replace=False):
        u = rb.random(); ang = rb.random() * 2 * math.pi; dd = rb.random() * 100
        x = net.ax[i] + u * (net.bx[i] - net.ax[i]) + dd * math.cos(ang); y = net.ay[i] + u * (net.by[i] - net.ay[i]) + dd * math.sin(ang)
        for r_ in (MATCH_M, PLACE_M): nb += net.near(x, y, r_) != brute(x, y, r_)
    assert nb == 0, f'GRID150: near() differs from brute force at {nb} of 2000'
    # 29 / 31 m from a road's own piece, away from other roads: found at 29, not at 31
    rng = np.random.default_rng(3); ok = bad = 0
    for i in rng.choice(len(net.seg), 400, replace=False):
        ax, ay, bx, by = net.ax[i], net.ay[i], net.bx[i], net.by[i]; Lp = math.hypot(bx - ax, by - ay)
        if Lp < 20: continue
        mx, my = (ax + bx) / 2, (ay + by) / 2; nx, ny = -(by - ay) / Lp, (bx - ax) / Lp; s = int(net.seg[i])
        if net.near(mx + 45 * nx, my + 45 * ny, 60) - {s} or net.near(mx - 45 * nx, my - 45 * ny, 60) - {s}: continue
        J = np.where(net.seg == s)[0]; J = J[J != i]     # skip where another piece of the same road lies near the test point
        if len(J) and np.min(np.hypot((net.ax[J] + net.bx[J]) / 2 - (mx + 31 * nx), (net.ay[J] + net.by[J]) / 2 - (my + 31 * ny))) < 80: continue
        a29 = s in net.near(mx + 29 * nx, my + 29 * ny); a31 = s in net.near(mx + 31 * nx, my + 31 * ny)
        ok += a29 and not a31; bad += (not a29) or a31
    assert ok >= 100 and bad == 0, (ok, bad)
    # every listed road of the 28 Dec lists has geometry and finds itself at its own line
    lists = build_lists('28', L)
    for k, v in lists.items(): assert isinstance(v, Pts) or set(v) <= net.ids, (k, len(set(v) - net.ids))
    assert len(lists['c']) == 1353 and len(lists['d']) == 1353 and len(lists['a']) == 313 and len(lists['b']) == 38
    # length budget counts written ahead in 28 Dec Op note 47
    exp = dict(c_len=614, c_sens_00z_len=623, d_len=770, e_len=645, f_len=626); got = {k: len(lists[k]) for k in exp}
    print('length budget', got, 'expected', exp)
    assert got == exp, (got, exp)
    for k in ('c_traffic', 'd_traffic'): assert k in lists and 1340 <= len(lists[k]) <= 1365, (k, len(lists.get(k, [])))
    # made-up reports: one on a c road (4 reports at one place), one east of the box, one on a road in no list
    i = int(np.where(net.seg == lists['c'][0])[0][0]); x, y = (net.ax[i] + net.bx[i]) / 2, (net.ay[i] + net.by[i]) / 2
    lo, la = inv.transform(x, y); rep = [dict(source='lsr', id=f'r{j}', t='2026-12-28T20:00Z', lon=lo + j * 1e-5, lat=la, src_decimals=5) for j in range(4)]
    lo2, la2 = inv.transform(240000.0, 900000.0); rep.append(dict(source='lsr', id='east', t='2026-12-28T20:00Z', lon=lo2, lat=la2, src_decimals=5))
    rep.append(dict(source='crowd', id='crowd1', t='2026-12-28T20:00Z', lon=lo, lat=la))
    S = score(net, rep, {'c': lists['c'], 'd': lists['d']}, ro, chance_n=0)
    assert S['reports'] == 5 and S['places'] == 2 and S['off_roster'] == 1, S
    assert S['lists']['c']['report_hits'] == 4 and S['lists']['c']['place_hits'] == 1 and S['counts_only'], S
    # chance rates sit above the plain length share of each list
    ch = chance(net, R, {'c': set(lists['c']), 'd': set(lists['d'])}, 4000)
    share = {k: sum(L.get(s, 0) for s in lists[k]) / sum(L.values()) for k in ('c', 'd')}
    print('chance', ch, 'length share', {k: round(v, 4) for k, v in share.items()})
    assert all(ch[k] >= share[k] for k in ch), (ch, share)
    # collect: the 14-15 Dec labels file (a storm already scored) converts, local time to UTC, sources mapped
    p14 = os.path.join(ROOT, 'proto', 'data', 'labels_arc20261214_auto.csv')
    if os.path.exists(p14):
        C = collect(p14, '2026-12-14T00:00Z', '2026-12-17T00:00Z'); assert C and all(c['t'].endswith('Z') for c in C)
        assert {c['source'] for c in C} <= {'lsr', 'stormevents', 'massdot', 'crowd'}, {c['source'] for c in C}
    St = score(net, [dict(source='lsr', id='t1', t='x', lon=lo, lat=la, cq='town', src_decimals=5)], {'c': lists['c']}, ro, chance_n=0)
    assert St['reports'] == 0 and St['town_only'] == ['t1'], St
    # SNAP_SCORE1: an LSR row naming a road 1-3 km from its point is scored at the SOURCE point, not moved to the road
    import storm_archive as SA, tempfile
    cat = os.path.join(ROOT, 'docs', 'proto', 'obs', 'catalog', 'lsr_ma_flood_2014_2026.csv')
    if os.path.exists(cat):
        best = None
        for x in csv.DictReader(open(cat)):
            try: lon, lat = float(x['LON']), float(x['LAT'])
            except Exception: continue
            lo2, la2, cq, road = SA.snap(lon, lat, x.get('REMARK') or '')
            if cq != 'approx': continue
            a_, b_ = tr.transform(lon, lat); c_, d_ = tr.transform(lo2, la2); m = math.hypot(a_ - c_, b_ - d_)
            if 1000 <= m <= 3000: best = (x, lon, lat, m); break
        assert best, 'no catalogue LSR row with a road 1-3 km away'
        x, lon, lat, m = best; td = tempfile.mkdtemp(); fp = os.path.join(td, 'lsr.csv')
        y = dict(x, VALID='202612281200', TYPETEXT=x.get('TYPETEXT') or 'FLOOD')
        with open(fp, 'w', newline='') as f: w = csv.DictWriter(f, fieldnames=list(y)); w.writeheader(); w.writerow(y)
        C2 = collect_src([fp, fp], [], '2026-12-28T00:00Z', '2026-12-29T00:00Z')
        assert len(C2) == 1 and C2[0]['lon'] == lon and C2[0]['lat'] == lat and C2[0]['moved_m'] >= 1000, (C2, m)
        print('snap check: source point kept, snap would have moved it', C2[0]['moved_m'], 'm')
    # LSR_ROUND1: floods placed ON list c roads: 4 decimals find them all, 2 decimals only a few; rounded chance about 3 %
    X, Y = road_points(net, set(lists['c']), 1500, seed=5); Sc = set(lists['c']); rate = {}
    for d in (4, 2):
        Xr, Yr = round_xy(X, Y, d); rate[d] = sum(bool(net.near(x, y) & Sc) for x, y in zip(Xr, Yr)) / len(X)
    chr2 = chance(net, R, {'c': Sc}, 4000, decimals=2)['c']
    print('perfect list c at 4 / 2 decimals', round(rate[4], 3), round(rate[2], 3), 'chance at 2 decimals', chr2)
    assert rate[4] >= 0.99 and rate[2] < 0.2 and chr2 < 0.06, (rate, chr2)
    five = [dict(source='lsr', id=f'p{j}', t='x', lon=lo, lat=la, cq='source', src_decimals=2) for j in range(5)]
    S5 = score(net, five, {'c': lists['c']}, ro, chance_n=0); assert S5['reports'] == 0 and S5['counts_only'] and S5['coarse']['2']['reports'] == 5, S5
    try: score(net, [dict(source='lsr', id='old', t='x', lon=lo, lat=la)], {'c': lists['c']}, ro, chance_n=0); raise AssertionError('no src_decimals must fail')
    except ValueError: pass
    # SRC_CHANCE1: chance on highway / arterial roads in the plain reading (autopilot: c 0.035 / d 0.075 highway, c 0.147 / d 0.048 numbered)
    Cl = classes(); Sd = set(lists['d']); got = {}
    for cl in ('highway', 'arterial'):
        keep = {i for i in R if Cl.get(i) == cl}; got[cl] = chance(net, keep, {'c': Sc, 'd': Sd}, 20000)
    cls_hw = chance(net, {i for i in R if Cl.get(i) == 'highway'}, {'c': Sc, 'd': Sd}, 20000, cls='highway', C=Cl)
    print('chance on highway', got['highway'], 'arterial', got['arterial'], 'highway, class reading', cls_hw)
    assert abs(got['highway']['c'] - 0.035) <= 0.01 and abs(got['highway']['d'] - 0.075) <= 0.01, got
    assert abs(got['arterial']['c'] - 0.147) <= 0.01 and abs(got['arterial']['d'] - 0.048) <= 0.01, got
    assert name_class('I-290 EB') == 'highway' and name_class('RT 9 WB') == 'arterial' and name_class('Main St') is None
    # a report on an interstate where it passes under a LISTED local road: hit in the plain reading, miss in the class reading
    hw = [i for i in range(len(net.seg)) if Cl.get(int(net.seg[i])) == 'highway' and int(net.seg[i]) in R]; found = None
    for i in hw:
        x, y = (net.ax[i] + net.bx[i]) / 2, (net.ay[i] + net.by[i]) / 2; nb = net.near(x, y)
        loc_l = {j for j in nb if Cl.get(j) not in ('highway',) and j in Sc}
        if loc_l and not ({j for j in nb if Cl.get(j) == 'highway'} & Sc): found = (x, y); break
    assert found, 'no interstate point under a listed local road'
    lo3, la3 = inv.transform(*found)
    o = score(net, [dict(source='massdot', id='hw1', t='x', lon=round(lo3, 6), lat=round(la3, 6), cq='source', src_decimals=6, road='I-290 EB')], {'c': lists['c']}, ro, chance_n=0)
    q = o['by_source']['massdot']['by_class']['highway']['lists']['c']; assert q['report_hits_plain'] == 1 and q['report_hits'] == 0, q
    print('interstate under a listed local road: plain hit, class miss')
    for k, v in STORMS['28']['lists'].items():
        p = os.path.join(ROOT, v[0] if isinstance(v, tuple) else v); print('frozen', k, hashlib.sha256(open(p, 'rb').read()).hexdigest()[:12])
    assert in_t73('Worcester') and in_t73('MAYNARD') and not any(in_t73(t) for t in ('Acton', 'Ayer', 'Medfield', 'Millbury', None)), 'TOWNS73_FROZEN'
    print('forward_score selftest ok')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd'); ap.add_argument('--storm', default='28'); ap.add_argument('--reports')
    ap.add_argument('--t0'); ap.add_argument('--t1'); ap.add_argument('--labels'); ap.add_argument('--raw-lsr', dest='raw_lsr'); ap.add_argument('--raw-se', dest='raw_se'); ap.add_argument('--out', default='/tmp/forward_score.json'); a = ap.parse_args()
    ap2 = a
    {'selftest': lambda: selftest(), 'collect': lambda: cmd_collect(a), 'score': lambda: cmd_score(a)}[a.cmd]()
