"""Nûru'l-envâr (envar) ve Menâr (menar) ünitelerini derler (depo kökünden; bidaye-kur.py'den uyarlandı): python3 tools/medreseler/kaynak/envar-kur.py <envar|menar>
kaynak/<kitap>-unite/00.txt (mukaddime mk:/mt:), NN.txt (üniteler), kaynak.json → serh/<kitap>0..9.txt. Serh dosyaları elle değiştirilmez.
envar: p: satırları harekeli yazılır, harekesi atılınca kaynak/envar.txt'deki ünitenin aynısı olmalıdır (envar-metin.py kurar: Şâmile metni + envar-duzelt.txt). ( ) Nesefî'nin Menâr'ı, dışı Molla Cîven; tercümede { } Menâr.
menar: p: satırları, aynı numaralı envar ünitesindeki ( ) sözlerin sırayla birleşmesidir; ayrılık hatadır. Nûru'l-envâr'da tekrar edilen parça [[…]] değil ⟦…⟧ içine yazılmaz, menar-atla.txt'ye yazılır.
Âyet ﴿﴾ içinde, yeri tercümede (Bakara 2/222) gibi; mushafla denetlenir. Dipnot satır içinde: [[kam 6|ne alındı|sayfadaki Arapça ibare]]; ibare sayfada yoksa hata verir.
k: izah · ms: misal (kaide → mesele → netice) · dk: nüsha notu, dikkat · tb: tablo · oz: 4–7 özet maddesi. Soru, temrin, kelime listesi yoktur."""
import sys,re,glob,importlib.util,os,json
K=sys.argv[1];KL=f'tools/medreseler/kaynak/{K}-unite/';AY=json.load(open(KL+'kaynak.json',encoding='utf8'))
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/envar-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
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
    if c not in B and k in TEK and (0,c[1]) in B:c=(0,c[1])   # cildi yazılmamış tek ciltli dizgi
    if c not in B:print('SAYFA YOK',yer,key);ER+=1
    elif not an:print('anahtarsız',yer,key);ER+=1
    elif an not in B[c]:print('ANAHTAR YOK',yer,key,'|',an,'→',[f'{x[0]}/{x[1]}' for x in B if an in B[x]][:6]);ER+=1
    KUL.add(k);return KAY[k][0]+' '+(str(c[1]) if k in TEK else p)
# Metin kuralı: p: ve b: satırları harekeli yazılır; harekesi atılınca kaynak/kafv.txt'deki ünitenin aynısı olmalı
import difflib
def envar_menar(u):   # Menâr'ın metni: aynı ünitenin Nûru'l-envâr'daki parantez içleri
    t=' '.join(l[3:] for l in open(f'tools/medreseler/kaynak/envar-unite/{u:02d}.txt',encoding='utf8') if l[:3]=='p: ')
    f='tools/medreseler/kaynak/menar-atla.txt';A=[l.split('|',1)[1].split(' # ')[0].strip() for l in open(f,encoding='utf8') if l.split('|')[0].strip()==str(u)] if os.path.exists(f) else []
    L=re.findall(r'\(([^()]*)\)',t)
    for a in A:
        n=[i for i,x in enumerate(L) if dizi(x)==dizi(a)]
        if not n:print('ATLANACAK PARÇA YOK',u,a);continue
        L.pop(n[-1])
    return re.sub(r'(^| )و\u064e? ',r'\1و',' '.join(L))   # tek başına (و) sonraki kelimeye bitişir
SU=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',open('medreseler.js',encoding='utf8').read())[1]);KK={}
def isk(s):
    s=re.sub('[،؛:]','',s).replace('تُؤْوِي','تُوِي')   # mushafta تُـْٔوِى
    s=re.sub('و\u0670(?=[\u0621-\u064a\u0671])|و\u0670(?=$)|[ى\u06cc]\u0670(?=[\u0621-\u064a])','',s)  # الصلوٰة، التورىٰة
    s=re.sub('(ش[\u064b-\u0652]*ي[\u064b-\u0652\u06e1]*)\u0640[\u064b-\u0655]*ا',r'\1ئا',s)  # شَيْـًٔا = شيئا
    s=re.sub('^(\u0671ل\u0651?[\u064b-\u0652]*)(?=ي[\u064b-\u0652\u06e1]*ل[\u064b-\u0652]?$)',r'\1ل',s);s=re.sub('^(\u0671ل[^ ]*ق[^ ]*ص[\u064b-\u0652]*)ا$',r'\1ى',s)  # ٱلَّيْل = الليل، ٱلْأَقْصَا = الأقصى
    s=re.sub('^(\u0671ل[\u064b-\u0652]*)(?=\u0640?\u0670ت)',r'\1ل',s)  # ٱلَّـٰتِى = اللاتي
    s=re.sub('([ى\u06cc][\u064b-\u0652]*)\u06e6',r'\1ي',s)  # يُحْىِۦ = يحيي
    s=re.sub('\u0653\u0624[\u064b-\u0652]*\u0627\u06df','',s)  # جزَٰٓؤُا۟ = جزاءُ
    s=re.sub('[\u0610-\u061a\u064b-\u0655\u0657-\u066f\u0670\u06d6-\u06ed\u0640\u0656]','',s);return re.sub('[اأإآٱءى\u06cc\u0649]',lambda m:'ي' if m[0] in 'ى\u06cc' else '',s).replace('ؤ','و').replace('ئ','ي').replace(' ','')
def ayet(u,p,t):
    global ER
    A=[y for x in re.findall('﴿([^﴾]*)﴾',p) for y in [x]];R=re.findall(r'\(([^()0-9]+?) (\d+)/(\d+)(?:[-–](\d+))?\)',t)
    if len(A)!=len(R):print('ÂYET SAYISI',u,len(A),R,t[:60]);ER+=1;return
    for a,(ad,s,n,m) in zip(A,R):
        s,n=int(s),int(n);KK.setdefault(s,json.load(open(f'data/kk/{s}.json',encoding='utf8'))['a']);w=''.join(isk(x[0]) for q in range(n,int(m or n)+1) for x in KK[s][q-1]['w'])
        if SU[s]!=ad.strip():print('SÛRE ADI',u,ad,SU[s]);ER+=1
        if any(isk(q.strip(' .،'))not in w for q in a.split('...')):print('ÂYET YANLIŞ',u,ad,s,n,a);ER+=1
UM={int(re.match(r'(\d+)\.',q)[1]):q.split('\n',1)[1] for q in re.split(r'(?m)^# (?=\d+\. )',open('tools/medreseler/kaynak/envar.txt',encoding='utf8').read())[1:]}
def dizi(t):return [re.sub('[أإآٱ]','ا',q).replace('ى','ي') for q in re.findall('[\u0621-\u064a\u0671]+',re.sub(r'(^|\s)و\s*﴿(?!و(?!ج))',r'\1و',re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed]','',t)))]
HR='\u064b-\u0652\u0670\u0653'
def harekesiz(t):   # harekesi eksik harfi olan kelimeler (med harfleri, elif, vasıl lâmı ve lafzatullah dışında)
    k=[]
    for w in re.findall('[\u0621-\u0653\u0670\u0671]+',t):
        L=re.findall(f'([\u0621-\u064a\u0671])([{HR}]*)',w)
        for n,(c,h) in enumerate(L):
            if h or w=='حمٓ' or c in 'اآٱىـ':continue   # حمٓ de
            on=L[n-1] if n else ('','')
            if c=='و' and '\u064f' in on[1] or c=='ي' and '\u0650' in on[1]:continue
            if c=='و' and n==len(L)-1 and ('\u064d' in on[1] or '\u064c' in on[1] or '\u0650' in on[1] and on[0]=='ر'):continue   # عَمْرٍو، عَمْرِو
            if c=='ل' and n and n+1<len(L) and '\u0651' in L[n+1][1] and re.fullmatch('[وف]?لل',''.join(q[0] for q in L[:n+1])):continue   # لِلرَّ
            if c=='ل' and on[0] in('ا','ٱ') and n+1<len(L) and '\u0651' in L[n+1][1]:continue
            if c=='ل' and n+1<len(L) and L[n+1][0]=='ل' and '\u0651' in L[n+1][1]:continue
            k.append(w);break
    return k
def denetle(u,P):
    global ER
    a=dizi(UM[u] if K=='envar' else envar_menar(u));b=dizi(' '.join(P))
    for o,i,j,x,y in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if o!='equal':print('METİN FARKI',u,' '.join(a[i:j]),'→',' '.join(b[x:y]));ER+=1
    for p in P:
        if (nk:=len(dizi(p)))>60:print('UZUN ÖBEK',u,nk,p[:50]);ER+=1
        if p.count('(')!=p.count(')'):print('PARANTEZ',u,p[:50]);ER+=1
        if h:=harekesiz(p):print('HAREKESİZ',u,h[:12]);ER+=1
F=sorted([f for f in glob.glob(KL+'[0-9]*.txt') if os.path.basename(f)!='00.txt'],key=lambda f:int(os.path.basename(f)[:-4]));T={};dip=0
for f in F:
    u=os.path.basename(f)[:-4];L=[l.rstrip() for l in open(f,encoding='utf8') if l.strip()];bas=[];B=[];son=[]
    L2=L;L=[];NN={};ml='';SON={}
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
    L=[l if isinstance(l,str) else f'N {l[1]} | {l[2][0]} | {l[2][1]}' for l in L]
    for l in L:
        if l[:4]=='ml: ':ml=l
        elif l[:4]=='bs: ':B.append([l]+([ml] if ml else []));ml=''
        elif re.match('(oz|al|s): ',l):son.append(l)
        elif B:B[-1].append(l)
        else:bas.append(l)
    denetle(int(u),[l[3:] for b in B for l in b if l[:3] in('p: ','b: ')])
    cik=[]
    for b in B:
        N={}
        for l in b:
            if l[:2]=='N ':
                x=[y.strip() for y in l[2:].split('|')]
                if len(x)<2:sys.exit(f'{u}: {l}')
                N[x[0]]=(x[1],x[2] if len(x)>2 else '')
        SON.update(N)
        b=[l for l in b if l[:2]!='N ']
        for l in b:
            if not re.match(r'(bs|p|t|k|ms|dk|tb|hd): |\|',l):sys.exit(f'{u} satır: {l[:80]}')
            if re.match('(k|kd|dk): ',l) and not l.startswith('dk: —') and '[[' not in l:print('DİPNOTSUZ',u,l[:70]);ER+=1
        sira=[l for z in('k: ','mh: ','ms: ','kd: ','dk: ') for l in b if l.startswith(z)];b=[l for l in b if not re.match('(k|mh|ms|kd|dk): ',l)];i=max(j for j,l in enumerate(b) if l[:3]=='t: ')+1;b=b[:i]+sira+b[i:];m={}
        def gg(x):
            if x[1] not in N and x[1] in SON:N[x[1]]=SON[x[1]]   # aynı ünitede daha önce açıklanmış dipnot yeniden yazılmaz
            if x[1] not in N:print('NOTU YOK',u,b[0][:40],x[1]);N[x[1]]=('?','')
            m.setdefault(x[1],len(m)+1);return '[^%d]'%m[x[1]]
        b=[l for l in b if l!='bs: ·']
        yz_=''.join(l for l in b if l[:2]=='p:');tz=''.join(l for l in b if l[:2]=='t:')
        if K=='menar' and '{' in tz:print('MENÂR’DA { } OLMAZ',u);ER+=1
        PP=[l for l in b if l[:3]=='p: '];TT=[l for l in b if l[:3]=='t: ']
        for x,y in zip(PP,TT):
            ayet(u,x,y)
            if K=='envar' and ('(' in re.sub('﴿[^﴾]*﴾','',x))!=('{' in y):print('RENK',u,y[:60]);ER+=1
            if y.count('{')!=y.count('}'):print('KIVRIK PARANTEZ',u,y[:60]);ER+=1
        if len(PP)!=len(TT) and not(not PP and len(TT)==1 and any(l[:3]=='b: ' for l in b)):print('ÇİFT SAYISI',u,b[0][:50],len(PP),len(TT));ER+=1
        if PP and any(l[:3]=='b: ' for l in b):print('BEYİT AYRI ÖBEKTE OLUR',u,b[0][:50]);ER+=1   # PDF beyti nesrin üstüne basar
        if any(l[:4]=='t: ¶' for l in b):b=[l for l in b if l[:4] in('bs: ','ml: ')]+[l for l in b if l[:3]=='p: ']+[l for l in b if l[:4] not in('bs: ','ml: ') and l[:3]!='p: ']   # ¶: uzun öbek; her p: kendi t: parçasıyla yan yana basılır
        par=[re.sub(r'\[\[(.+?)\]\]',gg,l) for l in b]
        if set(N)-set(m):print(u,'kullanılmayan not:',set(N)-set(m));ER+=1
        dip+=len(m);cik+=par+[f'ky: {ky(k,N[k][1],u)} | {N[k][0]}' for k in m]
    S=[len([l for l in son if l.startswith(z)]) for z in('oz: ','al: ','s: ')]
    if S[1] or S[2] or K=='envar' and not 4<=S[0]<=7 or K=='menar' and S[0]:print('ÖZET/SORU SAYISI',u,S);ER+=1
    T.setdefault(max(0,int(u)-1)//AY.get('basi',20),[]).extend(bas+cik+son+[''])
mk=[l.rstrip('\n') for l in open(KL+'00.txt',encoding='utf8') if l.strip()];T[0]=mk+T[0];assert max(T)<10,'basi değerini büyüt: en çok 10 dosya'
for q in sorted(KUL):
    if KAY[q][0] not in {l.strip('| ').split(' ')[0] for l in mk if l[0]=='|'}:print('MUKADDİMEDE RUMUZ YOK',q);ER+=1
for g,x in T.items():open(f'tools/medreseler/serh/{K}{g}.txt','w',encoding='utf8').write(f"# {AY['ad']} — {g+1}. kısım. kaynak/{K}-unite'den envar-kur.py ile derlenir, elle değiştirilmez\n"+'\n'.join(x).rstrip('\n')+'\n')
print(len(F),'ünite',dip,'dipnot · hata',ER)
