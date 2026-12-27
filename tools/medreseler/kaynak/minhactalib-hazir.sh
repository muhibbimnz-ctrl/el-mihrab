# harekeli Muğnî sayfaları (3252) ve Tuhfetü'l-muhtâc ilâ edilleti'l-Minhâc (1066) shamela.ws'den; sonra metin kurulur
cd "$(dirname "$0")/../../.."; K=tools/medreseler/kaynak; D=/home/claude/kay
python3 $K/minhactalib-samila.py 11444 1 3252 $D/mugh.json | tail -1; python3 $K/minhactalib-samila.py 5911 1 1066 $D/tdlh.json | tail -1
python3 - <<'P'
import json,re
J=json.load(open('/home/claude/kay/tdlh.json'))
with open('/home/claude/kay/tdl.txt','w') as w:
    w.write('#META#Header#End#\n')
    for p in sorted(J,key=int):
        c,n,x=J[p];w.write(re.sub('[⟦⟧]','',re.sub('[\u064b-\u065f\u0670]','',x)).replace('\n','\n# ')+f'\nPageV{c:02d}P{n:03d}\n')
# OpenITI Muğnî'sinde olmayan sayfa (1/475) harekeli nüshadan eklenir
f='/home/claude/kay/mug.txt';t=open(f).read();M=json.load(open('/home/claude/kay/mugh.json'))
if 'PageV01P475' not in t:
    x=next(v[2] for v in M.values() if v[:2]==[1,475]);x=re.sub('[⟦⟧]','',re.sub('[\u064b-\u065f\u0670]','',x)).replace('\n','\n# ')
    t=t.replace('PageV01P474\n','PageV01P474\n# '+x+'\n# PageV01P475\n',1);open(f,'w').write(t)
P
python3 $K/minhactalib-metin.py
