#!/bin/bash
# GPU inlet-sink build for the check of docs/proto/finegrid/PREREG.md Amendment 2 step 3 (CPU vs patched GPU solver, M1 2 m).
# Builds LISFLOOD-FP 8.2 with the opt-in CUDA infilfile kernel (LF_PATCH_CUDA_SINK=1, sim/colab/w9_lisflood.py patch_drain_sink) into its
# own folder, $HOME/scratch/lisflood_sinkgpu/build_cuda/lisflood, so the production builds in $LF_WORK (build_cuda, build_cpu) are never
# touched, then runs the sink probe (closed flat box, sink on the west half: volume_ratio -> 1 when the kernel removes the water).
#   queue: {"id": "sinkgpu_build", "kind": "build_sink", "sbatch": {"partition": "short", "gres": "gpu:1", "constraint": "A100", "time": "01:00:00"}}
# A run then uses it with LF_EXE=~/scratch/lisflood_sinkgpu/build_cuda/lisflood LF_EXE_CUDA=1 LF_DRAIN_ALLOW_CUDA=1 (w9 probes the sink
# again before the run and stops if the build ignores it).
#SBATCH -J lf_sinkgpu
#SBATCH -p short
#SBATCH --gres=gpu:1
#SBATCH -c 8
#SBATCH --mem=32G
#SBATCH -t 01:00:00
#SBATCH -o build_sink_%j.log
set -eo pipefail
source proto/turing/env.sh
SRC_FROM=$LF_WORK/src
export LF_WORK=$HOME/scratch/lisflood_sinkgpu LF_PATCH_CUDA_SINK=1 LF_CUDA_ARCH=${LF_CUDA_ARCH:-80;89;90;120}
unset LF_EXE LF_EXE_CUDA
nvidia-smi --query-gpu=name,compute_cap --format=csv || true
rm -rf $LF_WORK/build_cuda $LF_WORK/build_cpu $LF_WORK/src; mkdir -p $LF_WORK
if [ -d "$SRC_FROM" ]; then cp -r "$SRC_FROM" $LF_WORK/src; else cp -r tools/lisflood_src $LF_WORK/src; fi
python - <<'PY'
import os, sys, json; sys.path.insert(0, 'sim/colab'); import w9_lisflood as W
s = W.find_source(f'{W.WORK}/src'); st = W.patch_drain_sink(s, cuda=True); print('patch', st)
if not st['cuda']: raise SystemExit('CUDA sink patch did not apply (anchors not found in cuda_acc_simulate.cu)')
exe, cuda = W.build_lisflood(s, want_cuda=True); print('BUILT', exe, 'CUDA', cuda)
if not cuda: raise SystemExit('CUDA build failed (CPU fallback built instead); the GPU arm of the check cannot run')
pr = W.probe_sink(exe, True); print('SINK PROBE', json.dumps(pr))
if abs(pr['volume_ratio'] - 1) > 0.05: raise SystemExit('patched CUDA build does not remove the probe water within 5 %')
PY
