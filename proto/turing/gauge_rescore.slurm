#!/bin/bash
# DEPTH1 tier B (docs/proto/depth/PREREG_DEPTH1.md): score kept runs of a plan against USGS gauges with proto/score.py (unchanged), once the
# gauge records exist on main (docs/proto/obs/gauges_<storm>.json, proto/depth_gauges_fetch.py). Reads each task's kept out/ dir
# ($LF_WORK/<results_root>/work_<NAME>/run_<STORM>_proto_<NAME>/out, kept by run_inlets.slurm for re-scoring) and writes score.json into
# the task's results dir, where collect_scores.slurm picks it up. A task without a kept run or without gauge records is skipped and listed.
#   queue: {"id": "depth_rescore_base", "kind": "gauge_rescore", "env": {"PLANS": "proto/turing/plans/open_base_v1.json,proto/turing/plans/open_a2_v1.json"},
#           "sbatch": {"partition": "short", "time": "06:00:00"}}
#SBATCH -J gauges
#SBATCH -p short
#SBATCH -c 4
#SBATCH --mem=32G
#SBATCH -t 06:00:00
#SBATCH -o gauges_%j.out
set -eo pipefail
source proto/turing/env.sh
[[ "${PLANS:-}" =~ ^(proto/turing/plans/[A-Za-z0-9_]+\.json,?){1,6}$ ]] || { echo "PLANS: comma-separated proto/turing/plans/<name>.json"; exit 2; }
git pull -q --rebase --autostash "$(git remote get-url --push origin)" main || true
IFS=, read -ra PL <<< "$PLANS"
for P in "${PL[@]}"; do
  python - $P <<'PY'
import json, os, subprocess, sys
sys.path.insert(0, 'proto/turing'); import inlets_plan as IP
P = json.load(open(sys.argv[1])); IP.check(P); root = os.path.join(os.environ['LF_WORK'], P['results_root']); n = dict(scored=0, no_run=0, no_gauges=0, error=0)
for t in P['tasks']:
    out = os.path.join(root, f"work_{t['name']}", f"run_{t['storm']}_proto_{t['name']}", 'out'); R = os.path.join(root, t['name'])
    obs = f"docs/proto/obs/gauges_{t['storm']}.json"
    if not os.path.exists(os.path.join(out, 'meta.json')) or not os.path.isdir(R): n['no_run'] += 1; continue
    if not os.path.exists(obs): n['no_gauges'] += 1; continue
    r = subprocess.run([sys.executable, 'proto/score.py', '--run-dir', out, '--obs', obs, '--out', os.path.join(R, 'score.json')], capture_output=True, text=True)
    if r.returncode: n['error'] += 1; print(t['name'], 'error', r.stderr[-300:])
    else: n['scored'] += 1
print(sys.argv[1], n)
PY
done
