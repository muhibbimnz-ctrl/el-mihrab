# onbak2.py C ilk: onbak'ın gösterdiği yerlerden (1) tek satırlık ayraçlı başlıkları, (2) dipnot rakamlı nüsha ayraçlarını metin-duzelt.txt'ye yazar; kalanı döker
import sys,re,json,subprocess,unicodedata as u
C,a=sys.argv[1],sys.argv[2];ek={'1':23,'2':736,'3':1306}[C]
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه');return re.sub('[^ء-ي]','',t)
var=open('metin-duzelt.txt',encoding='utf8').read();o='';sen={}
for l in subprocess.run(['python3','yardimci/onbak.py',C,a],capture_output=True,text=True).stdout.split('\n'):
    m=re.match(r'(\d+) \( (.*?) \)  bek',l)
    if not m:continue
    p,w=m[1],nz(m[2])
    b=sen.setdefault(p,json.load(open('/home/claude/kay/sm/%04d.json'%(ek+int(p))))['text'].partition('\n===\n')[2])
    ok=False
    for z in b.split('\n'):
        x=re.fullmatch(r'\s*\[?((?:فصلٌ?|بابٌ?|كتابُ?)?\s*)\(([^()]*)\)\s*(\([٠-٩]\))?\]?\s*',z)
        if x and nz(x[2])[:len(w)]==w:
            y=(x[1].strip()+' '+x[2]).strip()+(' '+x[3] if x[3] else '');e=f'{C}/{p}|{z}|{y}|başlık';ok=True
            if e not in var and e not in o:o+=e+'\n'
            break
    if ok:continue
    for x in re.finditer(r'\(([^()\n]*)\)(\s*\([٠-٩]\))',b):
        if nz(x[1])[:len(w)]==w:
            e=f'{C}/{p}|{x[0]}|{x[1]}{x[2]}|nâşir ayracı';ok=True
            if e not in var and e not in o:o+=e+'\n'
            break
    if not ok:print(l[:230])
open('metin-duzelt.txt','a',encoding='utf8').write(o);print(o.count('\n'),'yazıldı')
