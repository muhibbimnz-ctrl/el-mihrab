#!/bin/bash
# Kullanım: tools/ingilizce-kelime/yayin.sh "mesaj" — main'in son hâlini alır, sw.js sürümünü +1 yapar, yalnız main'e gönderir
set -e -o pipefail
cd "$(dirname "$0")/../.."
[ -z "$1" ] && { echo "mesaj gerekli"; exit 1; }
python3 tools/ingilizce-kelime/derle.py | tail -1   # hata varsa yayın durur
git add -A; git commit -q -m "$1" -m "Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git fetch -q --depth=50 origin main
git rebase -q origin/main
N=$(grep -o "mihrab-v[0-9]*" sw.js | head -1 | grep -o "[0-9]*$")
sed -i "0,/mihrab-v$N/s//mihrab-v$((N+1))/" sw.js
git commit -q --amend --no-edit sw.js
git -c push.negotiate=true push -q origin HEAD:main
echo "sw v$N -> v$((N+1))"; git log --oneline -1; git ls-remote origin main
