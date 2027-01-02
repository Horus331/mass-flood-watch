#!/bin/bash
# The one Turing job of the forecast-to-map system (floodmap/, branch claude/forecast-to-map-i5v5wa). It runs one stage at a fixed commit of
# that branch and sends the small results back to that branch. It never writes to main, never touches the public page or the frozen models.
#   queue: {"id": "fm_solve_2027010212", "kind": "floodmap", "env": {"PIN": "<commit>", "STAGE": "solve", "RUN": "live_2027010212"},
#           "sbatch": {"partition": "short", "gres": "gpu:1", "constraint": "A100|H100|H200", "time": "03:00:00"}}
# STAGE: build (solver, once), prep (rain and soil, CPU), solve (LISFLOOD-FP, GPU), post (depths, balance, roads, map data, CPU).
# A later stage names the earlier one in "after". Big files stay in $LF_WORK/floodmap; files under <run>/send go to floodmap/live/<RUN>/.
#SBATCH -J floodmap
#SBATCH -N 1
#SBATCH -n 8
#SBATCH --mem=64G
#SBATCH -t 02:00:00
#SBATCH -o floodmap_%j.out
#SBATCH --nice=1000
set -eo pipefail
source proto/turing/env.sh
BRANCH=claude/forecast-to-map-i5v5wa
[[ "${PIN:-}" =~ ^[0-9a-f]{7,40}$ ]] || { echo "PIN must be a commit"; exit 2; }
[[ "${STAGE:-}" =~ ^(build|prep|solve|post)$ ]] || { echo "STAGE must be build, prep, solve or post"; exit 2; }
[[ "${RUN:-none}" =~ ^[a-z0-9_]{3,60}$ ]] || { echo "RUN not allowed"; exit 2; }
ROOT=$LF_WORK/floodmap; CODE=$ROOT/code_$PIN; MIR=$ROOT/mirror; URL=$(git remote get-url --push origin); mkdir -p "$ROOT"
( flock 9      # own mirror: the shared checkout and its FETCH_HEAD are never touched
  [ -e "$MIR/HEAD" ] || git clone -q --bare --single-branch -b "$BRANCH" "$URL" "$MIR"
  if [ ! -e "$CODE/.git" ]; then
    git -C "$MIR" fetch -q origin "+refs/heads/$BRANCH:refs/heads/$BRANCH"
    git -C "$MIR" merge-base --is-ancestor "$PIN" "refs/heads/$BRANCH" || { echo "$PIN is not on $BRANCH"; exit 2; }
    git -C "$MIR" worktree add --detach -f "$CODE" "$PIN"
  fi
) 9>"$ROOT/mirror.lock"
cd "$CODE"; export FM_ROOT=$ROOT OMP_NUM_THREADS=${SLURM_NTASKS:-8} FM_BRANCH=$BRANCH FM_URL=$URL FM_PIN=$PIN
exec python -u -m floodmap.job "$STAGE" "${RUN:-none}"
