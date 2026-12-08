#!/bin/bash
# Kullanım: tools/arapca/yayin.sh "commit mesajı"  — sw.js sürümünü +1, commit, main ve kadem'e push
set -e
cd "$(dirname "$0")/../.."
MSG="$1"; [ -z "$MSG" ] && { echo "mesaj gerekli"; exit 1; }
N=$(grep -o "mihrab-v[0-9]*" sw.js | head -1 | grep -o "[0-9]*$")
sed -i "0,/mihrab-v$N/s//mihrab-v$((N+1))/" sw.js
echo "sw: v$N -> v$((N+1))"
git add -A
git commit -q -m "$MSG

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TVnD5xyKnTTTgxgfW7Gvup"
git fetch -q --depth=20 origin main && git rebase -q origin/main  # otomatik haber güncellemesi araya girerse
git -c push.negotiate=true push -q origin main
git -c push.negotiate=true push -q origin main:kadem 2>/dev/null || echo "kadem dalı main'den ayrışmış: kadem'e gönderilmedi"
git log --oneline -1
git ls-remote origin main kadem
