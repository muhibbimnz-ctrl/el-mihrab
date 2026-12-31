#!/bin/bash
# Ünitenin malzemesini dosyaya yazar, ekrana 28 bin karakterlik parçalar hâlinde basar: envar-oku.sh <ünite> <nes aralığı> <kam aralığı> [parça]
cd "$(dirname "$0")"; export KAY=${KAY:-/home/user/envar-kaynak}; f=$KAY/oku-$1.txt
exec 9>$f.kilit; flock 9; [ -s $f ] || { { python3 envar-getir.py $1 m; python3 envar-ara.py "nes|s $2"; python3 envar-ara.py "kam|s $3"; } > $f.yeni && mv $f.yeni $f; }; flock -u 9
python3 -c "
import sys;s=open('$f',encoding='utf8').read();n=15200;p=int(sys.argv[1]);print(s[(p-1)*n:p*n]);print('== parça',p,'/',-(-len(s)//n))" ${4:-1}
