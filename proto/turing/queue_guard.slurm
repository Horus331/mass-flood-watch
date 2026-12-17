#!/bin/bash
# Queue guard (17 Dec 2026). A second, independent chain beside the queue runner: every 3 h it renews itself, then runs watchdog.sh, which
# resubmits the runner (job name flood_queue) if it is not in squeue. The runner in turn starts this guard if it is missing, so each one
# restarts the other and no sign-in is needed when one of them dies. Turing has no scrontab (job 2781848), hence the self-renewing job.
#   stop both:  touch ~/scratch/queue/STOP
#SBATCH -J mfw_guard
#SBATCH -p short
#SBATCH -N 1
#SBATCH -c 1
#SBATCH --mem=1G
#SBATCH -t 00:15:00
#SBATCH -o /dev/null
export PATH=/cm/shared/apps/slurm/current/bin:$PATH
QDIR=${QDIR:-$HOME/scratch/queue}; GUARD_H=${GUARD_H:-3}; mkdir -p $QDIR
exec >> $QDIR/guard.log 2>&1
echo "== guard $(date -u +%FT%TZ) on $(hostname) job ${SLURM_JOB_ID:-local}"
[ -f $QDIR/STOP ] && { echo "STOP file present: guard ends"; exit 0; }
cd ~/mass-flood-watch || exit 1
# never more than one guard waiting: renew only if no other mfw_guard is pending (a failed squeue in the runner could add a second one)
if P=$(squeue --me -h -n mfw_guard -t PD -o %i 2>/dev/null) && [ -n "$P" ]; then echo "another guard is queued ($P): not renewing"; else
for t in 1 2 3 4 5; do sbatch --parsable --begin=now+${GUARD_H}hours --dependency=singleton proto/turing/queue_guard.slurm && break; echo "guard resubmit refused (try $t)"; sleep 60; done
fi
bash proto/turing/watchdog.sh
tail -n 500 $QDIR/guard.log > $QDIR/guard.tmp && mv $QDIR/guard.tmp $QDIR/guard.log
