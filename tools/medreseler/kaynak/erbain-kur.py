"""Kırk Hadis ünitelerini derler (depo kökünden): python3 tools/medreseler/kaynak/erbain-kur.py
kaynak/erbain-unite/NN.txt (00 mukaddime, 01–42 her hadis tek ünite, 43 hâtime) → serh/erbain1..9.txt.
p: #12 → harekeli metni kaynak/erbain.txt’den, tercümeyi kaynak/erbain-tercume.txt’den alır. Dipnot [[dak 44]]; aynı sr: öbeğinin sonunda
`N dak 44 | ne alındı | o sayfada geçen Arapça ibare`. Aynı sayfa aynı öbekte ikinci kez anılacaksa [[dak 44b]].
Dipnot numarası ekranda görünen sıraya göre (k → kd → dk) verilir ve ünite boyunca sürer. İbare sayfada yoksa haber verir ve bulunduğu sayfayı yazar. Serh dosyaları elle değiştirilmez."""
import sys,re,glob,importlib.util,os
KAY_D=os.environ.get('KAY','/home/claude/kay')
s=importlib.util.spec_from_file_location('k','tools/medreseler/kaynak/bulug-kur.py');K=importlib.util.module_from_spec(s);s.loader.exec_module(K)
s=importlib.util.spec_from_file_location('o','tools/medreseler/kaynak/bulug-oku.py');O=importlib.util.module_from_spec(s);s.loader.exec_module(O)
AD={'dak':'İbn Dakīkul‘îd, Şerhu’l-Erbaîn','cam':'İbn Receb, Câmiu’l-ulûm ve’l-hikem'}
ERB={'hutbe':'mukaddime','hutbe-nad':'lafız notları (mukaddime)','son':'kitabın sonundaki açıklama','hatime':'hâtime'}
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ﷺ','');return ' '.join(re.findall('[\u0621-\u064a]+',t))
P={}
def kit(k):
    if k not in P:
        P[k]={}
        for v,p,x in O.yukle(k):P[k][(v,p)]=P[k].get((v,p),'')+' '+x
        P[k]={a:nz(O.temiz(b)) for a,b in P[k].items()}
    return P[k]
E2=nz(re.sub(r'ms\d+|\n~~',' ',open(KAY_D+'/erb2.txt',encoding='utf8').read()))
M=dict(l.split('| ',1) for l in open('tools/medreseler/kaynak/erbain.txt',encoding='utf8').read().split('\n') if '| ' in l and l[0]!='#')
TR=dict(l.split('| ',1) for l in open('tools/medreseler/kaynak/erbain-tercume.txt',encoding='utf8').read().split('\n') if '| ' in l);ER=0
def ky(key,an,yer):
    global ER
    key=re.sub(r'(?<=\d)[bcd]$','',key);k,p=key.split(' ',1);an=nz(an or '')
    if k=='erb':
        if an and an not in E2:print('ERB YOK',yer,key,an);ER+=1
        return f'Nevevî, el-Erbaûn, {ERB.get(p) or "lafız notları ("+p+". hadis)"}'
    B=kit(k)
    if '/' in p:c=tuple(map(int,p.split('/')))
    else:
        c=[q for q in B if q[1]==int(p)]
        if len(c)!=1:print('SAYFA',yer,key,c);ER+=1;return '?'
        c=c[0]
    if c not in B:print('SAYFA YOK',yer,key);ER+=1
    elif an and an not in B[c]:
        print('ANAHTAR YOK',yer,key,'|',an,'→',[f'{a}/{b}' for a,b in B if an in B[(a,b)]][:6]);ER+=1
    elif not an:print('anahtarsız',yer,key)
    ad=AD.get(k) or K.KAY[k]
    return ad+', '+(f's. {c[1]}' if k=='dak' else f'{c[0]}/{c[1]}')
UN=[f'{i:02}' for i in range(44)];GR=[UN[i:i+5] for i in range(0,44,5)]
SIRA={'k':0,'kd':1,'dk':2}
for gi,g in enumerate(GR,1):
    T=[f'# EL-ERBAÛN (Kırk Hadis) — {gi}. kısım: {g[0]}–{g[-1]}. üniteler (00 mukaddime, 43 hâtime, ötekiler hadis numarasıdır). erbain-kur.py üretir, elle değiştirilmez. Metin: ../kaynak/erbain.txt · kaynaklar: ../kaynak/erbain-notlar.txt'];var=0
    for u in g:
        f=f'tools/medreseler/kaynak/erbain-unite/{u}.txt'
        if not os.path.exists(f):continue
        var=1;L=open(f,encoding='utf8').read().strip('\n').split('\n');B=[];cur=None;bas=[];no=0
        for l in L:
            m=re.match(r'p: #([MNH]?\d+)$',l);l=['p: '+M[m[1]].strip(),'t: '+TR[m[1]].strip()] if m else [l]
            if l[0].startswith('sr: '):cur=l;B.append(cur)
            elif cur is not None:cur+=l
            else:bas+=l
        cik=[]
        for b in B:
            N={}
            for l in b:
                if l.startswith('N '):
                    x=[y.strip() for y in l[2:].split('|')];assert len(x)==3 and x[0] not in N,(u,l);N[x[0]]=(x[1],x[2])
            b=[l for l in b if not l.startswith('N ')];m={}
            son=next((i for i,l in enumerate(b) if re.match('(oz|al|s): ',l)),len(b));ust=b[:son]
            for l in sorted((l for l in ust if re.match('(k|kd|dk): ',l)),key=lambda l:SIRA[l.split(':')[0]]):
                Q=re.findall(r'\[\[(.+?)\]\]',l)
                if not Q:print('DİPNOTSUZ',u,l[:70]);ER+=1
                for q in Q:
                    if q not in N:sys.exit(f'{u} notu yok: {q}')
                    if q in m:print('AYNI DİPNOT İKİ KEZ (b eki koy)',u,q);ER+=1
                    else:no+=1;m[q]=no
            if set(N)-set(m):sys.exit(f'{u} kullanılmayan: {set(N)-set(m)}')
            cik+=[re.sub(r'\[\[(.+?)\]\]',lambda x:f'[^{m[x[1]]}]',l) for l in ust]+[f'ky: {ky(q,N[q][1],u)} | {N[q][0]}' for q in m]+b[son:]
        S=[len([l for l in L if l.startswith(z)]) for z in('oz: ','al: ','s: ')]
        if not(3<=S[0]<=6 and S[1]==3 and 4<=S[2]<=5):print('SAYI',u,S)
        T+=bas+cik+['']
    if var:open(f'tools/medreseler/serh/erbain{gi}.txt','w',encoding='utf8').write('\n'.join(T).rstrip('\n')+'\n')
print('hata',ER)
