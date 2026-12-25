#!/bin/bash
# The one Turing job of the new model. It runs any job in flood/jobs at a fixed commit, then sends its small results back to the rebuild branch.
#   queue: {"id": "dry_run_1", "kind": "rebuild", "env": {"PIN": "<commit>", "JOB": "water_run", "ARG": "experiments/base.yaml"},
#           "sbatch": {"array": "0-3", "partition": "short", "time": "04:00:00", "gres": "gpu:1"}}
# JOB is a file flood/jobs/<JOB>.py with main(arg, index, outdir). Everything big stays in $LF_WORK/rebuild; files of 2 MB or less in <outdir>/send
# go to flood/results/<id>/ on the rebuild branch. It never writes to main and never touches the live site.
#SBATCH -J rebuild
#SBATCH -N 1
#SBATCH -n 8
#SBATCH --mem=48G
#SBATCH -t 04:00:00
#SBATCH -o rebuild_%A_%a.out
set -eo pipefail
source proto/turing/env.sh
BRANCH=claude/mfw-rebuild-m4iag0
[[ "${PIN:-}" =~ ^[0-9a-f]{7,40}$ ]] || { echo "PIN must be a commit"; exit 2; }
[[ "${JOB:-}" =~ ^[a-z_]{3,40}$ ]] || { echo "JOB must be a name in flood/jobs"; exit 2; }
[[ "${ARG:-none}" =~ ^[A-Za-z0-9_./-]{1,120}$ && "${ARG:-none}" != *..* ]] || { echo "ARG not allowed"; exit 2; }
I=${SLURM_ARRAY_TASK_ID:-0}; ID=${SLURM_ARRAY_JOB_ID:-${SLURM_JOB_ID:-0}}; REPO=$PWD; ROOT=$LF_WORK/rebuild; CODE=$ROOT/code_$PIN; OUT=$ROOT/runs/${JOB}_$ID/$I; mkdir -p "$OUT/send"
( flock 9
  if [ ! -e "$CODE/.git" ]; then git -C "$REPO" fetch -q origin "$BRANCH"; git -C "$REPO" merge-base --is-ancestor "$PIN" FETCH_HEAD || { echo "$PIN is not on $BRANCH"; exit 2; }; git -C "$REPO" worktree add --detach -f "$CODE" "$PIN"; fi
) 9>"$ROOT/code_$PIN.lock"
cd "$CODE"; export FLOOD_WORK=$ROOT/work OMP_NUM_THREADS=${SLURM_NTASKS:-8}; mkdir -p "$FLOOD_WORK"
python -c "import importlib, sys; importlib.import_module('flood.jobs.' + sys.argv[1]).main(sys.argv[2], int(sys.argv[3]), sys.argv[4])" "$JOB" "${ARG:-none}" "$I" "$OUT" 2>&1 | tail -c 200000 > "$OUT/log.txt" && S=done || S=failed
tail -c 20000 "$OUT/log.txt" > "$OUT/send/log.txt"; echo "$S $PIN $JOB ${ARG:-none} $I" > "$OUT/send/STATUS"; tail -5 "$OUT/log.txt"
( flock 9   # one task at a time sends its results
  B=$ROOT/back; URL=$(git -C "$REPO" remote get-url --push origin)
  [ -e "$B/.git" ] || git clone -q --depth 1 --filter=blob:none --sparse -b "$BRANCH" "$URL" "$B"
  cd "$B"; git sparse-checkout set flood/results; git fetch -q --depth 1 origin "$BRANCH"; git checkout -q -B "$BRANCH" FETCH_HEAD
  D=flood/results/${JOB}_$ID/$I; mkdir -p "$D"; find "$OUT/send" -maxdepth 1 -type f -size -2048k -exec cp {} "$D/" \;
  git add "$D"; git -c user.name=mfw-turing -c user.email=mfw-turing@users.noreply.github.com commit -qm "Results: $JOB $ID task $I ($S)"
  for k in 1 2 3 4 5; do git push -q "$URL" "HEAD:$BRANCH" && break; git fetch -q --depth 20 "$URL" "$BRANCH"; git rebase -q FETCH_HEAD; sleep $((k*7)); done
) 9>"$ROOT/back.lock"
[ $S = done ]
