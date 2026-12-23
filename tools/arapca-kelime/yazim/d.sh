cd /home/user/el-mihrab
[ -n "$1" ] && python3 /home/user/el-mihrab/tools/arapca-kelime/yazim/cevir.py $1
python3 tools/arapca-kelime/derle.py > /tmp/ak-log
for i in ${2}; do grep "^$i " /tmp/ak-log | cut -c1-60; done
sed -n '/harita/p;/ daha önce \|harekesiz\|Farsça harf\|olmalı\|farklı\|metninde yok:\|kaynak eksik\|: [0-9]* kelime$/p' /tmp/ak-log | grep -v 'hiçbir metinde'; tail -1 /tmp/ak-log | cut -c1-200
python3 - $2 <<'P'
import json,sys
for i in sys.argv[1:]:
    d=json.load(open(f'data/arapca-kelime/{i}.json'))
    if d['diyaloglar']:
        x=d['diyaloglar'][0]; n=len(x['satirlar']); h=len(' '.join(p[0] for p in d['hikaye']['paragraflar']).split())
        print(i,'diyalog',n,'soru',len(x['sorular']),len(d['hikaye']['sorular']),'hikâye',h, 'mini',[len(p['paragraflar'][0][0].split()) for p in d['pasaj']], 'KISA' if n<30 or h<355 else '')
P
