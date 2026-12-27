"""nâşir ayraçlarını ham metinden bulup metin-duzelt.txt'ye yazar: ayrac2.py cilt/sayfa 'ayraç içinin başı' ..."""
import json,sys,glob,re,unicodedata as u
N=lambda t:u.normalize('NFC',t)
b=lambda t:re.sub('[\u064b-\u0652\u0670\u0640]','',N(t)).strip()
AR=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
y=sys.argv[1]
for f in sorted(glob.glob('/home/claude/kay/sm/*.json')):
    s=json.load(open(f));m=re.search(r'\(([٠-٩]+)/ ([٠-٩]+)\)\]',s['citation']['markdown'])
    if f"{m[1].translate(AR)}/{m[2].translate(AR)}"==y:break
t=N(s['text']);i=t.find('\n===\n');i=max(i,0)
eski=open('metin-duzelt.txt').read();o=''
for w in sys.argv[2:]:
    for m in re.finditer(r'\(([^()]*)\)',t[i:]):
        if b(m[1]).startswith(b(w)):
            k=i+m.start();e=i+m.end();sag=t[e:e+8].split('\n')[0];sol=t[max(0,k-8):k].split('\n')[-1]
            a=sol+m[0]+sag;c=sol+m[1]+sag
            o+=f"{y}|{a}|{c}|nâşir ayracı\n".replace(a,a.replace('\n','\\n')).replace(c,c.replace('\n','\\n'));print(a,'→',c);break
    else:print('YOK',w)
open('metin-duzelt.txt','a').write(o)
