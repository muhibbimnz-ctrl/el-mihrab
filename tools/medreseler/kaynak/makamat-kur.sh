#!/bin/bash
# deneme derlemesi: kaynaksız "k:/dk:" satırlarını da bildirir
cd "$(dirname "$0")/../../.."; KAY=${KAY:-/home/claude/kay} CIKTI=${CIKTI:-/tmp/den} python3 tools/medreseler/kaynak/makamat-kur.py makamat --ara "$@"
for f in tools/medreseler/kaynak/makamat-unite/[1-9]*.txt; do grep -nE '^(k|dk): ' $f | grep -vE '\[\[|\[A' | sed "s|^|DİPNOTSUZ $(basename $f) |" | cut -c1-70; done | head -40
