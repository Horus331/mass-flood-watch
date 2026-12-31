#!/bin/bash
# box_push.sh NAME DIR : tar DIR, encrypt it to the study's one-off key (proto/firecalls/pub.pem) and push it to this branch.
# Rows never sit readable in this public repository; the box files are removed again once read.
set -e
B=claude/project-thread-jy9qog; mkdir -p proto/firecalls/box
tar czf - -C "$2" . | openssl cms -encrypt -binary -stream -aes256 -outform DER -out proto/firecalls/box/$1.cms proto/firecalls/pub.pem
ls -la proto/firecalls/box/$1.cms
git config user.name "Mohab Eldokla"; git config user.email "Horus331@users.noreply.github.com"
git add proto/firecalls/box/$1.cms; git commit -qm "Fire water calls: sealed transfer box $1"
for i in $(seq 1 12); do git pull -q --rebase origin $B && git push -q origin HEAD:$B && exit 0; sleep $((RANDOM % 15 + 3)); done; exit 1
