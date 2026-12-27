# ayrac4.py C  (stdin: "sayfa|ayraç içinin harekesiz başı[|kaçıncı]"): şerhte nâşir ayracını kaldıran düzeltmeyi metin-duzelt.txt'ye yazar (iç ayraçsız gruplar, satır aşabilir)
import sys,re,json
C=sys.argv[1];ek={'1':23,'2':736,'3':1306}[C]
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه');return re.sub('[^ء-ي]','',t)
o=''
for q in sys.stdin.read().strip().split('\n'):
    v=q.split('|');p,w=v[0],nz(v[1]);n=int(v[2]) if len(v)>2 else 1
    t=json.load(open('/home/claude/kay/sm/%04d.json'%(ek+int(p))))['text'];k=t.find('\n===\n')+5;b=t[k:]
    G=[m for m in re.finditer(r'\((?:[^()]|\([٠-٩]\))*\)',b) if nz(m[0]).startswith(w)]
    if len(G)<n or len(G)>1 and len(v)<3:print('SORUN',q,len(G),[g[0][:60] for g in G]);continue
    m=G[n-1];a=max(0,m.start()-12);e=min(len(b),m.end()+4)
    x=f'{C}/{p}|{b[a:e]}|{b[a:m.start()]+m[0][1:-1]+b[m.end():e]}|nâşir ayracı'.replace('\n','\\n');print(x[:200]);o+=x+'\n'
open('metin-duzelt.txt','a',encoding='utf8').write(o)
