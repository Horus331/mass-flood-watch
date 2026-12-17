#!/bin/bash
# Turing job queue tick (proto/turing/queue_runner.py, docs/proto/turing/QUEUE.md). Re-submits itself every TICK_MIN minutes (Turing has no
# scrontab), pulls main + the `turing-queue` branch, submits new whitelisted requests, writes status back to `turing-queue`.
#   start once:  cd ~/mass-flood-watch && sbatch proto/turing/queue_runner.slurm
#   stop:        touch ~/scratch/queue/STOP            (or "paused": true in jobs.json stops submissions but keeps polling)
#SBATCH -J flood_queue
#SBATCH -p short
#SBATCH -N 1
#SBATCH -c 1
#SBATCH --mem=2G
#SBATCH -t 00:45:00
#SBATCH -o /dev/null
QDIR=${QDIR:-$HOME/scratch/queue}; TICK_MIN=${TICK_MIN:-30}; mkdir -p $QDIR
exec >> $QDIR/runner.log 2>&1
echo "== tick $(date -u +%FT%TZ) on $(hostname) job ${SLURM_JOB_ID:-local}"
cd ~/mass-flood-watch || exit 1
# 1. next tick first, so one failure does not end the chain (singleton: never two queued ticks)
if [ ! -f $QDIR/STOP ]; then
  # retried: a full per-user submit cap refused this once and ended the chain (14 Dec 2026)
  for t in 1 2 3 4 5 6; do NEXT=$(sbatch --parsable --begin=now+${TICK_MIN}minutes --dependency=singleton proto/turing/queue_runner.slurm) && { CHAINED=1; break; }; echo "resubmit failed (try $t)"; sleep 60; done
  # the guard (queue_guard.slurm, every 3 h) restarts this runner if it ever dies; start it if it is missing (17 Dec 2026)
  if G=$(squeue --me -h -n mfw_guard -o %i 2>/dev/null) && [ -z "$G" ]; then sbatch --parsable --begin=now+3hours --dependency=singleton proto/turing/queue_guard.slurm && echo "guard started" || echo "guard submit refused"; fi
else echo "STOP file present: not resubmitting"; CHAINED=1; fi
# if the cap is still full, the end of this script keeps waiting and retrying (scrontab is disabled on Turing: checked 14 Dec 2026, job 2781848)
T0=$SECONDS
# runs on every exit path (also the early "repository busy" exits): if the chain was not renewed, wait and retry every 60 s until ~40 min
# into this 45 min job instead of just ending
keep_chain() {
  while [ "${CHAINED:-0}" != 1 ] && [ ! -f $QDIR/STOP ] && [ $((SECONDS - T0)) -lt 2100 ]; do
    sleep 60; (cd ~/mass-flood-watch && sbatch --parsable --begin=now+5minutes --dependency=singleton proto/turing/queue_runner.slurm) && { CHAINED=1; echo "resubmit ok after wait"; } || echo "resubmit still refused"
  done
  [ "${CHAINED:-0}" = 1 ] || echo "CHAIN ENDED: resubmit refused for the whole job; restart with: sbatch proto/turing/queue_runner.slurm"
}
trap keep_chain EXIT
source proto/turing/env.sh >/dev/null 2>&1
# compute nodes cannot fetch over https here ("could not read Username"); use the deploy-key ssh URL (the pushurl) for every fetch
exec 8>"$HOME/.mfw_repo_git.lock"; flock -w 900 8 || { echo "repository busy (a pack is pushing): skip this tick"; exit 0; }
R=$(git remote get-url --push origin)
# keep this clone identical to GitHub main. Turing commits to main only inside jobs that push at once, so local-only commits here are left-overs;
# since the 24 Nov 2026 history rewrite a plain `pull --rebase <url>` would replay the removed paper commits, so: fetch, keep a local backup of
# anything not on GitHub (never pushed), reset.
if git fetch -q "$R" main; then
  if ! git merge-base --is-ancestor HEAD FETCH_HEAD 2>/dev/null || ! git diff --quiet HEAD 2>/dev/null; then
    TS=$(date -u +%Y%m%dT%H%M%SZ); git branch -f "local-backup-$TS" HEAD >/dev/null 2>&1; git diff HEAD > $QDIR/local-changes-$TS.patch 2>/dev/null
    echo "main differed from GitHub: backup branch local-backup-$TS (local only), patch $QDIR/local-changes-$TS.patch"
  fi
  git reset -q --hard FETCH_HEAD && echo "main = $(git rev-parse --short HEAD)"
else echo "fetch main failed"; fi
# 2. the request branch
if [ ! -d $QDIR/repo/.git ]; then git clone -q -b turing-queue --single-branch "$R" $QDIR/repo || { echo "no turing-queue branch"; exit 0; }; fi
git -C $QDIR/repo pull -q --rebase "$R" turing-queue || echo "pull turing-queue failed"
# 3. tick
python proto/turing/queue_runner.py tick --qdir $QDIR || echo "tick failed"
# 4. heartbeat (proto/turing/heartbeat.py: next tick queued?, our jobs, Turing reservations) for the GitHub check turing_watch.yml, then status back
python proto/turing/heartbeat.py --out $QDIR/repo/heartbeat.json --chained "${CHAINED:-0}" --next "${NEXT:-}" || echo "heartbeat failed"
cd $QDIR/repo && git add -A status.json STATUS.md heartbeat.json 2>/dev/null; [ -d logs ] && git add -A logs 2>/dev/null
if ! git diff --cached --quiet; then
  git -c user.name="Mohab Eldokla" -c user.email="Horus331@users.noreply.github.com" commit -qm "queue status $(date -u +%FT%TZ)"
  for i in 1 2 3; do git pull -q --rebase "$R" turing-queue && git push -q "$R" HEAD:turing-queue && break; sleep 10; done
fi
# keep the log short
tail -n 2000 $QDIR/runner.log > $QDIR/runner.tmp && mv $QDIR/runner.tmp $QDIR/runner.log
