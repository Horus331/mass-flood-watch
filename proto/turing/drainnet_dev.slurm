#!/bin/bash
# Drainage development check, Marlborough (docs/proto/drainage/SWMM_PLAN.md section 5, pre-registered there before any run).
# Three CPU runs of the same storm in the same box with the live settings (proto/district_map_eval.py LIVE, LF_VOUT=0 in all three):
#   ref    one solver call (as deployed)
#   chunk  LF_DRAINNET=none: the same 5-min chunks and restarts with no pipes (what the restarts alone change)
#   drain  LF_DRAINNET=marlborough: the mapped pipe network, option (a) (proto/drainage/couple.py)
# Then: segment P and strict matches (forecast_ens.py proto --dump), the seven-site readout (marlborough_sites.py turing), and the
# comparison (proto/drainage/devcheck.py -> results/<ref>/devcheck.md).  Development only: the seven city sites are not a test.
#   queue: {"id": "drainnet_dev_1", "kind": "drainnet_dev", "env": {"STORM": "aug2023", "TOWN": "marlborough"}}
#SBATCH -J drainnet_dev
#SBATCH -p long
#SBATCH -N 1
#SBATCH -n 16
#SBATCH --mem=64G
#SBATCH -t 16:00:00
#SBATCH -o drainnet_dev_%j.out
set -eo pipefail
source proto/turing/env.sh
export LF_NO_UPLOAD=1 OMP_NUM_THREADS=${SLURM_NTASKS:-16}
STORM=${STORM:-aug2023}; TOWN=${TOWN:-marlborough}
[[ "$STORM" =~ ^[a-z0-9]+$ && "$TOWN" =~ ^[a-z_]+$ ]] || { echo "bad STORM/TOWN"; exit 2; }
[ -f data/drainage/$TOWN/network.json ] || { echo "no data/drainage/$TOWN/network.json"; exit 2; }
# box = network extent + 1 km, rounded out to 1 km (Marlborough: 188000,894000,203000,905000, as SWMM_PLAN.md section 7)
export BOX=$(python -c "import json,math;N=json.load(open('data/drainage/$TOWN/network.json'))['nodes'];xs=[n['x'] for n in N];ys=[n['y'] for n in N];print(','.join(str(v) for v in (math.floor(min(xs)/1000-1)*1000,math.floor(min(ys)/1000-1)*1000,math.ceil(max(xs)/1000+1)*1000,math.ceil(max(ys)/1000+1)*1000)))")
echo "box $BOX"
[ -n "${HOURS:-}" ] || export HOURS=$(python -c "import sys;sys.path.insert(0,'sim/colab');import w9_lisflood as W;print(W.storm_cfg('$STORM')['hours'])")
export RES=20 LF_LOSS=cn LF_CN_AMC=II LF_CN_SCALE=0.88 LF_PARITY=1 LF_INFIL_MMH=2 LF_QOUT=1 LF_VOUT=0 LF_NOTCH_FIX=1 LF_CHAN_ENFORCE=1 \
       PROTO_RES_CONSISTENT=1 PROTO_RC_START_H=rain STORM
export GIT_SHA=$(git rev-parse --short HEAD 2>/dev/null || true)

# CPU build with the mfw-drains patch (as run_drains.slurm)
python - <<'PY'
import os, sys; sys.path.insert(0, 'sim/colab'); import w9_lisflood as W
src = f'{W.WORK}/src'
if not os.path.isdir(src): z, ver, url = W.get_lisflood(); W.extract_all(z, src)
s = W.find_source(src); st = W.patch_drain_sink(s); exe = f'{W.WORK}/build_cpu/lisflood'
if not (st['cpu'] and os.path.exists(exe) and os.path.getmtime(exe) > os.path.getmtime(f'{s}/infevap.cpp')):
    exe, cuda = W.build_lisflood(s, want_cuda=False)
print('CPU build', exe); print(W.probe_sink(exe, False))
PY
export LF_EXE=$LF_WORK/build_cpu/lisflood LF_EXE_CUDA=0
ENGINE=${ENGINE:-simple}; [[ "$ENGINE" =~ ^(simple|swmm)$ ]] || { echo "ENGINE must be simple or swmm"; exit 2; }
export LF_DRAINNET_ENGINE=$ENGINE
[ "$ENGINE" = swmm ] && { python -c "import pyswmm" 2>/dev/null || pip install -q pyswmm==2.2.0; python -c "import pyswmm; print('pyswmm', pyswmm.__version__)"; }

NAMES=""
CASES=${CASES//,/ }   # the queue allows no spaces in env values: CASES=chunk,drain
for C in ${CASES:-ref chunk drain}; do
  unset LF_DRAINNET
  [ "$C" = chunk ] && export LF_DRAINNET=none
  [ "$C" = drain ] && export LF_DRAINNET=$TOWN
  [ "$C" = drain ] && [ "$ENGINE" = swmm ] && C=drainswmm
  # IMP=1: also the 1 m impervious grid (LF_IMP_FILE, docs/proto/imp/PREREG.md) in every case, names suffixed _imp (development only)
  if [ "${IMP:-0}" = 1 ]; then export LF_IMP_FILE=data/imp/ccap2016_d3_20m.npz; C=${C}_imp; else unset LF_IMP_FILE; fi
  export NAME=mdev_${TOWN}_${STORM}_${C}; export RUN_DIR=runs/${STORM}_proto_${NAME}
  echo "== $NAME (LF_DRAINNET=${LF_DRAINNET:-off})"
  time python sim/colab/w9_lisflood.py
  OUT=$(ls -d $LF_WORK/run_${STORM}_proto_${NAME}/out); mkdir -p results/$NAME
  python proto/forecast_ens.py proto --run-dir "$OUT" --out results/$NAME --storm $STORM --dump results/$NAME/seg.json | tail -5
  cp $OUT/meta.json results/$NAME/flood_meta.json
  [ -f $OUT/drainnet.json ] && cp $OUT/drainnet.json results/$NAME/
  [ "$TOWN" = marlborough ] && python proto/marlborough_sites.py turing $NAME || true
  NAMES="$NAMES $NAME"
done
SFX=""; [ "${IMP:-0}" = 1 ] && SFX=_imp
LAST=$(echo $NAMES | awk '{print $NF}'); [ -d results/mdev_${TOWN}_${STORM}_ref ] && [ -d results/mdev_${TOWN}_${STORM}_chunk$SFX ] && python proto/drainage/devcheck.py mdev_${TOWN}_${STORM}_ref mdev_${TOWN}_${STORM}_chunk$SFX $LAST | tail -60 || true
PUBLISH_SLIM=1 bash proto/turing/publish.sh $NAMES
