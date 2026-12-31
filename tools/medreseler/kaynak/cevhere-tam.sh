#!/bin/bash
# bir üniteyi baştan sona hazırlar: bash cevhere-tam.sh <ünite> "بيت …"
cd "$(dirname "$0")" || exit 1
python3 cevhere-pk.py >/dev/null
for k in cevhere ithafmurid tuhfemurid; do [ -f $k-unite/$1.txt ] || continue; echo "== $k"; python3 cevhere-duz.py $k $1 "$2"; python3 cevhere-sayfa.py $k $1 >/dev/null; python3 cevhere-yak.py $k $1; done
python3 cevhere-kj.py; bash cevhere-der.sh 2>&1 | cut -c1-400
