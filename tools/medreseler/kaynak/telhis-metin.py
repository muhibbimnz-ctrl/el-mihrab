"""Telhîs'in harekeli tam metnini kurar: meani.json'da ( ) içindeki Telhîs parçaları (hareke, âyet ve beyitler yerinde) + metin/telhis.json'un noktalaması → kaynak/telhis-ham.txt
Her satır: [sıra] parça (Muhtasaru'l-meânî'deki bir öbekte geçen Telhîs sözü). Sonra elle düzeltilir: kaynak/telhis-duzelt.txt (`eski => yeni # sebep`) → kaynak/telhis.txt
Kullanım: python3 tools/medreseler/kaynak/telhis-metin.py [--fark]"""
import json,re,sys,difflib,subprocess
K='tools/medreseler/kaynak/'
HR='\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed'
def nz(t):
    t=re.sub(f'[{HR}]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return ''.join(re.findall('[\u0621-\u064a]+',t))
S=json.load(open('data/medreseler/serh/meani.json',encoding='utf8'));L=[];TR=[]
for i,z in enumerate(S,1):
    for o in z['o']:
        ts=(o.get('t') or '').split('\n¶')
        for j,p in enumerate(o.get('p',[])):
            fr=[x.strip() for x in re.findall(r'\(([^()]*)\)',p)]
            t=ts[j] if j<len(ts) else '';tr=re.findall(r'\{([^{}]*)\}',t);by=[x for x in t.split('\n') if ' / ' in x and '{' not in x]
            if fr or tr:L.append((i,re.sub(r'(^| )([وفبلك][\u064b-\u0652]+) (?=[^ ])',r'\1\2',' '.join(fr))));TR.append(' • '.join(tr)+''.join(' ## '+x for x in by))
# noktalama: eski metindeki kelimeyle eşleşen kelimenin arkasındaki işaret, bizde yoksa eklenir
T=subprocess.run(['git','show','0b206943:data/medreseler/metin/telhis.json'],capture_output=True,text=True).stdout
W=[w for b in json.loads(T) for p in b[1] for w in p.split() if nz(w)];A=[nz(w) for w in W]
Y=[(a,b,w) for a,(i,x) in enumerate(L) for b,w in enumerate(x.split(' '))];Z=[(q,nz(w)) for q,(a,b,w) in enumerate(Y) if nz(w)]
D={a:x.split(' ') for a,(i,x) in enumerate(L)}
for m in difflib.SequenceMatcher(None,A,[n for q,n in Z],False).get_matching_blocks():
    for d in range(m.size):
        a,b,w=Y[Z[m.b+d][0]];e=re.search('[،؛:.؟!]$',W[m.a+d])
        if e and not re.search('[،؛:.؟!]$',w) and not (d+1==m.size):D[a][b]=w+e[0]
Q=[' '.join(D[a]) for a in range(len(L))]
open(K+'telhis-ham.txt','w',encoding='utf8').write('# telhis-metin.py çıktısı\n'+'\n'.join(f'[{a}] {x}' for a,x in enumerate(Q,1))+'\n')
DZ=[re.match(r'(.*?) => (.*?)(?: # .*)?$',l.rstrip('\n')) for l in open(K+'telhis-duzelt.txt',encoding='utf8') if ' => ' in l] if __import__('os').path.exists(K+'telhis-duzelt.txt') else []
X='\n'.join(f'[{a}] {x}' for a,x in enumerate(Q,1))
for l in open(K+'telhis-duzelt.txt',encoding='utf8') if __import__('os').path.exists(K+'telhis-duzelt.txt') else []:   # `[n] …` parçanın tamamını değiştirir; `[n] a => b` yalnız o parçada
    if m:=re.match(r'(\[\d+\]) (.*)',l.rstrip('\n')):
        y=re.search(re.escape(m[1])+r' (.*)',X)
        if ' => ' in m[2]:
            a,b=m[2].split(' => ');b=b.split(' # ')[0]
            if y[1].count(a)!=1:print('DÜZELTME YERİ',m[0]);continue
            X=X.replace(y[0],m[1]+' '+y[1].replace(a,b))
        else:X=X.replace(y[0],m[1]+' '+m[2].split(' # ')[0])
for m in DZ:
    if m[1][0] in '[#':continue
    if X.count(m[1])!=1:print('DÜZELTME YERİ',X.count(m[1]),m[0])
    X=X.replace(m[1],m[2])
open(K+'telhis.txt','w',encoding='utf8').write('# Telhîsü’l-Miftâh, harekeli tam metin: telhis-metin.py kurar, elle değiştirilmez (düzeltme: telhis-duzelt.txt)\n'+X+'\n')
json.dump([(L[a][0],TR[a]) for a in range(len(L))],open('/root/n/tel-tr.json','w'),ensure_ascii=False)
SUR=set('البقره ال عمران النساء الماءده الانعام الاعراف الانفال التوبه يونس هود يوسف الرعد ابراهيم الحجر النحل الاسراء الكهف مريم طه الانبياء الحج المومن المومنون النور الفرقان الشعراء النمل القصص العنكبوت الروم لقمان السجده الاحزاب سبا فاطر يس الصافات ص الزمر غافر فصلت الشوري الزخرف الدخان الجاثيه الاحقاف محمد الفتح الحجرات ق الذاريات الطور النجم القمر الرحمن الواقعه الحديد الملك القلم الحاقه المزمل القيامه الاخلاص الفاتحه العصر الكوثر الزلزله القارعه قال قوله تعالي وقال كقوله اي'.split())
if '--fark' in sys.argv:
    N=[w for l in X.split('\n') for w in map(nz,l.split()) if w];n=0
    for o,i,j,r,s in difflib.SequenceMatcher(None,A,N,False).get_opcodes():
        if o!='equal' and ''.join(A[i:j])!=''.join(N[r:s]) and not(o=='delete' and all(w in SUR or nz(w) in SUR for w in A[i:j])):
            n+=1;print(f'{" ".join(A[max(0,i-2):i])} [{" ".join(W[i:j])}] ⇒ [{" ".join(N[r:s])}] {" ".join(A[j:j+1])}')
    print(n)
print(len(L),'parça')
