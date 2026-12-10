#!/bin/bash
# CPU + CUDA builds with the inlet-sink volume counter (w9_lisflood.patch_sink_count, LF_PATCH_SINK_COUNT=1) for the re-check of
# docs/proto/finegrid/PREREG.md Amendment 2 step 3 (execution note 4): both solvers write the water the sink removed to mfw_sink.txt,
# so the 1 % removed-volume condition can be formed.  Own folder $HOME/scratch/lisflood_sinkcount/{build_cpu,build_cuda}; the production
# builds in $LF_WORK and the 8 Dec sinkgpu folder are never touched.  Both builds run the closed-box sink probe; the job fails unless each
# removes the probe water within 5 % and its counter agrees with the water the probe lost within 1 %.
#   queue: {"id": "sinkcount_build", "kind": "build_sinkcount", "sbatch": {"partition": "short", "gres": "gpu:1", "constraint": "A100", "time": "01:00:00"}}
#SBATCH -J lf_sinkcount
#SBATCH -p short
#SBATCH --gres=gpu:1
#SBATCH -c 8
#SBATCH --mem=32G
#SBATCH -t 01:00:00
#SBATCH -o build_sinkcount_%j.log
set -eo pipefail
source proto/turing/env.sh
SRC_FROM=$LF_WORK/src
export LF_WORK=$HOME/scratch/lisflood_sinkcount LF_PATCH_CUDA_SINK=1 LF_PATCH_SINK_COUNT=1 LF_CUDA_ARCH=${LF_CUDA_ARCH:-80;89;90;120}
unset LF_EXE LF_EXE_CUDA
nvidia-smi --query-gpu=name,compute_cap --format=csv || true
rm -rf $LF_WORK/build_cuda $LF_WORK/build_cpu $LF_WORK/src; mkdir -p $LF_WORK
if [ -d "$SRC_FROM" ]; then cp -r "$SRC_FROM" $LF_WORK/src; else cp -r tools/lisflood_src $LF_WORK/src; fi
python - <<'PY'
import os, sys, json; sys.path.insert(0, 'sim/colab'); import w9_lisflood as W
s = W.find_source(f'{W.WORK}/src'); st = W.patch_drain_sink(s, cuda=True); sc = W.patch_sink_count(s); print('patch', st, 'counter', sc)
if not (st['cuda'] and sc['cuda'] and sc['cpu']): raise SystemExit('sink or counter patch did not apply')
res = {}
for want in (False, True):
    exe, cuda = W.build_lisflood(s, want_cuda=want); print('BUILT', exe, 'CUDA', cuda)
    if cuda != want: raise SystemExit(f'build gave CUDA={cuda}, wanted {want}')
    pr = W.probe_sink(exe, cuda); print('SINK PROBE', 'cuda' if cuda else 'cpu', json.dumps(pr)); res['cuda' if cuda else 'cpu'] = pr
    if abs(pr['volume_ratio'] - 1) > 0.05: raise SystemExit('build does not remove the probe water within 5 %')
    if abs(pr.get('counter_ratio', 0) - 1) > 0.01: raise SystemExit('sink counter does not match the water the probe lost within 1 %')
print('PROBES', json.dumps(res))
PY
ls -la $LF_WORK/build_cpu/lisflood $LF_WORK/build_cuda/lisflood
