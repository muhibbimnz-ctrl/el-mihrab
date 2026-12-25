"""Kırk Hadis ünitelerini derler (depo kökünden): python3 tools/medreseler/kaynak/erbain-kur.py
kaynak/erbain-unite/NN.txt → serh/erbain1..4.txt. p: #12 → metni kaynak/erbain.txt’den alır. Dipnot [[dak 44]]; aynı sr: öbeğinin sonunda
`N dak 44 | ne alındı | o sayfada geçen Arapça ibare`. İbare sayfada yoksa haber verir ve bulunduğu sayfayı yazar. Serh dosyaları elle değiştirilmez."""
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
AR=str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩');ER=0
def ky(key,an,yer):
    global ER
    k,p=key.split(' ',1);an=nz(an or '')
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
GR=[['00','01','02','03','04'],['05','06','07','08','09'],['10','11','12','13'],['14','15','16','17']]
AC=['mukaddime, niyet, İslâm-iman-ihsan, kader, sünnet','helâl-haram, nasihat ve kardeşlik, yükümlülük, can dokunulmazlığı, dil-komşu-ibadet','öfke-hayâ-ahlâk, merhamet, tevekkül-zühd, istikamet','zulüm, sadaka, zarar-delil-münker, Allah dostları ve bağış']
for gi,g in enumerate(GR,1):
    T=[f'# EL-ERBAÛN (Kırk Hadis) — {gi}. kısım: {AC[gi-1]}. Biçim: ../serh.py · metin: ../kaynak/erbain.txt · okunan sayfalar: ../kaynak/erbain-notlar.txt'];var=0
    for u in g:
        f=f'tools/medreseler/kaynak/erbain-unite/{u}.txt'
        if not os.path.exists(f):continue
        var=1;L=open(f,encoding='utf8').read().strip('\n').split('\n');B=[];cur=None;bas=[]
        for l in L:
            m=re.match(r'p: #([MNH]?\d+)$',l)
            if m:l='p: '+(m[1].translate(AR)+' - ' if m[1].isdigit() else '')+M[m[1]].strip()
            if l.startswith('sr: '):cur=[l];B.append(cur)
            elif cur is not None:cur.append(l)
            else:bas.append(l)
        cik=[]
        for b in B:
            N={}
            for l in b:
                if l.startswith('N '):
                    x=[y.strip() for y in l[2:].split('|')];N[x[0]]=(x[1],x[2] if len(x)>2 else '')
            b=[l for l in b if not l.startswith('N ')];m={}
            def gg(x):
                if x[1] not in N:sys.exit(f'{u} notu yok: {x[1]}')
                m.setdefault(x[1],len(m)+1);return '[^%d]'%m[x[1]]
            son=next((i for i,l in enumerate(b) if re.match('(oz|al|s): ',l)),len(b))
            par=[re.sub(r'\[\[(.+?)\]\]',gg,l) for l in b[:son]]
            if set(N)-set(m):sys.exit(f'{u} kullanılmayan: {set(N)-set(m)}')
            for l in par:
                if re.match('(k|kd|dk): ',l) and '[^' not in l and not l.startswith('k: **İzah:**'):print('DİPNOTSUZ',u,l[:70]);ER+=1
            cik+=par+[f'ky: {ky(k,N[k][1],u)} | {N[k][0]}' for k in m]+b[son:]
        S=[len([l for l in L if l.startswith(z)]) for z in('oz: ','al: ','s: ')]
        if S!=[5,5,6]:print('SAYI',u,S)
        T+=bas+cik+['']
    if var:open(f'tools/medreseler/serh/erbain{gi}.txt','w',encoding='utf8').write('\n'.join(T).rstrip('\n')+'\n')
print('hata',ER)
