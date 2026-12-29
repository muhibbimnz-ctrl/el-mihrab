"""İşârâtü'l-merâm ünitelerini derler (depo kökünden): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/isarat-kur.py
kaynak/isarat-unite/00.txt (mukaddime mk:/mt:), NN.txt (üniteler), kaynak.json → serh/isarat0..9.txt. Serh dosyaları elle değiştirilmez.
Metin `p:` satırına harekeli yazılır ve kaynak/isarat.txt ile kelime kelime denetlenir. Asıl metin ( ) içindedir, tercümede { } ile işaretlenir. Parça 60 kelimeyi geçerse hata verir.
Bir şerhin altında birkaç metin parçası: p:/t: çiftleri art arda yazılır, ikinciden itibaren tercüme `t: ¶ …` ile başlar.
Dipnot satır içinde: [[ira 25|ne alındı|sayfadaki Arapça ibare]]; aynı öbekte ikinci defa [[ira 25]]. İbare sayfada yoksa hata verir. Çok ciltli: [[nuk 1/234|…|…]].
Istılahlar ünitenin en sonunda: `w: harekeli terim = Türkçe terim: mânâsı` (her satırda bir terim); kelime bölümü olarak derlenir."""
import sys,re,glob,importlib.util,os,json
K='isarat';KL=f'tools/medreseler/kaynak/{K}-unite/';AY=json.load(open(KL+'kaynak.json',encoding='utf8'))
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/isarat-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
KAY=AY['kaynak']
nz0=A.nz;kat=lambda x:' '.join(w for w in x.replace('ؤ','و').replace('ئ','ي').split() if len(w)>1);A.nz=lambda x:kat(nz0(x));SY={}   # ؤ=و, ئ=ي sayılır
def yuk(k):
    if k not in SY:SY[k]={a:kat(b) for a,b in A.yukle(k).items()}
    return SY[k]
TEK={x for x in KAY if KAY[x][2]}
ER=0;KUL=set()
def ky(key,an,yer):
    global ER
    k,p=key.split(' ',1);p0=p;B=yuk(k);p=p if p[0].isdigit() else '0';c=tuple(map(int,p.split('/'))) if '/' in p else (1,int(p));an=A.nz(an)
    if k=='tebo':c=(1,c[1]+(3 if c[1]<650 else 6))   # OCR metni PDF sayfasıyla dizilidir; dipnotta baskının sayfası yazılır
    if c not in B and k in TEK and (0,c[1]) in B:c=(0,c[1])   # cildi yazılmamış tek ciltli dizgi
    if c not in B:print('SAYFA YOK',yer,key);ER+=1
    elif not an:print('anahtarsız',yer,key);ER+=1
    elif an not in B[c]:print('ANAHTAR YOK',yer,key,'|',an,'→',[f'{x[0]}/{x[1]}' for x in B if an in B[x]][:6]);ER+=1
    KUL.add(k);return KAY[k][0]+' '+(p0 if k=='tebo' else str(c[1]) if k in TEK else p)
# Metin kuralı: p: satırları harekeli yazılır; harekesi atılınca kaynak/isarat.txt'deki ünitenin aynısı olmalı, parantez (asıl metin) sınırı da tutmalı
import difflib
UM={int(re.match(r'(\d+)\.',q)[1]):q.split('\n',1)[1] for q in re.split(r'(?m)^# (?=\d+\. )',open(f'tools/medreseler/kaynak/{K}.txt',encoding='utf8').read())[1:]}
def dizi(t):   # (kelime, asıl metinde mi)
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed]','',t);r=[];d=0
    for q in re.findall('[()]|[\u0621-\u064a\u0671]+',t):
        if q=='(':d=1
        elif q==')':d=0
        else:r.append((re.sub('[أإآٱ]','ا',q).replace('ى','ي'),d))
    return r
HR='\u064b-\u0652\u0670'
def harekesiz(t):   # harekesi eksik harfi olan kelimeler (med harfleri, elif, vasıl lâmı ve lafzatullah dışında)
    k=[]
    for w in re.findall('[\u0621-\u0652\u0670\u0671]+',t):
        L=re.findall(f'([\u0621-\u064a\u0671])([{HR}]*)',w)
        for n,(c,h) in enumerate(L):
            if h or c in 'اآٱى':continue
            on=L[n-1] if n else ('','')
            if c=='و' and '\u064f' in on[1] or c=='ي' and '\u0650' in on[1]:continue
            if c=='و' and n==len(L)-1 and ('\u064d' in on[1] or '\u0650' in on[1] and on[0]=='ر'):continue   # عَمْرٍو، عَمْرِو
            if c=='ل' and n and n+1<len(L) and '\u0651' in L[n+1][1] and re.fullmatch('[وف]?لل',''.join(q[0] for q in L[:n+1])):continue   # لِلرَّ
            if c=='ل' and on[0] in('ا','ٱ') and n+1<len(L) and '\u0651' in L[n+1][1]:continue
            if c=='ل' and n+1<len(L) and L[n+1][0]=='ل' and '\u0651' in L[n+1][1]:continue
            k.append(w);break
    return k
def denetle(u,P):
    global ER
    a=dizi(UM[u]);b=dizi(' '.join(P))
    for o,i,j,x,y in difflib.SequenceMatcher(None,[q[0] for q in a],[q[0] for q in b],autojunk=False).get_opcodes():
        if o!='equal':print('METİN FARKI',u,' '.join(q[0] for q in a[i:j]),'→',' '.join(q[0] for q in b[x:y]));ER+=1
    if [q[0] for q in a]==[q[0] for q in b]:
        for n,(p,q) in enumerate(zip(a,b)):
            if p[1]!=q[1]:print('RENK SINIRI',u,' '.join(x[0] for x in a[max(0,n-3):n+3]));ER+=1;break
    for p in P:
        if (nk:=len(dizi(p)))>60:print('UZUN ÖBEK',u,nk,p[:50]);ER+=1
        if p.count('(')!=p.count(')'):print('PARANTEZ',u,p[:50]);ER+=1
        if h:=harekesiz(p):print('HAREKESİZ',u,h[:12]);ER+=1
F=sorted([f for f in glob.glob(KL+'[0-9]*.txt') if os.path.basename(f)!='00.txt'],key=lambda f:int(os.path.basename(f)[:-4]));T={};dip=0
for f in F:
    u=os.path.basename(f)[:-4];L=[l.rstrip() for l in open(f,encoding='utf8') if l.strip()];bas=[];B=[];son=[]
    L2=[];mt=0
    for l in L:
        L2.append(l)
    L=[];NN={}
    for l in L2:
        if l[:4]=='bs: ':NN={}
        ek=[]
        def ic(x):
            y=[q.strip() for q in x[1].split('|')]
            if len(y)==3:
                if y[0] in NN:ek.append(None);NN[y[0]][0]+='; '+y[1]
                else:NN[y[0]]=[y[1],y[2]];ek.append(y[0])
            return f'[[{y[0]}]]'
        L.append(re.sub(r'\[\[(.+?)\]\]',ic,l));L+=[('N',q,NN[q]) for q in ek if q]
    IST=[l[3:].strip() for l in L if isinstance(l,str) and l[:3]=='w: '];L=[l for l in L if not(isinstance(l,str) and l[:3]=='w: ')]
    for q in IST:
        if q.count(' = ')!=1:print('ISTILAH BİÇİMİ',u,q[:60]);ER+=1
    if not IST:print('ISTILAH YOK',u);ER+=1
    L=[l if isinstance(l,str) else f'N {l[1]} | {l[2][0]} | {l[2][1]}' for l in L]
    for l in L:
        if l[:4]=='bs: ':B.append([l])
        elif re.match('(oz|al|s): ',l):son.append(l)
        elif B:B[-1].append(l)
        else:bas.append(l)
    denetle(int(u),[l[3:] for b in B for l in b if l[:3]=='p: '])
    cik=[]
    for b in B:
        N={}
        for l in b:
            if l[:2]=='N ':
                x=[y.strip() for y in l[2:].split('|')]
                if len(x)<2:sys.exit(f'{u}: {l}')
                N[x[0]]=(x[1],x[2] if len(x)>2 else '')
        b=[l for l in b if l[:2]!='N ']
        for l in b:
            if not re.match(r'(bs|b|p|t|k|mh|ms|kd|dk|or|hd|tb|w): |\|',l):sys.exit(f'{u} satır: {l[:80]}')
            if re.match('(k|kd|dk): ',l) and '[[' not in l:print('DİPNOTSUZ',u,l[:70]);ER+=1
        sira=[l for z in('k: ','mh: ','ms: ','kd: ','dk: ') for l in b if l.startswith(z)];b=[l for l in b if not re.match('(k|mh|ms|kd|dk): ',l)];i=max(j for j,l in enumerate(b) if l[:3] in('t: ','w: '))+1;b=b[:i]+sira+b[i:];m={}
        def gg(x):
            if x[1] not in N:print('NOTU YOK',u,b[0][:40],x[1]);N[x[1]]=('?','')
            m.setdefault(x[1],len(m)+1);return '[^%d]'%m[x[1]]
        b=[l for l in b if l!='bs: ·']
        yz_=''.join(l for l in b if l[:2]=='p:');tz=''.join(l for l in b if l[:2]=='t:')
        if not any(l[:3] in('k: ','kd:') for l in b) :print('ŞERHSİZ ÖBEK',u,tz[:60]);ER+=1
        PP=[l for l in b if l[:3]=='p: '];TT=[l for l in b if l[:3]=='t: ']
        if len(PP)!=len(TT):print('ÇİFT SAYISI',u,b[0][:50],len(PP),len(TT));ER+=1
        for x,y in zip(PP,TT):
            if y.count('{')!=y.count('}') or x.count('(')!=y.count('{'):print('RENK',u,x.count('('),y.count('{'),y[:60]);ER+=1
        if any(l[:4]=='t: ¶' for l in b):b=[l for l in b if l[:4]=='bs: ']+[l for l in b if l[:3]=='p: ']+[l for l in b if l[:4]!='bs: ' and l[:3]!='p: ']   # ¶: uzun öbek; her p: kendi t: parçasıyla yan yana basılır
        par=[re.sub(r'\[\[(.+?)\]\]',gg,l) for l in b]
        if set(N)-set(m):print(u,'kullanılmayan not:',set(N)-set(m));ER+=1
        dip+=len(m);cik+=par+[f'ky: {ky(k,N[k][1],u)} | {N[k][0]}' for k in m]
    S=[len([l for l in son if l.startswith(z)]) for z in('oz: ','al: ','s: ')]
    if not(3<=S[0]<=6 and S[1]>=5 and S[2]>=6):print('SAYI',u,S);ER+=1
    T.setdefault((int(u)-1)//AY.get('basi',20),[]).extend(bas+cik+(['sr: Bu ünitenin ıstılahları','w: '+'; '.join(IST)] if IST else [])+son+[''])
mk=[l.rstrip('\n') for l in open(KL+'00.txt',encoding='utf8') if l.strip()];T[0]=mk+T[0];assert max(T)<10,'basi değerini büyüt: en çok 10 dosya'
for q in sorted(KUL):
    if KAY[q][0] not in {l.strip('| ').split(' ')[0] for l in mk if l[0]=='|'}:print('MUKADDİMEDE RUMUZ YOK',q);ER+=1
for g,x in T.items():open(f'tools/medreseler/serh/{K}{g}.txt','w',encoding='utf8').write(f"# {AY['ad']} — {g+1}. kısım. kaynak/{K}-unite'den isarat-kur.py ile derlenir, elle değiştirilmez\n"+'\n'.join(x).rstrip('\n')+'\n')
print(len(F),'ünite',dip,'dipnot · hata',ER)
