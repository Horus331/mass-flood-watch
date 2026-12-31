"""Benchmark: the same storm run with LISFLOOD-FP 8.x (University of Bristol), the open-source reference local-inertial model.

    RUN_DIR=runs/sep2023_lisflood_20m BOX=150000,905000,170000,925000 RES=20 python w9_lisflood.py
    python w9_lisflood.py --selftest            (offline: checks the input writers on a tiny synthetic grid)

env: HF_TOKEN, RUN_DIR, GIT_SHA, BOX 'x0,y0,x1,y1' (EPSG:26986), RES (m, multiple of 10), STORM (default sep2023), T0, HOURS,
     LF_LOSS none|fc|cn|cn_dcia|ga (default none; ga: Green-Ampt on the unpaved share from SSURGO, LF_INFIL_MMH=0, lf_greenampt.py; LF_CN_AMC I|II|III|auto|nwm (nwm: NWM SOILSAT_TOP -> continuous CN, lf_nwm_soil.py), LF_CN_FROZEN 1 (what-if: frozen ground = paved CN everywhere), LF_XINGS_BLOCKED 1 (what-if: culverts pass no water; LF_XING_BLOCK_M) (default II; auto = class from 5-day MRMS rain, lf_antecedent.py); cn_dcia: LF_DCIA sutherland|sutherland_high|<fraction of TIA>, LF_DCIA_IA mm, see cn_dcia_excess; LF_CN_IA 0.2|0.05 initial abstraction ratio for cn and cn_dcia, default 0.2, VOL1), LF_CHAN vol|none (default vol), LF_BASEFLOW 1|0, LF_BASEFLOW_WATER 1|0 (0: no channel start water on lake cells, DEM_CREST3), LF_ZENODO (record id override),
     LF_INFIL_MMH (constant infiltration mm/h, default 4) + LF_INFIL_MODE solver|rain (default solver = the solver's keyword, CPU only;
     rain = out of the hourly rain excess, identical on CPU and GPU; docs/proto/parity/PARITY.md),
     LF_URBAN_DRAIN_MMH (opt-in, default 0: drain-off mm/h out of the hourly rain excess in built-up cells, impervious >= LF_URBAN_IMP_MIN
     (default 0.20); needs LF_INFIL_MODE=rain; docs/proto/runoff/PREREG_DRAIN1.md),
     LF_PARITY 1 (= LF_INFIL_MODE rain + LF_INIT_TSTEP 1: the same physics and time step on the CPU and CUDA builds),
     LF_INIT_TSTEP (s, default 10; the CUDA build also caps every step at it), LF_CUDA_T0_FROM_START 1|0 (CUDA: t = 0 snapshot = start file, default 1),
     LF_SAVEINT (s, default 1800), LF_QOUT 1 (face fluxes -> flow through crossings and gauges),
     LF_VOUT 1 ('hazard' in the .par -> vel_max.npz: peak cell speed m/s from .maxVc, peak depth x speed m2/s),
     LF_DOMAIN basin + LF_DOMAIN_FILE (watershed-shaped domain, sim/colab/lf_domain.py; default box), LF_EXE / LF_EXE_CUDA (prebuilt LISFLOOD-FP),
     LF_MRMS_DIR (MRMS file cache: stage on a login node, then run offline),
     LF_DRAINS (path to a storm-drain pipe shapefile .zip/.shp; private data, read only) / LF_DRAIN_DESIGN 1 (generic design-storm drains):
     storm-drain capacity as a per-cell sink (sim/colab/lf_drains.py; CPU build, LF_FORCE_CPU 1 forces it), off by default,
     LF_INLETS 1 (catch basins / inlets: HEC-22 sag capacity x (1 - clog), pipe-network limit; sim/colab/lf_inlets.py, same patched infilfile
     sink and CPU rule as LF_DRAINS; docs/proto/drains/INLETS_PREREG.md), off by default,
     LF_RAIN_SHIFT_M 'dx,dy' (opt-in, metres EPSG:26986: the storm is moved by dx, dy; MRMS or HRRR; proto/surrogate),
     LF_SURR_SAVE 1 (opt-in: surr_inputs.npz = static layers + hourly rain for the flood surrogate, proto/surrogate/dataset.py; LF_SURR_OUT path,
     LF_SURR_RAIN_COARSEN cells per rain block, default 5); both unset by default, and then nothing changes
Steps:  1. download LISFLOOD-FP from Zenodo (v8.2, record 13121102; concept record 4073010 as fallback) and build it with CMake,
           with CUDA when nvcc and a GPU are present, else the OpenMP CPU build; everything lives under /content/lisflood.
        2. inputs from the same data as w4_flood_gpu.py: 10 m DEM tiles (HF data/dem10) averaged to RES, the channels30 burn
           (volume-equivalent, as w4 with SUBGRID=0), NLCD impervious -> Manning n (0.035 water/channel, 0.10 >30 % paved,
           0.08 other), MRMS hourly QPE (same mrms_hour) -> TUFLOW-format NetCDF dynamic rain, FREE boundaries on all edges.
        3. two tiny probe runs fix the rain-file conventions empirically (y orientation, units, which interval a time stamp
           covers), then the real run with the acceleration (local-inertial) solver, GPU if built.
        4. hmax.npy (float32 m), hsnap.npy (peak of the 30-min snapshots), z.npy (model DEM: burnt, notched, breached),
           z_raw.npz (lidar DEM before those edits, and the highest 10 m cell per cell: road crests), vel_max.npz (LF_VOUT=1), meta.json -> HF RUN_DIR in ONE commit,
           so w6_validate.py scores it unchanged.
"""
import math, os, sys, re, json, time, gzip, glob, shutil, zipfile, subprocess
import numpy as np

WORK = os.environ.get('LF_WORK', '/content/lisflood')
# Scratch names private to this process: several Turing jobs share one $LF_WORK at the same time, and a shared q.grib2 / probe folder lets one
# job read another job's MRMS hour or probe (found 9 Dec 2026: the M1 1 m and 2 m runs of one storm saw different rain-onset hours).
PRIV = f"{os.environ.get('SLURM_JOB_ID', 'local')}_{os.getpid()}_{os.urandom(3).hex()}"
REPO = 'mohabeldokla/mass-flood-watch-tiles'
STORMS = {'sep2023': dict(t0='2023-09-11T16:00Z', hours=36, frame_min=30, title='Sept 11, 2023 flash floods'),
          'test_leominster': dict(t0='2023-09-11T17:00Z', hours=12, frame_min=30, title='Leominster test'),
          'jul2023vt': dict(t0='2023-07-09T18:00Z', hours=60, frame_min=30, title='July 10-11, 2023 Vermont flood'),
          'aug2021': dict(t0='2021-08-19T09:00Z', hours=18, frame_min=30, title='Aug 19, 2021 flash floods (Fred)'),   # inputs: LF_DATA_DIR (sim/colab/vt_inputs.py)
          # District 3 storm catalogue (docs/proto/obs/catalog.json, CATALOG.md: boxes, reports, gauges); MRMS Pass2 on AWS for all
          'jul2021': dict(t0='2021-07-09T08:00Z', hours=18, frame_min=30, title='July 9, 2021 flash floods (Elsa), Worcester'),
          'sep2021': dict(t0='2021-09-01T18:00Z', hours=24, frame_min=30, title='Sept 1-2, 2021 flash floods (Ida), Worcester'),
          'sep2022': dict(t0='2022-09-05T06:00Z', hours=18, frame_min=30, title='Sept 5, 2022 flash floods, Webster-Southbridge'),
          'jul2023': dict(t0='2023-07-14T08:00Z', hours=18, frame_min=30, title='July 14, 2023 flash floods, Worcester-Holden'),
          'aug2023': dict(t0='2023-08-08T07:00Z', hours=18, frame_min=30, title='Aug 8, 2023 flash floods, MetroWest'),
          'aug2023b': dict(t0='2023-08-18T05:00Z', hours=18, frame_min=30, title='Aug 18, 2023 flash floods, Millbury-Grafton'),
          'aug2026': dict(t0='2026-08-03T04:00Z', hours=18, frame_min=30, title='Aug 3, 2026 flash floods, Leominster-Fitchburg'),
          # 24 Dec 2026 forward test, check D10 (docs/proto/prospective/dec2026_24/PREREG.md Op notes 44, 60, 76): MRMS Pass2 from 12 h before the
          # 24 Dec 06Z issue cycle (= the District run's 12 h start-up) to its 48 h end, 26 Dec 06Z; rule-3 storm end 26 Dec 03Z
          'dec2026_24': dict(t0='2026-12-23T18:00Z', hours=60, frame_min=30, title='Dec 24-25, 2026 storm, District 3 (radar rain, D10)'),
          # 28 Dec 2026 forward test, D10_28 (docs/proto/prospective/dec2026_28/PREREG.md Op note 61): the same settings as D10, MRMS Pass2 from
          # 12 h before the 28 Dec 06Z issue cycle to its 48 h end, 30 Dec 06Z; rule-2 rain end 29 Dec 09Z (hours not yet on AWS run dry, logged)
          'dec2026_28': dict(t0='2026-12-27T18:00Z', hours=60, frame_min=30, title='Dec 28-29, 2026 storm, District 3 (radar rain, D10_28)'),
          # live forecast (LF_RAIN=hrrr): t0 and hours come from the HRRR cycle (proto/forecast.py, .github/workflows/forecast.yml)
          'forecast': dict(t0='2026-01-01T00:00Z', hours=54, frame_min=30, title='Forecast')}
ZENODO_RECORDS = ['13121102', '4073010']        # LISFLOOD-FP v8.2 (DOI 10.5281/zenodo.13121102); 4073010 = concept record (latest)
NODATA = -9999.0
LOGP = None

# ------------------------------------------------------------------------------------------------ MRMS hourly QPE sources
# Default: AWS noaa-mrms-pds MultiSensor_QPE_01H_Pass2 (MRMS v12, first day 2020-10-14: docs/proto/obs/catalog/mrms_check.json).
# Before that day (and when an AWS hour is missing) the hourly gauge-corrected QPE comes from the Iowa State (IEM) mtarchive mirror of the
# NCEP MRMS feed: MultiSensor_QPE_01H_Pass2 where IEM has it (v12, >= Oct 2020), else the v11 GaugeCorr_QPE_01H (gauge-corrected hourly,
# the predecessor of Pass2). RadarOnly_QPE_01H is the last resort (not gauge-corrected); every hour's product is recorded in meta.json.
# Same CONUS 0.01 deg grid (lon 0..360, -3 = missing) for all three, so the grid handling (mrms_sample) is shared.
MRMS_AWS_FIRST = '2020-10-14'
MRMS_AWS_URL = 'https://noaa-mrms-pds.s3.amazonaws.com/CONUS/MultiSensor_QPE_01H_Pass2_00.00/{d}/MRMS_MultiSensor_QPE_01H_Pass2_00.00_{f}.grib2.gz'
MRMS_IEM_URL = 'https://mtarchive.geol.iastate.edu/{y}/{m}/{dd}/mrms/ncep/{p}/{p}_00.00_{f}.grib2.gz'


def mrms_sources(ts):
    """Ordered (label, url) candidates for the hourly QPE ending at ts (UTC pandas Timestamp / datetime). AWS Pass2 first when it exists."""
    d, f = ts.strftime('%Y%m%d'), ts.strftime('%Y%m%d-%H%M%S')
    iem = lambda p: (f'IEM {p}', MRMS_IEM_URL.format(y=ts.strftime('%Y'), m=ts.strftime('%m'), dd=ts.strftime('%d'), p=p, f=f))
    if os.environ.get('LF_MRMS_SRC') == 'iem': aws = []          # testing: skip AWS
    else: aws = [('AWS MultiSensor_QPE_01H_Pass2', MRMS_AWS_URL.format(d=d, f=f))] if d >= MRMS_AWS_FIRST.replace('-', '') else []
    v12 = [iem('MultiSensor_QPE_01H_Pass2'), iem('GaugeCorr_QPE_01H')] if d >= MRMS_AWS_FIRST.replace('-', '') else [iem('GaugeCorr_QPE_01H'), iem('MultiSensor_QPE_01H_Pass2')]
    return aws + v12 + [iem('RadarOnly_QPE_01H')]


def mrms_fetch_raw(ts, fetch, cache=None):
    """-> (gzipped grib2 bytes, product label, url) from the first source that has the hour; fetch(url) -> bytes or None (missing).
    cache: optional folder (LF_MRMS_DIR); files keyed by their own basename (AWS and IEM names differ)."""
    tried = []
    for lab, url in mrms_sources(ts):
        cp_ = os.path.join(cache, os.path.basename(url)) if cache else None
        if cp_ and os.path.exists(cp_): return open(cp_, 'rb').read(), lab, url
        raw_ = fetch(url)
        if raw_:
            if cp_: os.makedirs(cache, exist_ok=True); open(cp_, 'wb').write(raw_)
            return raw_, lab, url
        tried.append(lab)
    raise RuntimeError(f'no MRMS hourly QPE for {ts}: tried {tried}')


def mrms_http_fetch(url, tries=4):
    """requests GET -> bytes; None at once on 404/403 (the hour or product is not in that archive), retries on other failures."""
    import requests
    for kk in range(tries):
        try:
            r = requests.get(url, timeout=120)
            if r.status_code == 200 and r.content: return r.content
            if r.status_code in (403, 404): return None
        except Exception: pass
        time.sleep(3 * (kk + 1))
    return None


def mrms_sample(raw_gz, lat_c, lon_c, gp):
    """gzipped MRMS grib2 -> float32 mm on the model's (lat_c, lon_c) cell centres (bilinear on the 0.01 deg grid; missing/negative -> 0)."""
    import pygrib
    from scipy.interpolate import RegularGridInterpolator
    open(gp, 'wb').write(gzip.decompress(raw_gz))
    g = pygrib.open(gp); m = g[1]; la, lo = m.latlons(); v = np.ma.filled(m.values, 0).astype(np.float32); g.close(); v[v < 0] = 0
    lat1d = la[:, 0]; lon1d = lo[0, :]; lon1d = np.where(lon1d > 180, lon1d - 360, lon1d)
    if lat1d[0] < lat1d[-1]: lat1d = lat1d[::-1]; v = v[::-1]          # north-up, as the NCEP grids are (scanning mode guard)
    i0 = np.searchsorted(-lat1d, -lat_c.max() - 0.05); i1 = np.searchsorted(-lat1d, -lat_c.min() + 0.05) + 1
    j0 = np.searchsorted(lon1d, lon_c.min() - 0.05); j1 = np.searchsorted(lon1d, lon_c.max() + 0.05) + 1
    fi = RegularGridInterpolator((lat1d[i0:i1][::-1], lon1d[j0:j1]), v[i0:i1, j0:j1][::-1], bounds_error=False, fill_value=0)
    LA, LO = np.meshgrid(lat_c, lon_c, indexing='ij'); return fi((LA, LO)).astype(np.float32)


def mrms_npz_hour(ts, lat_c, lon_c, storm=None, d=None):
    """MRMS_SRC1 (22 Dec 2026): the hour ending at ts from LF_MRMS_NPZ_DIR/<STORM>.npz (proto/mrms_stage.py: dynamical.org copy of the NOAA
    MRMS hourly analysis, GaugeCorr_QPE_01H before 2020-10-14), on the model's cell centres as mrms_sample does; None if not staged."""
    d = d or os.environ.get('LF_MRMS_NPZ_DIR'); storm = storm or os.environ.get('STORM', '')
    if not d or not storm: return None
    p_ = os.path.join(d, f'{storm}.npz')
    if not os.path.exists(p_): return None
    from scipy.interpolate import RegularGridInterpolator
    Z = np.load(p_); key = ts.strftime('%Y-%m-%dT%H:%MZ'); T = [str(t) for t in Z['times']]
    if key not in T: return None
    v = Z['mm'][T.index(key)].astype(np.float32)
    if not (v >= 0).any(): return None                                     # hour missing in the copy too
    v[v < 0] = 0; la, lo = Z['lat'], Z['lon']
    if la[0] > la[-1]: la, v = la[::-1], v[::-1]
    fi = RegularGridInterpolator((la, lo), v, bounds_error=False, fill_value=0)
    LA, LO = np.meshgrid(lat_c, lon_c, indexing='ij'); return fi((LA, LO)).astype(np.float32)


def rain_shift():
    """LF_RAIN_SHIFT_M 'dx,dy' (m, EPSG:26986; opt-in for the surrogate training runs, proto/surrogate/scenarios.py): the rain that fell at
    (x - dx, y - dy) is put at (x, y), i.e. the observed or forecast storm is moved by (dx, dy).  Unset or 0,0 (default) -> None: no change."""
    s_ = os.environ.get('LF_RAIN_SHIFT_M', '').strip()
    if not s_: return None
    dx, dy = (float(v) for v in s_.split(','))
    return (dx, dy) if (dx or dy) else None


def surr_pack(path, I, BOX, RES, S, coarsen=5):
    """LF_SURR_SAVE=1 (opt-in): the inputs the flood surrogate needs (proto/surrogate/dataset.py) in one file: model DEM after the
    hydraulic edits, lidar DEM and its 10 m crest, masks, impervious share, curve number, and the hourly observed / forecast rain
    (before losses, after LF_RAIN_SCALE / LF_RAIN_SHIFT_M) as block means of `coarsen` x `coarsen` cells (float16 mm)."""
    R = np.asarray(I['RAIN_OBS'], np.float32); T, ny, nx = R.shape; k = max(1, int(coarsen))
    py_, px_ = (-ny) % k, (-nx) % k
    Rp = np.pad(R, ((0, 0), (0, py_), (0, px_)), mode='edge') if (py_ or px_) else R
    Rc = Rp.reshape(T, (ny + py_) // k, k, (nx + px_) // k, k).mean(axis=(2, 4)).astype(np.float16)
    mask = (I['water'].astype(np.uint8) | (I['chan'].astype(np.uint8) << 1) | (I['carved'].astype(np.uint8) << 2) | (I['sea'].astype(np.uint8) << 3))
    cn = I.get('CN'); env_ = {k_: os.environ[k_] for k_ in sorted(os.environ) if k_.startswith('LF_') and k_ not in ('LF_WORK',)}
    np.savez_compressed(path, z=I['Z'].astype(np.float32), z_raw=I['Z_RAW'].astype(np.float32), z_raw_max10=I['ZMAX10'].astype(np.float32),
                        mask=mask.astype(np.uint8), imp=np.clip(np.round(I['IMP'] * 100), 0, 100).astype(np.uint8),
                        cn=(cn if cn is not None else np.zeros((ny, nx), np.float32)).astype(np.float16), rain=Rc, rain_coarsen=np.int32(k),
                        meta=np.array(json.dumps(dict(box=list(BOX), res_m=RES, shape=[ny, nx], t0=S['t0'], hours=int(S['hours']), rain_src=S.get('rain_src', 'mrms'),
                                                      hrrr_init=S.get('hrrr_init'), mask_bits='1 water (incl. sea), 2 channel, 4 carved (breached), 8 sea / no data',
                                                      env=env_, missing=I.get('missing', []), git_sha=os.environ.get('GIT_SHA', '')[:8]))))
    return dict(path=path, rain_shape=list(Rc.shape), mb=round(os.path.getsize(path) / 1e6, 1))


def storm_cfg(sid):
    """STORMS entry, else the storm catalogue (docs/proto/obs/catalog.json: t0, hours) for the storms added there."""
    if sid in STORMS: return dict(STORMS[sid])
    md = re.match(r'^design(1|2|5|10|25|50|100|200|500)yr24h', sid)     # Atlas 14 design storm (sim/colab/lf_design.py, docs/proto/design/PREREG_DESIGN1.md)
    if md:     # a nominal date only (no observed data is read for it); 24 rain hours then drain-down to HOURS (default 36)
        return dict(t0='2030-07-01T00:00Z', hours=int(os.environ.get('HOURS') or 36), frame_min=30, rain_src='design', design_T=int(md.group(1)),
                    title=f'NOAA Atlas 14 {md.group(1)}-year 24-hour design storm (alternating block)')
    cat = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'proto', 'obs', 'catalog.json')
    cold = os.path.join(os.path.dirname(cat), 'catalog_cold.json')     # cold-season storms (docs/proto/coldseason/PREREG.md)
    opn = os.path.join(os.path.dirname(cat), 'catalog_open.json')      # open event-database storms (proto/events_import.py)
    hst = os.path.join(os.path.dirname(cat), 'catalog_hist.json')      # storms before MRMS, Stage IV rain (docs/proto/depth/PREREG_HWM2010.md)
    for e in json.load(open(cat))['events'] + sum((json.load(open(f))['events'] for f in (cold, opn, hst) if os.path.exists(f)), []):
        if e['id'] == sid:
            if e.get('rain_src'):
                return dict(t0=e['t0'], hours=int(os.environ.get('HOURS') or e['hours']), frame_min=30, rain_src=e['rain_src'], title=e.get('title', sid))
            return dict(t0=e['t0'], hours=int(e['hours']), frame_min=30,
                        title=f"{e.get('date_local', sid)} flash floods, {', '.join((e.get('towns') or [e.get('area', '')])[:3])} (catalogue {sid})")
    if os.environ.get('T0') and os.environ.get('HOURS'):      # auto-archived storms (proto/storm_archive.py): window given by T0 / HOURS
        return dict(t0=os.environ['T0'], hours=int(os.environ['HOURS']), frame_min=30, title=f"Archived storm {sid} (observed MRMS radar rain)")
    raise SystemExit(f'unknown STORM {sid}: not in STORMS nor docs/proto/obs/catalog.json (or set T0 and HOURS)')


def log(*a):
    s = time.strftime('%H:%M:%S ') + ' '.join(str(x) for x in a); print(s, flush=True)
    if LOGP:
        with open(LOGP, 'a') as f: f.write(s + '\n')


# ======================================================================================================================
# writers / readers (pure numpy + scipy; checked by --selftest)
# ======================================================================================================================
def write_asc(path, a, x0, y0, res, fmt='%.3f'):
    """ESRI ASCII grid.  `a` rows run north -> south (same as our .npy grids); (x0, y0) = lower-left corner of the box."""
    a = np.asarray(a, np.float64); ny, nx = a.shape
    with open(path, 'w') as f:
        f.write(f'ncols {nx}\nnrows {ny}\nxllcorner {x0:.3f}\nyllcorner {y0:.3f}\ncellsize {res:.3f}\nNODATA_value {NODATA:.0f}\n')
        np.savetxt(f, np.where(np.isfinite(a), a, NODATA), fmt=fmt, delimiter=' ')


def _rp(p):
    """A solver output path as it is on disk now: the file itself, or its gzip copy (LF_COMPACT compresses snapshots during the run)."""
    return p if os.path.exists(p) or not os.path.exists(p + '.gz') else p + '.gz'


def _rexists(p): return os.path.exists(p) or os.path.exists(p + '.gz')


def _rremove(p):
    for q in (p, p + '.gz'):
        if os.path.exists(q): os.remove(q)


def _sglob(pattern):
    """glob for solver snapshots, compressed or not -> sorted logical names (without .gz)."""
    return sorted({q[:-3] if q.endswith('.gz') else q for q in glob.glob(pattern) + glob.glob(pattern + '.gz')})


class SnapshotCompactor:
    """LF_COMPACT=1: while the solver runs, gzip (level 1) every snapshot file (res-NNNN.wd/.Vx/.Vy/.Qx/.Qy/.elev) the solver has finished
    with, and delete the ASCII.  5-min snapshots of a whole-district run are ~400 GB of ASCII; mostly-dry rasters compress ~20x.  A file is
    finished when two later snapshot numbers exist and it has not changed for 20 s.  Nothing else changes: read_asc and the snapshot globs
    read the .gz copies (values identical)."""
    PAT = re.compile(r'^res-(\d{4,})\.(wd|Vx|Vy|Qx|Qy|elev)$')

    def __init__(self, d, threads=4):
        import threading, concurrent.futures as cf
        self.d = d; self.stop_ = threading.Event(); self.pool = cf.ThreadPoolExecutor(max(1, threads)); self.busy = set(); self.n = 0; self.saved = 0
        self.lock = threading.Lock(); self.t = threading.Thread(target=self.loop, daemon=True); self.t.start()

    def one(self, f):
        import gzip
        p = os.path.join(self.d, f)
        try:
            sz = os.path.getsize(p)
            with open(p, 'rb') as a, gzip.open(p + '.gz.tmp', 'wb', compresslevel=1) as b: shutil.copyfileobj(a, b, 16 << 20)
            os.replace(p + '.gz.tmp', p + '.gz'); os.remove(p)
            with self.lock: self.n += 1; self.saved += sz - os.path.getsize(p + '.gz')
        except Exception as e:
            log('compact failed', f, repr(e)[:120])
            for q in (p + '.gz.tmp',):
                if os.path.exists(q): os.remove(q)
        finally:
            with self.lock: self.busy.discard(f)

    def scan(self, final=False):
        try: names = os.listdir(self.d)
        except FileNotFoundError: return
        M = [(f, int(m.group(1))) for f in names for m in [self.PAT.match(f)] if m]
        if not M: return
        top = max(k for _, k in M); now = time.time()
        for f, k in M:
            if f in self.busy: continue
            if not final and (k > top - 2 or now - os.path.getmtime(os.path.join(self.d, f)) < 20): continue
            with self.lock: self.busy.add(f)
            self.pool.submit(self.one, f)

    def loop(self):
        while not self.stop_.wait(10): self.scan()

    def close(self, final=False):
        """Stop scanning; final=True also compresses what is left (after the solver exited) and waits."""
        self.stop_.set(); self.t.join()
        if final: self.scan(final=True)
        self.pool.shutdown(wait=True)
        log(f'LF_COMPACT: {self.n} snapshot files gzipped, {self.saved / 1e9:.1f} GB of disk saved')


def read_asc(path):
    """-> (array north->south float32 with NODATA as nan, header dict).  Reads a gzip copy when only that exists (LF_COMPACT)."""
    hdr = {}; path = _rp(path)
    if path.endswith('.gz'):
        import gzip
        with gzip.open(path, 'rt') as f: txt = f.read()
    else:
        with open(path) as f:
            txt = f.read()
    pos = 0
    while True:   # header lines (13 Dec 2026: values parsed in C by np.fromstring, ~1.4x faster; identical float32, see selftest)
        e_ = txt.find('\n', pos); line = txt[pos:] if e_ < 0 else txt[pos:e_]
        if not re.match(r'^\s*[A-Za-z_]+\s', line): break
        k, v = line.split()[:2]; hdr[k.lower()] = float(v)
        if e_ < 0: pos = len(txt); break
        pos = e_ + 1
    ny, nx = int(hdr['nrows']), int(hdr['ncols'])
    a = np.fromstring(txt[pos:], dtype=np.float64, sep=' ').astype(np.float32)   # str -> double -> float32, as np.array(str list, float32)
    if a.size != ny * nx: raise ValueError(f'{path}: {a.size} values for {ny}x{nx}')
    a = a.reshape(ny, nx); nd = hdr.get('nodata_value', NODATA)
    a[a == nd] = np.nan
    return a, hdr


def write_rain_nc(path, rain_mm, x0, y0, res, times_h, flip_y=False, flip_x=False):
    """Dynamic rain file in the TUFLOW NetCDF rainfall format that LISFLOOD-FP 8 reads with `dynamicrainfile`.
    rain_mm: (nt, ny, nx) mm in each interval (rows north -> south, like our grids).  With 1-hour intervals mm == mm/h, so the
    depth-vs-rate ambiguity of the format does not matter.  Coordinates are cell centres, x ascending and y descending (north row
    first, as LISFLOOD-FP's DynamicRain indexes it), so the grid's lower-left corner equals the DEM's xllcorner/yllcorner.  flip_y/flip_x exist only to undo an orientation the probe run detects."""
    # LISFLOOD-FP's reader (lisflood2/file_tool.cpp, read_file_netCDF_start) uses the *variable* id of "time" as a dimension id and the
    # *dimension* ids of x/y as variable ids, so variable ids must equal dimension ids: define time, y, x as dims AND as the first three
    # variables in that order.  scipy.io.netcdf_file reorders variables (record variables last), which breaks this; netCDF4 keeps the order.
    import netCDF4
    r = np.asarray(rain_mm, np.float32); nt, ny, nx = r.shape
    # y is written DESCENDING (first row = north) with rows north -> south.  LISFLOOD-FP's DynamicRain takes dy = ys[0] - ys[1] and
    # tly = ys[0] + dy/2; with ascending y, dy < 0, every DEM row j reads file row ny - j (one row off) and the north row reads past the
    # end of the buffer (garbage rain, the north-edge water source found 21 Oct 2026).  Descending y gives dy > 0, tly = top, row j -> j.
    if flip_y: r = r[:, ::-1, :]
    if flip_x: r = r[:, :, ::-1]
    f = netCDF4.Dataset(path, 'w', format='NETCDF3_64BIT_OFFSET')
    f.title = 'Gridded Rainfall'; f.source = 'mass-flood-watch w9_lisflood.py (MRMS QPE 01H Pass2)'
    f.comment = 'Contains time-varying gridded rainfall (mm per interval) for LISFLOOD-FP dynamicrainfile'
    f.createDimension('time', nt); f.createDimension('y', ny); f.createDimension('x', nx)
    t = f.createVariable('time', 'f8', ('time',)); t.standard_name = 'time'; t.long_name = 'time'; t.units = 'hours'; t.axis = 'T'
    y = f.createVariable('y', 'f8', ('y',)); y.standard_name = 'projection_y_coordinate'; y.long_name = 'y-coordinate in cartesian system'; y.units = 'm'; y.axis = 'Y'
    x = f.createVariable('x', 'f8', ('x',)); x.standard_name = 'projection_x_coordinate'; x.long_name = 'x-coordinate in cartesian system'; x.units = 'm'; x.axis = 'X'
    # CDF-2 (64-bit offset) allows a fixed-size variable of 4 GiB or more only as the LAST variable (sub-metre grids, e.g. 0.5 m over
    # ~3.8 x 2.8 km x 37 records = 6.3 GB, failed with "Operation not allowed in define mode"). Only then is the total defined first;
    # smaller files keep the old order byte for byte. Readers look both variables up by name; time/y/x stay ids 0-2.
    big = nt * ny * nx * 4 >= 2**32 - 4
    if big: tot = f.createVariable('total_rainfall_depth', 'f4', ('y', 'x'), fill_value=np.float32(-999.0))
    v = f.createVariable('rainfall_depth', 'f4', ('time', 'y', 'x'), fill_value=np.float32(-999.0)); v.units = 'mm'
    if not big: tot = f.createVariable('total_rainfall_depth', 'f4', ('y', 'x'), fill_value=np.float32(-999.0))
    y[:] = y0 + (ny - np.arange(ny) - 0.5) * res; x[:] = x0 + (np.arange(nx) + 0.5) * res
    t[:] = np.asarray(times_h, np.float64); v[:] = r; tot[:] = r.sum(axis=0)
    f.close()


def rain_records(rain_hourly, convention='forward'):
    """Hourly MRMS grids (hour h covers sim time [h, h+1) h) -> (records, times_h) for the rain file.
    forward  : LISFLOOD-FP holds a record from its time stamp until the next one   -> stamp at the interval start
    backward : a record covers the interval ending at its stamp                    -> stamp at the interval end
    linear   : records are interpolated linearly                                   -> stamp at interval centres
    A closing zero record ends the rain."""
    H = len(rain_hourly); z = np.zeros_like(rain_hourly[0])
    if convention == 'forward':
        return np.stack(list(rain_hourly) + [z]), np.arange(H + 1, dtype=float)
    if convention == 'backward':
        return np.stack([z] + list(rain_hourly)), np.arange(H + 1, dtype=float)
    if convention == 'linear':
        return np.stack([z] + list(rain_hourly) + [z]), np.r_[0.0, np.arange(H) + 0.5, float(H)]
    raise ValueError(convention)


def write_bci(path, x0, y0, x1, y1):
    """FREE (normal-depth outflow) on all four edges: the open boundary of w4 (edge cells drain out)."""
    with open(path, 'w') as f:
        f.write(f'N {x0:.1f} {x1:.1f} FREE\nS {x0:.1f} {x1:.1f} FREE\nW {y0:.1f} {y1:.1f} FREE\nE {y0:.1f} {y1:.1f} FREE\n')


def write_par(path, resroot, sim_time, saveint=1800, massint=300, cuda=False, dem='dem.asc', manning=None, rain=None,
              bci=None, start=None, dirroot='results', initial_tstep=10.0, infiltration=None, extra=None):
    """LISFLOOD-FP parameter file for the local-inertial ('acceleration') solver; `cuda` selects the GPU version (8.1+)."""
    L = [f'DEMfile {dem}', f'resroot {resroot}', f'dirroot {dirroot}', f'sim_time {int(sim_time)}', f'initial_tstep {initial_tstep:g}',
         f'massint {int(massint)}', f'saveint {int(saveint)}', 'fpfric 0.08', 'acceleration']
    if cuda: L.append('cuda')
    if manning: L.append(f'manningfile {manning}')
    if rain: L.append(f'dynamicrainfile {rain}')
    if bci: L.append(f'bcifile {bci}')
    if start: L.append(f'startfile {start}')
    if infiltration: L.append(f'infiltration {infiltration:.3e}')
    if extra: L += list(extra)     # m/s on wet floodplain cells (infevap.cpp FPInfiltration)
    with open(path, 'w') as f: f.write('\n'.join(L) + '\n')
    return L


# Floodplain Manning n by NLCD class for the undeveloped classes (Chow 1959 table 5-6 flood plains; Arcement & Schneider 1989 USGS WSP 2339):
# pasture / short grass 0.035, cultivated 0.04, scattered brush 0.05-0.07, heavy stand of timber 0.10-0.12 (0.12-0.16 with flow into the
# branches), wooded swamp ~0.12, emergent marsh 0.07-0.10.  Forest and woody wetland take LF_N_FOREST.  Developed classes keep the paved rule.
NLCD_N = {31: 0.03, 52: 0.07, 71: 0.035, 81: 0.035, 82: 0.04, 95: 0.08}
NLCD_FOREST = (41, 42, 43, 90)


def cn_S_ia(CN, ia=None):
    """Retention S and initial abstraction Ia (mm) for curve number CN.  LF_CN_IA 0.2 (default, TR-55) or 0.05 (opt-in, VOL1:
    Hawkins et al. 2002, S0.05 = 1.33 S0.2^1.15 in inches, Ia = 0.05 S0.05; docs/proto/vol/PREREG_VOL1.md)."""
    ia = os.environ.get('LF_CN_IA', '0.2') if ia is None else ia
    S_ = 25400.0 / np.maximum(CN, 1.0) - 254.0
    if str(ia) in ('0.2', '0.20'): return S_, 0.2 * S_
    if str(ia) != '0.05': raise SystemExit(f'LF_CN_IA must be 0.2 or 0.05, not {ia!r}')
    S5 = 1.33 * (S_ / 25.4) ** 1.15 * 25.4
    return S5, 0.05 * S5


def cn_excess(P, CN, ia=None):
    """TR-55 cumulative runoff Q(P) (mm) for cumulative rain P (mm) and curve number CN (Ia = 0.2 S unless LF_CN_IA=0.05)."""
    S_, Ia = cn_S_ia(CN, ia)
    return np.where(P > Ia, (P - Ia) ** 2 / np.maximum(P - Ia + S_, 1e-6), 0.0)


def dcia_fraction(imp, mode='sutherland'):
    """Directly connected impervious area (share of the cell) from total impervious share `imp` (0-1).
    'sutherland' = Sutherland (1995) 'average' connection, DCIA% = 0.1 TIA%^1.5 (TIA >= 1 %), the relation in EPA SWMM /
    Lee & Heaney (2003) guidance; 'sutherland_high' = highly connected 0.4 TIA%^1.2; a number (e.g. '1' or '0.7') = that
    fixed fraction of TIA (1 = every paved square metre drains straight to the street / pipe)."""
    tia = np.clip(np.asarray(imp, np.float64), 0, 1) * 100
    if mode == 'sutherland': d = np.where(tia >= 1, 0.1 * tia ** 1.5, 0.0)
    elif mode == 'sutherland_high': d = np.where(tia >= 1, 0.4 * tia ** 1.2, 0.0)
    else: d = float(mode) * tia
    return (np.minimum(d, tia) / 100).astype(np.float32)


def cn_dcia_excess(RAIN, imp, cnp, water=None, scale=1.0, amc='II', ia_imp=2.0, mode='sutherland'):
    """LF_LOSS=cn_dcia: hourly rain excess (mm) per cell, cumulative per event like LF_LOSS=cn.
    Cell = DCIA + unconnected impervious (UIA) + pervious. DCIA sheds cumulative rain minus a depression storage `ia_imp` mm.
    UIA sheds the same depth onto the pervious part (run-on, spread evenly), which then loses water by TR-55 CN on the
    pervious CN only (AMC, then x `scale`, clipped 30-98). Cell excess = DCIA * Q_imp + pervious share * Q_perv; water cells = rain."""
    RAIN = np.asarray(RAIN, np.float64); P = np.cumsum(RAIN, axis=0)
    cnp = np.asarray(cnp, np.float64)
    if amc == 'III': cnp = 23.0 * cnp / (10.0 + 0.13 * cnp)
    cnp = np.clip(cnp * scale, 30, 98)
    tia = np.clip(np.asarray(imp, np.float64), 0, 1); dc = dcia_fraction(tia, mode).astype(np.float64)
    ua = tia - dc; pv = 1.0 - tia
    Qi = np.maximum(P - ia_imp, 0.0)
    runon = np.where(pv > 1e-6, ua / np.maximum(pv, 1e-6), 0.0)
    Qp = cn_excess(P + runon * Qi, cnp)
    Q = dc * Qi + pv * Qp + np.where(pv > 1e-6, 0.0, ua * Qi)       # fully paved cell: unconnected part has nowhere to go -> runs off
    if water is not None: Q = np.where(water, P, Q)
    return np.diff(np.concatenate([np.zeros_like(Q[:1]), Q]), axis=0).astype(np.float32), dict(dcia_mean=float(dc.mean()), tia_mean=float(tia.mean()), cnp_mean=float(cnp.mean()))


def rain_minus_infil(RAIN, mmh):
    """LF_INFIL_MODE=rain: the constant infiltration LF_INFIL_MMH taken out of the hourly rain excess before the solver,
    max(R - mmh, 0) per cell and hour (a phi-index), so the CPU and the CUDA acceleration solvers get the same water.  The CPU
    solver's own 'infiltration' (infevap.cpp FPInfiltration) instead drains every cell deeper than 1 mm at that rate for the
    whole run, ponds and rivers included, and the CUDA acceleration solver (cuda/acc/cuda_acc_simulate.cu) has no infiltration
    call at all (docs/proto/parity/PARITY.md).  Returns (rain, stats)."""
    R = np.asarray(RAIN, np.float32); out = np.maximum(R - np.float32(mmh), 0).astype(np.float32)
    tin, tout = float(R.sum()), float(out.sum())
    return out, dict(excess_in_mean_mm=round(tin / max(R[0].size, 1), 2), excess_out_mean_mm=round(tout / max(R[0].size, 1), 2),
                     kept_share=round(tout / tin, 3) if tin > 0 else None)


def urban_drain(RAIN, mmh, dev):
    """LF_URBAN_DRAIN_MMH: a uniform drain-off rate (mm/h) taken out of the hourly rain excess in built-up cells only (dev: impervious
    share >= LF_URBAN_IMP_MIN, water and channel cells excluded), after the constant soak-in. The Environment Agency surface-water map's
    default loss in urban areas (18 mm/h; 12 mm/h national default) stands for the storm-drain network where no pipe map exists.
    Returns (rain, stats)."""
    R = np.asarray(RAIN, np.float32); d = np.asarray(dev, bool)
    out = np.where(d[None, :, :], np.maximum(R - np.float32(mmh), 0), R).astype(np.float32)
    nd = max(int(d.sum()), 1)
    return out, dict(mmh=float(mmh), dev_share=round(float(d.mean()), 4), dev_in_mean_mm=round(float(R[:, d].sum()) / nd, 2),
                     dev_out_mean_mm=round(float(out[:, d].sum()) / nd, 2))


def manning_map(water, chan, imp, lc=None):
    """w4 rule (PHYS 2): channels and open water LF_N_CHAN (0.035), dense urban (>30 % paved) 0.10, everything else LF_N_FP (0.08).
    lc (NLCD class grid, LF_N_LANDCOVER=1): undeveloped land takes the NLCD_N table / LF_N_FOREST (0.12) instead of LF_N_FP."""
    nch = float(os.environ.get('LF_N_CHAN', '0.035')); nfp = float(os.environ.get('LF_N_FP', '0.08'))
    other = np.full(water.shape, nfp, np.float32)
    if lc is not None:
        for cls, v in NLCD_N.items(): other[lc == cls] = v
        other[np.isin(lc, NLCD_FOREST)] = float(os.environ.get('LF_N_FOREST', '0.12'))
    return np.where(water | chan, nch, np.where(imp > 0.3, 0.10, other)).astype(np.float32)


def nlcd_landcover(BOX, RES, ny, nx):
    """NLCD 2021 land cover classes on the run grid from the MRLC WCS (nearest-neighbour resample to RES); None if unavailable."""
    import io, requests
    x0, y0, x1, y1 = BOX
    for cov in ('mrlc_download:NLCD_2021_Land_Cover_L48', 'NLCD_2021_Land_Cover_L48', 'mrlc_download:NLCD_2019_Land_Cover_L48'):
        u = ('https://www.mrlc.gov/geoserver/mrlc_download/wcs?service=WCS&version=1.0.0&request=GetCoverage&coverage=' + cov +
             f'&CRS=EPSG:26986&BBOX={x0},{y0},{x1},{y1}&WIDTH={nx}&HEIGHT={ny}&FORMAT=GeoTIFF')
        for k in range(3):
            try:
                r = requests.get(u, timeout=240)
                if r.status_code == 200 and r.content[:2] in (b'II', b'MM'):
                    try:
                        import tifffile; a = tifffile.imread(io.BytesIO(r.content))
                    except ImportError:
                        from PIL import Image; a = np.asarray(Image.open(io.BytesIO(r.content)))
                    a = a[..., 0] if a.ndim == 3 else a
                    if a.shape == (ny, nx): return a.astype(np.uint8), cov
                    log('land cover: unexpected shape', a.shape, cov); break
                log('land cover: bad response', cov, r.status_code, r.content[:120])
                break
            except Exception as e:
                log('land cover retry', k, cov, repr(e)[:100]); time.sleep(5 + 10 * k)
    return None, None


def analyse_probe(hA, hB, expect_A=0.072, expect_B_forward=0.036):
    """Decide the rain-file conventions from the two probe runs on an 8x8 flat closed box (north-up arrays).
    A: 36 mm/h on the NW quadrant for the whole 2 h  -> which quadrant got water (orientation) and how much (units).
    B: 36 mm in the first record only, then zeros    -> forward (0.036 m), linear (~0.018) or backward (0)."""
    n = hA.shape[0] // 2
    q = {'NW': np.nanmean(hA[:n, :n]), 'NE': np.nanmean(hA[:n, n:]), 'SW': np.nanmean(hA[n:, :n]), 'SE': np.nanmean(hA[n:, n:])}
    wet = max(q, key=q.get)
    flip_y, flip_x = wet[0] == 'S', wet[1] == 'E'
    # water spreads across the flat box, so judge units by the volume (sum of the four quadrant means vs 0.072 m on one quadrant), not by NW alone
    vol = float(sum(q.values()))
    scale = vol / expect_A if vol > 0 else float('nan')
    if np.isfinite(scale) and abs(scale - 1) < 0.25: scale = 1.0
    b = float(np.nanmean(hB)) / max(scale, 1e-12) if np.isfinite(scale) else float('nan')
    r = b / expect_B_forward if np.isfinite(b) else float('nan')
    conv = 'forward' if r > 0.75 else ('linear' if r > 0.25 else 'backward')
    return dict(quadrants={k: round(float(v), 5) for k, v in q.items()}, flip_y=bool(flip_y), flip_x=bool(flip_x), scale=round(scale, 4),
                probe_B_ratio=round(r, 3), convention=conv)


# ======================================================================================================================
# LISFLOOD-FP: download + build
# ======================================================================================================================
def sh(cmd, cwd=None, check=True, timeout=None):
    log('$', cmd if isinstance(cmd, str) else ' '.join(cmd))
    p = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), capture_output=True, text=True, timeout=timeout)
    out = (p.stdout or '') + (p.stderr or '')
    if p.returncode != 0:
        log(out[-3000:])
        if check: raise RuntimeError(f'command failed ({p.returncode})')
    return p.returncode, out


def zenodo_files(rec):
    import requests
    j = requests.get(f'https://zenodo.org/api/records/{rec}', timeout=60).json()
    ver = j.get('metadata', {}).get('version') or j.get('metadata', {}).get('title', '')
    out = []
    for f in j.get('files', []):
        key = f.get('key') or f.get('filename'); link = (f.get('links') or {}).get('self') or f'https://zenodo.org/records/{rec}/files/{key}?download=1'
        out.append((key, link, f.get('size', 0), f.get('checksum', '')))
    return ver, out


def get_lisflood():
    """-> (path to the zip, version string, source url).  Cached under /content/lisflood."""
    import requests
    os.makedirs(WORK, exist_ok=True)
    recs = [os.environ['LF_ZENODO']] if os.environ.get('LF_ZENODO') else ZENODO_RECORDS
    def cached():                     # a zip saved by an earlier run (forecast.yml caches $LF_WORK/*.zip + .meta.json): no Zenodo call at all
        import glob, hashlib
        for m in sorted(glob.glob(f'{WORK}/*.zip.meta.json')):
            try:
                M = json.load(open(m)); dst = m[:-len('.meta.json')]
                if M.get('rec') in recs and os.path.exists(dst) and (not M.get('md5') or hashlib.md5(open(dst, 'rb').read()).hexdigest() == M['md5']):
                    log(f"LISFLOOD-FP {M.get('ver')} from the cache ({os.path.basename(dst)}, zenodo {M['rec']})"); return dst, str(M.get('ver')), f"https://doi.org/10.5281/zenodo.{M['rec']}"
            except Exception as e: log('cached LISFLOOD zip unusable:', repr(e)[:120])
        return None
    c = cached()
    if c: return c
    for k, rec in enumerate([r for _ in range(4) for r in recs]):     # Zenodo rate-limits parallel CI jobs (HTML 429 -> JSONDecodeError): 4 rounds, backoff
        if k and k % len(recs) == 0: time.sleep(30 * (k // len(recs)) + 30 * np.random.rand())
        try:
            ver, files = zenodo_files(rec)
            zips = [f for f in files if f[0].lower().endswith('.zip')]
            if not zips: log(f'zenodo {rec}: no zip in {[f[0] for f in files]}'); continue
            key, link, size, ck = zips[0]; dst = f'{WORK}/{key}'
            if not (os.path.exists(dst) and (not size or os.path.getsize(dst) == size)):
                log(f'downloading LISFLOOD-FP {ver} from zenodo {rec}: {key} ({size / 1e6:.0f} MB)')
                with requests.get(link, stream=True, timeout=600) as r:
                    r.raise_for_status()
                    with open(dst + '.part', 'wb') as f:
                        for chunk in r.iter_content(1 << 22): f.write(chunk)
                os.replace(dst + '.part', dst)
            if ck.startswith('md5:'):
                import hashlib; h = hashlib.md5(open(dst, 'rb').read()).hexdigest()
                if h != ck[4:]: raise RuntimeError(f'md5 mismatch {h} != {ck}')
            json.dump(dict(rec=rec, ver=str(ver), md5=ck[4:] if ck.startswith('md5:') else None), open(dst + '.meta.json', 'w'))
            return dst, str(ver), f'https://doi.org/10.5281/zenodo.{rec}'
        except Exception as e:
            log(f'zenodo {rec} failed:', repr(e)[:200])
    raise SystemExit('could not download LISFLOOD-FP from Zenodo')


def extract_all(zpath, dst, depth=0):
    """Unzip, and unzip any zip inside (the 8.2 archive bundles source + test cases), at most 2 levels down."""
    with zipfile.ZipFile(zpath) as z:
        for m in z.namelist():                         # no absolute paths / parent escapes
            if m.startswith('/') or '..' in m.split('/'): raise RuntimeError(f'unsafe member {m}')
        z.extractall(dst)
    if depth < 2:
        try: find_source(dst); return                   # source tree already visible
        except SystemExit: pass
        for inner in glob.glob(f'{dst}/**/*.zip', recursive=True):
            if os.path.getsize(inner) < 400e6 and not os.path.isdir(inner[:-4]):
                extract_all(inner, inner[:-4], depth + 1)


def find_source(root):
    cands = []
    for p in glob.glob(f'{root}/**/CMakeLists.txt', recursive=True):
        try: txt = open(p, errors='ignore').read()
        except Exception: continue
        if re.search(r'project\s*\(\s*[^)]*lisflood', txt, re.I) or re.search(r'add_executable\s*\(\s*lisflood', txt, re.I):
            cands.append((p.count('/'), os.path.dirname(p)))
    if not cands: raise SystemExit('no LISFLOOD-FP CMakeLists.txt found in the archive')
    return sorted(cands)[0][1]


def patch_source(src):
    """Source fixes for newer toolchains (idempotent).  cuda/adaptive/utilities/cuda_utils.cuh declares `cudaError_t sync();`, which
    clashes with glibc's `void sync(void)` from <unistd.h> on Ubuntu 24.04 ("cannot overload functions distinguished by return type
    alone", seen on WPI Turing, 22 Oct 2026): rename the CUDA helper to lfp_cuda_sync in the cuda/ tree."""
    n = 0
    for p in glob.glob(f'{src}/cuda/**/*', recursive=True):
        if not p.endswith(('.cu', '.cuh', '.h', '.hpp', '.cpp')) or not os.path.isfile(p): continue
        t = open(p, errors='replace').read()
        if '/cuda/adaptive/' in p.replace(os.sep, '/'):          # only the global helper in cuda/adaptive clashes with ::sync
            t2 = re.sub(r'(?<![\w:.>])sync\s*\(', 'lfp_cuda_sync(', t)
        else:                                                    # lis::cuda::sync elsewhere is namespaced and fine (undo an older wider patch)
            t2 = t.replace('lfp_cuda_sync(', 'sync(')
        if t2 != t: open(p, 'w').write(t2); n += 1
    if n: log(f'patched sync() -> lfp_cuda_sync() in {n} CUDA source files')
    patch_drain_sink(src)
    if os.environ.get('LF_PATCH_SINK_COUNT', '0') == '1': patch_sink_count(src)
    if os.environ.get('LF_PATCH_NEGH_COUNT', '0') == '1': patch_negh_count(src)


# Storm-drain sink (sim/colab/lf_drains.py, LF_DRAINS / LF_DRAIN_DESIGN).  LISFLOOD-FP 8.2 reads 'infilfile' (ESRI ascii, mm/h) into
# Arrptr->dist_infiltration (input.cpp LoadDistInfil, converted to m/s), but only the sub-grid solver (lisflood2/sgm_fast.cpp) uses it;
# the CPU acceleration solver (iterateq.cpp -> infevap.cpp FPInfiltration) applies the scalar 'infiltration' rate only, and the CUDA
# acceleration solver (cuda/acc/cuda_acc_simulate.cu) has no infiltration at all.  Patch 1 (always applied; inert unless the .par
# names an infilfile): FPInfiltration removes InfilRate + dist_infiltration[cell] per second from wet cells, never below zero, and
# books it in InfilTotalLoss (so the .mass file balances).  Patch 2 (CUDA, opt-in LF_PATCH_CUDA_SINK=1, compiled but not run-tested
# here): the same sink as a kernel after the rain update; the GPU mass file does not book it (it shows up as volume error).
DRAIN_MARK = 'mfw-drains'
CPU_SINK_OLD = 'cell_inf = Parptr->InfilRate * Solverptr->Tstep; //rate for depth, not area'
CPU_SINK_NEW = ('cell_inf = (Parptr->InfilRate + (Arrptr->dist_infiltration != NULL ? Arrptr->dist_infiltration[i+j*Parptr->xsz] : C(0.0)))'
                ' * Solverptr->Tstep; //rate for depth, not area  /* mfw-drains: + per-cell infilfile sink (m/s) */')
CUDA_KERNEL = '''
// mfw-drains (mass-flood-watch patch): per-cell sink from 'infilfile' (m/s after conversion), H -= rate*dt on wet cells, never below 0
__global__ void mfw_drain_sink_ACC(NUMERIC_TYPE* DEM, NUMERIC_TYPE* H, NUMERIC_TYPE* sink)
{
	int global_i = blockIdx.x*blockDim.x + threadIdx.x;
	int global_j = blockIdx.y*blockDim.y + threadIdx.y;
	for (int j=global_j; j<lis::cuda::geometry.ysz; j+=blockDim.y*gridDim.y)
	{
		for (int i=global_i; i<lis::cuda::geometry.xsz; i+=blockDim.x*gridDim.x)
		{
			int p = j*lis::cuda::geometry.xsz + i;
			if (FABS(DEM[p] - lis::cuda::solver_params.nodata_elevation) < C(1e-6)) continue;
			NUMERIC_TYPE r = sink[p];
			if (r > C(0.0) && H[p] > C(0.0)) { NUMERIC_TYPE h = H[p] - r * lis::cuda::dt; H[p] = h > C(0.0) ? h : C(0.0); }
		}
	}
}

void lis::cuda::acc::Simulation::run'''
CUDA_LOAD_ANCHOR = '\tBoundCs boundCs;\n\tload_boundaries(filenames, states, pars, boundCs, verbose);'
CUDA_LOAD = '''\tNUMERIC_TYPE* d_mfw_sink = nullptr;   // mfw-drains: per-cell sink raster (infilfile, mm/h -> m/s)
\tif (strlen(filenames.infilfilename) > 0)
\t{
\t\tNUMERIC_TYPE* mfw_sink = lis::GhostRaster::allocate_H(geometry);
\t\tinitialise_manning(mfw_sink, filenames.infilfilename, geometry, pitch, offset, verbose);   // generic ascii grid reader, same grid as the DEM
\t\tfor (int k = 0; k < lis::GhostRaster::elements_H(geometry); k++) mfw_sink[k] = mfw_sink[k] > C(0.0) ? mfw_sink[k] / C(3600000.0) : C(0.0);
\t\td_mfw_sink = lis::cuda::GhostRaster::allocate_device_H(geometry);
\t\tGhostRaster::copy_H(d_mfw_sink, mfw_sink, geometry);
\t\tif (verbose) printf("mfw-drains: per-cell sink from %s\\n", filenames.infilfilename);
\t}

'''
CUDA_STEP_ANCHOR = '\t\tstats_collector.zero_instantaneous_mass(); \n\n\t\tdynamic_dt.update_dt_ACC(); '
CUDA_STEP = '\t\tif (d_mfw_sink != nullptr) mfw_drain_sink_ACC << <grid_size, CUDA_BLOCK_SIZE >> > (d_DEM, d_U.H, d_mfw_sink);   // mfw-drains\n\n'


# Sink volume counter (opt-in LF_PATCH_SINK_COUNT=1, build_sinkcount.slurm only; production builds never set it).  PREREG Amendment 2 step 3
# needs the water the inlet sink removed on both solvers; the CUDA .mass file books neither rain nor the sink (cuda/stats.cpp writes 0), so
# both builds write it themselves to mfw_sink.txt in the run folder at every mass interval: CPU = InfilTotalLoss (all sink when the solver
# infiltration is off, LF_PARITY=1), CUDA = an atomic sum in the sink kernel.  The kernel then also skips cells at or below DepthThresh,
# as CPU FPInfiltration does.  Output-neutral otherwise (writes a file, no change to the water).
COUNT_MARK = 'mfw-sinkcount'
COUNT_CUDA = [
    ('NUMERIC_TYPE* H, NUMERIC_TYPE* sink)\n{', 'NUMERIC_TYPE* H, NUMERIC_TYPE* sink, double* removed)   // mfw-sinkcount\n{'),
    ('if (r > C(0.0) && H[p] > C(0.0)) { NUMERIC_TYPE h = H[p] - r * lis::cuda::dt; H[p] = h > C(0.0) ? h : C(0.0); }',
     'if (r > C(0.0) && H[p] > lis::cuda::solver_params.DepthThresh) { NUMERIC_TYPE d = r * lis::cuda::dt; if (d > H[p]) d = H[p]; H[p] -= d; '
     'if (removed != nullptr) atomicAdd(removed, (double)d); }'),
    ('\tNUMERIC_TYPE* d_mfw_sink = nullptr;   // mfw-drains: per-cell sink raster (infilfile, mm/h -> m/s)\n',
     '\tNUMERIC_TYPE* d_mfw_sink = nullptr;   // mfw-drains: per-cell sink raster (infilfile, mm/h -> m/s)\n'
     '\tdouble* d_mfw_removed = nullptr; FILE* mfw_fp = nullptr; double mfw_removed_h = 0.0;   // mfw-sinkcount\n'),
    ('\t\tGhostRaster::copy_H(d_mfw_sink, mfw_sink, geometry);\n',
     '\t\tGhostRaster::copy_H(d_mfw_sink, mfw_sink, geometry);\n'
     '\t\tcudaMalloc((void**)&d_mfw_removed, sizeof(double)); cudaMemset(d_mfw_removed, 0, sizeof(double));   // mfw-sinkcount\n'
     '\t\tmfw_fp = fopen("mfw_sink.txt", "w"); if (mfw_fp) fprintf(mfw_fp, "time removed_m3 solver=cuda\\n");\n'),
    ('(d_DEM, d_U.H, d_mfw_sink);', '(d_DEM, d_U.H, d_mfw_sink, d_mfw_removed);'),
    ('\t\t\tstats.write(Stats_Entry);\n',
     '\t\t\tstats.write(Stats_Entry);\n'
     '\t\t\tif (d_mfw_removed != nullptr && mfw_fp != nullptr) { cudaMemcpy(&mfw_removed_h, d_mfw_removed, sizeof(double), cudaMemcpyDeviceToHost); '
     'fprintf(mfw_fp, "%.3f %.6f\\n", (double)solver.t, mfw_removed_h * (double)geometry.dx * (double)geometry.dy); fflush(mfw_fp); }   // mfw-sinkcount\n'),
]
COUNT_CPU = ('\t\t\tParptr->InfilLoss = Parptr->InfilTotalLoss;\n',
             '\t\t\t{ static FILE* mfw_fp = NULL;   /* mfw-sinkcount */\n'
             '\t\t\t  if (Arrptr->dist_infiltration != NULL) { if (!mfw_fp) { mfw_fp = fopen("mfw_sink.txt", "w"); if (mfw_fp) fprintf(mfw_fp, "time removed_m3 solver=cpu infilrate=%g\\n", (double)Parptr->InfilRate); }\n'
             '\t\t\t    if (mfw_fp) { fprintf(mfw_fp, "%.3f %.6f\\n", (double)Solverptr->t, (double)Parptr->InfilTotalLoss); fflush(mfw_fp); } } }\n'
             '\t\t\tParptr->InfilLoss = Parptr->InfilTotalLoss;\n')


def patch_sink_count(src):
    """LF_PATCH_SINK_COUNT=1 (after patch_drain_sink): the counter above in iterateq.cpp (CPU) and, if the CUDA sink patch is present, in
    cuda_acc_simulate.cu.  Returns {'cpu': bool, 'cuda': bool} = counter present.  Refuses a partial CUDA patch (all anchors or none)."""
    out = dict(cpu=False, cuda=False)
    def rd(p):
        raw = open(p, newline='', errors='replace').read(); return raw.replace('\r\n', '\n'), '\r\n' in raw
    def wr(p, t, crlf): open(p, 'w', newline='').write(t.replace('\n', '\r\n') if crlf else t)
    p = f'{src}/iterateq.cpp'
    if os.path.exists(p):
        t, crlf = rd(p)
        if COUNT_MARK not in t and t.count(COUNT_CPU[0]) == 1: t = t.replace(COUNT_CPU[0], COUNT_CPU[1], 1); wr(p, t, crlf); log('patched iterateq.cpp: sink volume counter (mfw-sinkcount)')
        out['cpu'] = COUNT_MARK in t
    p = f'{src}/cuda/acc/cuda_acc_simulate.cu'
    if os.path.exists(p):
        t, crlf = rd(p)
        if COUNT_MARK not in t and DRAIN_MARK in t:
            if all(t.count(a) == 1 for a, _ in COUNT_CUDA):
                for a, b in COUNT_CUDA: t = t.replace(a, b, 1)
                wr(p, t, crlf); log('patched cuda_acc_simulate.cu: sink volume counter (mfw-sinkcount)')
            else: log('sink counter: CUDA anchors missing, not patched:', [a[:40] for a, _ in COUNT_CUDA if t.count(a) != 1])
        out['cuda'] = COUNT_MARK in t
    return out


# CPU fault diagnostic (docs/proto/finegrid/CPU_FAULT_DIAG.md, next step of 12 Dec 2026): UpdateH in iterateq.cpp sets negative depths to
# zero without booking the water it adds.  LF_PATCH_NEGH_COUNT=1 (own build folder only) sums that volume (-h * dA at each reset) and writes
# the running total to mfw_negh.txt at every mass interval.  Diagnostic only; never in a production build.
NEGH_MARK = 'mfw-neghcount'
NEGH_DECL = '/* mfw-neghcount */ static double mfw_negh_m = 0.0;\n'
NEGH_RESET = ('\t\t\t\t\t(*hptr) += dV / Parptr->dA;\n\t\t\t\t\tif (*hptr<C(0.0)) *hptr = C(0.0);\n',
              '\t\t\t\t\t(*hptr) += dV / Parptr->dA;\n\t\t\t\t\tif (*hptr<C(0.0)) {\n#pragma omp atomic\n\t\t\t\t\t\tmfw_negh_m -= (double)(*hptr);   /* mfw-neghcount */\n'
              '\t\t\t\t\t\t*hptr = C(0.0); }\n')
NEGH_WRITE = ('\t\t\tParptr->InfilLoss = Parptr->InfilTotalLoss;\n',
              '\t\t\tParptr->InfilLoss = Parptr->InfilTotalLoss;\n'
              '\t\t\t{ static FILE* mfw_nf = NULL;   /* mfw-neghcount */\n'
              '\t\t\t  if (!mfw_nf) { mfw_nf = fopen("mfw_negh.txt", "w"); if (mfw_nf) fprintf(mfw_nf, "time reset_added_m3\\n"); }\n'
              '\t\t\t  if (mfw_nf) { fprintf(mfw_nf, "%.3f %.6f\\n", (double)Solverptr->t, mfw_negh_m * (double)Parptr->dA); fflush(mfw_nf); } }\n')


def patch_negh_count(src):
    """LF_PATCH_NEGH_COUNT=1: the reset counter above in iterateq.cpp (CPU only).  Returns True when present; all anchors or none."""
    p = f'{src}/iterateq.cpp'
    if not os.path.exists(p): return False
    raw = open(p, newline='', errors='replace').read(); crlf = '\r\n' in raw; t = raw.replace('\r\n', '\n')
    if NEGH_MARK not in t:
        if t.count(NEGH_RESET[0]) != 1 or t.count(NEGH_WRITE[0]) != 1:
            log('negh counter: anchors missing, not patched', t.count(NEGH_RESET[0]), t.count(NEGH_WRITE[0])); return False
        t = NEGH_DECL + t.replace(NEGH_RESET[0], NEGH_RESET[1], 1).replace(NEGH_WRITE[0], NEGH_WRITE[1], 1)
        open(p, 'w', newline='').write(t.replace('\n', '\r\n') if crlf else t); log('patched iterateq.cpp: negative-depth reset counter (mfw-neghcount)')
    return NEGH_MARK in t

def patch_drain_sink(src, cuda=None):
    """Idempotent source patch for the storm-drain sink (see the comment above).  Returns {'cpu': bool, 'cuda': bool} = patch present."""
    cuda = os.environ.get('LF_PATCH_CUDA_SINK', '0') == '1' if cuda is None else cuda; out = dict(cpu=False, cuda=False)
    def rd(p):        # keep the file's own line endings (the 8.2 sources are CRLF): patch on '\n' text, write back as found
        raw = open(p, newline='', errors='replace').read(); return raw.replace('\r\n', '\n'), '\r\n' in raw
    def wr(p, t, crlf): open(p, 'w', newline='').write(t.replace('\n', '\r\n') if crlf else t)
    p = f'{src}/infevap.cpp'
    if os.path.exists(p):
        t, crlf = rd(p)
        if DRAIN_MARK not in t and CPU_SINK_OLD in t: t = t.replace(CPU_SINK_OLD, CPU_SINK_NEW, 1); wr(p, t, crlf); log('patched infevap.cpp FPInfiltration: + per-cell infilfile sink (mfw-drains)')
        out['cpu'] = DRAIN_MARK in t
    p = f'{src}/cuda/acc/cuda_acc_simulate.cu'
    if cuda and os.path.exists(p):
        t, crlf = rd(p)
        if DRAIN_MARK not in t and all(a in t for a in ('\nvoid lis::cuda::acc::Simulation::run', CUDA_LOAD_ANCHOR, CUDA_STEP_ANCHOR)):
            t = t.replace('\nvoid lis::cuda::acc::Simulation::run', '\n' + CUDA_KERNEL.lstrip('\n'), 1)
            t = t.replace(CUDA_LOAD_ANCHOR, CUDA_LOAD + CUDA_LOAD_ANCHOR, 1).replace(CUDA_STEP_ANCHOR, CUDA_STEP + CUDA_STEP_ANCHOR, 1)
            wr(p, t, crlf); log('patched cuda_acc_simulate.cu: per-cell infilfile sink kernel (mfw-drains, LF_PATCH_CUDA_SINK=1)')
        out['cuda'] = DRAIN_MARK in t
    return out


def probe_sink(exe, cuda, rate_mmh=360.0, h0=0.1, sim_s=600):
    """Tiny closed flat box: start depth h0 everywhere, infilfile sink on the west half only.  Water flows west into the drained half,
    so the check is on volume: removed volume / (rate x west-half area x time) -> 1 when the sink works (unpatched builds ignore
    the infilfile on the acceleration solver -> 0); west_minus_east > 0 shows the sink is spatial, not a scalar rate."""
    wd = f'{WORK}/probe_sink_{PRIV}'; shutil.rmtree(wd, ignore_errors=True); os.makedirs(f'{wd}/results')
    n = 8; write_asc(f'{wd}/dem.asc', np.full((n, n), 10.0), 0.0, 0.0, 100.0); write_asc(f'{wd}/start.wd', np.full((n, n), h0), 0.0, 0.0, 100.0)
    s = np.zeros((n, n)); s[:, :n // 2] = rate_mmh; write_asc(f'{wd}/sink.asc', s, 0.0, 0.0, 100.0, fmt='%.3f')
    write_par(f'{wd}/p.par', 'p', sim_s, saveint=sim_s, massint=60, cuda=cuda, start='start.wd', initial_tstep=5, extra=['infilfile sink.asc'])
    run_lisflood(exe, wd, 'p.par', timeout=600)
    snaps = sorted(glob.glob(f'{wd}/results/p-*.wd')); h = np.nan_to_num(read_asc(snaps[-1])[0])
    expect = rate_mmh / 3.6e6 * sim_s
    out = dict(volume_ratio=round(float((h0 - h.mean()) / (0.5 * expect)), 3), west_minus_east_m=round(float(h[:, n // 2:].mean() - h[:, :n // 2].mean()), 5),
               expect_west_m=round(expect, 5))
    cf = f'{wd}/mfw_sink.txt'
    if os.path.exists(cf):   # LF_PATCH_SINK_COUNT builds: the solver's own count of removed water vs the depth the probe lost
        L = [l.split() for l in open(cf)][1:]
        if L: rem = float(L[-1][1]); out['counter_m3'] = round(rem, 3); out['counter_ratio'] = round(float(rem) / float(max((h0 - h.mean()) * n * n * 100.0 ** 2, 1e-9)), 4)
    mp = glob.glob(f'{wd}/results/p.mass')
    if mp: out['mass_last'] = open(mp[0]).read().strip().split('\n')[-1]
    shutil.rmtree(wd, ignore_errors=True); log('sink probe:', out); return out


def build_lisflood(src, want_cuda):
    """CMake build.  The build switches are read from the source itself (option()/set() names containing CUDA or NETCDF in
    CMakeLists.txt / *.cmake), because the 8.x tree keeps them in a user config.cmake; every name and value is logged."""
    sh('apt-get -qq update && DEBIAN_FRONTEND=noninteractive apt-get -qq install -y cmake libnetcdf-dev netcdf-bin libnuma-dev > /dev/null', check=False)
    cm = glob.glob(f'{src}/*.cmake') + glob.glob(f'{src}/cmake/*.cmake') + [f'{src}/CMakeLists.txt']
    names = set()
    for p in cm:
        txt = open(p, errors='ignore').read()
        names |= set(re.findall(r'option\s*\(\s*(\w+)', txt)) | set(re.findall(r'set\s*\(\s*(\w*(?:CUDA|NETCDF|NetCDF)\w*)\s', txt))
        names |= set(re.findall(r'if\s*\(\s*(\w*(?:CUDA|NETCDF)\w*)\s*\)', txt))
    log('cmake files:', [os.path.relpath(p, src) for p in cm]); log('build switches found:', sorted(names))
    if not os.path.exists(f'{src}/config.cmake'):        # 8.x ships an example config to copy
        ex = [p for p in glob.glob(f'{src}/*config*.cmake') if 'example' in p.lower() or 'default' in p.lower() or 'template' in p.lower()]
        if ex: shutil.copy(ex[0], f'{src}/config.cmake'); log('config.cmake from', os.path.basename(ex[0]))
    patch_source(src)
    cfg_txt = open(f'{src}/config.cmake').read() if os.path.exists(f'{src}/config.cmake') else ''

    def attempt(cuda):
        bld = f'{WORK}/build_{"cuda" if cuda else "cpu"}'; shutil.rmtree(bld, ignore_errors=True); os.makedirs(bld)
        if cfg_txt:
            t = cfg_txt
            for nm in re.findall(r'set\s*\(\s*(\w+)\s+(?:ON|OFF|0|1|TRUE|FALSE)\s*\)', cfg_txt, re.I):
                on = ('NETCDF' in nm.upper()) or ('CUDA' in nm.upper() and cuda)
                if 'CUDA' in nm.upper() or 'NETCDF' in nm.upper():
                    t = re.sub(rf'set\s*\(\s*{nm}\s+\w+\s*\)', f'set({nm} {"ON" if on else "OFF"})', t)
            open(f'{src}/config.cmake', 'w').write(t); log('config.cmake used:\n' + t[-1500:])
        D = ['-DCMAKE_BUILD_TYPE=Release']
        for nm in names:
            if 'NETCDF' in nm.upper(): D.append(f'-D{nm}=ON')
            elif 'CUDA' in nm.upper() and not nm.upper().startswith('CMAKE'): D.append(f'-D{nm}={"ON" if cuda else "OFF"}')
        if cuda:
            if os.environ.get('LF_CUDA_ARCH'): D.append(f"-DCMAKE_CUDA_ARCHITECTURES={os.environ['LF_CUDA_ARCH']}")   # e.g. '80;89;90;120' for a mixed cluster
            else:
                try:
                    cc = subprocess.run(['nvidia-smi', '--query-gpu=compute_cap', '--format=csv,noheader'], capture_output=True, text=True).stdout.split()[0]
                    D.append(f'-DCMAKE_CUDA_ARCHITECTURES={cc.replace(".", "")}')
                except Exception: pass
            D.append('-DCMAKE_CUDA_COMPILER=' + (shutil.which('nvcc') or '/usr/local/cuda/bin/nvcc'))
        sh(['cmake', '-S', src, '-B', bld] + D)
        sh(f'cmake --build {bld} -j {os.cpu_count() or 2}', timeout=3600)
        exes = [p for p in glob.glob(f'{bld}/**/lisflood*', recursive=True) if os.path.isfile(p) and os.access(p, os.X_OK) and not p.endswith(('.so', '.a', '.o'))]
        exes = sorted(exes, key=lambda p: (os.path.basename(p) != 'lisflood', len(p)))
        if not exes: raise RuntimeError('build finished but no lisflood executable')
        _, ld = sh(['ldd', exes[0]], check=False)
        return exes[0], ('cudart' in ld or 'libcuda' in ld or cuda)

    if want_cuda:
        try: return attempt(True)
        except Exception as e: log('CUDA build failed, falling back to the CPU build:', repr(e)[:200])
    return attempt(False)


def run_lisflood(exe, wd, par, timeout=None):
    # LF_SOLVE_TIMEOUT_H (opt-in; default 6 h as before): sub-metre fine-grid boxes need more than 6 h inside a 12 h Slurm slot.
    if timeout is None: timeout = float(os.environ.get('LF_SOLVE_TIMEOUT_H') or 6) * 3600
    t = time.time()
    C = SnapshotCompactor(f'{wd}/results', int(os.environ.get('LF_COMPACT_THREADS', '4'))) if os.environ.get('LF_COMPACT', '0') == '1' and par == 'run.par' else None
    try: p = subprocess.run([exe, '-v', par], cwd=wd, capture_output=True, text=True, timeout=timeout)
    finally:
        if C is not None: C.close(final=True)
    out = (p.stdout or '') + (p.stderr or ''); open(f'{wd}/lisflood_stdout.txt', 'w').write(out)
    if p.returncode != 0: log(out[-3000:]); raise RuntimeError(f'lisflood exited {p.returncode}')
    return time.time() - t, out


def max_depth(wd, resroot, dirroot='results'):
    """Peak depth: the model's own <resroot>.max if written, else the max of the .wd snapshots."""
    d = f'{wd}/{dirroot}'
    p = f'{d}/{resroot}.max'
    if os.path.exists(p): return read_asc(p)[0], 'max file'
    snaps = _sglob(f'{d}/{resroot}-*.wd')
    if not snaps: raise RuntimeError(f'no .max or .wd output in {d}: {os.listdir(d) if os.path.isdir(d) else "missing"}')
    h = None
    for s in snaps: a = read_asc(s)[0]; h = a if h is None else np.fmax(h, a)
    return h, 'max of snapshots'


def probe(exe, cuda):
    """Two 8x8 flat closed-box runs that pin the rain-file conventions (see analyse_probe)."""
    res = {}
    for name in ('A', 'B'):
        wd = f'{WORK}/probe_{name}_{PRIV}'; shutil.rmtree(wd, ignore_errors=True); os.makedirs(f'{wd}/results')
        n = 8; write_asc(f'{wd}/dem.asc', np.full((n, n), 10.0), 0.0, 0.0, 100.0)
        r = np.zeros((3, n, n), np.float32)
        if name == 'A': r[:, :n // 2, :n // 2] = 36.0      # NW quadrant (rows north->south) every record
        else: r[0] = 36.0
        write_rain_nc(f'{wd}/rain.nc', r, 0.0, 0.0, 100.0, [0.0, 1.0, 2.0])
        write_par(f'{wd}/p.par', 'p', 7200, saveint=3600, massint=600, cuda=cuda, rain='rain.nc', initial_tstep=5)
        run_lisflood(exe, wd, 'p.par', timeout=600)
        res[name] = max_depth(wd, 'p')[0]
        shutil.rmtree(wd, ignore_errors=True)
    out = analyse_probe(res['A'], res['B']); log('probe:', out); return out


# ======================================================================================================================
# inputs from Hugging Face / MRMS (copied from w4_flood_gpu.py, which cannot be imported: it runs at top level)
# ======================================================================================================================
def breach_depressions(Z, max_cut=4.0, chan=None, max_cut_chan=None, d4=False, protect=None):
    """Least-cost breaching of every closed depression to the box edge (Barnes et al. 2014 priority-flood with carving), applied to all
    cells.  Lidar keeps road, rail and runway fill but not the pipes and culverts under them, so water ponds behind every embankment
    with no surface outlet.  A carved one-cell path stands in for those pipes.  No cell is lowered more than max_cut m (deeper basins
    are kept: real ponds, quarries).  chan / max_cut_chan (LF_BREACH_CHAN_MAX): a pit whose bottom is a mapped channel cell may be cut
    up to max_cut_chan instead.  A river never runs uphill and a real dam holds a flat pool level with its crest, so a closed pit on a
    mapped river is a DEM artifact (bridge deck or road fill left in the bare earth, culvert fill); the default cap leaves those deeper
    than max_cut as dead storage that never drains.  d4 (LF_BREACH_D4=1): search and carve over the 4 face neighbours only.  LISFLOOD-FP
    exchanges water across cell faces (x and y fluxes, Bates et al. 2010), never corner to corner, so an 8-connected one-cell path that
    steps diagonally is no outlet at all: the pit behind it stays closed and its water can only leave by infiltration.
    protect (LF_DAMS, sim/colab/lf_dams.py): cells never lowered -- a carve whose path crosses one is abandoned (the basin is kept).
    Returns (carved Z, mask of lowered cells, stats)."""
    import heapq
    ny_, nx_ = Z.shape; Zc = Z.astype(np.float64).copy(); seen = np.zeros(Z.size, bool); par = np.full(Z.size, -1, np.int64)
    edge = np.zeros(Z.shape, bool); edge[[0, -1], :] = True; edge[:, [0, -1]] = True
    hq = [(float(Zc.flat[k]), int(k)) for k in np.flatnonzero(edge)]; heapq.heapify(hq); seen[np.flatnonzero(edge)] = True
    nb8 = ((-1, 0), (0, -1), (0, 1), (1, 0)) if d4 else ((-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1))
    Zf = Zc.ravel(); Zo = Z.ravel(); skipped = 0; prf = protect.ravel() if protect is not None else None
    chf = chan.ravel() if (chan is not None and max_cut_chan is not None) else None; chan_deep = 0
    while hq:
        zc, k = heapq.heappop(hq); r, c = divmod(k, nx_)
        for dr, dc in nb8:
            rr, cc = r + dr, c + dc
            if rr < 0 or cc < 0 or rr >= ny_ or cc >= nx_: continue
            kk = rr * nx_ + cc
            if seen[kk]: continue
            seen[kk] = True; par[kk] = k; zn = Zf[kk]
            if zn < zc:
                path = []; p_ = k; ok = True; cap = max_cut if chf is None or not chf[kk] else max(max_cut, max_cut_chan)
                while p_ >= 0 and Zf[p_] > zn:
                    if Zo[p_] - zn > cap or (prf is not None and prf[p_]): ok = False; break
                    path.append(p_); p_ = int(par[p_])
                if ok:
                    for p_ in path: Zf[p_] = zn
                    if cap > max_cut and path and max(Zo[p_] - zn for p_ in path) > max_cut: chan_deep += 1
                else: skipped += 1
            heapq.heappush(hq, (float(Zf[kk]), kk))
    Zc = Zf.reshape(Z.shape).astype(np.float32); d = Z - Zc; low = d > 0.01
    return Zc, low, dict(cells=int(low.sum()), mean_cut_m=round(float(d[low].mean()), 2) if low.any() else 0.0, max_cut_m=round(float(d.max()), 2), kept_deep=skipped,
                         chan_deep_cut=chan_deep)


FINE_CHAN_R = 0.71   # cells within max(W / 2, 0.71 RES) of a flowline: at least one face-connected cell wide on a diagonal


def fine_channels(F, BOX, RES, ny, nx):
    """LF_FINE_CHAN (opt-in; P1 fine-grid benchmark, docs/proto/finegrid/PREREG.md Amendment 1): NHDPlus HR flowlines (proto/finegrid_nest.py
    flowlines) rasterised at the run grid: a cell is channel when its centre is within max(W / 2, 0.71 RES) of a flowline, W and the bankfull
    depth from the upstream area (Bieger et al. 2015, as channels30); where flowlines overlap the larger stream wins.  The burn rule is unchanged
    (depth x min(W / RES, 1)), so a stream wider than the cell is cut to bankfull depth over its width, a narrower one volume-equivalent."""
    x0, y0, x1, y1 = BOX; chan = np.zeros((ny, nx), bool); CW = np.zeros((ny, nx), np.float32); CD = np.zeros((ny, nx), np.float32)
    A_ = np.full((ny, nx), -1.0, np.float32)
    for L in sorted(F['lines'], key=lambda l: l['a']):
        A = max(float(L['a']), 0.01); W = 2.70 * A ** 0.352 * ((A / 500.0) ** 0.15 if A > 500 else 1.0); D = 0.30 * A ** 0.213
        r = max(W / 2.0, FINE_CHAN_R * RES)
        for (xa, ya), (xb, yb) in zip(L['xy'][:-1], L['xy'][1:]):
            if max(xa, xb) < x0 - r or min(xa, xb) > x1 + r or max(ya, yb) < y0 - r or min(ya, yb) > y1 + r: continue
            c0 = max(0, int((min(xa, xb) - r - x0) // RES)); c1 = min(nx, int((max(xa, xb) + r - x0) // RES) + 1)
            r0 = max(0, int((y1 - max(ya, yb) - r) // RES)); r1 = min(ny, int((y1 - min(ya, yb) + r) // RES) + 1)
            if c1 <= c0 or r1 <= r0: continue
            X = x0 + (np.arange(c0, c1) + 0.5) * RES; Y = y1 - (np.arange(r0, r1) + 0.5) * RES; XX, YY = np.meshgrid(X, Y)
            dx, dy = xb - xa, yb - ya; L2 = dx * dx + dy * dy
            t = np.clip(((XX - xa) * dx + (YY - ya) * dy) / L2, 0, 1) if L2 > 0 else np.zeros_like(XX)
            m = (np.hypot(XX - (xa + t * dx), YY - (ya + t * dy)) <= r) & (A_[r0:r1, c0:c1] <= A)
            chan[r0:r1, c0:c1] |= m; CW[r0:r1, c0:c1][m] = W; CD[r0:r1, c0:c1][m] = D; A_[r0:r1, c0:c1][m] = A
    return chan, CW, CD


def enforce_channels(Z, chan, cap=10.0):
    """LF_CHAN_ENFORCE=1 (opt-in; docs/proto/terrain/PREREG.md): hydro-enforce the mapped flowlines (NHDPlus HR, which include buried
    reaches) so that every channel cell has a face-connected path along the channel network, never rising, to the box edge.  Lidar keeps
    the streets and buildings over a stream that runs in a conduit (e.g. Mill Brook under downtown Worcester): the burnt flowline then climbs
    over every block between two street crossings, and the depression breaching (cap LF_BREACH_MAX, any cell) leaves the hollows beside it
    as closed basins that fill metres deep.  Here the breaching runs on the channel network only (other cells are walls), from the box edge,
    with a separate cap (cut per cell <= cap m, default 10 m, LF_CHAN_ENFORCE_MAX), so a conduit route is carved as conveyance; reaches that
    would need more, or channel fragments not joined to the edge through the network, are left as they are.  Corner-only steps of the
    rasterised flowline are closed with the lower of the two face cells.  Lakes keep their lidar level (a path through a dam is cut only
    down to the pool).  Returns (Z, mask of lowered cells, stats)."""
    M = chan.astype(bool).copy(); Zf = Z.astype(np.float32)
    a, b, c_, d_ = M[:-1, :-1], M[1:, 1:], M[:-1, 1:], M[1:, :-1]
    dg1 = a & b & ~c_ & ~d_; dg2 = c_ & d_ & ~a & ~b; add = 0
    for dg, (p, q) in ((dg1, ((0, 1), (1, 0))), (dg2, ((0, 0), (1, 1)))):
        rr, cc = np.nonzero(dg)
        for r, c in zip(rr, cc):
            (r1, c1), (r2, c2) = (r + p[0], c + p[1]), (r + q[0], c + q[1])
            if Zf[r1, c1] <= Zf[r2, c2]: M[r1, c1] = True
            else: M[r2, c2] = True
            add += 1
    WALL = 1e6; ZW = np.where(M, Zf, WALL).astype(np.float32)
    Zc, low, st = breach_depressions(ZW, cap, d4=True)
    low &= M; Zo = np.where(low, Zc, Zf).astype(np.float32); d = Zf - Zo
    return Zo, low, dict(chan_cells=int(M.sum()), corner_cells_added=add, cells=int(low.sum()), mean_cut_m=round(float(d[low].mean()), 2) if low.any() else 0.0,
                         max_cut_m=round(float(d.max()), 2), kept_deep=st['kept_deep'], cap_m=cap)


CULVERT_SHAPES = ('circular', 'elliptical', 'pipe_arch', 'box', 'arch_open', 'arch_closed')


def sized_notch(row, zmin, zcrest, res, n_min=0.035, n_max=5.0):
    """LF_BREACH_SIZED: (cut level, Manning n) for a crossing with a surveyed culvert, else None (keep the default opening).
    A 20 m grid cannot hold a 1 m barrel, so the 3x3-cell notch (width W = 3 res, length L = 3 res) keeps its place and is (a) cut no lower
    than the culvert invert, estimated as the DEM crest minus NAACC fill + rise (the lowest ground within LF_BREACH_M otherwise), and
    (b) given the Manning n at which it passes the barrel's HDS-5 capacity at headwater = rise (inlet just submerged, the usual design
    limit HW/D = 1): steady local-inertial flux Q = W h^(5/3) S^(1/2) / n with mean depth h = rise / 2 and head drop = rise over L
    -> n = W (D/2)^(5/3) (D/L)^(1/2) / Q_cap(HW = D), clipped to [n_min, n_max].  Above the crown the notch conveys like an open
    channel (more than a pressurised barrel) and the road cells around it overtop as weirs."""
    shape, rise, span = row.get('shape'), row.get('rise_m'), row.get('span_m')
    if shape not in CULVERT_SHAPES or not rise or rise <= 0 or (shape != 'circular' and not span): return None
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'infra'))
    import culvert as CV
    nb_ = int(row.get('n_barrels') or 1); fill = row.get('fill_m'); L_ = row.get('length_m') or None
    S_ = (row.get('slope_pct') or 1.0) / 100.0
    qcap = CV.q_at_headwater(rise, shape, span or rise, rise, row.get('material') or 'concrete', row.get('inlet') or 'headwall', S_, L_ or 20.0, 0.0, nb_)
    W = 3 * res; n_eq = W * (0.5 * rise) ** (5 / 3) * math.sqrt(rise / W) / max(qcap, 1e-3)
    zcut = max(zmin, zcrest - (fill + rise)) if fill is not None else zmin
    return float(min(zcut, zcrest)), float(np.clip(n_eq, n_min, n_max))


def notch_outlet_path(Z0, rq, cq, ra, ca, ny, nx, nh=1):
    """LF_NOTCH_FIX: the cells of a face-connected (4-neighbour) path from the edge of the 3x3 notch centred on (rq, cq) to the cell (ra, ca)
    that set the notch level.  Two L-shaped paths (rows first / columns first); the one whose highest unedited cell (Z0) is lower is used.
    Cells inside the notch block are not returned."""
    def inblk(r, c): return abs(r - rq) <= nh and abs(c - cq) <= nh
    paths = []
    for rows_first in (True, False):
        r, c = rq, cq; p = []
        while (r, c) != (ra, ca):
            if rows_first and r != ra or (not rows_first and c == ca): r += 1 if ra > r else -1
            else: c += 1 if ca > c else -1
            if 0 <= r < ny and 0 <= c < nx and not inblk(r, c): p.append((r, c))
        paths.append(p)
    hi = [max((float(Z0[r, c]) for r, c in p), default=-np.inf) for p in paths]
    return paths[int(np.argmin(hi))]


def road_cells(BOX, RES, half_m):
    """P1.3 Amendment 3: cells within half_m of a road centreline of docs/graph_segments.json (the scored road network), so a building outline
    that overlaps a road (structures over or beside it in the 2-D outline layer) never blocks the road.  Returns a bool grid."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'infra')); import impacts as IM
    from scipy import ndimage
    x0, y0, x1, y1 = BOX; ny, nx = int(round((y1 - y0) / RES)), int(round((x1 - x0) / RES))
    S = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'graph_segments.json')))
    P = IM.road_points(S, dict(box=list(BOX), res_m=RES, shape=[ny, nx]), step=min(RES / 2, 1.0))
    M = np.zeros((ny, nx), bool); r, c = P['r'], P['c']; ok = (r >= 0) & (r < ny) & (c >= 0) & (c < nx); M[r[ok], c[ok]] = True
    k = int(np.floor(half_m / RES))
    if k > 0: yy, xx = np.mgrid[-k:k + 1, -k:k + 1]; M = ndimage.binary_dilation(M, structure=(xx * xx + yy * yy) * RES * RES <= half_m * half_m)
    return M


def raise_buildings(Z, B, BOX, RES, keep, h=10.0, roof='lidar'):
    """P1.3 (opt-in LF_BUILDINGS): cells whose centre lies inside a building outline (MassGIS 2-D roof outlines, EPSG:26986; B = the
    proto/finegrid_buildings.py file) are raised h m above the lidar so water goes round them (blocked cells; the outlines carry no heights).
    Rain on a raised cell runs off it onto the ground beside it. Cells in `keep` (channels, open water, crossing notches) stay as they are.
    Holes (courtyards) stay open. Returns (Z, mask, info)."""
    from matplotlib.path import Path
    x0, y0, x1, y1 = BOX; ny, nx = Z.shape; M = np.zeros((ny, nx), bool); n = used = 0; area = 0.0; FL = []
    for f in B.get('features', []):
        rings = f.get('rings') or []
        if not rings: continue
        n += 1; O = np.asarray(rings[0], float)
        if len(O) < 3 or O[:, 0].max() < x0 or O[:, 0].min() > x1 or O[:, 1].max() < y0 or O[:, 1].min() > y1: continue
        c0 = max(0, int(np.floor((O[:, 0].min() - x0) / RES))); c1 = min(nx, int(np.ceil((O[:, 0].max() - x0) / RES)) + 1)
        r0 = max(0, int(np.floor((y1 - O[:, 1].max()) / RES))); r1 = min(ny, int(np.ceil((y1 - O[:, 1].min()) / RES)) + 1)
        if c0 >= c1 or r0 >= r1: continue
        cx = x0 + (np.arange(c0, c1) + 0.5) * RES; cy = y1 - (np.arange(r0, r1) + 0.5) * RES
        XX, YY = np.meshgrid(cx, cy); P = np.c_[XX.ravel(), YY.ravel()]
        k = Path(O).contains_points(P)
        for r in rings[1:]:
            if len(r) >= 3: k &= ~Path(np.asarray(r, float)).contains_points(P)
        k = k.reshape(XX.shape); M[r0:r1, c0:c1] |= k; used += 1
        if roof == 'flat' and k.any(): FL.append((r0, c0, k))
        area += 0.5 * abs(np.dot(O[:-1, 0], O[1:, 1]) - np.dot(O[1:, 0], O[:-1, 1]))
    kept = int((M & keep).sum()); M &= ~keep
    if roof == 'flat':     # Amendment 3: one level per outline, the highest lidar cell inside it + h, so a roof copies no ground hollow (no roof pond)
        R = np.full((ny, nx), -np.inf, np.float32)
        for r0, c0, k in FL:
            sub = M[r0:r0 + k.shape[0], c0:c0 + k.shape[1]] & k
            if sub.any():
                lvl = float(Z[r0:r0 + k.shape[0], c0:c0 + k.shape[1]][sub].max()) + h
                v = R[r0:r0 + k.shape[0], c0:c0 + k.shape[1]]; v[sub] = np.maximum(v[sub], lvl)
        Z = np.where(M, R, Z).astype(np.float32)
        return Z, M, dict(n=n, n_used=used, cells=int(M.sum()), kept_cells=kept, h_m=h, roof='flat',
                          area_share=round(float((M.sum() + kept) * RES * RES / area), 3) if area else None)
    Z = np.where(M, Z + h, Z).astype(np.float32)
    return Z, M, dict(n=n, n_used=used, cells=int(M.sum()), kept_cells=kept, h_m=h, area_share=round(float((M.sum() + kept) * RES * RES / area), 3) if area else None)


def open_crossings(Z, rows_x, xx, yy, BOX, RES, kw, sized=False, fix=None):
    """Open a 3x3-cell notch at every crossing in the box down to the lowest ground within kw cells (default), or sized to the surveyed culvert
    (sized_notch).  Returns (Z, NOV: Manning n of sized notches else nan, XG: one dict per opened crossing).
    fix (LF_NOTCH_FIX=1, opt-in; docs/proto/terrain/PREREG.md): two corrections to the default notch.
      (a) The lowest ground, the crest and the outlet are read from the DEM as it was before any notch (Z0).  By default each notch reads the
          DEM already lowered by the notches opened before it, so at interchanges and dense crossings a deep cut is copied from notch to notch
          ("chained"): on Route 2 in Leominster a 3x3 pit 25 m below the road (zraw 114.7 m, model 89.3 m), in downtown Worcester one 8.6 m
          below the street (segment 12771).
      (b) The notch is joined to the cell that set its level by a face-connected path cut to the same level.  The lowest cell within kw cells
          is often only corner-adjacent to the 3x3 block (or two cells away), and LISFLOOD-FP exchanges water across cell faces only, so by
          default the notch can be a closed pit that the depression breaching (cap LF_BREACH_MAX) refuses to open when it is deep."""
    x0, y0, x1, y1 = BOX; ny, nx = Z.shape; Z = Z.copy(); NOV = np.full((ny, nx), np.nan, np.float32); XG = []
    Z0 = Z.copy() if fix else None
    # LF_NOTCH_M (opt-in; P1 fine grids, PREREG Amendment 1): a square notch of about this many metres (odd number of cells), so the deployed 20 m
    # size (3 x 3 cells = 60 m) is kept at every grid.  Unset: 3 x 3 cells, as deployed.
    NH = max(1, int(math.floor((float(os.environ['LF_NOTCH_M']) / RES - 1) / 2 + 0.5))) if os.environ.get('LF_NOTCH_M') else 1
    for row, xq, yq in zip(rows_x, xx, yy):
        if not (x0 <= xq < x1 and y0 <= yq < y1): continue
        rq, cq = int((y1 - yq) // RES), int((xq - x0) // RES)
        r0_, r1_, c0_, c1_ = max(0, rq - kw), min(ny, rq + kw + 1), max(0, cq - kw), min(nx, cq + kw + 1)
        ZS = Z0 if fix else Z
        win = ZS[r0_:r1_, c0_:c1_]; zmin = float(win.min()); blk = (slice(max(0, rq - NH), rq + NH + 1), slice(max(0, cq - NH), cq + NH + 1))
        zcrest = float(ZS[blk].max()); zcut, n_eq = zmin, None
        if sized:
            sz = sized_notch(row, zmin, zcrest, RES)
            if sz is not None: zcut, n_eq = sz; NOV[blk] = np.fmax(NOV[blk], n_eq)
        Z[blk] = np.minimum(Z[blk], zcut); npath = 0
        if fix:
            ia = int(np.argmin(win)); ra, ca = r0_ + ia // win.shape[1], c0_ + ia % win.shape[1]
            for (rp, cp) in notch_outlet_path(Z0, rq, cq, ra, ca, ny, nx, NH):
                if Z[rp, cp] > zcut: Z[rp, cp] = zcut; npath += 1
        XG.append(dict(id=row.get('id'), r=rq, c=cq, r0=blk[0].start, r1=min(ny, rq + NH + 1), c0=blk[1].start, c1=min(nx, cq + NH + 1), zmin=round(zmin, 2),
                       zcrest=round(zcrest, 2), zcut=round(float(zcut), 2), n_eq=None if n_eq is None else round(float(n_eq), 3), **({'outlet_cells': npath} if fix else {})))
    return Z, NOV, XG


def is_bridge(row):
    """A mapped crossing that is a bridge (stays open when culverts are blocked): in the NBI, a MassDOT bridge, NAACC shape 'bridge',
    a structure type other than a culvert, or a span of 6 m or more."""
    xt = (row.get('xtype') or '').lower()
    return bool(row.get('nbi_id')) or 'bridge' in (row.get('mdot_cat') or '').lower() or (row.get('shape') or '') == 'bridge' or \
        (xt not in ('', 'tiger2020 road') and 'culvert' not in xt) or float(row.get('span_m') or 0) >= 6.0


def block_crossings(Z, rows_x, xx, yy, BOX, RES, kp, mode=1, burn=None):
    """Culverts full or blocked (LF_XINGS_BLOCKED=1): the opposite of open_crossings.  The 3x3 cells at each crossing are raised to their
    highest cell (the road fill is solid: no notch, and the channel burn cannot pass under the road there), and a (2 kp + 1)^2 block around
    it is protected from depression breaching, so no carved path stands in for the pipe.  Water behind the road can only leave over the
    road.  Returns (Z, protect mask, XG in open_crossings' format with zcut = crest)."""
    x0, y0, x1, y1 = BOX; ny, nx = Z.shape; Z = Z.copy(); P = np.zeros((ny, nx), bool); XG = []
    for row, xq, yq in zip(rows_x, xx, yy):
        if not (x0 <= xq < x1 and y0 <= yq < y1): continue
        rq, cq = int((y1 - yq) // RES), int((xq - x0) // RES)
        blk = (slice(max(0, rq - 1), rq + 2), slice(max(0, cq - 1), cq + 2))
        if mode == 2:     # version 2 (docs/proto/whatif/PREREG_BLOCKED_V2.md): lidar surface kept, only the channel burn undone; nothing raised
            if burn is not None: Z[blk] = Z[blk] + burn[blk]
            zmin, zcrest = float(Z[blk].min()), float(Z[blk].max())
        else: zmin, zcrest = float(Z[blk].min()), float(Z[blk].max()); Z[blk] = zcrest
        P[max(0, rq - kp):rq + kp + 1, max(0, cq - kp):cq + kp + 1] = True
        XG.append(dict(id=row.get('id'), r=rq, c=cq, r0=blk[0].start, r1=min(ny, rq + 2), c0=blk[1].start, c1=min(nx, cq + 2), zmin=round(zmin, 2),
                       zcrest=round(zcrest, 2), zcut=round(zcrest, 2), n_eq=None, blocked=True))
    return Z, P, XG


def small_third(rows_x, xx, yy, BOX):
    """Ids of the smallest-capacity third of the sized culverts in the box (NAACC span x rise x barrels; bridges excluded)."""
    x0, y0, x1, y1 = BOX; cap = []
    for row, xq, yq in zip(rows_x, xx, yy):
        if not (x0 <= xq < x1 and y0 <= yq < y1) or is_bridge(row): continue
        if row.get('span_m') and row.get('rise_m'): cap.append((float(row['span_m']) * float(row['rise_m']) * float(row.get('n_barrels') or 1), row.get('id')))
    cap.sort(); return {i for _, i in cap[:max(1, len(cap) // 3)]} if cap else set()


def partial_block(Z, XG, rows_x, xx, yy, BOX, RES, frac, which='all', kp=2):
    """LF_XINGS_PARTIAL=f (opt-in; parametric study): culvert openings partly blocked from the bottom (sediment / debris).  The model has no
    culvert barrel: each crossing is a 3x3 notch cut to zcut through a road whose crest is zcrest (open_crossings).  Blocking a fraction f
    of the opening raises the notch floor to zcut + f (zcrest - zcut): f = 1 is solid road fill.  Bridges (is_bridge) stay open, except a crossing named in 'ids:'.
    which = 'all' (every culvert in the box), 'small' (only the smallest-capacity third of the NAACC-sized culverts: small_third) or
    'ids:<id>,<id>' (only the named crossings, e.g. culverts a town reported clogged).
    A (2 kp + 1)^2 block around each raised notch is protected from depression breaching, so no carved path stands in for the blocked
    opening.  Returns (Z, protect mask, number raised)."""
    ny, nx = Z.shape; Z = Z.copy(); P = np.zeros((ny, nx), bool); R = {r.get('id'): r for r in rows_x}
    keep = (small_third(rows_x, xx, yy, BOX) if which == 'small' else
            set(which[4:].split(',')) if which.startswith('ids:') else None); n = 0   # ids:<id>,<id> = only these crossings (named-site checks)
    for g in XG:
        row = R.get(g['id'], {})
        if (keep is not None and g['id'] not in keep) or (is_bridge(row) and not (which.startswith('ids:') and g['id'] in keep)): continue   # a crossing named in ids: is blocked even if inventoried as a bridge (4 Dec 2026: Marlborough Farm Rd, a MassDOT short-span bridge the city calls a clogged culvert)
        zc = g['zcut'] + frac * (g['zcrest'] - g['zcut'])
        Z[g['r0']:g['r1'], g['c0']:g['c1']] = np.maximum(Z[g['r0']:g['r1'], g['c0']:g['c1']], zc); g['partial'] = round(frac, 2); g['zcut'] = round(float(zc), 2)
        P[max(0, g['r'] - kp):g['r'] + kp + 1, max(0, g['c'] - kp):g['c'] + kp + 1] = True; n += 1
    return Z, P, n


def block_throughflow(Qx, Qy, r0, r1, c0, c1):
    """Flow through a block of cells rows r0..r1-1, cols c0..c1-1 from LISFLOOD-FP flux grids (m3/s per face; Qx (ny, nx+1), column c = face
    between cells c-1 and c, + eastwards; Qy (ny+1, nx), row r = face between rows r-1 and r, + southwards, rows north -> south).
    Returns (inflow, outflow) summed over the block's perimeter faces."""
    inw = np.r_[Qx[r0:r1, c0], -Qx[r0:r1, c1], Qy[r0, c0:c1], -Qy[r1, c0:c1]]
    inw = np.nan_to_num(inw)
    return float(inw[inw > 0].sum()), float(-inw[inw < 0].sum())


_POSTW = {}   # post_snapshot_pass: set before the worker processes fork


def _post_snap(task):
    """One snapshot of post_snapshot_pass: read the depth grid and the flux pair once; flow through each block from the fluxes."""
    j, pwd, pqx = task; W = _POSTW; r = dict(j=j)
    if pwd is not None: r['h'] = np.nan_to_num(read_asc(pwd)[0], nan=0.0)
    if pqx is not None:
        pqy = pqx[:-3] + '.Qy'
        if not _rexists(pqy): r['flux'] = ('no_qy',)
        else:
            try: Qx = np.nan_to_num(read_asc(pqx)[0]); Qy = np.nan_to_num(read_asc(pqy)[0])
            except Exception as e: r['flux'] = ('unreadable', repr(e)[:80])
            else:
                if W['qscale'] != 1.0: Qx = Qx * W['qscale']; Qy = Qy * W['qscale']
                ny, nx = W['shape']
                if Qx.shape != (ny, nx + 1) or Qy.shape != (ny + 1, nx): r['flux'] = ('shape', Qx.shape, Qy.shape)
                else:
                    qq = [block_throughflow(Qx, Qy, *b) for b in W['blocks']]
                    r['flux'] = ('ok', np.array([a for a, _ in qq], np.float64), np.array([b for _, b in qq], np.float64))
    return r


def post_snapshot_pass(snaps, qfiles, frame_js, land, res, saveint, shape, blocks, qscale=1.0, workers=1):
    """Everything the post-processing takes from the solver snapshots, in ONE read of each file (13 Dec 2026; it read every depth
    snapshot twice and the fluxes once more: 1.5 h for a 5-min whole-district run).  snaps {j: .wd path}; qfiles .Qx paths (empty: no
    fluxes); frame_js the snapshot numbers that are map frames.  workers > 1: that many forked processes read the files; the results are
    used in snapshot order, so the outputs are identical to workers = 1 (checked in the selftest).  Returns dict(hsnap, FR, FT, tover15,
    tover30, tarr30, fstats {j: wet_km2/deep_km2}, flux {j: ('ok', inflow[], outflow[]) | ('no_qy',) | ('unreadable', msg) | ('shape', ..)})."""
    ny, nx = shape
    qj = {int(re.search(r'-(\d+)\.Qx$', q).group(1)): q for q in qfiles}
    tasks = [(j, snaps.get(j), qj.get(j)) for j in sorted(set(snaps) | set(qj))]
    tover15 = np.zeros((ny, nx), np.float32); tover30 = np.zeros((ny, nx), np.float32); tarr30 = np.full((ny, nx), np.nan, np.float32)
    FR = np.empty((len(snaps), ny, nx), np.uint16); FT = []   # filled in place: a list + np.stack held the frames twice (5-min district runs)
    hsnap = None; fstats = {}; flux = {}
    _POSTW.clear(); _POSTW.update(shape=(ny, nx), blocks=list(blocks), qscale=float(qscale))
    workers = max(1, min(int(workers), len(tasks) or 1))
    pool = None
    if workers > 1:
        import multiprocessing as mp_, concurrent.futures as cf_   # a worker that dies (out of memory) raises BrokenProcessPool, never hangs
        def _windowed(ex_, n_):   # in order, at most 2 x workers results waiting (each holds a whole grid)
            from collections import deque
            q_ = deque(); k_ = 0
            while k_ < len(tasks) or q_:
                while k_ < len(tasks) and len(q_) < 2 * n_: q_.append(ex_.submit(_post_snap, tasks[k_])); k_ += 1
                yield q_.popleft().result()
        try: pool = cf_.ProcessPoolExecutor(workers, mp_context=mp_.get_context('fork')); it = _windowed(pool, workers)
        except Exception as e: log('post: worker pool failed, reading in this process:', repr(e)[:120]); pool = None; workers = 1
    if pool is None: it = map(_post_snap, tasks)
    try:
        for r in it:
            j = r['j']
            if 'flux' in r: flux[j] = r['flux']
            h = r.get('h')
            if h is None: continue
            if j in frame_js:
                hsnap = h if hsnap is None else np.maximum(hsnap, h)
                fstats[j] = dict(wet_km2=round(float(((h >= 0.1) & land).sum() * res * res / 1e6), 1), deep_km2=round(float(((h >= 0.5) & land).sum() * res * res / 1e6), 1))
            if h.shape != (ny, nx): continue
            FR[len(FT)] = np.clip(np.round(h * 100), 0, 65000); FT.append(j * saveint / 3600.0)
            tover15 += (h >= 0.15) * (saveint / 3600.0); tover30 += (h >= 0.30) * (saveint / 3600.0)
            tarr30 = np.where(np.isnan(tarr30) & (h >= 0.30), j * saveint / 3600.0, tarr30)
    finally:
        if pool is not None: pool.shutdown(wait=True, cancel_futures=True)
    return dict(hsnap=hsnap, FR=FR, FT=FT, tover15=tover15, tover30=tover30, tarr30=tarr30, fstats=fstats, flux=flux, workers=workers)


def cell_speed(Vx, Vy):
    """Cell-centre speed (m/s) from LISFLOOD-FP face velocities, the way its own UpdateV does it (util.cpp): the larger |V| of the two x faces
    and of the two y faces, combined as a vector.  Vx (ny, nx+1), Vy (ny+1, nx), as the .Vx / .Vy snapshot grids (voutput)."""
    Vx = np.abs(np.nan_to_num(Vx)); Vy = np.abs(np.nan_to_num(Vy))
    xv = np.maximum(Vx[:, :-1], Vx[:, 1:]); yv = np.maximum(Vy[:-1, :], Vy[1:, :])
    return np.sqrt(xv * xv + yv * yv).astype(np.float32)


def velocity_peaks(wd, resroot, shape, dirroot='results', keep=False):
    """LF_VOUT=1 ('hazard' in the .par: voutput + voutput_max + hazard, pars.cpp): peak speed and peak depth x speed per cell.
    vmax  : <resroot>.maxVc, the cell speed maximised every time step (UpdateV), m/s; else the max over the .Vx/.Vy snapshots
    dvmax : max over the saveint snapshots of h x speed (both from the same snapshot), and at least maxVc x maxVcd (depth at the time of peak
            speed), m2/s.  Snapshots are 30 min apart, so dvmax can miss a short spike between them; maxVc x maxVcd is a lower bound at every step.
    Snapshot .Vx/.Vy files are deleted after reading unless keep (each is ~1M cells of ascii).
    LF_VDUR='0.6,1.0,1.5,1.8' (opt-in, m/s): also keep the snapshot-only peaks (vsnap_max, dvsnap_max) and count, per cell, the snapshots whose speed is at or above each listed speed with depth
    >= 0.02 m (time above an erosion threshold; x saveint = hours).  Returned as info['_vdur'] = dict(vdur_thr, vdur_count, vdur_snapshots)."""
    d = f'{wd}/{dirroot}'; ny, nx = shape; info = {}
    vmax = np.zeros(shape, np.float32); dv = np.zeros(shape, np.float32); vsnap = np.zeros(shape, np.float32); n = 0
    vthr = [float(t) for t in os.environ.get('LF_VDUR', '').split(',') if t.strip()]; vcnt = np.zeros((len(vthr), ny, nx), np.uint16); dvs = np.zeros(shape, np.float32)
    VX_ = _sglob(f'{d}/{resroot}-*.Vx')
    VFR = [] if os.environ.get('LF_VFRAMES', '0') == '1' else None
    if VFR is not None: VU = np.empty((len(VX_), ny, nx), np.float16); VV = np.empty((len(VX_), ny, nx), np.float16)   # in place (5-min district runs)
    for fx in VX_:
        fy = fx[:-3] + '.Vy'; fh = fx[:-3] + '.wd'
        if not _rexists(fy): continue
        try: Vx = read_asc(fx)[0]; Vy = read_asc(fy)[0]
        except Exception as e: log('velocity file unreadable', fx, repr(e)[:80]); continue
        if Vx.shape != (ny, nx + 1) or Vy.shape != (ny + 1, nx): log('unexpected velocity grid shapes', Vx.shape, Vy.shape); break
        v = cell_speed(Vx, Vy); vsnap = np.maximum(vsnap, v); hs = None
        if VFR is not None:   # LF_VFRAMES=1: the solver's own signed velocity at every snapshot, cell centre = mean of the two faces
            m_ = re.search(r'-(\d+)\.Vx$', fx)
            k_ = len(VFR); VFR.append(int(m_.group(1)) if m_ else k_)
            VU[k_] = 0.5 * (np.nan_to_num(Vx[:, :-1]) + np.nan_to_num(Vx[:, 1:]))      # +east
            VV[k_] = -0.5 * (np.nan_to_num(Vy[:-1, :]) + np.nan_to_num(Vy[1:, :]))     # +north (rows run north -> south)
        if _rexists(fh): hs = np.nan_to_num(read_asc(fh)[0]); dv = np.maximum(dv, hs * v); dvs = np.maximum(dvs, hs * v)
        for k_, t_ in enumerate(vthr): vcnt[k_] += (v >= t_) & ((hs >= 0.02) if hs is not None else True)
        n += 1
        if not keep: _rremove(fx); _rremove(fy)
    info['snapshots'] = n
    if os.path.exists(f'{d}/{resroot}.maxVc'):
        vmax = np.nan_to_num(read_asc(f'{d}/{resroot}.maxVc')[0]).astype(np.float32); info['vmax_source'] = 'maxVc (every time step)'
        if os.path.exists(f'{d}/{resroot}.maxVcd'):
            dv = np.maximum(dv, vmax * np.nan_to_num(read_asc(f'{d}/{resroot}.maxVcd')[0])); info['dv_source'] = 'max(snapshot h x speed, maxVc x maxVcd)'
    else:
        vmax = vsnap; info['vmax_source'] = 'max of snapshots'
    info.setdefault('dv_source', 'snapshot h x speed')
    if vthr: info['_vdur'] = dict(vdur_thr=np.array(vthr, np.float32), vdur_count=vcnt, vdur_snapshots=np.array(n), vsnap_max=vsnap.astype(np.float32),
                                  dvsnap_max=dvs.astype(np.float32))   # snapshot-only peaks: free of the single-time-step spikes in .maxVc
    if VFR:
        o_ = np.argsort(VFR, kind='stable'); n_ = len(VFR)
        if (o_ != np.arange(n_)).any(): VU[:n_] = VU[o_]; VV[:n_] = VV[o_]   # _sglob is sorted by name = by snapshot number: normally already in order
        info['_vframes'] = dict(snap=np.array(VFR, np.int32)[o_], u_ms=VU[:n_], v_ms=VV[:n_])
    return vmax.astype(np.float32), dv.astype(np.float32), info


def edge_report(Z, label):
    """One log line per box edge: NaN cells, elevation range, and cells more than 1 m below their inward neighbour (a FREE boundary on such a
    cliff misbehaves)."""
    out = []
    for nm, e, inner in (('N', Z[0], Z[1]), ('S', Z[-1], Z[-2]), ('W', Z[:, 0], Z[:, 1]), ('E', Z[:, -1], Z[:, -2])):
        f = np.isfinite(e)
        out.append(f"{nm}: nan {int((~f).sum())}, z {np.nanmin(e) if f.any() else float('nan'):.1f}..{np.nanmax(e) if f.any() else float('nan'):.1f}, "
                   f"median {np.nanmedian(e) if f.any() else float('nan'):.1f}, >1 m below inner {int(np.sum((inner - e) > 1.0))}")
    log(f'edges ({label}): ' + ' | '.join(out))


def build_inputs(BOX, RES, S, TOK):
    from huggingface_hub import hf_hub_download
    if os.environ.get('LF_DATA_DIR'):    # local mirror of the HF data/ layout (Vermont: sim/colab/vt_inputs.py); nothing else changes
        hf_hub_download = lambda repo, f, **kw: os.path.join(os.environ['LF_DATA_DIR'], f)
    from scipy import ndimage
    import pandas as pd
    x0, y0, x1, y1 = BOX; T = 20000
    # LF_FINE_DEM (opt-in; P1 fine-grid benchmark, docs/proto/finegrid/PREREG.md): the elevation comes from a fine lidar grid at RES (< 10 m:
    # 5, 2, 1, 0.5 m; proto/finegrid_dem.py) and every 10 m layer (land cover) is repeated onto the RES grid (m = 10 / RES cells per 10 m cell).
    # 'hf:<path>' reads data/finegrid/<path> from the data repository. Unset: the 10 m tiles averaged to RES, as deployed.
    FINE = os.environ.get('LF_FINE_DEM')
    if FINE:
        m10 = int(round(10 / RES)); assert abs(m10 * RES - 10) < 1e-6 and m10 >= 1, 'LF_FINE_DEM: RES must divide 10 m (10, 5, 2, 1, 0.5)'
        assert abs((x1 - x0) % 10) < 1e-6 and abs((y1 - y0) % 10) < 1e-6, 'LF_FINE_DEM: the box must be a multiple of 10 m'
        k = 1
    else:
        k = int(round(RES / 10)); assert abs(k * 10 - RES) < 1e-6, 'RES must be a multiple of 10 m'
    idx = json.load(open(hf_hub_download(REPO, 'data/dem10/index.json', repo_type='dataset', token=TOK)))
    nx10, ny10 = int((x1 - x0) / 10), int((y1 - y0) / 10)
    Z10 = np.full((ny10, nx10), np.nan, np.float32)
    need = [(key, v) for key, v in idx.items() if v['valid'] > 0 and v['x'] < x1 and v['x'] + T > x0 and v['y'] < y1 and v['y'] + T > y0]
    log(f'elevation: {len(need)} tiles of 10 m')
    def paste(dst, a, v):
        c0 = int((v['x'] - x0) / 10); r0 = int((y1 - (v['y'] + T)) / 10)
        rs, cs = max(r0, 0), max(c0, 0); re_, ce = min(r0 + a.shape[0], ny10), min(c0 + a.shape[1], nx10)
        dst[rs:re_, cs:ce] = a[rs - r0:re_ - r0, cs - c0:ce - c0]
    for key, v in need: paste(Z10, np.load(hf_hub_download(REPO, f'data/dem10/{key}.npy', repo_type='dataset', token=TOK)), v)
    if FINE:
        fp = hf_hub_download(REPO, 'data/finegrid/' + FINE[3:], repo_type='dataset', token=TOK) if FINE.startswith('hf:') else FINE
        D_ = np.load(fp); fb = [float(v) for v in D_['box']]; fr = float(D_['res_m'])
        if abs(fr - RES) > 1e-6: raise SystemExit(f'LF_FINE_DEM is at {fr} m, the run at {RES} m')
        c0_, r0_ = (x0 - fb[0]) / fr, (fb[3] - y1) / fr
        ny, nx = int(round((y1 - y0) / RES)), int(round((x1 - x0) / RES))
        if min(c0_, r0_) < 0 or abs(c0_ - round(c0_)) > 1e-6 or abs(r0_ - round(r0_)) > 1e-6 or round(r0_) + ny > D_['z'].shape[0] or round(c0_) + nx > D_['z'].shape[1]:
            raise SystemExit(f'LF_FINE_DEM grid {fb} at {fr} m does not cover / align with the run box {BOX}')
        Z = D_['z'][int(round(r0_)):int(round(r0_)) + ny, int(round(c0_)):int(round(c0_)) + nx].astype(np.float32)
        Z = np.where(np.isfinite(Z), Z, np.repeat(np.repeat(Z10, m10, 0), m10, 1)[:ny, :nx]).astype(np.float32)   # lidar gaps -> the 10 m tile value
        ZMAX10 = Z.copy()            # the fine cell is already narrower than a road crest: no sub-cell maximum
        log(f'LF_FINE_DEM: {os.path.basename(fp)} at {RES:g} m, {ny} x {nx} cells; 10 m layers repeated x{m10}')
    else:
        ny, nx = ny10 // k, nx10 // k
        Z = np.nanmean(Z10[:ny * k, :nx * k].reshape(ny, k, nx, k), axis=(1, 3)).astype(np.float32)
    # highest 10 m cell in each RES cell: a road crest on fill is narrower than the cell and the mean smears it with the ditches beside it
    import warnings
    if not FINE:
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', RuntimeWarning); ZMAX10 = np.nanmax(Z10[:ny * k, :nx * k].reshape(ny, k, nx, k), axis=(1, 3)).astype(np.float32)
    del Z10
    edge_report(Z, 'raw DEM at RES'); log('row 0 (north edge) every 20th cell: ' + ' '.join(f'{v:.1f}' for v in Z[0, ::20]))
    log('row 1 every 20th cell: ' + ' '.join(f'{v:.1f}' for v in Z[1, ::20]))
    nod = np.isnan(Z); low = nod | (Z <= 0.3)
    lab, _ = ndimage.label(low); edge = np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]]); edge = edge[edge > 0]
    sea = np.isin(lab, edge); del lab
    inland_void = nod & ~sea
    if inland_void.any():
        fill = ndimage.grey_erosion(np.where(nod, 1e4, Z), size=7); Z = np.where(inland_void, fill, Z)
    Z = np.where(np.isnan(Z), -2.0, Z).astype(np.float32)
    # the lidar surface before any hydraulic edit (channel burn, crossing notches, depression breaching): the road crest for the freeboard rule
    # (proto/prototype.py).  Notches lower the road cells at crossings, so the model DEM must never be used for road height.
    Z_RAW = Z.copy(); ZMAX10 = np.where(np.isfinite(ZMAX10), np.maximum(ZMAX10, Z_RAW), Z_RAW).astype(np.float32)
    log(f'grid {ny} x {nx} = {ny * nx / 1e6:.2f} M cells at {RES:g} m; sea {sea.mean() * 100:.1f}%')
    from pyproj import Transformer
    tr = Transformer.from_crs(26986, 4326, always_xy=True)
    xc = x0 + (np.arange(nx) + 0.5) * RES; yc = y1 - (np.arange(ny) + 0.5) * RES
    lon_c, _ = tr.transform(xc, np.full(nx, (y0 + y1) / 2)); _, lat_c = tr.transform(np.full(ny, (x0 + x1) / 2), yc)
    lon_c, lat_c = np.asarray(lon_c), np.asarray(lat_c)
    SHIFT = rain_shift(); lon_r, lat_r = lon_c, lat_c      # where the rain is read (= the cells themselves unless LF_RAIN_SHIFT_M)
    if SHIFT:
        if os.environ.get('LF_RAIN_GAUGE') or int(os.environ.get('LF_RAIN_DT', '60') or 60) < 60:
            raise SystemExit('LF_RAIN_SHIFT_M cannot be combined with LF_RAIN_GAUGE or LF_RAIN_DT')
        lon_r, _ = tr.transform(xc - SHIFT[0], np.full(nx, (y0 + y1) / 2 - SHIFT[1])); _, lat_r = tr.transform(np.full(ny, (x0 + x1) / 2 - SHIFT[0]), yc - SHIFT[1])
        lon_r, lat_r = np.asarray(lon_r), np.asarray(lat_r); log(f'LF_RAIN_SHIFT_M {SHIFT}: rain read {SHIFT[0]:+.0f} m E, {SHIFT[1]:+.0f} m N of each cell, i.e. the storm is moved by that much')
    # NLCD impervious
    IMP = np.zeros((ny, nx), np.float32)
    try:
        from PIL import Image
        I10 = np.zeros((ny10, nx10), np.float32); got = 0
        for key, v in need:
            try: a = np.asarray(Image.open(hf_hub_download(REPO, f'data/nlcd10/{key}.png', repo_type='dataset', token=TOK))).astype(np.float32)
            except Exception: continue
            paste(I10, a, v); got += 1
        IMP = ((np.repeat(np.repeat(I10, m10, 0), m10, 1)[:ny, :nx] if FINE else I10[:ny * k, :nx * k].reshape(ny, k, nx, k).mean(axis=(1, 3)))
               .astype(np.float32) / 100); del I10
        log(f'NLCD impervious: {got}/{len(need)} tiles, mean {IMP.mean() * 100:.1f}% paved')
    except Exception as e:
        log('NLCD unavailable:', repr(e)[:120])
    # ---- LF_IMP_FILE (opt-in; docs/proto/imp/PREREG.md): impervious share from a 1 m land-cover grid aggregated to 20 m
    #      (proto/ccap_imp.py: C-CAP 2016 high-resolution, class 2 "Impervious") in place of NLCD; same use downstream (CN, Manning) ----
    if os.environ.get('LF_IMP_FILE'):
        D_ = np.load(os.environ['LF_IMP_FILE']); bx_ = [float(v) for v in D_['box']]; r_ = float(D_['res_m'])
        if abs(r_ - RES) > 1e-6: raise SystemExit(f'LF_IMP_FILE is at {r_} m, the run at {RES} m')
        c0_, r0_ = (x0 - bx_[0]) / r_, (bx_[3] - y1) / r_
        if min(c0_, r0_) < 0 or abs(c0_ - round(c0_)) > 1e-6 or abs(r0_ - round(r0_)) > 1e-6 or round(r0_) + ny > D_['imp'].shape[0] or round(c0_) + nx > D_['imp'].shape[1]:
            raise SystemExit(f'LF_IMP_FILE grid {bx_} does not cover / align with the run box {BOX}')
        IMP_N = IMP; IMP = D_['imp'][int(round(r0_)):int(round(r0_)) + ny, int(round(c0_)):int(round(c0_)) + nx].astype(np.float32) / 100
        log(f"LF_IMP_FILE: impervious from {os.path.basename(os.environ['LF_IMP_FILE'])}: mean {IMP.mean() * 100:.1f}% (NLCD {IMP_N.mean() * 100:.1f}%)")
    # ---- LF_IMP_FILE (end) ----
    # grids from HF (soils, channels) cut to the box (w4 hf_grid)
    def hf_grid(name, meta_name, fields):
        D = np.load(hf_hub_download(REPO, f'data/{name}', repo_type='dataset', token=TOK)); M = json.load(open(hf_hub_download(REPO, f'data/{meta_name}', repo_type='dataset', token=TOK)))
        sx0, sy0, sx1, sy1 = M['box']; sres = M['res_m']
        if not (x0 >= sx0 - 1 and y0 >= sy0 - 1 and x1 <= sx1 + 1 and y1 <= sy1 + 1): raise RuntimeError(f'{name}: run box outside the grid')
        rr_ = np.clip(((sy1 - (y1 - (np.arange(ny) + 0.5) * RES)) / sres).astype(int), 0, M['shape'][0] - 1)
        cc_ = np.clip(((x0 + (np.arange(nx) + 0.5) * RES - sx0) / sres).astype(int), 0, M['shape'][1] - 1)
        return {f: D[f][rr_][:, cc_] for f in fields}
    water = sea.copy(); chan = np.zeros((ny, nx), bool); burn = np.zeros((ny, nx), np.float32); CW = np.zeros((ny, nx), np.float32); CD = np.zeros((ny, nx), np.float32)
    SGC = os.environ.get('LF_SGC', '0') == '1'
    if os.environ.get('LF_CHAN', 'vol') != 'none':
        try:
            _CHD = os.environ.get('LF_CHANNELS', 'channels30')     # AQUEDUCT1 (opt-in): channels30_v2 = no buried aqueducts
            CH = hf_grid(f'{_CHD}/channels30.npz', f'{_CHD}/channels30_meta.json', ['chan', 'water', 'width', 'depth'])
            water |= CH['water'].astype(bool); chan = CH['chan'].astype(bool) & ~sea
            CW = np.where(chan, CH['width'].astype(np.float32), 0); CD = np.where(chan, CH['depth'].astype(np.float32), 0)
            if FINE and os.environ.get('LF_FINE_CHAN'):   # P1 fine grids (PREREG Amendment 1): the 30 m channel raster is ~30 m wide at 1 m; take the
                chan, CW, CD = fine_channels(json.load(open(os.environ['LF_FINE_CHAN'])), BOX, RES, ny, nx)     # flowlines at the run grid instead
                chan &= ~sea; CW = np.where(chan, CW, 0).astype(np.float32); CD = np.where(chan, CD, 0).astype(np.float32)
                log(f"LF_FINE_CHAN: {int(chan.sum()):,} channel cells from {os.path.basename(os.environ['LF_FINE_CHAN'])} (width >= {FINE_CHAN_R:g} x RES)")
            burn = (CD * np.minimum(CW / RES, 1.0)).astype(np.float32)          # w4 SUBGRID=0: volume-equivalent channel depth
            if not SGC: Z = np.where(chan, Z - burn, Z).astype(np.float32)     # LF_SGC=1: rivers go in LISFLOOD-FP's sub-grid channel model instead
            log(f'channels: {int(chan.sum()):,} cells burnt, mean {float(burn[chan].mean()) if chan.any() else 0:.2f} m (volume-equivalent)')
        except Exception as e:
            log('no channel grid, rivers unburnt:', repr(e)[:120])
    # culverts are not in the lidar DEM: road fill over a culvert is a dam (USGS lidar base spec).  Open a notch at every mapped crossing
    # to the lowest ground within LF_BREACH_M (default 40 m), so water passes under the road as it does through the culvert.
    # LF_BREACH_SIZED=1: where the NAACC survey gives the culvert (shape, span, rise), the notch is sized to it (sized_notch): cut no deeper
    # than the surveyed invert (crest - fill - rise) and given the Manning n at which the 3x3-cell notch passes the HDS-5 capacity of the
    # real barrel(s); crossings without a size (and bridges) keep the default full opening.
    nb = 0; NOV = np.full((ny, nx), np.nan, np.float32); XG = []; nsized = 0
    XPROT = None
    if os.environ.get('LF_XINGS_BLOCKED', '0') in ('1', '2'):      # opt-in (what-if scenarios; 2 = PREREG_BLOCKED_V2): culverts full / blocked, sim/colab/w9_lisflood.py block_crossings
        try:
            xp = os.environ.get('LF_CROSSINGS') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'network', 'crossings_all.json')
            XJ = json.load(open(xp)); C = XJ['columns']; il, ia = C.index('lon'), C.index('lat')
            from pyproj import Transformer
            tf = Transformer.from_crs(4326, 26986, always_xy=True)
            rows_x = [dict(zip(C, r_)) for r_ in XJ['rows'] if r_[il] is not None and not is_bridge(dict(zip(C, r_)))]
            xx, yy = tf.transform([r_['lon'] for r_ in rows_x], [r_['lat'] for r_ in rows_x])
            Z, XPROT, XG = block_crossings(Z, rows_x, xx, yy, BOX, RES, int(math.ceil(float(os.environ.get('LF_XING_BLOCK_M', '40')) / RES)),
                                           mode=int(os.environ['LF_XINGS_BLOCKED']), burn=None if SGC else burn)
            log(f"LF_XINGS_BLOCKED={os.environ['LF_XINGS_BLOCKED']}: {len(XG)} culverts / small crossings closed (road fill kept as a dam, no notch, never carved); bridges stay open")
        except Exception as e:
            raise SystemExit(f'LF_XINGS_BLOCKED=1 failed: {e!r}')
    if os.environ.get('LF_BREACH_XINGS', '1') == '1' and XPROT is None:
        try:
            SIZED = os.environ.get('LF_BREACH_SIZED', '0') == '1'
            xp = os.environ.get('LF_CROSSINGS') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'network', 'crossings_all.json')
            XJ = json.load(open(xp)); C = XJ['columns']; il, ia = C.index('lon'), C.index('lat')
            from pyproj import Transformer
            tf = Transformer.from_crs(4326, 26986, always_xy=True)
            rows_x = [dict(zip(C, r_)) for r_ in XJ['rows'] if r_[il] is not None]
            if os.environ.get('LF_XING_SKIP'):     # opt-in (AQUEDUCT1 Amendment 3): no notch at the listed crossings (road over a buried aqueduct)
                _sk = set(json.load(open(os.environ['LF_XING_SKIP']))['ids']); _n0 = len(rows_x); rows_x = [r_ for r_ in rows_x if r_['id'] not in _sk]
                log(f"LF_XING_SKIP: {_n0 - len(rows_x)} crossings left without a notch ({os.environ['LF_XING_SKIP']})")
            xx, yy = tf.transform([r_['lon'] for r_ in rows_x], [r_['lat'] for r_ in rows_x])
            kw = int(math.ceil(float(os.environ.get('LF_BREACH_M', '40')) / RES))
            NFIX = os.environ.get('LF_NOTCH_FIX', '0') == '1'     # opt-in: notches read the un-notched DEM and are joined to their outlet (open_crossings)
            Z, NOV, XG = open_crossings(Z, rows_x, xx, yy, BOX, RES, kw, SIZED, fix=NFIX); nb = len(XG); nsized = sum(1 for g in XG if g['n_eq'] is not None)
            if os.environ.get('LF_XINGS_PARTIAL'):     # opt-in (parametric study, docs/proto/phase1/PARAMETRIC_PREREG.md): partly blocked culverts
                Z, XPROT, npb = partial_block(Z, XG, rows_x, xx, yy, BOX, RES, float(os.environ['LF_XINGS_PARTIAL']), os.environ.get('LF_XINGS_SET', 'all'))
                log(f"LF_XINGS_PARTIAL={os.environ['LF_XINGS_PARTIAL']} ({os.environ.get('LF_XINGS_SET', 'all')}): {npb} culvert notches raised; bridges stay open")
            log(f'crossings: {nb} road fills opened to the lowest ground within {kw * RES:.0f} m' + (f'; {nsized} sized to the NAACC culvert (LF_BREACH_SIZED)' if SIZED else '')
                + (f"; LF_NOTCH_FIX=1: levels from the un-notched DEM, {sum(1 for g in XG if g.get('outlet_cells'))} notches joined to their outlet ({sum(g.get('outlet_cells', 0) for g in XG)} cells)" if NFIX else ''))
        except Exception as e:
            log('crossing breach skipped:', repr(e)[:150])
    BLDG = None
    if os.environ.get('LF_BUILDINGS'):   # opt-in (P1.3, docs/proto/finegrid/PREREG_P13_BUILDINGS.md): building outlines as obstacles
        fp = hf_hub_download(REPO, 'data/finegrid/' + os.environ['LF_BUILDINGS'][3:], repo_type='dataset', token=TOK) if os.environ['LF_BUILDINGS'].startswith('hf:') else os.environ['LF_BUILDINGS']
        keep = water | chan | sea
        for g in XG: keep[g['r0']:g['r1'], g['c0']:g['c1']] = True      # rivers, open water and crossing notches are never blocked
        rm_ = float(os.environ.get('LF_BUILDING_ROAD_M', '0') or 0)     # Amendment 3 (opt-in): road strips stay open through outlines
        if rm_ > 0: RC_ = road_cells(BOX, RES, rm_); log(f'LF_BUILDING_ROAD_M={rm_:g}: {int(RC_.sum()):,} road cells never raised'); keep = keep | RC_
        Z, BLDG, binfo = raise_buildings(Z, json.load(open(fp)), BOX, RES, keep, float(os.environ.get('LF_BUILDING_H', '10')),
                                         roof=os.environ.get('LF_BUILDING_ROOF', 'lidar'))
        log(f"LF_BUILDINGS: {binfo['cells']:,} cells raised {binfo['h_m']:g} m from {binfo['n_used']:,} of {binfo['n']:,} outlines "
            f"({binfo['area_share']:.2f} of the outline area as whole cells; {binfo['kept_cells']:,} cells left open: river / water / notch)")
    CURB = None
    if os.environ.get('LF_CURBS', '0') == '1':   # opt-in (docs/proto/curbs/PREREG_CURBS1.md): MassDOT Road Inventory curbs as low walls, fine grids only
        if RES > 1.0 + 1e-9: log(f'LF_CURBS skipped: the run is at {RES:g} m; curbs are for grids of 1 m or finer')
        else:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_curbs
            keep_c = water | chan | sea
            for g in XG: keep_c[g['r0']:g['r1'], g['c0']:g['c1']] = True     # rivers, open water and crossing notches are never raised
            if BLDG is not None: keep_c = keep_c | BLDG
            Z, CURB, cinfo = lf_curbs.burn(Z, lf_curbs.load(os.environ.get('LF_CURBS_FILE') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'proto', 'curbs', 'road_inventory_d3.json.gz')),
                                           BOX, RES, keep_c, float(os.environ.get('LF_CURB_H', '0.15')), float(os.environ.get('LF_CURB_RIDGE', '0.10')))
            log(f"LF_CURBS: {cinfo['cells']:,} cells raised (mean {cinfo['mean_lift_m']} m) on {cinfo['walled']:,} of {cinfo['sides']:,} curbed road-side stretches; "
                f"{cinfo['skipped_ridge']:,} already hold a lidar ridge >= {cinfo['ridge_m']:g} m, {cinfo['skipped_nodata']:,} off the grid")
    DAMS = None
    if os.environ.get('LF_DAMS', '0') == '1':      # opt-in: dams / mill ponds / lake outlets hold their pool (sim/colab/lf_dams.py)
        if SGC: log('LF_DAMS skipped: not set up for the sub-grid channel model (LF_SGC=1)')
        else:
            try:
                sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_dams
                Z, water, DAMS = lf_dams.apply(Z, Z_RAW, ZMAX10, water, chan, CW, BOX, RES, log=log)
            except Exception as e:
                log('LF_DAMS failed, running without dams:', repr(e)[:300]); DAMS = None
    if os.environ.get('LF_CHAN_ENFORCE', '0') == '1' and chan.any():   # opt-in: flowlines (incl. buried conduits) carved as conveyance, enforce_channels
        CM = chan.copy()
        for g in XG:
            if not g.get('blocked'): CM[g['r0']:g['r1'], g['c0']:g['c1']] = True     # the crossing notches sit on the flowline
        if DAMS: CM &= ~DAMS['protect']
        if XPROT is not None: CM &= ~XPROT
        Z, _, st_ = enforce_channels(Z, CM, float(os.environ.get('LF_CHAN_ENFORCE_MAX', '10')))
        log(f"LF_CHAN_ENFORCE=1: {st_['cells']:,} of {st_['chan_cells']:,} channel cells lowered (mean {st_['mean_cut_m']} m, max {st_['max_cut_m']} m, cap {st_['cap_m']} m), "
            f"{st_['corner_cells_added']} corner steps closed")
    DOM = None
    if os.environ.get('LF_DOMAIN', 'box') == 'basin':  # opt-in watershed-shaped domain (sim/colab/lf_domain.py): cells outside the basin mask become walls before breaching
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_domain
        DOM = lf_domain.prepare(lf_domain.load(os.environ['LF_DOMAIN_FILE']), Z, BOX, RES, d4=os.environ.get('LF_BREACH_D4', '1') == '1', log=log)
        Z = np.where(DOM['mask'], Z, lf_domain.WALL).astype(np.float32)
    carved = np.zeros((ny, nx), bool)
    _bprot = lambda P_, B_: P_ if B_ is None else (B_ if P_ is None else (P_ | B_))     # LF_BUILDINGS: breaching never cuts a building
    if os.environ.get('LF_BREACH_DEPRESSIONS', '1') == '1':
        t_ = time.time(); mcc = os.environ.get('LF_BREACH_CHAN_MAX')
        D4 = os.environ.get('LF_BREACH_D4', '1') == '1'     # carve 4-connected outlets (the solver's face fluxes; default since 22 Oct 2026); LF_BREACH_D4=0 restores the old 8-connected carving
        Z, carved, st_ = breach_depressions(Z, float(os.environ.get('LF_BREACH_MAX', '4')), chan if mcc else None, float(mcc) if mcc else None, d4=D4, protect=_bprot((DAMS['protect'] | XPROT) if (DAMS and XPROT is not None) else DAMS['protect'] if DAMS else XPROT, BLDG if CURB is None else (CURB if BLDG is None else (BLDG | CURB))))
        log(f'depressions ({"4" if D4 else "8"}-connected): {st_["cells"]:,} cells carved (mean {st_["mean_cut_m"]} m, max {st_["max_cut_m"]} m), {st_["kept_deep"]} basins deeper than the cap kept'
            + (f', {st_["chan_deep_cut"]} channel pits cut deeper than the cap (LF_BREACH_CHAN_MAX={mcc})' if mcc else '') + f', {time.time() - t_:.0f}s')
    loss = None
    if os.environ.get('LF_LOSS', 'none') == 'fc':      # rain-excess approximation of w4's losses: steady soil rate + storm drains
        try:
            SO = hf_grid('soils30/soils30.npz', 'soils30/soils30_meta.json', ['hydgrp', 'wtd'])
            grp = np.where(SO['hydgrp'] >= 5, 4, SO['hydgrp']).astype(np.int64); grp[(SO['wtd'] < 25) & (grp > 0)] = 4
            FC = np.array([3.0, 25.4, 12.7, 6.4, 2.5], np.float32)[grp]
            loss = np.where(water, 0.0, FC * (1.0 - 0.9 * IMP) + np.where(IMP > 0.05, 7.0 * IMP, 0.0)).astype(np.float32)   # mm/h
            log(f'LF_LOSS=fc: mean loss {float(loss.mean()):.1f} mm/h subtracted from each hour of rain')
        except Exception as e:
            raise SystemExit(f'LF_LOSS=fc needs soils30: {e!r}')
    CNG = None
    if os.environ.get('LF_LOSS', 'none') == 'cn':      # NRCS curve number (TR-55): cumulative rain excess per cell, the standard event-loss method
        SO = hf_grid('soils30/soils30.npz', 'soils30/soils30_meta.json', ['hydgrp', 'wtd'])
        grp = np.where(SO['hydgrp'] >= 5, 4, SO['hydgrp']).astype(np.int64); grp[(SO['wtd'] < 25) & (grp > 0)] = 4
        CNP = np.array([77.0, 36.0, 60.0, 73.0, 79.0], np.float32)[grp]        # pervious: woods/grass mix, good condition, HSG A-D (TR-55 table 2-2); 0 = unknown -> C/D
        CNG = IMP * 98.0 + (1.0 - IMP) * CNP
        amc = os.environ.get('LF_CN_AMC', 'II')
        if amc == 'auto':    # opt-in: AMC I/II/III from 5-day antecedent MRMS rain, NEH-4 thresholds (sim/colab/lf_antecedent.py, docs/proto/runoff/AMC.md)
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_antecedent
            amc, p5_, _ = lf_antecedent.resolve(S['t0'], lat_c, lon_c, log=log)
            os.environ['LF_CN_AMC_RESOLVED'] = f'{amc} (P5 {p5_:.1f} mm)'; log(f'LF_CN_AMC=auto: 5-day antecedent rain {p5_:.1f} mm -> AMC {amc}')
        # ---- begin LF_CN_AMC=nwm (opt-in; NWM SOILSAT_TOP at t0 -> continuous CN between CN(I) and CN(III); sim/colab/lf_nwm_soil.py,
        #      docs/proto/runoff/NWM_AMC_PREREG.md). Not entered unless LF_CN_AMC=nwm: the default path is unchanged. ----
        if amc == 'nwm':
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_nwm_soil
            th_, src_ = lf_nwm_soil.resolve(os.environ.get('STORM', ''), S['t0'], log=log); CN2_ = CNG
            CNG = lf_nwm_soil.cn_nwm(CN2_, th_).astype(np.float32); pos_ = float(np.mean(lf_nwm_soil.position(CNG, CN2_)[~water]))
            os.environ['LF_CN_AMC_RESOLVED'] = f'nwm SOILSAT_TOP {th_:.4f} (cal {lf_nwm_soil.THETA_CAL}), mean CN {float(CN2_[~water].mean()):.2f} -> {float(CNG[~water].mean()):.2f}, I-III position {pos_:.3f}'
            log(f'LF_CN_AMC=nwm: SOILSAT_TOP {th_:.4f} from {src_} -> ' + os.environ['LF_CN_AMC_RESOLVED']); amc = 'nwm'
        # ---- end LF_CN_AMC=nwm ----
        if os.environ.get('LF_CN_FROZEN', '0') == '1':   # opt-in (what-if scenarios): frozen ground sheds rain like pavement (concrete frost): every land cell
            CNG = np.full_like(CNG, 98.0); amc = 'frozen'; log('LF_CN_FROZEN=1: frozen ground, every land cell at the paved CN 98 before the scale')
        elif os.environ.get('LF_CN_FROZEN') == 'knisel':   # opt-in (parametric study): Knisel (1980, CREAMS) / SWAT frozen-soil rule, CN 95 where the
            CNG = np.where(CNG <= 80.0, 95.0, 98.0).astype(np.float32); amc = 'frozen (Knisel)'   # unfrozen CN <= 80, else 98; before the scale like every CN
            log('LF_CN_FROZEN=knisel: frozen ground, CN 95 where unfrozen CN <= 80, else 98, before the scale')
        if amc == 'I': CNG = 4.2 * CNG / (10.0 - 0.058 * CNG)                    # dry antecedent conditions (Chow et al. 1988); explicit LF_CN_AMC=I or auto
        if amc == 'III': CNG = 23.0 * CNG / (10.0 + 0.13 * CNG)                  # wet antecedent conditions (Chow et al. 1988)
        CNG = np.clip(CNG * float(os.environ.get('LF_CN_SCALE', '1')), 30, 98); CNG = np.where(water, 100.0, CNG).astype(np.float32)
        log(f'LF_LOSS=cn: AMC {amc}, mean CN {float(CNG[~water].mean()):.1f} (HSG A-D + NLCD impervious)')
    CNP_D = None
    if os.environ.get('LF_LOSS', 'none') == 'cn_dcia':   # opt-in: connected pavement sheds rain minus depression storage, CN on the pervious part only (cn_dcia_excess)
        SO = hf_grid('soils30/soils30.npz', 'soils30/soils30_meta.json', ['hydgrp', 'wtd'])
        grp = np.where(SO['hydgrp'] >= 5, 4, SO['hydgrp']).astype(np.int64); grp[(SO['wtd'] < 25) & (grp > 0)] = 4
        CNP_D = np.array([77.0, 36.0, 60.0, 73.0, 79.0], np.float32)[grp]      # same pervious CN table as LF_LOSS=cn
        log(f"LF_LOSS=cn_dcia: DCIA {os.environ.get('LF_DCIA', 'sutherland')}, impervious depression storage {os.environ.get('LF_DCIA_IA', '2')} mm, "
            f"AMC {os.environ.get('LF_CN_AMC', 'II')}, pervious CN x {os.environ.get('LF_CN_SCALE', '1')}")
    # ---- begin LF_LOSS=ga (opt-in; Green-Ampt soak-in on the unpaved share from SSURGO, sim/colab/lf_greenampt.py,
    #      docs/proto/runoff/PREREG_GA1.md). Not entered unless LF_LOSS=ga: the default path is unchanged. ----
    GA = None
    if os.environ.get('LF_LOSS', 'none') == 'ga':
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_greenampt
        if float(os.environ.get('LF_INFIL_MMH', '4')) != 0: raise SystemExit('LF_LOSS=ga replaces the constant soak-in: set LF_INFIL_MMH=0')
        SO = hf_grid('soils30/soils30.npz', 'soils30/soils30_meta.json', ['hydgrp', 'wtd'])
        GM = json.load(open(hf_hub_download(REPO, 'data/soils_ga/ga_params.json', repo_type='dataset', token=TOK)))
        MK = np.load(hf_hub_download(REPO, 'data/soils_ga/mukey30_d3.npz', repo_type='dataset', token=TOK))['mukey']
        gx0, gy0, gx1, gy1 = GM['box']; gres = GM['res_m']
        if not (x0 >= gx0 - 1 and y0 >= gy0 - 1 and x1 <= gx1 + 1 and y1 <= gy1 + 1): raise SystemExit('LF_LOSS=ga: run box outside the SSURGO grid (District 3 only)')
        rr_ = np.clip(((gy1 - (y1 - (np.arange(ny) + 0.5) * RES)) / gres).astype(int), 0, MK.shape[0] - 1)
        cc_ = np.clip(((x0 + (np.arange(nx) + 0.5) * RES - gx0) / gres).astype(int), 0, MK.shape[1] - 1)
        Kg_, Pg_, Dg_, gst_ = lf_greenampt.params_grid(MK[rr_][:, cc_], GM['params'], SO['hydgrp'], SO['wtd'],
                                                       float(os.environ.get('LF_GA_KFACTOR', '0.5')), float(os.environ.get('LF_GA_SE0', '0.5')))
        GA = (Kg_, Pg_, Dg_); os.environ['LF_GA_RESOLVED'] = json.dumps(gst_)
        log(f'LF_LOSS=ga: unpaved K mean {gst_["k_mean"]:.1f} mm/h (median {gst_["k_median"]:.1f}, {100 * gst_["k_fallback_share"]:.0f}% from HSG), '
            f'suction mean {gst_["psi_mean"]:.0f} mm, dtheta mean {gst_["dtheta_mean"]:.3f}, shallow water table {100 * gst_["shallow_wt_share"]:.0f}%')
    # ---- end LF_LOSS=ga ----
    # MRMS hourly (w4 mrms_hour): AWS Pass2 by default, IEM mtarchive (Pass2 / GaugeCorr_QPE_01H) before Oct 2020 or when AWS lacks the hour
    gp = f'{WORK}/q_{PRIV}.grib2'; PRODUCTS = {}
    def mrms_hour(ts):
        if ts.strftime('%Y-%m-%d') < MRMS_AWS_FIRST:            # MRMS_SRC1: before AWS, the staged dynamical.org copy first (IEM mtarchive gone)
            v_ = mrms_npz_hour(ts, lat_r, lon_r)
            if v_ is not None:
                PRODUCTS[ts.strftime('%Y-%m-%dT%H:%MZ')] = 'dynamical GaugeCorr_QPE_01H'; return v_
        raw_, lab, url = mrms_fetch_raw(ts, mrms_http_fetch, os.environ.get('LF_MRMS_DIR'))
        PRODUCTS[ts.strftime('%Y-%m-%dT%H:%MZ')] = lab
        return mrms_sample(raw_, lat_r, lon_r, gp)
    t0 = pd.Timestamp(S['t0']); hours = [t0 + pd.Timedelta(hours=h + 1) for h in range(S['hours'])]
    RAIN, MISSING = [], []
    if S.get('rain_src') == 'design':    # Atlas 14 design storm (sim/colab/lf_design.py): no observed rain is read
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_design
        RAIN = lf_design.design_rain(S['design_T'], lat_c, lon_c, S['hours'], log=log)
    elif S.get('rain_src') == 'stage4':  # NCEP Stage IV hourly (sim/colab/lf_stage4.py): storms before the MRMS record
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_stage4
        RAIN = lf_stage4.rain(os.environ.get('STORM', ''), lat_c, lon_c, hours, log=log)
    elif S.get('rain_src') == 'hrrr':      # LF_RAIN=hrrr: NOAA HRRR forecast buckets; forecast hour fh = model hour fh - 1 (hrrr_rain.py), zero rain after the horizon (drain-down)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import hrrr_rain
        SP = int(S.get('spinup_h') or 0)
        for ts in hours[:SP]:                                    # LF_SPINUP_H: observed MRMS hours before the cycle (zero when the hour is not on AWS yet)
            try: RAIN.append(mrms_hour(ts))
            except Exception as e: log('  spin-up: no MRMS', ts, repr(e)[:80]); RAIN.append(np.zeros((ny, nx), np.float32)); MISSING.append(ts.strftime('%Y-%m-%dT%H:%MZ'))
        if SP: log(f'spin-up: {SP} observed MRMS hours before the cycle, {float(np.stack(RAIN).sum(0).max()) if RAIN else 0:.0f} mm max')
        init, H = pd.Timestamp(S['hrrr_init']), int(S['hrrr_hours']); nh = min(H, S['hours'] - SP)
        m1 = None
        for fh in range(1, nh + 1):
            m1 = hrrr_rain.apcp(init, fh)
            if m1 is not None: break
        if m1 is None: raise SystemExit(f'no HRRR APCP on AWS for the {init:%Y-%m-%d %H}z cycle')
        XX, YY = np.meshgrid(xc - SHIFT[0], yc - SHIFT[1]) if SHIFT else np.meshgrid(xc, yc); sampler = hrrr_rain.LccGrid(m1).bilinear(XX, YY); del XX, YY
        F = hrrr_rain.hourly(init, nh, sampler, log=log)
        for k_, v_ in enumerate(F):
            if v_ is None: MISSING.append((init + pd.Timedelta(hours=k_ + 1)).strftime('%Y-%m-%dT%H:%MZ')); v_ = np.zeros((ny, nx), np.float32)
            RAIN.append(v_)
        RAIN += [np.zeros((ny, nx), np.float32)] * (S['hours'] - SP - nh)
        log(f'HRRR {init:%Y-%m-%d %H}z: forecast hours 1-{nh} (cycle horizon {H} h), {S["hours"] - SP - nh} dry drain-down hours; window {sampler.window}')
        if os.environ.get('LF_NOWCAST') == '1':   # opt-in (docs/proto/forecast/NOWCAST_WINDOWS_PREREG.md part A): radar in the first hours.
            # Issue time tau = cycle + LF_NOWCAST_LAG_H (default 1 h, when the cycle is on the web): the hours ending <= tau are observed MRMS,
            # the next hour is the radar nowcast (proto/live_feeds advection), the hour after it half nowcast half HRRR, then HRRR.
            sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'proto'))
            import live_feeds as LFD, nowcast_hindcast as NH
            lag = int(os.environ.get('LF_NOWCAST_LAG_H', '1')); tau = (init + pd.Timedelta(hours=lag)).to_pydatetime()
            for k_ in range(lag):                            # hours ending init+1..tau: observed (MRMS Pass2)
                try: RAIN[SP + k_] = mrms_hour(init + pd.Timedelta(hours=k_ + 1))
                except Exception as e: log('  nowcast: observed hour missing', k_ + 1, repr(e)[:80])
            N_ = NH.nowcast_hourly(tau, LFD)
            if N_ is None: log('LF_NOWCAST: no radar frames at', tau, '-> HRRR kept')
            else:
                NV, nla, nlo, how_ = N_
                ii = np.abs(nla[:, None] - lat_c[None, :]).argmin(0); jj = np.abs(nlo[:, None] - lon_c[None, :]).argmin(0)
                for h_, w_ in NH.W_RADAR.items():
                    k_ = SP + lag + h_ - 1
                    if k_ < len(RAIN): RAIN[k_] = (w_ * NV[h_ - 1][np.ix_(ii, jj)] + (1 - w_) * RAIN[k_]).astype(np.float32)
                log(f'LF_NOWCAST: issue {tau:%Y-%m-%d %H:%M}Z, {lag} observed hour(s), radar nowcast ({how_}) for the next {len(NH.W_RADAR)} hours (weights {NH.W_RADAR})')
    else:
        for ts in hours:
            for kk in range(4):
                try: RAIN.append(mrms_hour(ts)); break
                except Exception as e:
                    if kk == 3: log('  no MRMS', ts, repr(e)[:80]); RAIN.append(np.zeros((ny, nx), np.float32)); MISSING.append(ts.strftime('%Y-%m-%dT%H:%MZ'))
                    else: time.sleep(5 + 10 * kk)
    RAIN = np.stack(RAIN)
    try: os.remove(gp)
    except OSError: pass
    if os.environ.get('LF_RAIN_SCALE'):     # ensemble hook (proto/ensemble.py): storm-wide multiplicative radar-rain error; unset = MRMS as is
        sc_ = float(os.environ['LF_RAIN_SCALE']); sp_ = int(S.get('spinup_h') or 0) if S.get('rain_src') == 'hrrr' else 0
        if sp_:     # 21 Dec (PREREG_DEM_CREST2 Amendment 1): on the HRRR path only the forecast hours are scaled; the observed spin-up stays
            RAIN = np.concatenate([RAIN[:sp_], RAIN[sp_:] * sc_]).astype(np.float32); log(f"LF_RAIN_SCALE {sc_:g}: HRRR forecast hours multiplied ({sp_} observed spin-up hours kept)")
        else:
            RAIN = (RAIN * sc_).astype(np.float32); log(f"LF_RAIN_SCALE {sc_:g}: all rain multiplied" + (' (HRRR, no spin-up)' if S.get('rain_src') == 'hrrr' else ' (MRMS)'))
    GAUGE = None
    if os.environ.get('LF_RAIN_GAUGE') and S.get('rain_src') != 'hrrr':     # opt-in: gauge-adjusted Pass2 (sim/colab/lf_raingauge.py, docs/proto/rain/RAIN.md)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_raingauge
        RAIN, GAUGE = lf_raingauge.adjust(RAIN, os.environ.get('STORM', 'sep2023'), lat_c, lon_c, os.environ['LF_RAIN_GAUGE'], log=log)
    SUB = None
    if int(os.environ.get('LF_RAIN_DT', '60') or 60) < 60 and S.get('rain_src') != 'hrrr':    # opt-in: radar timing inside each Pass2 hour (sim/colab/lf_subhourly.py, docs/proto/rain/RAIN.md)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_subhourly
        SUB = lf_subhourly.build(hours, int(os.environ['LF_RAIN_DT']), lat_c, lon_c, cache=os.environ.get('LF_MRMS_DIR'), log=log, pass2=RAIN)
    PHASE = None
    if os.environ.get('LF_PHASE') == '1':    # candidate C1 (docs/proto/prospective/storm_2026-11-13_watch.md): frozen precipitation kept out of the water
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_phase
        XX_, YY_ = np.meshgrid(xc - SHIFT[0], yc - SHIFT[1]) if SHIFT else np.meshgrid(xc, yc)
        RAIN, _swe, PHASE = lf_phase.apply(RAIN, hours, XX_, YY_, init=S.get('hrrr_init') if S.get('rain_src') == 'hrrr' else None,
                                           spinup=int(S.get('spinup_h') or 0) if S.get('rain_src') == 'hrrr' else 0, log=log)
        del XX_, YY_, _swe
    tot = RAIN.sum(0); log(f'rain: max {tot.max():.0f} mm, mean {tot.mean():.0f} mm over {len(hours)} h; missing {MISSING}')
    if tot.max() <= 0 and os.environ.get('LF_ALLOW_DRY') != '1': raise SystemExit('no rain data at all; refusing to run a dry storm')
    RAIN_OBS = RAIN.copy()
    if loss is not None: RAIN = np.maximum(RAIN - loss[None], 0).astype(np.float32); log(f'effective rain mean {RAIN.sum(0).mean():.0f} mm')
    if CNG is not None:
        Sx, Ia = cn_S_ia(CNG); P = np.cumsum(RAIN, axis=0)     # Ia = 0.2 S unless LF_CN_IA=0.05 (VOL1, opt-in)
        Q = np.where(P > Ia, (P - Ia) ** 2 / np.maximum(P - Ia + Sx, 1e-6), 0.0)
        RAIN = np.diff(np.concatenate([np.zeros_like(Q[:1]), Q]), axis=0).astype(np.float32)
        log(f'effective rain (CN) mean {RAIN.sum(0).mean():.0f} mm of {RAIN_OBS.sum(0).mean():.0f} mm ({100 * RAIN.sum() / max(RAIN_OBS.sum(), 1):.0f}%)')
    if GA is not None:     # LF_LOSS=ga (opt-in block above)
        RAIN, gst2_ = lf_greenampt.excess(RAIN, IMP, water, *GA, ia_imp=float(os.environ.get('LF_GA_IA', '2')))
        log(f"effective rain (Green-Ampt) mean {RAIN.sum(0).mean():.0f} mm of {RAIN_OBS.sum(0).mean():.0f} mm ({100 * (gst2_['kept_share'] or 0):.0f}% kept), "
            f"unpaved soak-in mean {gst2_['soaked_mean_mm']} mm")
    if CNP_D is not None:
        RAIN, dst_ = cn_dcia_excess(RAIN, IMP, CNP_D, water, float(os.environ.get('LF_CN_SCALE', '1')), os.environ.get('LF_CN_AMC', 'II'),
                                    float(os.environ.get('LF_DCIA_IA', '2')), os.environ.get('LF_DCIA', 'sutherland'))
        log(f"effective rain (CN+DCIA) mean {RAIN.sum(0).mean():.0f} mm of {RAIN_OBS.sum(0).mean():.0f} mm ({100 * RAIN.sum() / max(RAIN_OBS.sum(), 1):.0f}%); "
            f"mean impervious {100 * dst_['tia_mean']:.1f}%, connected {100 * dst_['dcia_mean']:.1f}%, mean pervious CN {dst_['cnp_mean']:.1f}")
    if PRODUCTS:
        cnt_ = {}
        for v_ in PRODUCTS.values(): cnt_[v_] = cnt_.get(v_, 0) + 1
        log(f'MRMS products (hours): {cnt_}')
    return dict(BLDG=BLDG, CURB=CURB, Z=Z, sea=sea, water=water, chan=chan, burn=burn, IMP=IMP, CN=CNG, RAIN=RAIN, rain_total=tot, missing=MISSING, rain_products=PRODUCTS, phase=PHASE, ny=ny, nx=nx, RAIN_OBS=RAIN_OBS, carved=carved, CW=CW, CD=CD, SGC=SGC,
                NOV=NOV, XG=XG, Z_RAW=Z_RAW, ZMAX10=ZMAX10, DAMS=DAMS, DOM=DOM, SUB=SUB, GAUGE=GAUGE)


# ======================================================================================================================
def lf_dams_weirfile(D):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_dams; return lf_dams.weirfile(D)


def lf_dams_report(D, Zm, FR, FT):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_dams; return lf_dams.report(D, Zm, FR, FT)


def main():
    global LOGP
    import pandas as pd
    t_all = time.time(); os.makedirs(WORK, exist_ok=True); LOGP = f'{WORK}/w9_log_{PRIV}.txt' if os.environ.get('SLURM_JOB_ID') else f'{WORK}/w9_log.txt'   # shared $LF_WORK on Turing: one log per job
    if os.environ.get('LF_PARITY') == '1':     # CPU/GPU parity settings (docs/proto/parity/PARITY.md); an explicit LF_INFIL_MODE / LF_INIT_TSTEP still wins
        os.environ.setdefault('LF_INFIL_MODE', 'rain'); os.environ.setdefault('LF_INIT_TSTEP', '1')
    BOX = tuple(float(v) for v in os.environ.get('BOX', '150000,905000,170000,925000').split(',')); RES = float(os.environ.get('RES', '20'))
    if os.environ.get('LF_DOMAIN', 'box') == 'basin': BOX = tuple(float(v) for v in json.load(open(os.environ['LF_DOMAIN_FILE']))['box'])   # the domain file sets the box
    STORM = os.environ.get('STORM', 'sep2023'); S = storm_cfg(STORM)
    if os.environ.get('T0'): S['t0'] = os.environ['T0']
    if os.environ.get('HOURS'): S['hours'] = int(os.environ['HOURS'])
    if os.environ.get('LF_RAIN', 'mrms') == 'hrrr':     # forecast rain: T0 = HRRR issue time, HOURS = horizon (or HOURS - drain-down) + LF_DRAIN_H dry hours
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import hrrr_rain
        if os.environ.get('LF_HRRR_INIT'): init = hrrr_rain.parse_init(os.environ['LF_HRRR_INIT']); H = hrrr_rain.horizon(init)
        else: init, H = hrrr_rain.latest_cycle()
        if init is None: raise SystemExit('LF_RAIN=hrrr: no complete HRRR cycle found on AWS')
        if os.environ.get('LF_HRRR_HOURS'): H = min(H, int(os.environ['LF_HRRR_HOURS']))       # use fewer forecast hours than the cycle has
        drain = int(os.environ.get('LF_DRAIN_H', '6'))
        if not os.environ.get('HOURS'): S['hours'] = H + drain
        S.update(t0=f'{init:%Y-%m-%dT%H:00Z}', rain_src='hrrr', hrrr_init=f'{init:%Y-%m-%dT%H:00}', hrrr_hours=min(H, S['hours']),
                 title=(S['title'] + ' · ' if STORM != 'forecast' else '') + f'NOAA HRRR forecast issued {init:%b %d %H}z')
        SP = int(os.environ.get('LF_SPINUP_H', '0') or 0)      # opt-in: start SP hours before the cycle on observed MRMS rain, so water that has
        if SP > 0:                                               # already fallen is on the ground when the forecast hours begin
            S.update(t0=f'{init - pd.Timedelta(hours=SP):%Y-%m-%dT%H:00Z}', hours=S['hours'] + SP, spinup_h=SP)
    RUN_DIR =os.environ.get('RUN_DIR', f'runs/{STORM}_lisflood_{RES:.0f}m'); TOK = os.environ.get('HF_TOKEN')
    run_name = RUN_DIR.rstrip('/').split('/')[-1]
    if not run_name.startswith(STORM + '_'): run_name = f'{STORM}_{run_name}'        # w6 takes the gauge storm id from run.split('_')[0]
    x0, y0, x1, y1 = BOX; SAVEINT = int(os.environ.get('LF_SAVEINT', '1800'))
    for mod, pkg in (('pygrib', 'pygrib'), ('pyproj', 'pyproj'), ('huggingface_hub', 'huggingface_hub'), ('PIL', 'pillow'), ('requests', 'requests')):
        try: __import__(mod)
        except ImportError: subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', pkg], check=False)
    gpu = shutil.which('nvidia-smi') is not None and subprocess.run(['nvidia-smi'], capture_output=True).returncode == 0
    if not shutil.which('nvcc') and os.path.exists('/usr/local/cuda/bin/nvcc'): os.environ['PATH'] += ':/usr/local/cuda/bin'
    want_cuda = gpu and shutil.which('nvcc') is not None
    DRAINS_ON = bool(os.environ.get('LF_DRAINS')) or os.environ.get('LF_DRAIN_DESIGN', '0') == '1'      # storm-drain sink (sim/colab/lf_drains.py)
    if os.environ.get('LF_FORCE_CPU') == '1' or (DRAINS_ON and want_cuda and os.environ.get('LF_DRAIN_ALLOW_CUDA', '0') != '1'):
        want_cuda = False; log('CPU build: ' + ('LF_FORCE_CPU=1' if os.environ.get('LF_FORCE_CPU') == '1' else 'the drain sink is run-tested on the CPU solver only (LF_DRAIN_ALLOW_CUDA=1 with a LF_PATCH_CUDA_SINK=1 build to try the GPU)'))
    # ---- LF_INLETS (begin; sim/colab/lf_inlets.py, docs/proto/drains/INLETS_PREREG.md) ----
    INLETS_ON = os.environ.get('LF_INLETS', '0') == '1'
    if INLETS_ON and DRAINS_ON: raise SystemExit('LF_INLETS and LF_DRAINS / LF_DRAIN_DESIGN both write the infilfile sink: use one')
    if INLETS_ON and want_cuda and os.environ.get('LF_DRAIN_ALLOW_CUDA', '0') != '1': want_cuda = False; log('CPU build: the LF_INLETS sink is run-tested on the CPU solver only')
    # ---- LF_INLETS (end) ----
    # ---- LF_DRAINNET (begin; proto/drainage/couple.py, docs/proto/drainage/SWMM_PLAN.md option (a)): mapped pipe network, chunked solver ----
    DRAINNET = os.environ.get('LF_DRAINNET', '').strip(); DRAINNET_REP = None
    if DRAINNET:
        if INLETS_ON or DRAINS_ON: raise SystemExit('LF_DRAINNET replaces LF_INLETS / LF_DRAINS (all write the infilfile sink): use one')
        if want_cuda: want_cuda = False; log('CPU build: LF_DRAINNET uses the patched infilfile sink, run-tested on the CPU solver only')
    # ---- LF_DRAINNET (end) ----
    log(f'w9 LISFLOOD-FP benchmark: {run_name} box {BOX} res {RES} m, {S["hours"]} h from {S["t0"]}; GPU {gpu}, nvcc {shutil.which("nvcc")}')
    # 1. get + build
    tb = time.time()
    if os.environ.get('LF_EXE'):      # offline compute nodes (proto/turing): a LISFLOOD-FP 8.2 built beforehand by setup_lisflood.sh; LF_EXE_CUDA=1 if it is the CUDA build
        exe, is_cuda, zp, ver, src_url = os.environ['LF_EXE'], os.environ.get('LF_EXE_CUDA', '0') == '1', os.environ['LF_EXE'], '8.2', 'https://doi.org/10.5281/zenodo.13121102'
    else:
        zp, ver, src_url = get_lisflood()
        srcroot = f'{WORK}/src'
        if not os.path.isdir(srcroot): extract_all(zp, srcroot)
        src = find_source(srcroot); log('source tree:', src)
        exe, is_cuda = build_lisflood(src, want_cuda)
    build_s = time.time() - tb; log(f'built {exe} (CUDA {is_cuda}) in {build_s:.0f}s')
    m = re.search(r'(\d+\.\d+(?:\.\d+)?)', ver or '') or re.search(r'v?(\d+\.\d+(?:\.\d+)?)', os.path.basename(zp))
    model = f'LISFLOOD-FP {m.group(1) if m else ver}'
    # 2. conventions probe
    # LF_STAGE (opt-in; proto/turing/run_plan_display.slurm, run_storm.slurm): 'solve' stops after the solver and leaves the raw results in
    # the run folder (GPU job); 'post' skips the solver and post-processes those results (CPU job, no GPU held idle). Unset = both.
    STAGE = os.environ.get('LF_STAGE', '')
    if STAGE not in ('', 'solve', 'post'): raise SystemExit(f'LF_STAGE must be solve or post, not {STAGE!r}')
    STAGEF = f'{WORK}/run_{run_name}/stage_solve.json'
    if STAGE == 'post':
        if not os.path.exists(STAGEF): raise SystemExit(f'LF_STAGE=post: no finished solve stage ({STAGEF})')
        P = json.load(open(STAGEF))['probe']; log('LF_STAGE=post: probe result from the solve stage, solver not run')
    else:
        try: P = probe(exe, is_cuda)
        except Exception as e: log('probe failed, assuming forward / y-ascending / mm:', repr(e)[:200]); P = dict(flip_y=False, flip_x=False, scale=1.0, convention='forward', failed=repr(e)[:200])
    scale = P.get('scale') or 1.0
    if not (np.isfinite(scale) and 1e-4 < scale < 1e4): scale = 1.0
    if abs(scale - 1) > 0.2: log(f'WARNING: probe depth {scale:.3f} x expected; rain will be divided by it')
    # 3. inputs
    I = build_inputs(BOX, RES, S, TOK); ny, nx = I['ny'], I['nx']
    edge_report(I['Z'], 'model DEM'); log('model row 0 every 20th cell: ' + ' '.join(f'{v:.1f}' for v in I['Z'][0, ::20]))
    log(f"edge flags: sea N/S/W/E {int(I['sea'][0].sum())}/{int(I['sea'][-1].sum())}/{int(I['sea'][:, 0].sum())}/{int(I['sea'][:, -1].sum())}, "
        f"chan {int(I['chan'][0].sum())}/{int(I['chan'][-1].sum())}/{int(I['chan'][:, 0].sum())}/{int(I['chan'][:, -1].sum())}, "
        f"water {int(I['water'][0].sum())}/{int(I['water'][-1].sum())}/{int(I['water'][:, 0].sum())}/{int(I['water'][:, -1].sum())}, "
        f"rain total row 0 mean {float(I['RAIN'][:, 0].sum(0).mean()):.0f} mm vs box {float(I['RAIN'].sum(0).mean()):.0f} mm")
    SURR = None
    if os.environ.get('LF_SURR_SAVE') == '1':      # opt-in: inputs for the flood surrogate (proto/surrogate/dataset.py); kept outside wd, copied to out/ below
        SURR = os.environ.get('LF_SURR_OUT') or f'{WORK}/surr_inputs_{run_name}.npz'; os.makedirs(os.path.dirname(os.path.abspath(SURR)), exist_ok=True)
        log('LF_SURR_SAVE:', surr_pack(SURR, I, BOX, RES, S, int(os.environ.get('LF_SURR_RAIN_COARSEN', '5'))))
    if os.environ.get('LF_INPUTS_ONLY') == '1': log('LF_INPUTS_ONLY: stopping after the inputs'); return
    wd = f'{WORK}/run_{run_name}'
    if STAGE != 'post': shutil.rmtree(wd, ignore_errors=True); os.makedirs(f'{wd}/results')     # post: keep the solver's results/
    DOM = I.get('DOM'); MSK = DOM['mask'] if DOM else None
    write_asc(f'{wd}/dem.asc', I['Z'] if DOM is None else np.where(MSK, I['Z'], np.nan), x0, y0, RES)     # LF_DOMAIN=basin: NODATA outside the mask (LISFLOOD-FP walls)
    LC = None
    if os.environ.get('LF_N_LANDCOVER', '0') == '1':
        LC, cov = nlcd_landcover(BOX, RES, ny, nx)
        if LC is None: log('LF_N_LANDCOVER=1 but NLCD land cover unavailable: floodplain n stays LF_N_FP')
        else: log(f'land cover {cov}: forest/woody wetland {np.isin(LC, NLCD_FOREST).mean() * 100:.0f}%, '
                  + ', '.join(f'{c} {(LC == c).mean() * 100:.0f}%' for c in (11, 21, 22, 23, 24, 52, 71, 81, 82, 95)))
    NM = manning_map(I['water'], I['chan'], I['IMP'], LC)
    log(f"Manning n: channel/water {os.environ.get('LF_N_CHAN', '0.035')}, land mean {float(NM[~(I['water'] | I['chan'])].mean()):.3f}")
    if np.isfinite(I['NOV']).any(): NM = np.where(np.isfinite(I['NOV']), np.maximum(NM, np.nan_to_num(I['NOV'])), NM).astype(np.float32)   # sized culvert notches
    write_asc(f'{wd}/n.asc', NM, x0, y0, RES, fmt='%.3f')
    # constant infiltration LF_INFIL_MMH (mm/h): LF_INFIL_MODE solver (default) = the solver's 'infiltration' keyword (CPU only: the
    # CUDA acceleration solver ignores it); rain = taken out of the hourly rain excess here, solver infiltration off, the same on both
    # solvers (rain_minus_infil; docs/proto/parity/PARITY.md)
    infil_mmh = float(os.environ.get('LF_INFIL_MMH', '4')); INFIL_MODE = os.environ.get('LF_INFIL_MODE', 'solver').strip().lower()
    if INFIL_MODE not in ('solver', 'rain'): raise SystemExit(f'LF_INFIL_MODE must be solver or rain, not {INFIL_MODE!r}')
    RAIN_LF = I['RAIN']; INFIL = dict(mode=INFIL_MODE, mmh=infil_mmh)
    if infil_mmh <= 0: INFIL['applied_by'] = 'none (LF_INFIL_MMH=0)'
    elif INFIL_MODE == 'rain':
        RAIN_LF, st_ = rain_minus_infil(I['RAIN'], infil_mmh); INFIL.update(st_, applied_by='rain excess, hourly, before the solver (both solvers)'); infil_mmh = 0.0
        log(f"LF_INFIL_MODE=rain: {INFIL['mmh']:g} mm/h out of the hourly rain excess: mean {st_['excess_in_mean_mm']} -> {st_['excess_out_mean_mm']} mm "
            f"({100 * (st_['kept_share'] or 0):.0f}% kept); solver infiltration off")
    elif I['SGC']: INFIL['applied_by'] = 'sub-grid solver: evaporation term on wet cells (no infiltration call)'
    elif is_cuda:
        INFIL['applied_by'] = 'NONE: the CUDA acceleration solver ignores the infiltration keyword'
        log(f'WARNING: LF_INFIL_MMH={infil_mmh:g} with LF_INFIL_MODE=solver on the CUDA build: the GPU solver has no infiltration, so this run '
            'is NOT comparable with CPU runs (docs/proto/parity/PARITY.md). Set LF_INFIL_MODE=rain on both solvers for parity.')
    else: INFIL['applied_by'] = 'solver (CPU FPInfiltration: every cell deeper than 1 mm, whole run)'
    URB_MMH = float(os.environ.get('LF_URBAN_DRAIN_MMH', '0') or 0)   # opt-in drain-off in built-up cells (docs/proto/runoff/PREREG_DRAIN1.md)
    if URB_MMH > 0:
        if INFIL_MODE != 'rain' or I.get('SUB') is not None:
            raise SystemExit('LF_URBAN_DRAIN_MMH needs LF_INFIL_MODE=rain (LF_PARITY=1) and hourly rain (no LF_RAIN_DT)')
        dev_ = (np.asarray(I['IMP']) >= float(os.environ.get('LF_URBAN_IMP_MIN', '0.20'))) & ~(I['water'] | I['chan'])
        RAIN_LF, st_ = urban_drain(RAIN_LF, URB_MMH, dev_); INFIL['urban_drain'] = st_
        log(f"LF_URBAN_DRAIN_MMH={URB_MMH:g}: {100 * st_['dev_share']:.1f}% of cells built up (impervious >= "
            f"{os.environ.get('LF_URBAN_IMP_MIN', '0.20')}); their rain excess {st_['dev_in_mean_mm']} -> {st_['dev_out_mean_mm']} mm")
    SUBR = None
    if I.get('SUB') is not None:     # LF_RAIN_DT: the same hourly excess, split into LF_RAIN_DT-minute records by the radar's timing (lf_subhourly)
        import lf_subhourly
        PS = lf_subhourly.probe_subhourly(sys.modules[__name__], exe, is_cuda, I['SUB'].dt)
        if PS['units'] is None or P['convention'] != 'forward':
            raise SystemExit(f"LF_RAIN_DT: this LISFLOOD-FP build does not read {I['SUB'].dt}-min rain records as expected (probe {PS}, hourly convention {P['convention']})")
        sub_inf = os.environ.get('LF_RAIN_DT_INFIL', 'hour') == 'sub' and INFIL_MODE == 'rain' and INFIL['mmh'] > 0   # opt-in: the rain-mode loss per record, not per hour
        st_ = lf_subhourly.write_rain_nc_sub(f'{wd}/rain.nc', I['RAIN'] if sub_inf else RAIN_LF, I['SUB'], x0, y0, RES, unit=PS['units'], divide=(scale if abs(scale - 1) > 0.2 else 1.0),
                                             flip_y=P['flip_y'], flip_x=P['flip_x'], infil_mmh=INFIL['mmh'] if sub_inf else 0.0)
        if sub_inf: INFIL['applied_by'] = f"rain excess, per {I['SUB'].dt}-min record, before the solver (both solvers; LF_RAIN_DT_INFIL=sub)"
        SUBR = dict(I['SUB'].report, probe=PS, file=st_); log(f'LF_RAIN_DT={I["SUB"].dt}: rain file {st_}')
    else:
        rec, th = rain_records(RAIN_LF / (scale if abs(scale - 1) > 0.2 else 1.0), P['convention'])
        write_rain_nc(f'{wd}/rain.nc', rec, x0, y0, RES, th, flip_y=P['flip_y'], flip_x=P['flip_x'])
    write_bci(f'{wd}/run.bci', x0, y0, x1, y1)
    if DOM: open(f'{wd}/run.bci', 'w').write('\n'.join(DOM['bci']) + '\n')     # FREE only where the outlet corridors reach the box edge; other edges closed
    start = None
    extra = []
    INFLOW = None
    if os.environ.get('LF_INFLOW', 'none') == 'usgs':     # opt-in: upstream inflow point sources from USGS gauges (sim/colab/lf_inflow.py)
        try:
            sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_inflow
            from pyproj import Transformer
            tg_ = Transformer.from_crs(4326, 26986, always_xy=True); gp_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'proto', 'obs', f'gauges_{STORM}.json')
            gl_ = [g for g in (json.load(open(gp_))['gauges'] if os.path.exists(gp_) else []) if x0 <= tg_.transform(g['lon'], g['lat'])[0] < x1 and y0 <= tg_.transform(g['lon'], g['lat'])[1] < y1]
            GE_ = None
            if os.environ.get('LF_INFLOW_PREP'):     # inflows prepared beforehand (lf_inflow.py --prep on Actions): no web calls in the run
                pp_ = os.environ['LF_INFLOW_PREP']
                if not os.path.isabs(pp_) and not os.path.exists(pp_): pp_ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', pp_)   # repo-relative
                INFLOW = lf_inflow.from_prep(json.load(open(pp_)), BOX, RES, I['Z'], I['chan'], log=log)
            elif os.environ.get('LF_INFLOW_SCOPE', 'gauges') == 'edge':   # opt-in (docs/proto/inflow/PREREG.md): every river entering the box, not only gauged ones
                from huggingface_hub import hf_hub_download as hfd_
                D_ = np.load(hfd_(REPO, f"data/{os.environ.get('LF_CHANNELS', 'channels30')}/channels30.npz", repo_type='dataset', token=TOK))
                M_ = json.load(open(hfd_(REPO, f"data/{os.environ.get('LF_CHANNELS', 'channels30')}/channels30_meta.json", repo_type='dataset', token=TOK)))
                GE_ = lf_inflow.grid_entries(D_['area'], D_['chan'], M_['box'], M_['res_m'], BOX, float(os.environ.get('LF_INFLOW_MIN_KM2', '10')))
                log(f'LF_INFLOW_SCOPE=edge: {len(GE_)} rivers enter the box (channel grid, >= {os.environ.get("LF_INFLOW_MIN_KM2", "10")} km2): '
                    + ', '.join(f"{g['edge']} {g['up_km2_grid']:.0f}" for g in GE_[:12]))
            if not os.environ.get('LF_INFLOW_PREP'): INFLOW = lf_inflow.build_inflows(BOX, RES, I['Z'], I['chan'], S['t0'], S['hours'], gl_, log=log, extra=GE_)
            if INFLOW['n']:
                with open(f'{wd}/run.bci', 'a') as f_: f_.write('\n'.join(INFLOW['bci_lines']) + '\n')
                open(f'{wd}/run.bdy', 'w').write(INFLOW['bdy']); extra.append('bdyfile run.bdy')
            log(f"LF_INFLOW=usgs: {INFLOW['n']} inflow point sources")
        except Exception as e:
            log('LF_INFLOW failed, running without inflows:', repr(e)[:300])
    elif os.environ.get('LF_INFLOW') == 'file':    # opt-in: edge inflows from a coarse run of this model (one-way nesting, sim/colab/vt_inputs.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import vt_inputs
        im_, sm_ = os.environ.get('LF_INFLOW_INSET_M'), os.environ.get('LF_INFLOW_SEARCH_M')   # opt-in (P1 Amendment 1): the 20 m values (3, 4 cells) in metres
        bl_, bdy_, cells_ = vt_inputs.point_sources(json.load(open(os.environ['LF_INFLOW_FILE'])), I['Z'], I['chan'], BOX, RES,
                                                    inset=int(round(float(im_) / RES)) if im_ else 3, search=int(round(float(sm_) / RES)) if sm_ else 4)
        if bl_:
            with open(f'{wd}/run.bci', 'a') as f_: f_.write('\n'.join(bl_) + '\n')
            open(f'{wd}/run.bdy', 'w').write(bdy_); extra.append('bdyfile run.bdy')
        INFLOW = dict(n=len(bl_), report=dict(source='file', file=os.environ['LF_INFLOW_FILE'], cells=cells_)); log(f'LF_INFLOW=file: {len(bl_)} inflow point sources at {cells_[:8]}')
    QOUT = os.environ.get('LF_QOUT', '0') == '1'
    if QOUT: extra.append('qoutput')          # .Qx/.Qy face fluxes (m3/s) at every saveint: flow through each crossing notch, river flow at gauges
    VOUT = os.environ.get('LF_VOUT', '0') == '1'
    if VOUT: extra.append('hazard')           # voutput + voutput_max + hazard (pars.cpp): .Vx/.Vy (m/s) per saveint, .maxVc/.maxVcd/.maxHaz at the end
    for k_, kw_ in (('LF_THETA', 'theta'), ('LF_CFL', 'cfl')):     # opt-in solver stability: theta < 1 = q-centred diffusion (de Almeida et al. 2012 suggest 0.7), cfl default 0.7
        if os.environ.get(k_): extra.append(f'{kw_} {float(os.environ[k_]):g}')
    if I['SGC'] and I['chan'].any():
        # LISFLOOD-FP sub-grid channels (Neal et al. 2012): width raster, bank = DEM, bed = bank - bankfull depth (channels30, Bieger 2015)
        W_ = np.where(I['chan'], np.maximum(I['CW'], 1.0), 0.0); bed = np.where(I['chan'], I['Z'] - np.maximum(I['CD'], 0.3), I['Z'])
        write_asc(f'{wd}/sgc_width.asc', W_, x0, y0, RES, fmt='%.2f'); write_asc(f'{wd}/sgc_bank.asc', I['Z'], x0, y0, RES); write_asc(f'{wd}/sgc_bed.asc', bed, x0, y0, RES)
        extra += ['SGCwidth sgc_width.asc', 'SGCbank sgc_bank.asc', 'SGCbed sgc_bed.asc', f"SGCn {os.environ.get('LF_SGCN', '0.035')}"]
        if infil_mmh > 0:     # the sub-grid solver has no infiltration call; its evaporation term (mm/day, all wet cells) drains ponded water instead
            open(f'{wd}/drain.evap', 'w').write(f'# constant drainage of ponded water as evaporation (mm/day)\n2 hours\n{infil_mmh * 24:.1f} 0\n{infil_mmh * 24:.1f} {S["hours"] + 1}\n')
            extra.append('evaporation drain.evap'); infil_mmh = 0
        log(f'sub-grid channels: {int(I["chan"].sum()):,} cells, width mean {float(W_[I["chan"]].mean()):.1f} m, bankfull depth mean {float((I["Z"] - bed)[I["chan"]].mean()):.2f} m')
    elif os.environ.get('LF_BASEFLOW', '1') == '1' and I['chan'].any():
        st_ = np.where(I['chan'], 0.3 * I['burn'], 0.0)     # w4: channels start a third full
        if os.environ.get('LF_BASEFLOW_WATER', '1') == '0':     # opt-in (DEM_CREST3): no start water on lake / reservoir cells (water mask)
            log(f"LF_BASEFLOW_WATER=0: channel start water removed from {int((I['chan'] & I['water']).sum())} lake/reservoir cells"); st_ = np.where(I['water'], 0.0, st_)
        write_asc(f'{wd}/start.wd', st_, x0, y0, RES); start = 'start.wd'
    if I.get('DAMS'):        # LF_DAMS: lakes start full at their pool level (overrides the channel start depth there); native weirs at the outlets
        D_ = I['DAMS']; st0 = read_asc(f'{wd}/start.wd')[0] if start else np.zeros((ny, nx), np.float32)
        write_asc(f'{wd}/start.wd', np.where(D_['start'] > 0, D_['start'], np.nan_to_num(st0)), x0, y0, RES); start = 'start.wd'
        if D_['weirs']:
            open(f'{wd}/run.weir', 'w').write(lf_dams_weirfile(D_)); extra.append('weirfile run.weir')
            if is_cuda: log('WARNING: LF_DAMS weirs are read by the CPU solver (fp_flow.cpp); the CUDA acceleration solver may ignore them')
        extra += D_.get('par', [])
    if os.environ.get('LF_START_FROM'):     # START_POOL1 (30 Dec 2026, opt-in, default off): start from the water of another run's LAST saved frame
        sp_ = os.environ['LF_START_FROM']; sp_ = sp_ if os.path.isabs(sp_) else os.path.join(os.environ.get('LF_WORK', ''), sp_)   # (frames_cm.npz, same box and grid)
        Fz = np.load(sp_); A_ = Fz['depth_cm'][-1].astype(np.float32) / 100.0
        if A_.shape != (ny, nx): raise SystemExit(f'LF_START_FROM: frame grid {A_.shape} is not this run grid {(ny, nx)}')
        write_asc(f'{wd}/start.wd', A_, x0, y0, RES); start = 'start.wd'
        log(f'LF_START_FROM: start water from the last frame of {sp_} (hour {float(Fz["hours"][-1]):.1f}), {int((A_ >= 0.30).sum()):,} cells at 30 cm or more')
    for k_ in ('theta', 'cfl'):     # LF_THETA / LF_CFL: solver damping on its own (de Almeida et al. 2012); after LF_DAMS's so an explicit value wins
        if os.environ.get('LF_' + k_.upper()): extra.append(f"{k_} {os.environ['LF_' + k_.upper()]}")
    if DOM and start: write_asc(f'{wd}/start.wd', np.where(MSK, np.nan_to_num(read_asc(f'{wd}/start.wd')[0]), 0.0), x0, y0, RES)   # no water on wall cells
    SINK_PROBE = {}
    def sink_probe_():
        # LF_STAGE=post runs on a CPU node: a CUDA build cannot be probed there, so the solve stage records its sink probe and post reuses it
        if STAGE == 'post':
            rec = json.load(open(STAGEF)).get('sink_probe')
            if rec: log('LF_STAGE=post: sink probe from the solve stage', rec); return rec
            if is_cuda: raise SystemExit('LF_STAGE=post: the solve stage recorded no sink probe and a CUDA build cannot be probed without a GPU; rerun the solve stage')
        SINK_PROBE.update(probe_sink(exe, is_cuda)); return dict(SINK_PROBE)
    DRAINS = None
    if DRAINS_ON:     # opt-in storm-drain capacity sink (sim/colab/lf_drains.py): 'infilfile' raster in mm/h, read by the patched solver
        if I['SGC']: raise SystemExit('LF_DRAINS / LF_DRAIN_DESIGN need the acceleration solver without LF_SGC (8.2 sgm_fast.cpp applies an infilfile rate per step, not per second)')
        if is_cuda and os.environ.get('LF_DRAIN_ALLOW_CUDA', '0') != '1':
            raise SystemExit('LF_DRAINS / LF_DRAIN_DESIGN: this is a CUDA build; the sink is tested on the CPU solver. Set LF_EXE to a CPU build (LF_EXE_CUDA=0) or LF_FORCE_CPU=1')
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_drains
        sink_, drep_ = lf_drains.from_env(I['Z_RAW'], I['IMP'], I['water'] | I['chan'], BOX, RES, log=log)
        if DOM: sink_ = np.where(MSK, sink_, 0.0).astype(np.float32)
        pr_ = sink_probe_()
        if abs(pr_['volume_ratio'] - 1) > 0.05: raise SystemExit(f'LF_DRAINS: this LISFLOOD-FP build ignores the infilfile sink (probe {pr_}); rebuild it (patch_source applies the mfw-drains patch)')
        write_asc(f'{wd}/drains.asc', sink_, x0, y0, RES, fmt='%.2f'); extra.append('infilfile drains.asc')
        DRAINS = dict(drep_, probe=pr_, cells_m2=RES * RES, note='aggregate only; the per-cell raster is deleted after the run (pipe data shared for research only)')
    # ---- LF_INLETS (begin): catch basins as a capped, clogging-aware per-cell sink through the same patched 'infilfile' as LF_DRAINS ----
    INLETS = None
    if INLETS_ON:
        if I['SGC']: raise SystemExit('LF_INLETS needs the acceleration solver without LF_SGC (8.2 sgm_fast.cpp applies an infilfile rate per step, not per second)')
        if is_cuda and os.environ.get('LF_DRAIN_ALLOW_CUDA', '0') != '1':
            raise SystemExit('LF_INLETS: this is a CUDA build; the sink is tested on the CPU solver. Set LF_EXE to a CPU build (LF_EXE_CUDA=0) or LF_FORCE_CPU=1')
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_inlets
        isink_, irep_ = lf_inlets.build(I['Z_RAW'], I['water'] | I['chan'], BOX, RES, t0=S['t0'], log=log)
        if DOM: isink_ = np.where(MSK, isink_, 0.0).astype(np.float32)
        ipr_ = sink_probe_()
        if abs(ipr_['volume_ratio'] - 1) > 0.05: raise SystemExit(f'LF_INLETS: this LISFLOOD-FP build ignores the infilfile sink (probe {ipr_}); rebuild it (patch_source applies the mfw-drains patch)')
        write_asc(f'{wd}/inlets.asc', isink_, x0, y0, RES, fmt='%.2f'); extra.append('infilfile inlets.asc')
        INLETS = dict(irep_, probe=ipr_, cells_m2=RES * RES)
    # ---- LF_INLETS (end) ----
    INIT_TSTEP = float(os.environ.get('LF_INIT_TSTEP', '10'))     # s; on CUDA also the cap on every step (max_dt), and the whole first step (docs/proto/parity/PARITY.md)
    par = write_par(f'{wd}/run.par', 'res', S['hours'] * 3600, saveint=SAVEINT, cuda=is_cuda, manning='n.asc', rain='rain.nc', bci='run.bci', start=start,
                    infiltration=infil_mmh / 3.6e6 if infil_mmh > 0 else None, extra=extra, initial_tstep=INIT_TSTEP)
    log('par:', ' | '.join(par))
    # 4. run
    if STAGE == 'post':
        run_s = float(json.load(open(STAGEF))['run_s']); out = open(f'{wd}/lisflood_stdout.txt').read() if os.path.exists(f'{wd}/lisflood_stdout.txt') else ''
        log(f'LF_STAGE=post: solver results of the solve stage ({run_s:.0f}s)')
        if DRAINS is not None and os.path.exists(f'{wd}/drains.asc'): os.remove(f'{wd}/drains.asc')
    elif DRAINNET:     # LF_DRAINNET: the same run in DT chunks with the drain network between them (proto/drainage/couple.py)
        if I['SGC'] or SUBR or infil_mmh > 0 or P.get('convention') != 'forward' or is_cuda:
            raise SystemExit('LF_DRAINNET needs the CPU acceleration solver, LF_INFIL_MODE=rain (LF_PARITY=1), forward hourly rain and no LF_RAIN_DT')
        npth_ = None if DRAINNET == 'none' else os.environ.get('LF_DRAINNET_FILE') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'data', 'drainage', DRAINNET, 'network.json')
        pr_ = probe_sink(exe, is_cuda)
        if abs(pr_['volume_ratio'] - 1) > 0.05: raise SystemExit(f'LF_DRAINNET: this LISFLOOD-FP build ignores the infilfile sink (probe {pr_}); rebuild it')
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'proto', 'drainage')); import couple
        t_ = time.time()
        DRAINNET_REP = couple.run_coupled(sys.modules[__name__], exe, wd, npth_, I['Z_RAW'], BOX, RES, RAIN_LF, S['hours'], SAVEINT,
                                          dict(cuda=False, manning='n.asc', bci='run.bci', initial_tstep=INIT_TSTEP, extra=extra),
                                          chan=I['water'] | I['chan'], valid=MSK, flips=(P['flip_y'], P['flip_x']),
                                          scale=(scale if abs(scale - 1) > 0.2 else 1.0), start=start, log=log)
        DRAINNET_REP.update(town=DRAINNET, network=os.path.relpath(npth_) if npth_ else 'none (restarts only, no pipes)', probe=pr_); run_s = time.time() - t_; out = ''
        log(f'LF_DRAINNET: {DRAINNET_REP["chunks"]} chunks in {run_s:.0f}s; ' + json.dumps(DRAINNET_REP['totals_m3']))
        if DRAINNET_REP.get('failed'): raise SystemExit(f"LF_DRAINNET: {DRAINNET_REP['failed']} failed: {json.dumps(DRAINNET_REP['mass_balance'])}")
    else:
        try: run_s, out = run_lisflood(exe, wd, 'run.par'); log(f'LISFLOOD-FP run {run_s:.0f}s'); log(out[-1200:])
        finally:
            if DRAINS is not None and os.path.exists(f'{wd}/drains.asc'): os.remove(f'{wd}/drains.asc')    # derived from private pipe data: never kept
    if STAGE == 'solve':
        json.dump(dict(run_s=run_s, probe=P, sink_probe=SINK_PROBE or None, model=model, build_s=build_s, cuda=bool(is_cuda), utc=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())),
                  open(STAGEF, 'w'), default=str)
        shutil.copy(LOGP, f'{wd}/w9_log_solve.txt')
        log(f'LF_STAGE=solve: solver done in {run_s:.0f}s, raw results left in {wd}/results for LF_STAGE=post'); return
    T0_SNAP = 'solver'
    if is_cuda and start and _rexists(f'{wd}/results/res-0000.wd') and os.environ.get('LF_CUDA_T0_FROM_START', '1') == '1':
        # the CUDA build's t = 0 snapshot is not the initial state the CPU build writes (the start file, channels a third full); put the
        # start file there so frames, the gauge start level (proto/score.py) and start-up checks read the same t = 0 on both solvers
        _rremove(f'{wd}/results/res-0000.wd'); shutil.copy(f'{wd}/{start}', f'{wd}/results/res-0000.wd'); T0_SNAP = 'start file (CUDA t = 0 snapshot replaced)'
        log('CUDA: t = 0 snapshot replaced by the start file (the initial state), as the CPU build writes it')
    hmax, hsrc = max_depth(wd, 'res'); hmax = np.nan_to_num(hmax, nan=0.0)
    if DOM and hmax.shape == MSK.shape: hmax = np.where(MSK, hmax, 0.0)
    if hmax.shape != (ny, nx): raise SystemExit(f'output shape {hmax.shape} != grid {(ny, nx)}')
    land = ~I['chan']; t0 = pd.Timestamp(S['t0']); nfr = int(S['hours'] * 60 / S['frame_min']) + 1
    snaps = {int(re.search(r'-(\d+)\.wd$', p).group(1)): p for p in _sglob(f'{wd}/results/res-*.wd')}
    # flow through every crossing notch and past every gauge from the face fluxes (LF_QOUT=1): peak over the snapshots
    XG = I['XG']; GQ = []
    gp_ = os.environ.get('LF_GAUGES') or os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'proto', 'obs', f'gauges_{STORM}.json')
    if os.path.exists(gp_):
        from pyproj import Transformer
        tg = Transformer.from_crs(4326, 26986, always_xy=True)
        for g in json.load(open(gp_))['gauges']:
            gx, gy = tg.transform(g['lon'], g['lat'])
            if x0 <= gx < x1 and y0 <= gy < y1:
                rg, cg = int((y1 - gy) // RES), int((gx - x0) // RES); kg = max(2, int(math.ceil(100 / RES)))
                GQ.append(dict(site=g['site'], name=g['name'], r0=max(0, rg - kg), r1=min(ny, rg + kg + 1), c0=max(0, cg - kg), c1=min(nx, cg + kg + 1),
                               obs_peak_q_m3s=round(g['peak_q_cfs'][1] * 0.0283168, 1) if g.get('peak_q_cfs') else None))
    qfiles = _sglob(f'{wd}/results/res-*.Qx') if QOUT else []
    # the CUDA acceleration solver keeps unit-width flux q (m2/s; cuda_acc_solver.cu) and writes it to .Qx/.Qy, the CPU solver writes
    # face discharge (m3/s): scale by the cell width for GPU runs (LF_QX_SCALE overrides)
    QSCALE = float(os.environ.get('LF_QX_SCALE') or (RES if is_cuda else 1.0))
    if qfiles and QSCALE != 1.0: log(f'flux files scaled by {QSCALE:g} (unit-width q from the CUDA solver -> m3/s)')
    # one pass over the snapshots (13 Dec 2026, docs/proto/forecast/LATENCY_D3.md fix 4): each depth snapshot and flux pair is read once,
    # by LF_POST_WORKERS processes (default 1); results are used in the same order as before, so every output is identical
    frame_j = {}
    for i in range(nfr):
        j = int(round(i * S['frame_min'] * 60 / SAVEINT)) if SAVEINT else -1
        if j in snaps and abs(j * SAVEINT - i * S['frame_min'] * 60) < 1: frame_j[i] = j
    t_ = time.time()
    PS = post_snapshot_pass(snaps, qfiles, set(frame_j.values()), land, RES, SAVEINT, (ny, nx), [(B['r0'], B['r1'], B['c0'], B['c1']) for B in XG + GQ],
                            QSCALE, int(os.environ.get('LF_POST_WORKERS', '1') or 1))
    hsnap, FR, FT, tover15, tover30, tarr30 = PS['hsnap'], PS['FR'], PS['FT'], PS['tover15'], PS['tover30'], PS['tarr30']
    frames = []
    for i in range(nfr):
        fr = dict(t=(t0 + pd.Timedelta(minutes=S['frame_min'] * i)).strftime('%Y-%m-%dT%H:%MZ'))
        if i in frame_j: fr.update(PS['fstats'][frame_j[i]])
        frames.append(fr)
    log(f'snapshots: {len(snaps)} depth and {len(qfiles)} flux snapshots read in {time.time() - t_:.0f}s ({PS["workers"]} worker(s))')
    peak_wet = round(float(((hmax >= 0.1) & land).sum() * RES * RES / 1e6), 1)
    peak_frame_wet = max([f.get('wet_km2', 0) for f in frames] or [0])
    log(f'peak wet (hmax >= 10 cm, land) {peak_wet} km2; largest snapshot wet area {peak_frame_wet} km2; {len(snaps)} snapshots')
    if QOUT and qfiles:
        for B in XG: B.update(q_peak_m3s=0.0, q_peak_h=None)
        for B in GQ: B.update(q_peak_m3s=0.0, q_peak_h=None, q_series=[])
        for fq in qfiles:
            j = int(re.search(r'-(\d+)\.Qx$', fq).group(1)); fy = fq[:-3] + '.Qy'; R_ = PS['flux'].get(j)
            if R_ is None or R_[0] == 'no_qy': continue
            if R_[0] == 'unreadable': log('flux file unreadable', fq, R_[1]); continue
            if R_[0] == 'shape': log('unexpected flux grid shapes', R_[1], R_[2]); break
            QI, QO = R_[1], R_[2]
            for k_, B in enumerate(XG + GQ):
                qi, qo = float(QI[k_]), float(QO[k_]); q = 0.5 * (qi + qo)
                if 'q_series' in B: B['q_series'].append(round(qo, 2))
                if j > 0 and q > B['q_peak_m3s']: B['q_peak_m3s'] = round(q, 3); B['q_peak_h'] = round(j * SAVEINT / 3600.0, 2)   # j = 0: start-file transient (channels start a third full), not flow
            _rremove(fq); _rremove(fy)
        log(f'fluxes: {len(qfiles)} snapshots; gauge peak flow ' + ', '.join(f"{g['site']} {g['q_peak_m3s']:.1f} m3/s (obs {g['obs_peak_q_m3s']})" for g in GQ))
    VEL = None
    if VOUT:
        try:
            t_ = time.time(); vmx, dvmx, vinfo = velocity_peaks(wd, 'res', (ny, nx)); vdur = vinfo.pop('_vdur', {}); vfr = vinfo.pop('_vframes', None)
            if vfr is not None:   # read by docs/site/build_data.py (flow field from the solver, not a slope estimate)
                os.makedirs(f'{wd}/out', exist_ok=True)
                np.savez_compressed(f'{wd}/out/vel_frames.npz', hours=(vfr['snap'] * SAVEINT / 3600.0).astype(np.float32), u_ms=vfr['u_ms'], v_ms=vfr['v_ms'],
                                    note='LISFLOOD-FP .Vx/.Vy snapshots (voutput), cell centre = mean of the two faces; u +east, v +north, m/s')
                log(f"velocity frames: {len(vfr['snap'])} snapshots -> out/vel_frames.npz")
            VEL = dict(vmax=vmx, dvmax=dvmx, **{k: str(v) for k, v in vinfo.items()}, **vdur)
            if vdur: VEL['vdur_saveint_s'] = np.array(SAVEINT)
            wetv = hmax >= 0.1
            log(f"velocity ({vinfo}): peak speed on wet land p50/p95/max {np.percentile(vmx[wetv & land], 50) if (wetv & land).any() else 0:.2f}/"
                f"{np.percentile(vmx[wetv & land], 95) if (wetv & land).any() else 0:.2f}/{vmx.max():.2f} m/s, peak dv max {dvmx.max():.2f} m2/s, {time.time() - t_:.0f}s")
        except Exception as e:
            log('velocity output unreadable:', repr(e)[:200])
    mass = sorted(glob.glob(f'{wd}/results/res.mass'))
    mass_tail = open(mass[0]).read().strip().split('\n')[-2:] if mass else []
    # 5. run layout + one commit
    OUT = f'{wd}/out'; os.makedirs(OUT, exist_ok=True)
    np.save(f'{OUT}/hmax.npy', hmax.astype(np.float32)); np.save(f'{OUT}/z.npy', (I['Z'] if DOM is None else np.where(MSK, I['Z'], I['Z_RAW'])).astype(np.float32))
    if hsnap is not None: np.save(f'{OUT}/hsnap.npy', hsnap.astype(np.float32))
    FR = FR[:len(FT)]
    if len(FT):   # Turing scratch (Ceph) has failed this large write with EAGAIN (Errno 11) under load: retry, writing to a temp name first
        for _try in range(5):
            try:
                np.savez_compressed(f'{OUT}/frames_cm.tmp.npz', depth_cm=FR, hours=np.array(FT, np.float32)); os.replace(f'{OUT}/frames_cm.tmp.npz', f'{OUT}/frames_cm.npz'); break
            except BlockingIOError as e_:
                log(f'frames_cm.npz write failed ({e_}); retry {_try + 1} of 5 in 30 s'); time.sleep(30)
        else: raise RuntimeError('frames_cm.npz could not be written (EAGAIN 5 times)')
    np.save(f'{OUT}/watermask.npy', (I['water'] | I['chan'] | I['carved']).astype(np.uint8))
    if I.get('BLDG') is not None: np.save(f'{OUT}/buildings.npy', I['BLDG'].astype(np.uint8))
    if I.get('CURB') is not None: np.save(f'{OUT}/curbs.npy', I['CURB'].astype(np.uint8))
    np.savez_compressed(f'{OUT}/z_raw.npz', z_raw=I['Z_RAW'], z_raw_max10=I['ZMAX10'],
                        note='lidar DEM at RES before channel burn / crossing notches / depression breaching (m); z_raw_max10 = highest 10 m cell in each cell')
    if VEL is not None: np.savez_compressed(f'{OUT}/vel_max.npz', **VEL)
    np.savez_compressed(f'{OUT}/timing.npz', tover15=tover15, tover30=tover30, tarr30=tarr30, saveint_s=SAVEINT)
    R = I['RAIN_OBS']; r3 = np.stack([R[i:i + 3].sum(0) for i in range(max(1, len(R) - 2))])
    np.savez_compressed(f'{OUT}/rainstats.npz', total=R.sum(0), peak1h=R.max(0), peak3h=r3.max(0), hour_of_peak=R.argmax(0).astype(np.int16),
                        hourly_mean=R.reshape(len(R), -1).mean(1), hourly_max=R.reshape(len(R), -1).max(1))
    json.dump(dict(note='crossing notches: block rows r0..r1-1, cols c0..c1-1; zmin lowest ground within LF_BREACH_M, zcrest highest DEM cell of the block before the cut, '
                        'zcut notch level, n_eq Manning n of a sized notch (LF_BREACH_SIZED), q_peak_m3s peak flow through the block (LF_QOUT, 30-min snapshots)',
                   sized=os.environ.get('LF_BREACH_SIZED', '0') == '1', qout=QOUT, crossings=XG, gauges=GQ), open(f'{OUT}/xings.json', 'w'))
    for f in ('run.par', 'run.bci', 'lisflood_stdout.txt'): shutil.copy(f'{wd}/{f}', f'{OUT}/{f}')
    if SURR and os.path.exists(SURR): shutil.copy(SURR, f'{OUT}/surr_inputs.npz')
    if os.path.exists(f'{wd}/run.bdy'): shutil.copy(f'{wd}/run.bdy', f'{OUT}/run.bdy')
    if mass: shutil.copy(mass[0], f'{OUT}/lisflood.mass')
    meta = dict(run=run_name, title=S['title'] + ' · LISFLOOD-FP benchmark', box=list(BOX), res_m=RES, shape=[ny, nx], t0=S['t0'], frame_min=S['frame_min'], frames=frames,
                crs='EPSG:26986', model=model, model_source=src_url, model_build=dict(cuda=bool(is_cuda), exe=os.path.basename(exe), build_s=round(build_s)),
                solver='acceleration (local inertial, Bates et al. 2010)' + (' on GPU (cuda)' if is_cuda else ' on CPU (OpenMP)'),
                inputs=dict(dem='HF data/dem10 averaged to RES', channels=os.environ.get('LF_CHAN', 'vol'), manning=f"{os.environ.get('LF_N_CHAN', '0.035')} water/channel, 0.10 dense urban, " + ('NLCD table (forest ' + os.environ.get('LF_N_FOREST', '0.12') + ')' if LC is not None else os.environ.get('LF_N_FP', '0.08') + ' other'),
                            rain=(f"NOAA HRRR forecast APCP 1-h buckets, cycle {S['hrrr_init']}Z, forecast hours 1-{S['hrrr_hours']} (bilinear from the 3 km Lambert grid), then dry" if S.get('rain_src') == 'hrrr' else f"NOAA Atlas 14 {S.get('design_T')}-yr 24-h design storm (alternating block, sim/colab/lf_design.py), then dry" if S.get('rain_src') == 'design' else "NCEP Stage IV hourly 4 km (IEM archive, sim/colab/lf_stage4.py)" if S.get('rain_src') == 'stage4' else 'MRMS ' + ' + '.join(sorted(set(I.get('rain_products', {}).values())) or ['AWS MultiSensor_QPE_01H_Pass2'])) + ' -> TUFLOW NetCDF dynamicrainfile', phase=I.get('phase'), loss=os.environ.get('LF_LOSS', 'none'),
                            boundary='FREE on all edges', baseflow=start is not None, inflows=INFLOW['report'] if INFLOW else 'none',
                            env={k: ('set (private file; path not recorded)' if k == 'LF_DRAINS' else os.environ[k]) for k in sorted(os.environ) if k.startswith('LF_') and k not in ('LF_WORK',)},
                            drains=DRAINS or 'none', infiltration=INFIL, initial_tstep_s=INIT_TSTEP, t0_snapshot=T0_SNAP),
                rain_probe=P, hmax_source=hsrc, rain_total_max_mm=round(float(I['rain_total'].max())), rain_total_mean_mm=round(float(I['rain_total'].mean())),
                rain_missing_hours=I['missing'], runtime_s=round(run_s), total_s=round(time.time() - t_all), peak_wet_km2=peak_wet, peak_snapshot_wet_km2=peak_frame_wet,
                mass_tail=mass_tail, git_sha=os.environ.get('GIT_SHA', '')[:8],
                forecast=dict(source='hrrr', issued=S['hrrr_init'] + 'Z', forecast_hours=S['hrrr_hours'], run_hours=S['hours'], spinup_h=int(S.get('spinup_h') or 0)) if S.get('rain_src') == 'hrrr' else None)
    if SUBR: meta['inputs']['rain_subhourly'] = SUBR
    if INLETS: meta['inputs']['inlets'] = INLETS     # LF_INLETS (aggregate report only)
    if DRAINNET_REP is not None:     # LF_DRAINNET: aggregate in meta, node list in its own file
        meta['inputs']['drainnet'] = {k: v for k, v in DRAINNET_REP.items() if k not in ('first_overflowing_nodes',)}
        json.dump(DRAINNET_REP, open(f'{OUT}/drainnet.json', 'w'), indent=1, default=str)
    if I.get('rain_products'):     # MRMS product per hour (AWS Pass2, or the IEM mtarchive fallback before Oct 2020)
        cnt_ = {}
        for v_ in I['rain_products'].values(): cnt_[v_] = cnt_.get(v_, 0) + 1
        meta['inputs']['rain_products'] = dict(hours=cnt_, by_hour=I['rain_products'])
    if I.get('GAUGE'): meta['inputs']['rain_gauge_adjust'] = I['GAUGE']
    if I.get('DAMS'):
        try: meta['dams'] = lf_dams_report(I['DAMS'], I['Z'], FR, FT)
        except Exception as e: log('dam report failed:', repr(e)[:200])
    if DOM:
        meta['domain'] = DOM['report']; meta['inputs']['boundary'] = 'LF_DOMAIN=basin: NODATA walls outside the mask, FREE on the outlet corridor edge cells, other edges closed'
        np.save(f'{OUT}/domain_mask.npy', MSK.astype(np.uint8))
    json.dump(meta, open(f'{OUT}/meta.json', 'w'))
    shutil.copy(LOGP, f'{OUT}/w9_log.txt')
    if not TOK or os.environ.get('LF_NO_UPLOAD') == '1': log('no upload: outputs left in', OUT); return
    from huggingface_hub import HfApi, CommitOperationAdd
    api = HfApi(token=TOK); files = sorted(os.listdir(OUT))
    ops = [CommitOperationAdd(path_in_repo=f'{RUN_DIR}/{f}', path_or_fileobj=f'{OUT}/{f}') for f in files]
    for k_ in range(5):
        try: api.create_commit(REPO, repo_type='dataset', operations=ops, commit_message=f'{RUN_DIR} LISFLOOD-FP benchmark ({len(ops)} files)'); break
        except Exception as e: log('  retry', k_, repr(e)[:120]); time.sleep(10 + 20 * k_)
    else: log('UPLOAD FAILED'); sys.exit(1)
    log(f'uploaded {len(files)} files to {RUN_DIR} | run {run_s:.0f}s, build {build_s:.0f}s, peak wet {peak_wet} km2 | ALL DONE')


# ======================================================================================================================
def selftest():
    """Offline: writers and readers on a tiny synthetic grid, plus the probe logic on synthetic outputs."""
    import tempfile
    from scipy.io import netcdf_file
    d = tempfile.mkdtemp(prefix='w9st_'); ok = []
    x0, y0, res = 150000.0, 905000.0, 20.0; ny, nx = 5, 7
    z = (np.arange(ny * nx, dtype=np.float32).reshape(ny, nx) * 0.5 + 100).astype(np.float32); z[0, 0] = np.nan
    write_asc(f'{d}/dem.asc', z, x0, y0, res)
    a, h = read_asc(f'{d}/dem.asc')
    assert (int(h['ncols']), int(h['nrows'])) == (nx, ny) and h['xllcorner'] == x0 and h['yllcorner'] == y0 and h['cellsize'] == res
    assert np.isnan(a[0, 0]) and np.allclose(a[1:], z[1:], atol=1e-3) and np.allclose(a[0, 1:], z[0, 1:], atol=1e-3); ok.append('DEM ascii round trip + NODATA')
    water = np.zeros((ny, nx), bool); water[2, :] = True; chan = np.zeros((ny, nx), bool); chan[:, 3] = True
    imp = np.zeros((ny, nx), np.float32); imp[0, :] = 0.5
    n = manning_map(water, chan, imp)
    assert n[2, 0] == np.float32(0.035) and n[4, 3] == np.float32(0.035) and n[0, 0] == np.float32(0.10) and n[4, 0] == np.float32(0.08)
    write_asc(f'{d}/n.asc', n, x0, y0, res); assert np.allclose(read_asc(f'{d}/n.asc')[0], n); ok.append('Manning map (w4 rule) + ascii')
    lc = np.full((ny, nx), 43, np.uint8); lc[:, 0] = 81; nl = manning_map(water, chan, imp, lc)
    assert nl[4, 1] == np.float32(0.12) and nl[4, 0] == np.float32(0.035) and nl[0, 1] == np.float32(0.10) and nl[2, 1] == np.float32(0.035)
    ok.append('Manning map with NLCD land cover (forest 0.12, pasture 0.035, paved and water unchanged)')
    H = 3; rain = np.zeros((H, ny, nx), np.float32)
    for k in range(H): rain[k, 0, :] = 10.0 * (k + 1)                  # rain only on the northern row, rising each hour
    rec, th = rain_records(rain, 'forward')
    assert rec.shape == (H + 1, ny, nx) and list(th) == [0, 1, 2, 3] and rec[-1].sum() == 0 and rec[0, 0, 0] == 10
    rb, tb = rain_records(rain, 'backward'); assert list(tb) == [0, 1, 2, 3] and rb[0].sum() == 0 and rb[1, 0, 0] == 10
    rl, tl = rain_records(rain, 'linear'); assert list(tl) == [0, 0.5, 1.5, 2.5, 3] and rl.shape[0] == H + 2
    write_rain_nc(f'{d}/rain.nc', rec, x0, y0, res, th)
    f = netcdf_file(f'{d}/rain.nc', 'r', mmap=False)
    v = f.variables['rainfall_depth']; y = f.variables['y'][:].copy(); x = f.variables['x'][:].copy(); t = f.variables['time'][:].copy()
    assert v.dimensions == ('time', 'y', 'x') and v.shape == (H + 1, ny, nx)
    assert f.variables['time'].units in (b'hours', 'hours') and np.all(np.diff(y) < 0) and np.all(np.diff(x) > 0)
    assert abs(y[0] - (y0 + (ny - 0.5) * res)) < 1e-6 and abs(x[0] - (x0 + res / 2)) < 1e-6 and abs(y[-1] - (y0 + res / 2)) < 1e-6
    vv = v[:].copy(); assert vv[0, 0, 0] == 10 and vv[0, -1, :].sum() == 0 and vv[2, 0, 3] == 30   # northern row = first row = largest y
    assert np.allclose(f.variables['total_rainfall_depth'][:][0, :], 60) and list(t) == [0, 1, 2, 3]
    # emulate LISFLOOD-FP DynamicRain::rate_at_cell: every DEM row j must map to file row j (in range, same y)
    gdy = y[0] - y[1]; gtly = y[0] + gdy / 2; ptly = y0 + ny * res
    tj = [int((j - (ptly - gtly) / res) * res / gdy) for j in range(ny)]
    assert gdy > 0 and tj == list(range(ny)) and abs((gtly - ny * gdy) - y0) < 1e-6
    f.close(); ok.append('rain NetCDF (y descending, LISFLOOD row mapping j -> j in range, hourly mm, interval-start stamps)')
    write_rain_nc(f'{d}/rain_f.nc', rec, x0, y0, res, th, flip_y=True)
    f = netcdf_file(f'{d}/rain_f.nc', 'r', mmap=False); assert f.variables['rainfall_depth'][:][0, -1, 0] == 10; f.close(); ok.append('rain flip_y option')
    write_bci(f'{d}/run.bci', x0, y0, x0 + nx * res, y0 + ny * res)
    bl = open(f'{d}/run.bci').read().split('\n'); assert bl[0] == f'N {x0:.1f} {x0 + nx * res:.1f} FREE' and bl[2].startswith('W 905000.0') and len([l for l in bl if l]) == 4
    ok.append('boundary file (FREE on 4 edges)')
    write_par(f'{d}/run.par', 'res', 36 * 3600, cuda=True, manning='n.asc', rain='rain.nc', bci='run.bci', start='start.wd')
    txt = open(f'{d}/run.par').read().split('\n')
    for need in ('DEMfile dem.asc', 'sim_time 129600', 'acceleration', 'cuda', 'manningfile n.asc', 'dynamicrainfile rain.nc', 'bcifile run.bci', 'startfile start.wd', 'saveint 1800'):
        assert need in txt, need
    assert 'cuda' not in write_par(f'{d}/cpu.par', 'r', 60)
    ok.append('parameter file (acceleration, cuda, manningfile, dynamicrainfile, bcifile, startfile)')
    # probe logic: synthetic outputs for the four orientations and three time conventions
    def fake(q, depth):
        a = np.zeros((8, 8)); r = slice(0, 4) if q[0] == 'N' else slice(4, 8); c = slice(0, 4) if q[1] == 'W' else slice(4, 8); a[r, c] = depth; return a
    for q, fy, fx in (('NW', False, False), ('SW', True, False), ('NE', False, True), ('SE', True, True)):
        p = analyse_probe(fake(q, 0.072), np.full((8, 8), 0.036)); assert (p['flip_y'], p['flip_x'], p['convention']) == (fy, fx, 'forward') and abs(p['scale'] - 1) < 1e-6
    assert analyse_probe(fake('NW', 0.072), np.full((8, 8), 0.0))['convention'] == 'backward'
    assert analyse_probe(fake('NW', 0.072), np.full((8, 8), 0.018))['convention'] == 'linear'
    p = analyse_probe(fake('NW', 72.0), np.full((8, 8), 36.0)); assert abs(p['scale'] - 1000) < 1e-3 and p['convention'] == 'forward'
    ok.append('probe analysis (orientation, units, time convention)')
    # output reader: a .max file in the layout LISFLOOD-FP writes
    os.makedirs(f'{d}/results'); write_asc(f'{d}/results/res-0000.wd', z * 0, x0, y0, res); write_asc(f'{d}/results/res-0001.wd', np.nan_to_num(z) * 0 + 0.2, x0, y0, res)
    hm, src = max_depth(d, 'res'); assert src == 'max of snapshots' and np.allclose(hm[1:], 0.2)
    write_asc(f'{d}/results/res.max', np.full((ny, nx), 0.3), x0, y0, res); hm, src = max_depth(d, 'res'); assert src == 'max file' and np.allclose(hm, 0.3)
    ok.append('output reader (.max, else max of .wd snapshots)')
    # LF_COMPACT: finished snapshots gzipped during the run; every reader sees the same values
    cd_ = f'{d}/compact'; os.makedirs(cd_)
    A_ = [np.round(np.random.default_rng(k).random((ny, nx)) * (k + 1), 3) for k in range(5)]
    for k, a_ in enumerate(A_):
        for ext in ('wd', 'Vx', 'Qx'): write_asc(f'{cd_}/res-{k:04d}.{ext}', a_, x0, y0, res)
    ref_ = {f: read_asc(f'{cd_}/{f}')[0] for f in os.listdir(cd_)}
    old_ = time.time() - 60
    for f in os.listdir(cd_): os.utime(f'{cd_}/{f}', (old_, old_))
    C_ = SnapshotCompactor(cd_, 2); C_.scan(); C_.close(final=False)
    left_ = sorted(os.listdir(cd_)); assert 'res-0000.wd.gz' in left_ and 'res-0004.wd' in left_ and 'res-0003.Qx' in left_ and not any(x.endswith('.tmp') for x in left_), left_
    C_ = SnapshotCompactor(cd_, 2); C_.close(final=True); assert all(x.endswith('.gz') for x in os.listdir(cd_)), os.listdir(cd_)
    assert _sglob(f'{cd_}/res-*.wd') == [f'{cd_}/res-{k:04d}.wd' for k in range(5)] and _rexists(f'{cd_}/res-0002.Vx')
    for f, a_ in ref_.items(): b_ = read_asc(f'{cd_}/{f}')[0]; assert np.array_equal(np.nan_to_num(a_, nan=-1), np.nan_to_num(b_, nan=-1)), f
    hc_, _ = max_depth(f'{d}', 'res', dirroot='compact'); assert np.allclose(hc_, np.max(A_, 0))
    _rremove(f'{cd_}/res-0001.wd'); assert not _rexists(f'{cd_}/res-0001.wd')
    ok.append('LF_COMPACT snapshot compression (gzip copies read back identical; snapshot globs and the .max fallback see them)')
    # crossing notches sized to the culvert (LF_BREACH_SIZED) and flow through a block from face fluxes (LF_QOUT)
    small = dict(shape='circular', rise_m=0.6, span_m=0.6, fill_m=1.0, material='concrete', inlet='headwall')
    big = dict(shape='box', rise_m=3.0, span_m=6.0, fill_m=1.0, material='concrete', inlet='wingwall')
    zc_s, n_s = sized_notch(small, 100.0, 103.0, 20.0); zc_b, n_b = sized_notch(big, 100.0, 103.0, 20.0)
    assert abs(zc_s - 101.4) < 1e-6 and zc_b == 100.0 and n_s > 1.0 and n_b < n_s and 0.035 <= n_b
    assert sized_notch(dict(shape='bridge', rise_m=2, span_m=10), 100, 103, 20) is None and sized_notch(dict(shape=None), 100, 103, 20) is None
    assert sized_notch(dict(small, fill_m=None), 100.0, 103.0, 20.0)[0] == 100.0
    two = sized_notch(dict(small, n_barrels=2), 100.0, 103.0, 20.0)[1]; assert abs(two - n_s / 2) / n_s < 0.02 or two == 0.035
    ok.append('sized crossing notch (invert cap from fill + rise, HDS-5-equivalent Manning n; bridges / unknown sizes keep the default)')
    Qx = np.zeros((5, 6)); Qy = np.zeros((6, 5)); Qx[2, :] = 3.0          # 3 m3/s eastwards along row 2
    assert block_throughflow(Qx, Qy, 1, 4, 1, 4) == (3.0, 3.0)
    Qy[:, 2] = -2.0; Qx[:] = 0                                              # 2 m3/s northwards along column 2
    assert block_throughflow(Qx, Qy, 1, 4, 1, 4) == (2.0, 2.0); ok.append('flow through a block from LISFLOOD-FP face fluxes')
    # one-pass snapshot reading (post_snapshot_pass, LF_POST_WORKERS): identical to the old loops (two depth reads + a flux loop), 1 or 3 workers
    rs_ = np.random.default_rng(7); dps = tempfile.mkdtemp(prefix='w9ps_'); ny_, nx_ = 9, 11; SV_ = 300; snp_ = {}; qf_ = []
    for j_ in range(13):
        h_ = np.where(rs_.random((ny_, nx_)) < 0.4, rs_.random((ny_, nx_)) * 0.8, 0.0); h_[0, 0] = np.nan
        write_asc(f'{dps}/res-{j_:04d}.wd', h_, 0, 0, 20.0); snp_[j_] = f'{dps}/res-{j_:04d}.wd'
        write_asc(f'{dps}/res-{j_:04d}.Qx', rs_.standard_normal((ny_, nx_ + 1)), 0, 0, 20.0)
        if j_ != 5: write_asc(f'{dps}/res-{j_:04d}.Qy', rs_.standard_normal((ny_ + 1, nx_)), 0, 0, 20.0)
        qf_.append(f'{dps}/res-{j_:04d}.Qx')
    with open(f'{dps}/res-0003.wd') as f_, gzip.open(f'{dps}/res-0003.wd.gz', 'wt') as g_: g_.write(f_.read())
    os.remove(f'{dps}/res-0003.wd')
    land_ = rs_.random((ny_, nx_)) < 0.8; blk_ = [(1, 4, 1, 4), (0, 9, 0, 11), (5, 8, 2, 9)]; fj_ = {0, 2, 4, 6, 8, 10, 12}
    # reference: the loops as they were before 13 Dec 2026
    hs_r = None; fs_r = {}
    for j_ in sorted(fj_):
        h_ = np.nan_to_num(read_asc(snp_[j_])[0], nan=0.0); hs_r = h_ if hs_r is None else np.maximum(hs_r, h_)
        fs_r[j_] = dict(wet_km2=round(float(((h_ >= 0.1) & land_).sum() * 400 / 1e6), 1), deep_km2=round(float(((h_ >= 0.5) & land_).sum() * 400 / 1e6), 1))
    t15 = np.zeros((ny_, nx_), np.float32); t30 = np.zeros((ny_, nx_), np.float32); ta_ = np.full((ny_, nx_), np.nan, np.float32); FR_r = []; FT_r = []
    for j_ in sorted(snp_):
        h_ = np.nan_to_num(read_asc(snp_[j_])[0], nan=0.0); FR_r.append(np.clip(np.round(h_ * 100), 0, 65000).astype(np.uint16)); FT_r.append(j_ * SV_ / 3600.0)
        t15 += (h_ >= 0.15) * (SV_ / 3600.0); t30 += (h_ >= 0.30) * (SV_ / 3600.0); ta_ = np.where(np.isnan(ta_) & (h_ >= 0.30), j_ * SV_ / 3600.0, ta_)
    fl_r = {}
    for fq_ in qf_:
        j_ = int(re.search(r'-(\d+)\.Qx$', fq_).group(1)); fy_ = fq_[:-3] + '.Qy'
        if not _rexists(fy_): continue
        Qx_ = np.nan_to_num(read_asc(fq_)[0]) * 20.0; Qy_ = np.nan_to_num(read_asc(fy_)[0]) * 20.0
        fl_r[j_] = [block_throughflow(Qx_, Qy_, *b_) for b_ in blk_]
    for nw_ in (1, 3):
        P_ = post_snapshot_pass(snp_, qf_, fj_, land_, 20.0, SV_, (ny_, nx_), blk_, 20.0, nw_)
        assert P_['workers'] == nw_ and np.array_equal(P_['hsnap'], hs_r) and P_['fstats'] == fs_r and P_['FT'] == FT_r
        assert np.array_equal(P_['FR'][:len(P_['FT'])], np.stack(FR_r)) and np.array_equal(P_['tover15'], t15) and np.array_equal(P_['tover30'], t30)
        assert np.array_equal(P_['tarr30'], ta_, equal_nan=True) and P_['flux'][5] == ('no_qy',)
        assert sorted(j_ for j_, v_ in P_['flux'].items() if v_[0] == 'ok') == sorted(fl_r)
        for j_, v_ in fl_r.items(): assert [(float(a_), float(b_)) for a_, b_ in zip(P_['flux'][j_][1], P_['flux'][j_][2])] == v_
    # the C parser gives the same float32 as the old str-split parser
    vv_ = np.concatenate([rs_.random(2000) * 100, 10 ** rs_.uniform(-8, 4, 2000)]); tx_ = ' '.join('%.6g' % v_ for v_ in vv_)
    write_asc(f'{dps}/p.asc', vv_.reshape(40, 100), 0, 0, 1.0, fmt='%.6g')
    assert np.array_equal(read_asc(f'{dps}/p.asc')[0].ravel(), np.array(tx_.split(), dtype=np.float32))
    shutil.rmtree(dps, ignore_errors=True)
    ok.append('one pass over the snapshots (1 and 3 workers): frames, timing grids and flux blocks identical to the old loops; C ascii parser identical')
    Zr = np.full((20, 20), 103.0, np.float32); Zr[:, 10] = 100.0                     # stream along column 10 under a road fill on row 5
    Zr[4:7, :] = 104.0
    rows_x = [dict(id='a', **small), dict(id='b', shape='bridge', rise_m=2.0, span_m=8.0), dict(id='out')]
    xs_ = [150000 + 10.5 * 20, 150000 + 10.5 * 20, 140000]; ys_ = [905400 - 5.5 * 20, 905400 - 5.5 * 20, 905000]
    Zd, Nd, Gd = open_crossings(Zr, rows_x, xs_, ys_, (150000, 905000, 150400, 905400), 20.0, 2, False)
    assert len(Gd) == 2 and Zd[5, 10] == 100.0 and Zd[4:7, 9:12].max() == 100.0 and np.isnan(Nd).all() and Zr[5, 10] == 104.0
    Zs, Ns, Gs = open_crossings(Zr, rows_x, xs_, ys_, (150000, 905000, 150400, 905400), 20.0, 2, True)
    assert Gs[0]['n_eq'] is not None and Gs[1]['n_eq'] is None and abs(Zs[5, 10] - 100.0) < 1e-6         # bridge on top keeps the full opening
    Zs, Ns, Gs = open_crossings(Zr, rows_x[:1], xs_[:1], ys_[:1], (150000, 905000, 150400, 905400), 20.0, 2, True)
    assert abs(Zs[5, 10] - (104.0 - 1.6)) < 1e-5 and np.isfinite(Ns[4:7, 9:12]).all() and Gs[0]['zcut'] == 102.4
    ok.append('crossing notches: default full opening, sized notch only where the survey gives a culvert')
    # LF_NOTCH_FIX: (a) no chaining of a deep notch into its neighbour, (b) the notch is face-connected to the cell that set its level
    Zn = np.full((12, 12), 110.0, np.float32); Zn[10, 1] = 90.0                       # one deep cell (a ravine) in the SW
    bx_ = (150000, 905000, 150240, 905240); cxy = lambda r, c: (150000 + (c + 0.5) * 20, 905240 - (r + 0.5) * 20)
    (xa, ya), (xb, yb) = cxy(8, 3), cxy(6, 5)                                       # crossing A two cells (corner) from the ravine, B 2 cells from A
    Zd_, _, Gd_ = open_crossings(Zn, [dict(id='A'), dict(id='B')], [xa, xb], [ya, yb], bx_, 20.0, 2, False)
    assert Zd_[6, 5] == 90.0 and Gd_[1]['zcut'] == 90.0                             # default: B copies A's 90 m cut (20 m below the ground)
    Zf_, _, Gf_ = open_crossings(Zn, [dict(id='A'), dict(id='B')], [xa, xb], [ya, yb], bx_, 20.0, 2, False, fix=True)
    assert Zf_[6, 5] == 110.0 and Gf_[1]['zcut'] == 110.0 and Zf_[8, 3] == 90.0      # fix: B reads the un-notched DEM; A still opens to the ravine
    assert Zf_[10, 2] == 90.0 or Zf_[9, 1] == 90.0                                  # ... and A's 3x3 block (rows 7-9, cols 2-4) is face-joined to (10, 1)
    Zb_, _, stb = breach_depressions(Zd_, 4.0, d4=True); Zc2, _, stc = breach_depressions(Zf_, 4.0, d4=True)
    assert stb['kept_deep'] >= 1 and Zb_[8, 3] == 90.0 and Zb_[9, 2] == 90.0
    ok.append('LF_NOTCH_FIX: notches read the un-notched DEM (no chained cuts) and are face-joined to their outlet cell')
    # LF_CHAN_ENFORCE: a flowline in a conduit under a 5 m rise (lidar keeps the street) between two open reaches, a hollow beside it
    Ze = np.full((7, 12), 50.0, np.float32); Ze[3, :] = np.linspace(40.0, 34.5, 12); Ze[3, 4:8] = 39.5 + np.r_[0, 5, 5, 0]   # buried reach climbs 5 m
    Ze[3, 0] = 50.0; Ze[2, 3] = 36.0; che = np.zeros_like(Ze, bool); che[3, 1:] = True                                   # source at col 1; hollow beside the channel
    Zk2, _, _ = breach_depressions(Ze, 4.0, d4=True); assert Zk2[3, 5] > 40                                              # the default keeps the hump
    Zen, lowe, ste = enforce_channels(Ze, che, 10.0); assert Zen[3, 5] <= Ze[3, 3] and lowe[3, 5] and not lowe[2, 3] and ste['max_cut_m'] <= 10
    Zen2, _, _ = enforce_channels(Ze, che, 2.0); assert Zen2[3, 5] > 40                                                  # over the cap: left as it is
    ok.append('LF_CHAN_ENFORCE: a buried reach is carved along the flowline within the cap, nothing off the channel is lowered')
    # channel pits may be cut deeper than the cap (LF_BREACH_CHAN_MAX)
    Zp = np.full((7, 9), 20.0, np.float32); Zp[3, :] = [20, 10, 10, 10, 16, 9, 9, 9, 8]   # river along row 3, a 6 m road fill at column 4
    ch = np.zeros_like(Zp, bool); ch[3, :] = True
    Zk, low_k, st_k = breach_depressions(Zp, 4.0); assert Zk[3, 4] == 16 and st_k['kept_deep'] >= 1
    Zc_, low_c, st_c = breach_depressions(Zp, 4.0, ch, 12.0); assert Zc_[3, 4] <= 10 and st_c['chan_deep_cut'] >= 1
    ok.append('channel pits behind a fill deeper than the cap are carved with LF_BREACH_CHAN_MAX, kept without it')
    # LF_BREACH_D4: a pit whose only low exit is a corner-to-corner step is closed for the face-flux solver; d4 carves a face-connected outlet
    Zq = np.full((5, 5), 7.0, np.float32); Zq[2, 2] = 5.0; Zq[3, 3] = 4.0; Zq[4, 4] = 3.0     # pit (2,2) drains diagonally to the SE corner
    Z8, _, _ = breach_depressions(Zq, 4.0); Z4, low4, _ = breach_depressions(Zq, 4.0, d4=True)
    assert Z8[2, 3] == 7 and Z8[3, 2] == 7                                       # 8-connected: no face-connected outlet carved
    assert min(Z4[2, 3], Z4[3, 2]) <= 5.0 and low4.any()                            # 4-connected: a face neighbour is cut to the pit level
    ok.append('LF_BREACH_D4 carves face-connected (4-neighbour) outlets; 8-connected carving leaves corner-only exits')
    # LF_XINGS_BLOCKED: a blocked culvert keeps the road fill as a dam that depression breaching may not carve through
    Zb = np.full((7, 9), 20.0, np.float32); Zb[3, :] = [20, 10, 10, 10, 13, 9, 9, 9, 8]   # river along row 3, a 3 m fill at column 4
    Zo_, _, _ = breach_depressions(Zb, 4.0); assert Zo_[3, 4] <= 10                   # unprotected: carved (the default stand-in for the pipe)
    xb_, yb_ = [150000 + 4.5 * 20], [905000 + 7 * 20 - 3.5 * 20]
    Zbl, Pb, XGb = block_crossings(Zb, [dict(id='x')], xb_, yb_, (150000, 905000, 150000 + 9 * 20, 905000 + 7 * 20), 20.0, 2)
    Zbb, _, _ = breach_depressions(Zbl, 4.0, protect=Pb); assert Zbb[3, 4] >= 13 and Pb[3, 4] and len(XGb) == 1 and XGb[0]['blocked']
    assert is_bridge(dict(nbi_id='123')) and is_bridge(dict(span_m=8.0)) and is_bridge(dict(xtype='slab')) and not is_bridge(dict(xtype='tiger2020 road')) \
        and not is_bridge(dict(shape='circular', xtype='culvert includes frame culverts'))
    ok.append('LF_XINGS_BLOCKED keeps a culvert fill as a dam (no notch, not carved); bridges stay open')
    # velocity output (LF_VOUT): cell speed as LISFLOOD-FP's UpdateV, peaks from snapshots and from .maxVc / .maxVcd
    Vx = np.zeros((2, 4)); Vy = np.zeros((3, 3)); Vx[0, 1] = -3.0; Vx[0, 2] = 1.0; Vy[1, 0] = 4.0
    sp = cell_speed(Vx, Vy); assert abs(sp[0, 0] - 5.0) < 1e-6 and abs(sp[0, 1] - 3.0) < 1e-6 and abs(sp[1, 0] - 4.0) < 1e-6 and sp[1, 2] == 0
    vd = f'{d}/vel'; os.makedirs(f'{vd}/results'); g = (2, 3)
    for j, (u, hh) in enumerate(((1.0, 0.2), (2.0, 0.5), (0.5, 1.0))):
        write_asc(f'{vd}/results/res-{j:04d}.Vx', np.full((2, 4), u), x0, y0, res); write_asc(f'{vd}/results/res-{j:04d}.Vy', np.zeros((3, 3)), x0, y0, res)
        write_asc(f'{vd}/results/res-{j:04d}.wd', np.full(g, hh), x0, y0, res)
    vm, dvm, inf_ = velocity_peaks(vd, 'res', g)
    assert np.allclose(vm, 2.0) and np.allclose(dvm, 1.0) and inf_['snapshots'] == 3 and inf_['vmax_source'] == 'max of snapshots' and not glob.glob(f'{vd}/results/*.Vx')
    write_asc(f'{vd}/results/res.maxVc', np.full(g, 2.5), x0, y0, res); write_asc(f'{vd}/results/res.maxVcd', np.full(g, 0.6), x0, y0, res)
    vm, dvm, inf_ = velocity_peaks(vd, 'res', g); assert np.allclose(vm, 2.5) and np.allclose(dvm, 1.5) and inf_['vmax_source'].startswith('maxVc')
    for j, (u, hh) in enumerate(((1.0, 0.2), (2.0, 0.5), (0.5, 1.0))):     # LF_VDUR: snapshots at or above each speed (with depth >= 0.02 m)
        write_asc(f'{vd}/results/res-{j:04d}.Vx', np.full((2, 4), u), x0, y0, res); write_asc(f'{vd}/results/res-{j:04d}.Vy', np.zeros((3, 3)), x0, y0, res)
    os.environ['LF_VDUR'] = '1.0,1.5'; _, _, inf_ = velocity_peaks(vd, 'res', g); del os.environ['LF_VDUR']
    assert inf_['_vdur']['vdur_count'][:, 0, 0].tolist() == [2, 1] and int(inf_['_vdur']['vdur_snapshots']) == 3
    assert 'hazard' in write_par(f'{d}/v.par', 'r', 60, extra=['hazard'])
    ok.append('velocity output: UpdateV cell speed, peak speed (.maxVc else snapshots), peak depth x speed')
    # storm-drain sink: source patch on a synthetic tree (CRLF kept, idempotent), lf_drains on synthetic pipes, infilfile in the .par
    sd = f'{d}/lfsrc'; os.makedirs(f'{sd}/cuda/acc')
    open(f'{sd}/infevap.cpp', 'w', newline='').write('void FPInfiltration()\r\n{\r\n          ' + CPU_SINK_OLD + '\r\n}\r\n')
    open(f'{sd}/cuda/acc/cuda_acc_simulate.cu', 'w', newline='').write('#include "x.cuh"\n\nvoid lis::cuda::acc::Simulation::run\n(\n)\n{\n' + CUDA_LOAD_ANCHOR + '\n\twhile (1)\n\t{\n' + CUDA_STEP_ANCHOR + '\n\t}\n}\n')
    r1 = patch_drain_sink(sd, cuda=True); t1 = open(f'{sd}/infevap.cpp', newline='').read(); c1 = open(f'{sd}/cuda/acc/cuda_acc_simulate.cu').read()
    r2 = patch_drain_sink(sd, cuda=True); assert r1 == r2 == dict(cpu=True, cuda=True) and open(f'{sd}/infevap.cpp', newline='').read() == t1
    assert 'dist_infiltration' in t1 and '\r\n' in t1 and '\n' not in t1.replace('\r\n', '') and c1.count('mfw_drain_sink_ACC') == 2 and c1 == open(f'{sd}/cuda/acc/cuda_acc_simulate.cu').read()
    assert c1.index('d_mfw_sink = nullptr') < c1.index('BoundCs boundCs') and c1.index('mfw_drain_sink_ACC <<') < c1.index('dynamic_dt.update_dt_ACC')
    assert patch_drain_sink(sd + '_none', cuda=False) == dict(cpu=False, cuda=False)
    assert 'infilfile drains.asc' in write_par(f'{d}/dr.par', 'r', 60, infiltration=1e-6, extra=['infilfile drains.asc'])
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import lf_drains; lf_drains.selftest()
    ok.append('storm-drain sink: LISFLOOD-FP source patch (CPU FPInfiltration + opt-in CUDA kernel, idempotent, CRLF kept), lf_drains synthetic pipes')
    # LF_LOSS=cn and cn_dcia against the hand numbers in docs/proto/urban/FINDINGS.md section 2 (HSG C, CN 73, AMC II, x 0.91)
    Pt = np.array([20.0, 30.0, 45.0, 60.0, 106.0])
    hand = {0.3: [0.0, 1.3, 5.9, 12.8, 42.4], 0.5: [0.4, 2.7, 9.0, 17.6, 51.1], 0.8: [2.0, 6.5, 15.6, 26.6, 65.5]}
    hand_imp = {0.3: [5.4, 8.4, 12.9, 17.4, 31.2], 0.5: [9.0, 14.0, 21.5, 29.0, 52.0], 0.8: [14.4, 22.4, 34.4, 46.4, 83.2]}
    for f_, q_ in hand.items():
        assert np.allclose(cn_excess(Pt, (f_ * 98 + (1 - f_) * 73) * 0.91), q_, atol=0.06), f_
    for f_, q_ in hand_imp.items():
        rp = Pt[None, :]                                              # one hour of rain, five storms side by side
        ex, _ = cn_dcia_excess(rp, np.full(5, f_), np.full(5, 73.0), None, 0.91, 'II', 2.0, '1')
        perv = (1 - f_) * cn_excess(Pt, 73 * 0.91)
        assert np.allclose(ex[0] - perv, q_, atol=0.06), (f_, ex[0] - perv)
    # LF_CN_IA (VOL1): HSG C, CN 73, 25 mm in one hour -> 0.4 mm with Ia = 0.2 S, 1.8 mm with Hawkins Ia = 0.05 S0.05
    assert abs(float(cn_excess(25.0, 73.0, '0.2')) - 0.38) < 0.01 and abs(float(cn_excess(25.0, 73.0, '0.05')) - 1.78) < 0.02
    r3 = np.array([[2.0], [20.0], [3.0]])                            # cumulative per event: hourly split sums to the event total
    e3, _ = cn_dcia_excess(r3, np.array([0.5]), np.array([73.0]), None, 0.91, 'II', 2.0, 'sutherland')
    e1, _ = cn_dcia_excess(r3.sum(0, keepdims=True), np.array([0.5]), np.array([73.0]), None, 0.91, 'II', 2.0, 'sutherland')
    assert abs(e3.sum() - e1.sum()) < 1e-4 and np.all(e3 >= -1e-6)
    assert abs(dcia_fraction(np.array([0.5]))[0] - 0.354) < 0.001 and dcia_fraction(np.array([0.005]))[0] == 0 and abs(dcia_fraction(np.array([1.0]))[0] - 1) < 1e-6
    e0, _ = cn_dcia_excess(r3, np.array([0.0]), np.array([73.0]), None, 0.91); assert np.allclose(e0[:, 0].sum(), cn_excess(25.0, 73 * 0.91), atol=1e-4)  # no pavement -> plain CN
    ew, _ = cn_dcia_excess(r3, np.array([0.5]), np.array([73.0]), np.array([True]), 0.91); assert np.allclose(ew[:, 0], r3[:, 0])
    m_ = cn_dcia_excess(np.array([[30.0]]), np.array([0.5]), np.array([73.0]), None, 0.91, 'II', 2.0, 'sutherland')[0][0, 0]
    assert 14.0 * 0.354 / 0.5 < m_ < 14.0 + 0.5 * 3.4, m_                 # 30 mm on a half-paved cell: between connected-only and all-connected
    ri_, si_ = rain_minus_infil(np.array([[[5.0, 1.0]], [[0.5, 3.0]], [[2.0, 0.0]]], np.float32), 2.0)
    assert np.allclose(ri_[:, 0, :], [[3.0, 0.0], [0.0, 1.0], [0.0, 0.0]]) and abs(si_['kept_share'] - 4.0 / 11.5) < 1e-3
    assert rain_minus_infil(np.ones((2, 1, 1), np.float32), 0.0)[0].sum() == 2.0
    ok.append('LF_INFIL_MODE=rain: max(R - mmh, 0) per cell and hour, kept share')
    Ru, su = urban_drain(np.full((2, 2, 3), 10.0, np.float32), 12.0, np.array([[True, False, True], [False, False, True]]))
    assert float(Ru[:, 0, 0].sum()) == 0.0 and float(Ru[:, 0, 1].sum()) == 20.0 and su['dev_share'] == 0.5, (Ru, su)
    ok.append('LF_URBAN_DRAIN_MMH: built-up cells only, max(R - mmh, 0)')
    ok.append('LF_LOSS=cn reproduces FINDINGS table; cn_dcia: connected pavement = IMP (P - 2 mm), CN on pervious only, event-cumulative, water = rain')
    import pandas as pd_
    t19 = pd_.Timestamp('2019-07-06T18:00Z'); t21 = pd_.Timestamp('2021-07-09T12:00Z')
    s19 = [l for l, _ in mrms_sources(t19)]; s21 = [l for l, _ in mrms_sources(t21)]
    assert s19[0] == 'IEM GaugeCorr_QPE_01H' and not any(l.startswith('AWS') for l in s19) and s19[-1] == 'IEM RadarOnly_QPE_01H', s19
    assert s21[0] == 'AWS MultiSensor_QPE_01H_Pass2' and s21[1] == 'IEM MultiSensor_QPE_01H_Pass2', s21
    assert dict(mrms_sources(t19))['IEM GaugeCorr_QPE_01H'] == ('https://mtarchive.geol.iastate.edu/2019/07/06/mrms/ncep/GaugeCorr_QPE_01H/'
                                                                'GaugeCorr_QPE_01H_00.00_20190706-180000.grib2.gz')
    assert dict(mrms_sources(t21))['AWS MultiSensor_QPE_01H_Pass2'].endswith('/20210709/MRMS_MultiSensor_QPE_01H_Pass2_00.00_20210709-120000.grib2.gz')
    seen = []
    fake = lambda have: (lambda url: (seen.append(url), b'x' if any(h in url for h in have) else None)[1])
    assert mrms_fetch_raw(t21, fake(['noaa-mrms-pds']))[1] == 'AWS MultiSensor_QPE_01H_Pass2' and len(seen) == 1
    assert mrms_fetch_raw(t21, fake(['mtarchive']))[1] == 'IEM MultiSensor_QPE_01H_Pass2'           # AWS hour missing -> IEM Pass2
    assert mrms_fetch_raw(t19, fake(['GaugeCorr']))[1] == 'IEM GaugeCorr_QPE_01H'
    assert mrms_fetch_raw(t19, fake(['RadarOnly']))[1] == 'IEM RadarOnly_QPE_01H'
    try: mrms_fetch_raw(t19, fake([])); raise AssertionError('no source should raise')
    except RuntimeError: pass
    cd_ = tempfile.mkdtemp(prefix='w9mr_'); mrms_fetch_raw(t19, fake(['GaugeCorr']), cd_); seen.clear()
    assert mrms_fetch_raw(t19, fake([]), cd_)[1] == 'IEM GaugeCorr_QPE_01H' and not seen; shutil.rmtree(cd_)   # cache hit, no download
    os.environ.pop('LF_RAIN_SHIFT_M', None); assert rain_shift() is None
    os.environ['LF_RAIN_SHIFT_M'] = '0,0'; assert rain_shift() is None
    os.environ['LF_RAIN_SHIFT_M'] = '-12000,3500'; assert rain_shift() == (-12000.0, 3500.0); del os.environ['LF_RAIN_SHIFT_M']
    I_ = dict(RAIN_OBS=np.arange(2 * 7 * 6, dtype=np.float32).reshape(2, 7, 6), Z=np.ones((7, 6), np.float32), Z_RAW=np.ones((7, 6), np.float32),
              ZMAX10=np.ones((7, 6), np.float32), water=np.eye(7, 6, dtype=bool), chan=np.zeros((7, 6), bool), carved=np.zeros((7, 6), bool),
              sea=np.zeros((7, 6), bool), IMP=np.full((7, 6), 0.25, np.float32), CN=np.full((7, 6), 80.0, np.float32))
    sp_ = surr_pack(os.path.join(tempfile.mkdtemp(prefix='w9sp_'), 's.npz'), I_, (0, 0, 120, 140), 20.0, dict(t0='2023-01-01T00:00Z', hours=2), coarsen=5)
    with np.load(sp_['path']) as q_:
        assert q_['rain'].shape == (2, 2, 2) and abs(float(q_['rain'][0, 0, 0]) - I_['RAIN_OBS'][0, :5, :5].mean()) < 0.05 and q_['imp'][0, 0] == 25
        assert q_['mask'][0, 0] == 1 and json.loads(str(q_['meta']))['shape'] == [7, 6] and int(q_['rain_coarsen']) == 5
    ok.append('LF_RAIN_SHIFT_M parsing (unset / 0,0 = no shift); LF_SURR_SAVE pack (block-mean rain, masks, meta)')
    c_ = storm_cfg('jul2019'); assert c_['t0'] == '2019-07-06T14:00Z' and c_['hours'] == 18 and c_['frame_min'] == 30
    assert storm_cfg('sep2023')['hours'] == 36 and storm_cfg('aug2018b')['hours'] == 22
    import tempfile as tf_
    td_ = tf_.mkdtemp(); la_ = np.array([42.6, 42.5, 42.4]); lo_ = np.array([-72.0, -71.9, -71.8]); mm_ = np.full((2, 3, 3), -1.0, np.float32); mm_[0] = [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
    np.savez_compressed(f'{td_}/evtest.npz', times=np.array(['2017-08-21T14:00Z', '2017-08-21T15:00Z']), lat=la_, lon=lo_, mm=mm_)
    import pandas as pd; t_ = pd.Timestamp('2017-08-21T14:00Z')
    v_ = mrms_npz_hour(t_, np.array([42.5]), np.array([-71.9]), 'evtest', td_); assert v_ is not None and abs(float(v_[0, 0]) - 4.0) < 1e-5, v_
    assert mrms_npz_hour(t_ + pd.Timedelta(hours=1), np.array([42.5]), np.array([-71.9]), 'evtest', td_) is None   # all missing -> falls back
    assert mrms_npz_hour(t_ + pd.Timedelta(hours=5), np.array([42.5]), np.array([-71.9]), 'evtest', td_) is None   # not staged
    assert mrms_npz_hour(t_, np.array([42.5]), np.array([-71.9]), 'nostorm', td_) is None; shutil.rmtree(td_)
    ok.append('MRMS_SRC1: staged dynamical.org hours read on the model grid; missing or unstaged hours fall back')
    ok.append('MRMS sources: AWS Pass2 first from 2020-10-14, IEM Pass2 when AWS lacks the hour, IEM GaugeCorr before; cache; catalogue storm config')
    shutil.rmtree(d)
    import lf_subhourly; ok += ['lf_subhourly: ' + o for o in lf_subhourly.selftest(sys.modules[__name__])]
    import lf_raingauge; ok += lf_raingauge.selftest()
    import lf_antecedent; ok += lf_antecedent.selftest()
    import lf_nwm_soil; ok += lf_nwm_soil.selftest()
    import lf_greenampt; ok += lf_greenampt.selftest()     # LF_LOSS=ga (docs/proto/runoff/PREREG_GA1.md)     # LF_CN_AMC=nwm (docs/proto/runoff/NWM_AMC_PREREG.md)
    import lf_curbs; ok += lf_curbs.selftest()     # LF_CURBS=1 (docs/proto/curbs/PREREG_CURBS1.md)
    for o in ok: print('ok  ', o)
    print(f'SELFTEST PASSED ({len(ok)} checks)')


if __name__ == '__main__':
    if '--selftest' in sys.argv: selftest()
    else: main()
