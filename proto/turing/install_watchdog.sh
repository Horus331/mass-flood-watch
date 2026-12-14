#!/bin/bash
#SBATCH -J mfw_watch_install
#SBATCH -p short
#SBATCH -t 00:10:00
#SBATCH -c 1
#SBATCH --mem=1G
# One-off (14 Dec 2026, Mo approved): install the queue watchdog as a scrontab entry, test it once, print the result.
export PATH=/cm/shared/apps/slurm/current/bin:$PATH
QDIR=$HOME/scratch/queue; mkdir -p $QDIR
echo "install $(date -u +%FT%TZ) on $(hostname)"
cat > $QDIR/watchdog.sh <<'EOF'
#!/bin/bash
# Queue watchdog (installed 14 Dec 2026 as a scrontab entry by proto/turing/install_watchdog.sh, with Mo's approval).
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
EOF
chmod +x $QDIR/watchdog.sh
echo "== scrontab: $(command -v scrontab || echo 'not found')"
OLD=$(scrontab -l 2>&1); RC=$?; echo "scrontab -l rc=$RC"; echo "$OLD"
NEW=$QDIR/scrontab.new; : > $NEW
if [ $RC -eq 0 ]; then echo "$OLD" | grep -v -e 'mfw_watchdog' -e 'watchdog.sh' -e '^#SCRON' >> $NEW || true; fi
cat >> $NEW <<EOF
#SCRON -J mfw_watchdog
#SCRON -p short
#SCRON -t 00:10:00
#SCRON -c 1
#SCRON --mem=1G
#SCRON -o $QDIR/watchdog.slurm.out
*/30 * * * * /bin/bash $QDIR/watchdog.sh
EOF
echo "== new scrontab file"; cat $NEW
if scrontab $NEW; then echo "SCRONTAB INSTALLED"; else echo "SCRONTAB FAILED rc=$?"; fi
echo "== scrontab -l now"; scrontab -l 2>&1
echo "== test 1 (real runner name)"; bash $QDIR/watchdog.sh
echo "== test 2 (dry, missing runner)"; DRY=1 RUNNER_NAME=mfw_no_such_job bash $QDIR/watchdog.sh
echo "== squeue"; squeue --me 2>&1 | head -20
echo "== watchdog.log"; tail -5 $QDIR/watchdog.log
