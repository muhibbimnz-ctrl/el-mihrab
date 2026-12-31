#!/bin/bash
# üç kitabı derler ve denetler; hata varsa yazar (depo kökünden)
cd "$(dirname "$0")/../../.." || exit 1
for k in cevhere ithafmurid tuhfemurid; do echo "== $k"; python3 tools/medreseler/kaynak/cevhere-kur.py $k; python3 tools/medreseler/kaynak/cevhere-serh.py $k 2>&1 | tail -2 | cut -c1-300; done
