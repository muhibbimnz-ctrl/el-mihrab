#!/bin/bash
# iki kitabı derler ve denetler; hata varsa yazar (depo kökünden)
cd "$(dirname "$0")/../../.." || exit 1
python3 tools/medreseler/kaynak/envar-metin.py | tail -4
for k in envar menar; do python3 tools/medreseler/kaynak/envar-kur.py $k; python3 tools/medreseler/kaynak/envar-serh.py $k 2>&1 | tail -2 | cut -c1-300; done
