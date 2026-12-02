#!/bin/bash
# kullanım: yay.sh "mesaj" dosyalar...
set -e
cd /home/claude/el-mihrab
m="$1"; shift
n=$(grep -o "mihrab-v[0-9]*" sw.js | head -1 | grep -o '[0-9]*'); sed -i "s/mihrab-v$n'/mihrab-v$((n+1))'/" sw.js
git add sw.js data/kadem "$@" 2>/dev/null || git add sw.js data/kadem
git commit -q -m "$m

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01DAGge4vCypPk8cAuCGmhbp"
git fetch -q --depth=20 origin main && git rebase -q origin/main   # otomatik haber güncellemeleri main’e itildiği için önce üstüne al
git -c push.negotiate=true push -q origin HEAD:kadem 2>&1 | grep -v negotiat || true
git -c push.negotiate=true push -q origin HEAD:main 2>&1 | grep -v negotiat || true
git log --oneline -1
