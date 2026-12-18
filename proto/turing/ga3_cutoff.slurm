#!/bin/bash
#SBATCH -J mfw_ga3
#SBATCH -p short
#SBATCH -c 4
#SBATCH --mem=48G
#SBATCH -t 04:00:00
#SBATCH -o ga3_cutoff_%j.out
# Green-Ampt soak-in GA3 (docs/proto/runoff/PREREG_GA3.md): per-segment p for the GA1 runs, the development-only cut-off, and the re-score.
# CPU only, no solver, no new runs.  Then collect_scores (PLAN=proto/turing/plans/ga_v1.json, WAIT_H=0, after this job) brings
# segp.json, score_v2_ga3.json and score_v2_ga3_audit1.json to docs/proto/runoff/ga_v1/<task>/ on main.
#   queue: {"id": "ga3_cutoff", "kind": "ga3_cutoff", "env": {}, "sbatch": {"partition": "short", "time": "04:00:00"}}
set -eo pipefail
source proto/turing/env.sh >/dev/null 2>&1 || true
GA_STEP=ga3 python proto/runoff/ga2_cutoff.py
