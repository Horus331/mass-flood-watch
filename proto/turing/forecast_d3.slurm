#!/bin/bash
# Live forecast, SHADOW run on Turing (docs/proto/forecast/GATE.md "Whole-district shadow run"): all of MassDOT District 3 at 20 m on the GPU for
# one HRRR cycle whose gate fired, one ARRAY task per time-lagged ensemble member. SHADOW: computed, published and archived beside the public
# forecast, clearly labelled, NOT the headline: forecast/DISTRICT.md found the district-wide run over-flags 3.2x (888 vs 276 segments, the
# 90th-percentile rain spreading), so the GitHub box runs stay the public forecast until a pre-registered fix passes.
# Queued by .github/workflows/forecast.yml (gate job, proto/forecast_turing.py request) at the FRONT of jobs.json on the turing-queue branch:
#   {"id": "fcd3_forecast_d3_2026110112", "kind": "forecast_d3", "env": {"CYCLE": "2026-11-01T12Z", "MEMBERS": "2026-11-01T12Z,...",
#    "HOURS": "48", "PFX": "forecast_d3", "REQ_AT": "2026-11-01T13:50:12Z"},
#    "sbatch": {"array": "0-7", "partition": "short", "gres": "gpu:1", "constraint": "A100|H100|H200", "time": "06:00:00"}}
# Turing limits (QUEUE.md, diag 1 Nov 2026): every array task counts against the per-user submit cap (short 100); short allows 12 GPUs per user,
# so the 8 members can run side by side (quick allows one GPU per user). A100 / H100 / H200 only: the CUDA build is FP64.
# Each task: the same flood-model set-up as the GitHub box jobs (HRRR rain of its member, 20 km / 90th percentile neighbourhood, CN x 0.88 AMC II,
# LF_PARITY=1, 2 mm/h, LF_QOUT=1), only the box is the whole district (17.6 M cells); 30-min depth frames (w9 default)
# feed the map. Then proto/prototype.py -> $LF_WORK/fcd3_<PFX>_<cycle>/m<j>/.
# Publishing (under a lock, from the task that completes it): when task 0 is done, and again when the last member is done (k-of-n complete):
# replay pack docs/site/data/<PFX>/ (build_tiled, 5-min frames, 80 m overview and 20 m tiles; the image sheets on the branch frames-<PFX>), k-of-n (proto/forecast_kofn.py), network.json and
# docs/site/data/<PFX>_status.json. The public forecast_status.json only gets a 'shadow' pointer (same cycle only); its headline, roads and map
# stay the boxes'. One commit per publish, pushed through the deploy key.
#   FORCE=1: run even if the gate is quiet for CYCLE (tests on past storms).  PFX other than forecast_d3: a test, live status untouched.
#   STAGE (8 Nov 2026): solve = GPU array job, solver only (w9 LF_STAGE=solve), always exits 0 and marks the member SOLVED or FAILED, so the
#   post job's afterok dependency can never hang; post = CPU array job "after" the solve request (no gres): w9 LF_STAGE=post, prototype.py,
#   publish. 5-min frames of 17.6 M cells take hours to post-process: on the GPU node that held a GPU idle (Turing alert, job 2485192).
#   No STAGE: both in one job (old behaviour; only with a GPU).
# GPU type: chosen by the request (constraint A100|H100|H200 for the live shadow run, proto/forecast_turing.py); tests may run on any free GPU.
#SBATCH -J fcd3
#SBATCH -p short
#SBATCH -N 1
#SBATCH -n 8
#SBATCH --mem=96G
#SBATCH -t 06:00:00
#SBATCH -o fcd3_%A_%a.out
set -eo pipefail
source proto/turing/env.sh
[[ "${CYCLE:-}" =~ ^20[0-9]{2}-[01][0-9]-[0-3][0-9]T[0-2][0-9]Z$ ]] || { echo "CYCLE must look like 2026-11-01T12Z"; exit 2; }
[[ "${MEMBERS:-}" =~ ^(20[0-9]{2}-[01][0-9]-[0-3][0-9]T[0-2][0-9]Z,?){1,12}$ ]] || { echo "MEMBERS: comma-separated cycles"; exit 2; }
[[ "${HOURS:-48}" =~ ^[0-9]{1,2}$ ]] || exit 2
PFX=${PFX:-forecast_d3}; [[ "$PFX" =~ ^[a-z0-9_]{3,40}$ ]] || exit 2
REPO=$PWD
IFS=, read -ra M <<< "$MEMBERS"; N=${#M[@]}; J=${SLURM_ARRAY_TASK_ID:-0}
[ $J -lt $N ] || { echo "task $J: no member"; exit 0; }
STAGE=${STAGE:-}; [[ "$STAGE" =~ ^(|solve|post)$ ]] || { echo "STAGE must be solve or post"; exit 2; }
MEM=${M[$J]}; TAG=$(echo $CYCLE | tr -dc 0-9); FC=$LF_WORK/fcd3_${PFX}_$TAG; R=$FC/m$J; mkdir -p $FC
now() { date -u +%Y-%m-%dT%H:%M:%SZ; }
if [ "$STAGE" != post ]; then rm -rf $R; rm -f $FC/PUBLISHED_ALL; mkdir -p $R; echo "start=$(now)" > $R/times; echo "member=$MEM" >> $R/times; nvidia-smi || true; fi
NAME=fcd3_${PFX}_${TAG}_m$J
export LF_NO_UPLOAD=1 OMP_NUM_THREADS=${SLURM_NTASKS:-8} GIT_SHA=$(git rev-parse --short HEAD)
export BOX=128000,856000,206000,946000 RES=20 STORM=forecast LF_RAIN=hrrr LF_HRRR_INIT=$MEM LF_HRRR_HOURS=$HOURS LF_ALLOW_DRY=1 LF_HRRR_NBHD=20,90
export LF_LOSS=cn LF_CN_AMC=II LF_CN_SCALE=0.88 LF_PARITY=1 LF_INFIL_MMH=2 LF_QOUT=1 LF_NOTCH_FIX=1 LF_CHAN_ENFORCE=1 LF_BASEFLOW_WATER=0 PROTO_RES_CONSISTENT=1 PROTO_RC_START_H=rain          # = forecast.yml flood job (same settings)
# 20 Dec 2026 (docs/proto/forecast/SPINUP_D3.md): forecast.yml also sets LF_SPINUP_H=12 (12 h of observed MRMS before the cycle) and
# LF_PHASE=1 (frozen precipitation kept out of the water); these runs started dry. SPINUP / PHASE switch them on here (on by default
# since 20 Dec 2026, when the SPINUP_D3 checks passed, docs/proto/forecast/spinup/RESULT.md); PUBLISH=0 writes only the k-of-n result to docs/proto/forecast/spinup/ (no site files)
SPINUP=${SPINUP:-12}; [[ "$SPINUP" =~ ^[0-9]{1,2}$ ]] || exit 2; PHASE=${PHASE:-1}; [[ "$PHASE" =~ ^[01]$ ]] || exit 2
PUBLISH=${PUBLISH:-1}; [[ "$PUBLISH" =~ ^[01]$ ]] || exit 2
[ "$SPINUP" != 0 ] && export LF_SPINUP_H=$SPINUP
# 26 Dec (SPREAD_ARM1, shadow test only, docs/agent/BACKLOG.md): NBHD=off runs the raw HRRR rain without the 20 km / 90th spreading;
# NBHD=R,P another spreading. Unset = 20,90 as live. Use with PUBLISH=0 and its own PFX so no site file changes.
NBHD=${NBHD:-}; [[ "$NBHD" =~ ^(|off|[0-9]{1,2},[0-9]{1,2})$ ]] || { echo "NBHD must be off or R,P"; exit 2; }
[ "$NBHD" = off ] && unset LF_HRRR_NBHD; [[ "$NBHD" =~ , ]] && export LF_HRRR_NBHD=$NBHD
[ "$PHASE" = 1 ] && export LF_PHASE=1
RAIN_SCALE=${RAIN_SCALE:-}; [[ "$RAIN_SCALE" =~ ^([0-2](\.[0-9]{1,3})?)?$ ]] || exit 2   # 21 Dec: upper-case arm of the 24 Dec test (descriptive only)
[ -n "$RAIN_SCALE" ] && export LF_RAIN_SCALE=$RAIN_SCALE
# 21 Dec (docs/proto/depth/PREREG_DEM_CREST2.md, test runs only): BASEFLOW / DAMS / CHAN_ENFORCE override the start water, dams and channel burn
for v_ in BASEFLOW BASEFLOW_WATER DAMS CHAN_ENFORCE; do x_=${!v_:-}; [[ "$x_" =~ ^[01]?$ ]] || { echo "$v_ must be 0 or 1"; exit 2; }; [ -n "$x_" ] && export LF_$v_=$x_; done
# 21 Dec: stamp each member with the code and settings it ran with (the k-of-n status lists them; a cycle that straddles a change is marked)
if [ "$STAGE" != post ]; then echo "git=$GIT_SHA" >> $R/times; echo "settings=$(env | grep -E '^(LF_BASEFLOW_WATER|LF_LOSS|LF_SPINUP_H|LF_PHASE|LF_CN_SCALE|LF_INFIL_MMH|LF_RAIN_SCALE|LF_HRRR_NBHD)=' | sort | tr '\n' ' ' | sed 's/ $//')" >> $R/times; fi
# depth frames every 5 min (8 Nov 2026: every run of the model at 5 min); LF_COMPACT gzips the solver's snapshot files during the run
# (5-min ASCII snapshots of the whole district would be ~400 GB), PROTO_FRAME_PNG=0 skips prototype.py's per-frame PNGs (unused here).
# No velocity output (the shadow map has no flow layer)
export LF_SAVEINT=300 LF_COMPACT=1 PROTO_FRAME_PNG=0
export RUN_DIR=runs/forecast_$NAME LF_STAGE=$STAGE
# post speed (13 Dec 2026, LATENCY_D3.md fix 4 step 2): the snapshots are read once, by the job's 8 cores (identical outputs, w9 selftest), and
# the culvert flows at the road crest (same every cycle) are kept between cycles (sim/infra/culvert.py memo; identical values)
export LF_POST_WORKERS=${SLURM_NTASKS:-8} CULVERT_QCACHE=$LF_WORK/cache/culvert_q_v1.json
OUT=$LF_WORK/run_forecast_$NAME/out
if [ "$STAGE" = solve ]; then   # GPU: the solver only; never a non-zero exit (the post job depends on this one with afterok)
  if python sim/colab/w9_lisflood.py > $R/w9_solve.txt 2>&1 && [ -f $LF_WORK/run_forecast_$NAME/stage_solve.json ]; then echo "solved=$(now)" >> $R/times; touch $R/SOLVED
  else tail -30 $R/w9_solve.txt || true; rm -rf $LF_WORK/run_forecast_$NAME/results; echo "finish=$(now)" >> $R/times; touch $R/FAILED; fi
  exit 0
fi
# 22 Dec (ISSUE_LATENCY1, operations only): stamp when the post task starts, to split Slurm wait from w9 post work
[ "$STAGE" = post ] && [ -f $R/SOLVED ] && echo "post_start=$(now)" >> $R/times
if [ "$STAGE" = post ] && [ ! -f $R/SOLVED ]; then echo "member $J: no solve ($( [ -f $R/FAILED ] && echo failed || echo missing))"; [ -f $R/FAILED ] || { echo "finish=$(now)" >> $R/times; touch $R/FAILED; }
elif python sim/colab/w9_lisflood.py > $R/w9.txt 2>&1 && [ -f $OUT/meta.json ] && echo "post_w9=$(now)" >> $R/times && \
     PROTO_PTFRAMES=1 python -m cProfile -o $R/proto.prof proto/prototype.py --run-dir $OUT --out $R/proto --storm forecast > $R/proto.txt 2>&1; then   # fix 4 (LATENCY_D3.md): profile the post
  python -c "import pstats,sys;pstats.Stats(sys.argv[1]).sort_stats('cumulative').print_stats(30)" $R/proto.prof > $R/proto_prof.txt 2>&1 || true
  cp $OUT/meta.json $R/proto/flood_meta.json; echo "$OUT" > $R/OUTDIR; rm -rf $LF_WORK/run_forecast_$NAME/results; echo "finish=$(now)" >> $R/times; touch $R/DONE
else
  tail -30 $R/w9.txt || true; tail -10 $R/proto.txt 2>/dev/null || true; echo "finish=$(now)" >> $R/times; touch $R/FAILED
fi
# ---- publish (one task at a time): after the issue member, and when the last member finishes
exec 9>$FC/pack.lock; flock 9
NDONE=$( (ls -d $FC/m*/DONE $FC/m*/FAILED 2>/dev/null || true) | wc -l)   # ls exits 2 when one pattern matches nothing: under set -eo pipefail that ended every task
if [ $J != 0 ] && [ $NDONE -lt $N ]; then echo "member $J done; $NDONE of $N finished, publishing later"; exit 0; fi
if [ $J != 0 ] && [ ! -f $FC/m0/DONE ] && [ ! -f $FC/m0/FAILED ]; then echo "last member but the issue member is still running: it publishes"; exit 0; fi
if [ -f $FC/PUBLISHED_ALL ]; then echo "member $J done; the complete set ($N of $N) is already published"; exit 0; fi   # PUBLISH_ONCE1 (2 Jan 2027): members that finished while another published the full set do not publish it again
P=$FC/pack; mkdir -p $P
python proto/forecast.py gate --init $CYCLE $( [ "${FORCE:-0}" = 1 ] && echo --force ) --out $P/gate.json --github-output $P/gate.env > $P/gate.txt 2>&1 || { tail $P/gate.txt; exit 1; }
python - $P/gate.json "$MEMBERS" <<'PY'
import json, sys
G = json.load(open(sys.argv[1])); G['boxes_issue'] = G.get('boxes', [])
G['boxes'] = [dict(id='b1', box=[128000.0, 856000.0, 206000.0, 946000.0], member=sys.argv[2].split(',')[0], about='all of MassDOT District 3')]
G['ensemble'] = dict(members=sys.argv[2].split(','), rule='likely closed: >= 2 of the members; possible: 1', basis='docs/proto/forecast/ENSEMBLE.md')
json.dump(G, open(sys.argv[1], 'w'), indent=1)
PY
MA=""; for j in $(seq 0 $((N - 1))); do MA="$MA --member ${M[$j]}:b1=$FC/m$j/proto"; done
ISSUE="${CYCLE%Z}:00Z"     # ISSUE_WIRE1 (29 Dec 2026): DRY_CYCLE1 / MID_STORM1 issue-hour rule on in the shadow District run (replays passed a-d and the 18Z case)
python proto/forecast_kofn.py ensemble --gate $P/gate.json $MA --out $P/kofn.json --viewers $P/viewers.txt --prefix $PFX --issue "$ISSUE"
read KEY DIR BID MM < $P/viewers.txt || { echo "no member finished"; exit 1; }
if [ "$PUBLISH" = 0 ]; then   # test run (SPINUP_D3.md): only the k-of-n readout and the solve times go to main
  O=docs/proto/forecast/spinup; mkdir -p $REPO/$O; cp $P/kofn.json $REPO/$O/${PFX}_${TAG}_kofn.json
  for d in $FC/m*; do [ -f $d/times ] && { echo "[$(basename $d)]"; cat $d/times; grep -m20 -iE 'spin|mrms' $d/w9_solve.txt 2>/dev/null; }; done > $REPO/$O/${PFX}_${TAG}_times.txt
  cd $REPO; exec 8>"$HOME/.mfw_repo_git.lock"; flock -w 1800 8 || true
  if bash tools/commit_paths.sh "Forecast test $PFX $CYCLE: k-of-n readout (no site files)" $O/${PFX}_${TAG}_kofn.json $O/${PFX}_${TAG}_times.txt; then [ $NDONE -eq $N ] && touch $FC/PUBLISHED_ALL; fi
  exit 0
fi
JD=$(basename $(dirname $DIR)); RD=$(cat $FC/$JD/OUTDIR)
cd $REPO
write_status() {   # $1 = 1 while the map frames are still being built (fix 3, LATENCY_D3.md: closures before frames)
python - $FC $P "$N" "${REQ_AT:-}" "$PFX" "$MM" "$1" <<'PY'
import json, os, sys, glob
fc, p, n, req, pfx, mm, pend = sys.argv[1:]; T = {}
for d in sorted(glob.glob(os.path.join(fc, 'm*'))):
    if not os.path.isdir(d) or not os.path.exists(os.path.join(d, 'times')): continue
    T[os.path.basename(d)] = dict(l.strip().split('=', 1) for l in open(os.path.join(d, 'times')) if '=' in l)
    T[os.path.basename(d)]['ok'] = os.path.exists(os.path.join(d, 'DONE'))
import datetime as dt
K = json.load(open(os.path.join(p, 'kofn.json'))); fin = len(K['finished'].get('b1', []))
SETS = sorted({v.get('settings', '(not stamped)') for v in T.values()})     # 21 Dec: members run on different settings -> marked
x = dict(display='turing', shadow_run=True, dir='data/%s/' % pfx, coverage='Shadow run, not the forecast: whole District 3 at 20 m (Turing GPU)',
         title='Shadow run \u00b7 District 3', kind='Not the forecast. A test of the whole-district model on WPI\u2019s Turing GPU cluster, one run per forecast member (%d of %s finished; the map shows the %s run). '
         'It flags about 3 times as many roads as the radar run of the same storm (forecast/DISTRICT.md), so the forecast stays the box runs until a fix passes.' % (fin, n, mm),
         turing=dict(requested=req or None, members=T, published=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'), finished_members=fin, n_members=int(n)))
if pend == '1': x['map_pending'] = True; x['turing']['closures_first'] = True
if len(SETS) > 1: x['mixed_settings'] = SETS; x['kind'] += ' Note: the members of this cycle ran on different model settings (a change went live while it ran), so its counts mix the two.'
json.dump(x, open(os.path.join(p, 'extra.json'), 'w'))
PY
python proto/forecast.py status --gate $P/gate.json --run "$PFX=$DIR" --kofn $P/kofn.json --extra $P/extra.json --out docs/site/data/${PFX}_status.json
}
# fix 3 (LATENCY_D3.md): the closures (k-of-n status) are published first, before the 5-min map frames are built
write_status 1
exec 8>"$HOME/.mfw_repo_git.lock"; flock -w 1800 8 || echo "git lock wait timed out"
bash tools/commit_paths.sh "Forecast $PFX $CYCLE: shadow run closures ($( [ -f $FC/m0/DONE ] && echo issue member || echo members) finished; map follows)" docs/site/data/${PFX}_status.json || true
flock -u 8
# fresh copy of the public status from GitHub (no pull/rebase in the shared clone; tools/commit_paths.sh commits on top of fresh main)
git fetch -q "$(git remote get-url --push origin)" main && git show FETCH_HEAD:docs/site/data/forecast_status.json > docs/site/data/forecast_status.json || true
python docs/site/build_data.py --run $PFX --src $DIR --run-dir $RD --frame-min 5 --budget-mb 400   # shadow map: 5-min frames, 80 m overview + 20 m tiles, no flow; all image sheets go to the frames branch below
python proto/forecast_kofn.py pack --kofn $P/kofn.json --key $PFX --box b1
[ -f $DIR/pt_frames.npz ] && { python proto/cascade.py stretches $PFX $DIR/pt_frames.npz || true; }   # impassable stretches (segment split v2, live 12 Dec 2026)
# image sheets -> branch frames-$PFX (one commit, replaced every cycle; raw.githubusercontent.com), main keeps the JSON (tools/frames_push.sh)
if ! GIT_AUTHOR_NAME="Mohab Eldokla" GIT_AUTHOR_EMAIL="Horus331@users.noreply.github.com" bash tools/frames_push.sh frames-$PFX $(echo $CYCLE | tr -dc 0-9 | cut -c1-10) docs/site/data/$PFX; then
  echo "frames push failed: this cycle keeps the 80 m overview on main, without the 20 m tiles (Pages size)"
  python - docs/site/data/$PFX <<'PY'
import json, os, shutil, sys
d = sys.argv[1]; shutil.rmtree(os.path.join(d, 'tiles'), ignore_errors=True)
m = json.load(open(os.path.join(d, 'meta.json'))); (m.get('depthc') or {}).pop('tiles', None); json.dump(m, open(os.path.join(d, 'meta.json'), 'w'), separators=(',', ':'))
PY
fi

python proto/build_network.py $PFX || true
write_status 0
ADD="docs/site/data/$PFX docs/site/data/${PFX}_status.json"
if [ "$PFX" = forecast_d3 ] && [ -f $FC/m0/proto_prof.txt ]; then cp $FC/m0/proto_prof.txt docs/proto/forecast/d3_post_profile.txt; ADD="$ADD docs/proto/forecast/d3_post_profile.txt"; fi   # fix 4
if [ "$PFX" = forecast_d3 ]; then   # live: the public status (the boxes') only gets a pointer to this shadow run, and only for the same cycle
  if python - docs/site/data/forecast_status.json docs/site/data/forecast_d3_status.json <<'PY'
import json, sys
sys.path.insert(0, 'proto'); import forecast_turing as FT
try: cur = json.load(open(sys.argv[1]))
except Exception: sys.exit(1)
new = json.load(open(sys.argv[2])); out = FT.attach_shadow(cur, new)
if out is None: sys.exit(1)
json.dump(out, open(sys.argv[1], 'w'), separators=(',', ':'))
PY
  then ADD="$ADD docs/site/data/forecast_status.json"; fi
fi
MSG="Forecast $PFX $CYCLE: whole District 3 at 20 m on Turing, shadow run ($(python -c "import json;s=json.load(open('docs/site/data/${PFX}_status.json'));print(s.get('likely_closed'), 'likely,', s.get('possible'), 'possible')"))"
exec 8>"$HOME/.mfw_repo_git.lock"; flock -w 1800 8 || echo "git lock wait timed out"   # take turns with other jobs on this shared repository
bash tools/commit_paths.sh "$MSG" $ADD
if [ $NDONE -eq $N ]; then touch $FC/PUBLISHED_ALL; fi   # PUBLISH_ONCE1: set only after the last commit succeeded (set -e stops the job on a failed push, so the next member publishes)
