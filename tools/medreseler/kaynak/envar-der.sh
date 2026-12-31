#!/bin/bash
# iki kitabı derler ve denetler; hata varsa yazar (depo kökünden)
cd "$(dirname "$0")/../../.." || exit 1
python3 tools/medreseler/kaynak/envar-metin.py | tail -4
der(){ python3 tools/medreseler/kaynak/envar-kur.py $1; python3 tools/medreseler/kaynak/envar-serh.py $1 2>&1 | tail -2 | cut -c1-300; }
T=$(mktemp); der menar > "$T" & der envar; wait; cat "$T"; rm -f "$T"
