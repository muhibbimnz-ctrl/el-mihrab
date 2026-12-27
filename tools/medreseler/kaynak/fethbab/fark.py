"""Yazılan ünitelerin Arapçasını ikinci kopya ($KAY/ham.txt, OpenITI ShamAY0033181) ile kelime kelime karşılaştırır: KAY=… python3 tools/medreseler/kaynak/fethbab/fark.py
Çıkan her fark metin-duzelt.txt'de olmalıdır; AÇIKLANMAYAN 0 olmadıkça metin tamam sayılmaz."""
import json,re,os,glob,difflib,importlib.util
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/serh-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
nz=lambda t:re.sub('[ئؤ]','ء',A.nz(t)).replace('يء','ء').split()
t=open(os.environ['KAY']+'/ham.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=t[t.find('# بسم الله الرحمن الرحيم'):]
z='# فصل في صلاة الكسوف والخسوف والاستسقاء';i=t.find(z);j=t.find(z,i+9);t=t[:i]+t[j:] if j>0 else t # ikinci kopyada 1/344-345 iki defa yazılmış
z='# كتاب الكراهية\n';i=t.find(z);j=t.find(z,i+9);t=t[:i]+t[j:] if j>0 else t # Kerâhiyet–Kurban arası ikinci kopyada iki defa yazılmış; birincisinde 3/61-62 eksik
t=re.sub(r'ms\d+|PageV\d+P\d+','',t).replace('\n~~',' ')
H=['الله' if x=='اللها' else x for x in nz(t)];U=[] # metin-kur.py'deki «اللهاِ» düzeltmesinin aynısı
for i in range(len(glob.glob('data/medreseler/serh/fethbab/*.json'))):
    for o in json.load(open(f'data/medreseler/serh/fethbab/{i}.json',encoding='utf8'))['o']:
        if o.get('h'):U+=nz(o['h'][0])
        for c in o['c']:
            for x in c:U+=nz(x[1])
H=H[:len(U)+900]
# hız: iki metinde de bir kere geçen 12 kelimelik parçalar dayanak alınır, araları ayrı ayrı karşılaştırılır (sonuç aynıdır)
from collections import Counter
G=12;gu=[' '.join(U[i:i+G]) for i in range(len(U)-G+1)];gh=[' '.join(H[i:i+G]) for i in range(len(H)-G+1)]
cu,ch=Counter(gu),Counter(gh);yer={g:i for i,g in enumerate(gh) if ch[g]==1}
K=[(0,0)];i=500
while i<len(gu):
    if cu[gu[i]]==1 and gu[i] in yer and yer[gu[i]]>K[-1][1] and abs((yer[gu[i]]-i)-(K[-1][1]-K[-1][0]))<400:K.append((i,yer[gu[i]]));i+=500
    else:i+=1
K.append((len(U),len(H)));B=[]
z=[abs((K[i+1][1]-K[i+1][0])-(K[i][1]-K[i][0]))>40 for i in range(len(K)-1)] # uzun fazlalık/eksiklik olan yerde iki yanındaki dayanak kaldırılır
K=[x for i,x in enumerate(K) if i in (0,len(K)-1) or not(z[i] or z[i-1])]
for (a0,c0),(a1,c1) in zip(K,K[1:]):
    B+=[(k,a+a0,b+a0,c+c0,d+c0) for k,a,b,c,d in difflib.SequenceMatcher(None,U[a0:a1],H[c0:c1],autojunk=False).get_opcodes()]
if B[-1][0]=='insert':B=B[:-1]
DZ=[(nz(l.split('|')[1]),nz(l.split('|')[2])) for l in open('tools/medreseler/kaynak/fethbab/metin-duzelt.txt',encoding='utf8') if '|' in l and l[0]!='#']
DZ+=[(nz(l.split('|')[1]),nz(l.split('|')[0])) for l in open('tools/medreseler/kaynak/fethbab/fark-bilinen.txt',encoding='utf8') if '|' in l and l[0]!='#']
n=0
for k,a,b,c,d in B:
    if k=='equal':continue
    u,h=U[a:b],H[c:d]
    if ''.join(u)==''.join(h):continue
    ok=any(all(x in y[1] for x in u) and all(x in y[0] for x in h) for y in DZ);n+=not ok
    print('düzeltme' if ok else 'AÇIKLANMAYAN',' '.join(U[max(0,a-3):a]),'[',' '.join(u),'|',' '.join(h),']')
print(len(U),'kelime · açıklanmayan fark',n)
