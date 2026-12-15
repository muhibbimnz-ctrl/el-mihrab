#!/bin/bash
# Aynı anda iki oturum aynı üniteyi yazmasın. Kullanım: kilit.sh al | birak
# al: main'i çeker; 100 dakikadan yeni kilit varsa "DOLU" yazar ve 1 ile çıkar, yoksa kilidi alıp main'e gönderir.
cd "$(dirname "$0")/../.." || exit 1
K=tools/yds-ders/KILIT
git fetch -q --depth=50 origin main && git rebase -q origin/main || exit 2
if [ "$1" = al ]; then
  if [ -s $K ] && [ $(( $(date +%s) - $(cat $K) )) -lt 6000 ]; then echo DOLU; exit 1; fi
  date +%s > $K; git add $K; git commit -q -m "YDS serisi: yazım başladı"; git push -q origin HEAD:main && echo ALINDI || { git reset -q --hard HEAD~1; echo DOLU; exit 1; }
else
  git rm -q -f $K 2>/dev/null; git commit -q -m "YDS serisi: yazım bitti" && git push -q origin HEAD:main; echo BIRAKILDI
fi
