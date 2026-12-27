# kullanım: ayrac3.py cilt sayfa 'düzenli ifade'  -> eşleşen parçanın ayraçlarını kaldıran satırı metin-duzelt.txt'ye ekler
import json,re,sys
c,p,rx=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
K={1:23,2:736,3:1306}
t=json.load(open('/home/claude/kay/sm/%04d.json'%(K[c]+p)))['text']
ms=list(re.finditer(rx,t)); assert len(ms)==1,len(ms)
m=ms[0]; r=m.group(0); y=re.sub(r'\(([^()\d٠-٩]*)\)',r'\1',r)
open('metin-duzelt.txt','a').write('%d/%d|%s|%s|nâşir ayracı\n'%(c,p,r,y)); print(r,'->',y)
