#!/bin/bash
#SBATCH -J mfw_segpd
#SBATCH -p short
#SBATCH -c 4
#SBATCH --mem=48G
#SBATCH -t 03:00:00
#SBATCH -o segpd_dump_%j.out
# Literature tests LIT1 (docs/proto/lit/PREREG_LIT1.md): per-segment p_close and peak depth of the deployed held-out runs, sparse, to
# <task>/segpd.json. CPU only, no solver, no new runs. Then collect_scores (PLAN=proto/turing/plans/lit_v1.json, WAIT_H=0, after this job).
#   queue: {"id": "lit1_segpd", "kind": "segpd_dump", "env": {"PLAN": "proto/turing/plans/lit_v1.json"}, "sbatch": {"partition": "short", "time": "03:00:00"}}
set -eo pipefail
source proto/turing/env.sh >/dev/null 2>&1 || true
[[ "${PLAN:-}" =~ ^proto/turing/plans/[A-Za-z0-9_]+\.json$ ]] || { echo "PLAN must be proto/turing/plans/<name>.json"; exit 2; }
python proto/lit/segpd_dump.py
