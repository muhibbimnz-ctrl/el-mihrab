# derle + denetle + dala kaydet: ihtiyar-kayit.sh <cüz> "<mesaj>"  (hata varsa kaydetmez)
cd /home/claude/el-mihrab; export KAY=/home/claude/kay
python3 tools/medreseler/kaynak/ihtiyar-kur.py $1 | tee /tmp/ih1; tail -1 /tmp/ih1 | grep -q "hata 0$" || exit 1
python3 tools/medreseler/serh.py ihtiyar --fark | tee /tmp/ih2; tail -1 /tmp/ih2 | grep -q "^fark: 0 " || exit 1; grep -q "BULUNAMADI\|HADİS YOK" /tmp/ih2 && exit 1
[ -z "$2" ] && exit 0
git add tools/medreseler/kaynak/ihtiyar* tools/medreseler/serh/DEVAM-IHTIYAR.md tools/medreseler/serh.py tools/medreseler/serh/ihtiyar*.txt
git commit -qm "[CF-Pages-Skip] ihtiyar: $2

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01DAGge2rujxTp8a1UL6Pog5" && git push -q -u origin claude/sira-ihtiyar 2>&1 | grep -v "^remote\|^$" ; git log --oneline -1
