#!/bin/bash
# P1 fine-grid benchmark helpers (docs/proto/finegrid/PREREG.md Amendment 1); no model run here.
#   STEP=inflows BOXES=L1,L2 COARSE=fg_sep2023_20m STORM=sep2023 : entry flows from the 20 m District run -> ~/scratch/finegrid/<box>_inflows.json
#   STEP=readout BOXES=L1 STORM=sep2023 NAMES=fg_sep2023_20m,fg_L1_10m,... : convergence table -> results/finegrid/L1_readout.json
#   STEP=sinkcheck BOXES=M1 STORM=aug2023b NAMES=<cpu run>,<gpu run> : CPU vs patched-GPU inlet sink -> results/finegrid/M1_sinkcheck.json
#   STEP=bldcheck BOXES=L1 STORM=sep2023 NAMES=fg_L1_1m,fg_L1_1m_bld : P1.3 checks -> results/finegrid/L1_bldcheck.json
#   STEP=p2check BOXES=M1 STORM=aug2023b NAMES=<ref>,<chunk>,<drain>,... : P2 drainage readouts (devcheck, sites, depth obs) -> results/finegrid/M1_p2_*
#   STEP=raincheck BOXES=M1 (any label) STORM=aug2023b NAMES=<run>,<run>,... [TAG=x] [SRC=nc] : rain used per run vs their median -> results/finegrid/M1_raincheck.json
#   STEP=diag05 BOXES=L2 STORM=sep2023 NAMES=fg_L2_1m,fg_L2_0p5m : where/why 0.5 m closes more -> results/finegrid/L2_diag05.json
#   queue: {"id": "fg_inflows_sep2023", "kind": "finegrid", "env": {"STEP": "inflows", "BOXES": "L1,L2", "COARSE": "fg_sep2023_20m", "STORM": "sep2023"}}
#SBATCH -J finegrid
#SBATCH -p short
#SBATCH -c 1
#SBATCH --mem=16G
#SBATCH -t 00:30:00
#SBATCH -o finegrid_%j.out
set -eo pipefail
source proto/turing/env.sh
[[ "${STEP:-}" = depthobs || ( ( "${STEP:-}" = raincheck || "${STEP:-}" = segsplit2 || "${STEP:-}" = segdiff || "${STEP:-}" = cascadev2 || "${STEP:-}" = envcheck || "${STEP:-}" = stretches ) && "${BOXES:-}" =~ ^[A-Za-z0-9_]{1,40}$ ) || "${BOXES:-}" =~ ^(L1|L2|W1|M1)(,(L1|L2|W1|M1))*$ ]] || { echo "BOXES must be a comma list of L1, L2, W1, M1"; exit 2; }
[[ "${STORM:-}" =~ ^[a-z0-9]+$ ]] || { echo "STORM required"; exit 2; }
[[ "${STEP:-}" != inflows || "${COARSE:-}" =~ ^[A-Za-z0-9_]+$ ]] || { echo "COARSE required for inflows"; exit 2; }
FG=$HOME/scratch/finegrid; mkdir -p $FG results/finegrid
case "${STEP:-}" in
  inflows)
    for B in ${BOXES//,/ }; do
      python proto/finegrid_nest.py inflows --box $B --coarse $LF_WORK/run_${STORM}_proto_${COARSE}/out --out $FG/${B}_inflows.json
      python -c "import json,sys;J=json.load(open(sys.argv[1]));json.dump(dict(source=J['source'],points=[{k:p[k] for k in ('name','x','y','edge','area_km2','peak_m3s')} for p in J['points']]),open(sys.argv[2],'w'),indent=1)" $FG/${B}_inflows.json results/finegrid/${B}_inflows_summary.json
    done
    PUBLISH_SLIM=1 bash proto/turing/publish.sh finegrid || true ;;
  readout)   # optional TAG=<word>: writes <B>_readout_<TAG>.json (side readouts; the main table is untouched)
    [[ -z "${TAG:-}" || "${TAG}" =~ ^[A-Za-z0-9_]+$ ]] || { echo "TAG: letters, digits, _"; exit 2; }
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)+$ ]] || { echo "NAMES: comma list of run names, coarse -> fine"; exit 2; }
    for B in ${BOXES//,/ }; do
      python proto/finegrid_nest.py readout --box $B --storm $STORM --names $NAMES --out results/finegrid/${B}_readout${TAG:+_$TAG}.json
    done
    PUBLISH_SLIM=1 bash proto/turing/publish.sh finegrid || true ;;
  depthobs)   # P3 depth observations vs a finished run (reporting only; docs/proto/obs/DEPTH_OBS.md)
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)*$ ]] || { echo "NAMES: comma list of run names"; exit 2; }
    for N in ${NAMES//,/ }; do
      python proto/depth_obs.py compare --run-dir $LF_WORK/run_${STORM}_proto_${N}/out --storm $STORM --out results/finegrid/depthobs_${N}.json || true
    done
    PUBLISH_SLIM=1 bash proto/turing/publish.sh finegrid || true ;;
  diag05)    # RESULT_P1 §3 diagnostic of the 1 m -> 0.5 m step (reporting only): NAMES=<1 m run>,<0.5 m run>
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+,[A-Za-z0-9_]+$ ]] || { echo "NAMES: <1 m run>,<0.5 m run>"; exit 2; }
    for B in ${BOXES//,/ }; do
      python proto/finegrid_diag05.py --box $B --storm $STORM --a ${NAMES%%,*} --b ${NAMES##*,} --out results/finegrid/${B}_diag05.json || true
    done
    PUBLISH_SLIM=1 bash proto/turing/publish.sh finegrid || true ;;
  sinkcheck) # PREREG Amendment 2 step 3: NAMES=<CPU-build run>,<patched GPU-build run>, same box, buildings + inlets
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+,[A-Za-z0-9_]+$ ]] || { echo "NAMES: <CPU run>,<GPU run>"; exit 2; }
    for B in ${BOXES//,/ }; do
      python proto/finegrid_nest.py sinkcheck --box $B --storm $STORM --cpu ${NAMES%%,*} --gpu ${NAMES##*,} --out results/finegrid/${B}_sinkcheck.json
    done
    PUBLISH_SLIM=1 bash proto/turing/publish.sh finegrid || true ;;
  fastmap)   # docs/proto/statewide/PREREG_FASTMAP.md: NAMES=<20 m parent>,<1 m buildings run>, one box at a time
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+,[A-Za-z0-9_]+$ ]] || { echo "NAMES: <20 m parent>,<1 m buildings run>"; exit 2; }
    for B in ${BOXES//,/ }; do
      python proto/fastmap.py check --box $B --storm $STORM --parent ${NAMES%%,*} --truth ${NAMES##*,} --out results/finegrid/${B}_fastmap.json || true
    done
    PUBLISH_SLIM=1 bash proto/turing/publish.sh finegrid || true ;;
  bldcheck)  # P1.3 checks (PREREG_P13_BUILDINGS.md section 4): NAMES=<reference run>,<buildings run>, one box at a time
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+,[A-Za-z0-9_]+$ ]] || { echo "NAMES: <reference run>,<buildings run>"; exit 2; }
    for B in ${BOXES//,/ }; do
      python proto/finegrid_nest.py bldcheck --box $B --storm $STORM --ref ${NAMES%%,*} --bld ${NAMES##*,} --out results/finegrid/${B}_bldcheck.json
    done
    PUBLISH_SLIM=1 bash proto/turing/publish.sh finegrid || true ;;
  curbcheck) # curbs 1 m box test (docs/proto/curbs/PREREG_CURBS1.md section 4): NAMES=<reference run>,<curbs run>, one box at a time
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+,[A-Za-z0-9_]+$ ]] || { echo "NAMES: <reference run>,<curbs run>"; exit 2; }
    for B in ${BOXES//,/ }; do
      python proto/finegrid_nest.py curbcheck --box $B --storm $STORM --ref ${NAMES%%,*} --curb ${NAMES##*,} --out results/finegrid/${B}_curbcheck.json
    done
    PUBLISH_SLIM=1 bash proto/turing/publish.sh finegrid || true ;;
  blddiag)   # P1.3 failure diagnostic (reporting only): NAMES=<reference run>,<buildings run>
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+,[A-Za-z0-9_]+$ ]] || { echo "NAMES: <reference run>,<buildings run>"; exit 2; }
    for B in ${BOXES//,/ }; do
      python proto/finegrid_blddiag.py --box $B --storm $STORM --ref ${NAMES%%,*} --bld ${NAMES##*,} --out results/finegrid/${B}_blddiag.json
    done
    PUBLISH_SLIM=1 bash proto/turing/publish.sh finegrid || true ;;
  p2check)   # P2 drainage on the 1 m grid (SWMM_PLAN.md sections 8-9; development only): NAMES=<ref>,<chunk>,<drain run>[,<drain run>...]
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+(,[A-Za-z0-9_]+){2,}$ ]] || { echo "NAMES: <ref>,<chunk>,<drain run>,..."; exit 2; }
    A=(${NAMES//,/ }); B=${BOXES%%,*}
    for N in "${A[@]}"; do
      O=$LF_WORK/run_${STORM}_proto_${N}/out
      [ -f $O/drainnet.json ] && cp $O/drainnet.json results/$N/ || true
      python proto/marlborough_sites.py turing $N || true
      python proto/depth_obs.py compare --run-dir $O --storm $STORM --out results/finegrid/depthobs_${N}.json || true
      for f in marl_sites.json drainnet.json; do [ -f results/$N/$f ] && cp results/$N/$f results/finegrid/${B}_p2_${N}_$f || true; done
    done
    for N in "${A[@]:2}"; do
      python proto/drainage/devcheck.py ${A[0]} ${A[1]} $N | tail -80 || true
      [ -f results/$N/devcheck.md ] && cp results/$N/devcheck.md results/finegrid/${B}_p2_${N}_devcheck.md || true
    done
    PUBLISH_SLIM=1 bash proto/turing/publish.sh finegrid || true ;;
  raincheck) # rain each run actually used (rainstats.npz) vs the median of the runs listed; shared q.grib2 check (9 Dec 2026), reporting only
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)+$ ]] || { echo "NAMES: comma list of >= 2 runs of one storm"; exit 2; }
    B=${BOXES%%,*}
    python proto/finegrid_raincheck.py --storm $STORM --names $NAMES ${SRC:+--source $SRC} --out results/finegrid/${B}_raincheck${TAG:+_$TAG}.json
    PUBLISH_SLIM=1 bash proto/turing/publish.sh finegrid || true ;;
  shot)   # side-by-side picture, coarse vs fine run, one street at one moment (work board shot-20m-vs-1m, reporting only); NAMES=coarse,fine
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+,[A-Za-z0-9_]+$ ]] || { echo "NAMES: coarse,fine"; exit 2; }
    B=${BOXES%%,*}; C=${NAMES%%,*}; F=${NAMES##*,}
    python proto/shot_grid_compare.py --box $B --storm $STORM --coarse $C --fine $F ${SEG:+--seg $SEG} --out results/shot_${B}${TAG:+_$TAG}/shot.png
    bash proto/turing/publish.sh shot_${B}${TAG:+_$TAG} || true ;;   # own folder (PNG + JSON); never the shared finegrid folder
  replay)   # close-up replay of one fine run: frames, MP4/GIF, stills (work board replay-1m-preview, reporting only); NAMES=<run> [CENTER=x,y]
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+$ ]] || { echo "NAMES: one run"; exit 2; }
    [[ -z "${CENTER:-}" || "${CENTER}" =~ ^[0-9]{6}(\.[0-9]+)?,[0-9]{6}(\.[0-9]+)?$ ]] || { echo "CENTER: x,y in EPSG:26986"; exit 2; }
    B=${BOXES%%,*}
    command -v ffmpeg >/dev/null || python -c "import imageio_ffmpeg" 2>/dev/null || pip install --user -q imageio-ffmpeg || true
    python proto/replay_fine.py --box $B --storm $STORM --run $NAMES ${CENTER:+--center $CENTER} --out results/replay_${B}${TAG:+_$TAG}
    bash proto/turing/publish.sh replay_${B}${TAG:+_$TAG} || true ;;   # own folder; not linked from the site
  winexport) # one window of each run at one moment as a small npz + segments (figure inputs; reporting only); NAMES=run[,run] WIN=x0,y0,x1,y1 UTC=YYYY-MM-DDTHH:MM [SAVEINT=s]
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)*$ && "${WIN:-}" =~ ^[0-9.]+,[0-9.]+,[0-9.]+,[0-9.]+$ && "${UTC:-}" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}$ ]] || { echo "NAMES, WIN, UTC"; exit 2; }
    [[ -z "${SAVEINT:-}" || "${SAVEINT}" =~ ^[0-9]{1,5}$ ]] || { echo "SAVEINT: seconds"; exit 2; }
    D=winexport${TAG:+_$TAG}; mkdir -p results/$D
    for N in ${NAMES//,/ }; do python proto/window_export.py --storm $STORM --run $N --win $WIN --utc $UTC ${SAVEINT:+--saveint $SAVEINT} --out results/$D/$N.npz || true; done
    bash proto/turing/publish.sh $D || true ;;
  segsplit2) # segment split v2 (docs/proto/network/SEGSPLIT_PREREG_V2.md; reporting only): prototype post step again into its own folder with the
             # per-point depth (PROTO_PTFRAMES=1; the job env carries the run's own post settings), then whole / v1 / v2 access and the 4 checks
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)*$ ]] || { echo "NAMES: comma list of runs of one storm"; exit 2; }
    D=segsplit2${TAG:+_$TAG}; mkdir -p results/$D
    for N in ${NAMES//,/ }; do
      W=$HOME/scratch/segsplit2/$N; mkdir -p $W
      [ -f $W/pt_frames.npz ] && [ "${REDO:-0}" != 1 ] && echo "reusing $W" || PROTO_PTFRAMES=1 PROTO_FRAME_PNG=0 python proto/prototype.py --run-dir $LF_WORK/run_${STORM}_proto_${N}/out --storm $STORM --out $W | tail -3 || true
      [ -f results/$N/hmax_cm.npz ] || [ -f $W/hmax_cm.npz ] || python proto/parity_pack.py $LF_WORK/run_${STORM}_proto_${N}/out $W || true
      python proto/segsplit_v2_dev.py --rerun $W --orig results/$N --out results/$D/$N.json --label $N || true
      if [ "${SEG:-}" = cascade ]; then   # trace: the live cascade code on the same rerun, totals beside the v2 result
        [ -f $W/hmax_cm.npz ] || cp results/$N/hmax_cm.npz $W/ 2>/dev/null || true
        python proto/cascade.py outdir $W | tail -2 || true
        python -c "import json,sys;C=json.load(open(sys.argv[1]));json.dump(dict(totals=C['totals'],params=C.get('params')),open(sys.argv[2],'w'),indent=1,default=str)" $W/cascade.json results/$D/${N}_cascade_live_code.json || true
      fi
    done
    bash proto/turing/publish.sh $D || true ;;
  segdiff)   # 12 Dec 2026, Sept 2023 access gap: what differs between the published post output (results/<N>) and the segsplit2 re-run of it
             # ($HOME/scratch/segsplit2/<N>); reporting only (proto/segdiff.py)
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)*$ ]] || { echo "NAMES: comma list of runs"; exit 2; }
    D=segdiff${TAG:+_$TAG}; mkdir -p results/$D
    for N in ${NAMES//,/ }; do python proto/segdiff.py --a results/$N --b $HOME/scratch/segsplit2/$N --out results/$D/$N.json || true; done
    bash proto/turing/publish.sh $D || true ;;
  cascadev2) # 12 Dec 2026, segment split v2 in the access step itself (proto/cascade.py CASCADE_SPLIT=v2; Mo: yes, test page first) on the
             # per-point re-run of each run ($HOME/scratch/segsplit2/<N>, from STEP=segsplit2): cascade.json, the per-snapshot stretches for the
             # map (stretches.json) and the per-point depth for the replay pack (pt_frames.npz)
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)*$ ]] || { echo "NAMES: comma list of runs"; exit 2; }
    D=cascadev2${TAG:+_$TAG}; mkdir -p results/$D
    for N in ${NAMES//,/ }; do
      W=$HOME/scratch/cascadev2/$N; mkdir -p $W results/$D/$N
      cp $HOME/scratch/segsplit2/$N/summary.json $HOME/scratch/segsplit2/$N/segments.geojson $HOME/scratch/segsplit2/$N/pt_frames.npz $W/ || continue
      CASCADE_SPLIT=v2 python proto/cascade.py outdir $W | tail -2 || true
      cp $W/cascade.json $W/stretches.json $W/stretches_m.json $W/pt_frames.npz results/$D/$N/ || true
    done
    bash proto/turing/publish.sh $D || true ;;
  stretches) # 12 Dec 2026, segment split v2 live (Mo: yes): the map's impassable stretches for a published 5-min replay pack. Post step of the
             # pack's own run again with the per-point depth (PROTO_PTFRAMES=1; give the run's own post settings, e.g. PROTO_RES_CONSISTENT=1
             # PROTO_RC_START_H=rain as in its repack), then proto/cascade.py stretches on the pack docs/site/data/<SITE>/ (SITE = NAME without
             # site_ / _t2 / _5m) -> results/stretches_<TAG>/<SITE>/stretches.json (copied into the pack from there). Computed here on Turing,
             # where the packs' depths were made (the projection differs slightly elsewhere: docs/proto/turing/envcheck_gap/).
    [[ "${NAMES:-}" =~ ^[A-Za-z0-9_]+(,[A-Za-z0-9_]+)*$ ]] || { echo "NAMES: comma list of runs of one storm"; exit 2; }
    D=stretches${TAG:+_$TAG}; mkdir -p results/$D
    for N in ${NAMES//,/ }; do
      SITE=${N#site_}; SITE=${SITE%_t2}; SITE=${SITE%_5m}
      [ -f docs/site/data/$SITE/meta.json ] || { echo "no pack docs/site/data/$SITE"; continue; }
      W=$HOME/scratch/ptframes/$N; mkdir -p $W results/$D/$SITE
      [ -f $W/pt_frames.npz ] && [ "${REDO:-0}" != 1 ] && echo "reusing $W" || PROTO_PTFRAMES=1 PROTO_FRAME_PNG=0 python proto/prototype.py --run-dir $LF_WORK/run_${STORM}_proto_${N}/out --storm $STORM --out $W | tail -3 || true
      python proto/cascade.py stretches $SITE $W/pt_frames.npz results/$D/$SITE/stretches.json 2>&1 | tail -2 | tee results/$D/$SITE/log.txt || true
    done
    bash proto/turing/publish.sh $D || true ;;
  envcheck)  # 12 Dec 2026, Sept 2023 access gap: the same code on the same published inputs, on Turing (compare with a run elsewhere); reporting only
    D=envcheck${TAG:+_$TAG}; mkdir -p results/$D
    python proto/envcheck.py --out results/$D/turing.json | tail -5 || true
    bash proto/turing/publish.sh $D || true ;;
  *) echo "STEP must be inflows, readout, fastmap, depthobs, diag05, sinkcheck, bldcheck, curbcheck, blddiag, p2check, raincheck, shot, replay, winexport segsplit2, segdiff, cascadev2, envcheck or stretches"; exit 2 ;;
esac
