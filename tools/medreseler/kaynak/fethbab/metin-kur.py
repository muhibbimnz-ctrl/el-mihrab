"""Şâmile 1141 sayfalarından metin deposunu kurar (depo kökünden): KAY=<klasör> python3 tools/medreseler/kaynak/fethbab/metin-kur.py
$KAY/sm/NNNN.json (shamela_open çıktısı) → metin-<cilt>.txt:  @@1/35 sayfa · %% en-Nukāye metni · öbür satırlar şerh.
Dipnot rakamları ve nokta dizileri atılır; metin-duzelt.txt'deki düzeltmeler uygulanır (sayfa|eski|yeni|sebep). Depo elle değiştirilmez."""
import json,glob,os,re,unicodedata
N=lambda t:unicodedata.normalize("NFC",t)
D='tools/medreseler/kaynak/fethbab/';K=os.environ.get('KAY','/home/claude/kay')
DZ={}
for l in open(D+'metin-duzelt.txt',encoding='utf8'):
    if l.strip() and l[0]!='#':
        s,a,b,*_=[x.replace('\\n','\n') for x in l.rstrip('\n').split('|')];DZ.setdefault(s,[]).append((N(a),N(b)))
AR=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789');C={}
for f in sorted(glob.glob(K+'/sm/*.json')):
    s=json.load(open(f,encoding='utf8'));m=re.search(r'\(([٠-٩]+)/ ([٠-٩]+)\)\]',s['citation']['markdown']);y=f"{m[1].translate(AR)}/{m[2].translate(AR)}"
    t=N(s["text"])
    for a,b in DZ.pop(y,[]):
        if a not in t:print('DÜZELTME YERİ YOK',y,a)
        t=t.replace(a,b)
    t=re.sub(r'\s*\(\s*[٠-٩\d]+\s*\)','',t);t=re.sub(r'\.(\s?\.){4,}','',t)
    mt,_,sr=t.partition('\n===\n') if '\n===' in t else ('','',t)
    C.setdefault(y.split('/')[0],[]).append('\n'.join(['@@'+y]+['%% '+l.strip() for l in mt.split('\n') if l.strip()]+[l.strip() for l in sr.split('\n') if l.strip()]))
for c,L in C.items():open(f'{D}metin-{c}.txt','w',encoding='utf8').write('\n'.join(L)+'\n');print('cilt',c,len(L),'sayfa')
if DZ:print('KULLANILMAYAN DÜZELTME',DZ)
