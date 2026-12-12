#!/bin/bash
# CPU build with the negative-depth reset counter (w9_lisflood.patch_negh_count, LF_PATCH_NEGH_COUNT=1) for the CPU fault diagnostic
# (docs/proto/finegrid/CPU_FAULT_DIAG.md, next step of 12 Dec 2026).  Own folder $HOME/scratch/lisflood_negh/build_cpu; production builds
# untouched.  Probe: a dam break on 2 m cells; the job fails unless the counter equals the solver's own unbooked volume (-Verror) within 1 %.
#   queue: {"id": "negh_build", "kind": "build_negh", "sbatch": {"partition": "short", "time": "01:00:00"}}
#SBATCH -J lf_negh
#SBATCH -p short
#SBATCH -c 8
#SBATCH --mem=64G
#SBATCH -t 01:00:00
#SBATCH -o build_negh_%j.log
set -eo pipefail
source proto/turing/env.sh
SRC_FROM=$LF_WORK/src
export LF_WORK=$HOME/scratch/lisflood_negh LF_PATCH_NEGH_COUNT=1
unset LF_EXE LF_EXE_CUDA LF_PATCH_SINK_COUNT
rm -rf $LF_WORK/build_cpu $LF_WORK/src; mkdir -p $LF_WORK
if [ -d "$SRC_FROM" ]; then cp -r "$SRC_FROM" $LF_WORK/src; else cp -r tools/lisflood_src $LF_WORK/src; fi
python - <<'PY'
import os, sys, numpy as np; sys.path.insert(0, 'sim/colab'); import w9_lisflood as W
s = W.find_source(f'{W.WORK}/src')
W.patch_drain_sink(s, cuda=False)   # as the production CPU build (inert without an infilfile)
if not W.patch_negh_count(s): raise SystemExit('negh counter patch did not apply')
exe, cuda = W.build_lisflood(s, want_cuda=False); print('BUILT', exe, 'CUDA', cuda)
wd = f'{W.WORK}/probe_negh'; import shutil; shutil.rmtree(wd, ignore_errors=True); os.makedirs(f'{wd}/results'); n = 20
dem = np.tile(np.linspace(10, 0, n), (n, 1)); h = np.zeros((n, n)); h[:, :3] = 2.0
W.write_asc(f'{wd}/dem.asc', dem, 0., 0., 2.); W.write_asc(f'{wd}/start.wd', h, 0., 0., 2.)
W.write_par(f'{wd}/p.par', 'p', 300, saveint=300, massint=30, cuda=False, start='start.wd', initial_tstep=5)
W.run_lisflood(exe, wd, 'p.par', timeout=600)
cnt = float(open(f'{wd}/mfw_negh.txt').read().split('\n')[-2].split()[1])
ve = -sum(float(l.split()[10]) for l in open(f'{wd}/results/p.mass').read().split('\n')[1:] if l.strip())
print('NEGH PROBE counter', cnt, 'unbooked', ve)
if ve <= 0 or abs(cnt / ve - 1) > 0.01: raise SystemExit('counter does not match the unbooked volume within 1 %')
PY
ls -la $LF_WORK/build_cpu/lisflood
