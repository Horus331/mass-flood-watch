#!/bin/bash
# Queue watchdog (14 Dec 2026, Mo: yes). scrontab is DISABLED on Turing (job 2781848), so this is not scheduled; run it by hand or from OnDemand.
# Every 30 min: if the queue runner (job name flood_queue) is not in squeue, submit it again. Nothing else.
# Respects ~/scratch/queue/STOP. DRY=1 only says what it would do. RUNNER_NAME overrides the job name (for the install test).
export PATH=/cm/shared/apps/slurm/current/bin:$PATH
QDIR=${QDIR:-$HOME/scratch/queue}; NAME=${RUNNER_NAME:-flood_queue}; mkdir -p $QDIR
log() { echo "$(date -u +%FT%TZ) $*" >> $QDIR/watchdog.log; echo "$*"; }
if [ -f $QDIR/STOP ]; then log "STOP file present: nothing done"; exit 0; fi
if squeue --me -h -n "$NAME" -o %i 2>/dev/null | grep -q .; then log "runner $NAME present: nothing to do"; exit 0; fi
if [ "$DRY" = 1 ]; then log "DRY: runner $NAME missing, would submit proto/turing/queue_runner.slurm"; exit 0; fi
cd ~/mass-flood-watch || { log "no repo"; exit 1; }
for t in 1 2 3 4 5; do
  if J=$(sbatch --parsable --dependency=singleton proto/turing/queue_runner.slurm); then log "runner missing: resubmitted as job $J"; exit 0; fi
  log "submit refused (try $t), retry in 60 s"; sleep 60
done
log "submit failed 5 times; next watchdog run tries again"
