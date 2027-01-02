"""Şerhu’l-Varakāt ünitelerini derler (depo kökünden; varakat-kur.py ile cem-kur.py'den uyarlandı): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/varakat-kur.py
kaynak/varakat.txt (harekeli esas metin, ünite ünite; ( ) içi Cüveynî'nin, dışı Mahallî'nin sözüdür), varakat-unite/00.txt (mukaddime), NN.txt, kaynak.json → serh/varakat0..9.txt. Serh dosyaları elle değiştirilmez.
Metin ünitede elle yazılmaz: `p: > son kelimeler` kalınan yerden o kelimelerin sonuna kadar alır; hemen altında `t:` tam tercümesi, Cüveynî'nin sözü { } içinde. Ünitenin metni bitmezse, harekesiz harf kalırsa, renk iki dilde tutmazsa hata verir.
Dipnot satır içinde: [[dmy 31|ne alındı|sayfadaki Arapça ibare]]; aynı öbekte ikinci defa [[dmy 31]] yahut yeni ibareyle. İbare sayfada yoksa hata verir. Çok ciltli: [[bur 1/106|…|…]].
Âyet dipnotu [[A 4:48]]: tamamı data/kk'dan, meâli varakat-meal.txt'den gelir. Hadis: [[buh 1483|…|…]] (sayı, hadis numarasıdır). oz: 3–6 özet maddesi. Soru, temrin, ezber, kelime listesi yoktur."""
import sys,re,glob,importlib.util,os,json
K='varakat';KL=f'tools/medreseler/kaynak/{K}-unite/';AY=json.load(open(KL+'kaynak.json',encoding='utf8'))
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/varakat-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
KAY=AY['kaynak']
nz0=A.nz;kat=lambda x:' '.join(w for w in x.replace('ؤ','و').replace('ئ','ي').split());A.nz=lambda x:kat(nz0(x));SY={}   # ؤ=و, ئ=ي sayılır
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
# Metin kuralı: p: ve b: satırları harekeli yazılır; harekesi atılınca kaynak/varakat.txt'deki ünitenin aynısı olmalı
import difflib
MT={};YR={}
for l in open(f'tools/medreseler/kaynak/{K}.txt',encoding='utf8'):
    if m:=re.match(r'# (\d+)\.',l):un=int(m[1]);MT[un]=[];YR[un]=0
    elif l.strip() and l[0]!='#':MT[un]+=l.split()
def metin(son,u):   # kalınan yerden son kelimelerin sonuna kadar
    global ER
    W=MT[u];WN=[A.nz(w) for w in W];q=A.nz(son).split();i=YR[u]
    while i<len(W):
        j=i;k=0
        while j<len(W) and k<len(q):
            if not WN[j]:j+=1;continue
            if WN[j]!=q[k]:break
            j+=1;k+=1
        if k==len(q):r=' '.join(W[YR[u]:j]);YR[u]=j;return r
        i+=1
    print('METİN YERİ YOK',u,son);ER+=1;return son
FRS='پچژگکی';MEAL={};AYE={}
for l in open('tools/medreseler/kaynak/varakat-meal.txt',encoding='utf8'):
    if m:=re.match(r'(\d+:\d+)\| *(.+)',l):MEAL[m[1]]=m[2].strip()
def aye(r):
    s,a=map(int,r.split(':'));AYE.setdefault(s,json.load(open(f'data/kk/{s}.json',encoding='utf8'))['a']);return ' '.join(w[0] for w in AYE[s][a-1]['w'])
SRA=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',open('medreseler.js',encoding='utf8').read())[1])
def dizi(t):return [re.sub('[أإآٱ]','ا',q).replace('ى','ي') for q in re.findall('[\u0621-\u064a\u0671'+FRS+'\u06c0]+',re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed]','',t))]
HR='\u064b-\u0652\u0670\u0653'
def harekesiz(t):   # harekesi eksik harfi olan kelimeler (med harfleri, elif, vasıl lâmı ve lafzatullah dışında)
    k=[]
    for w in re.findall('[\u0621-\u0653\u0670\u0671]+',t):
        L=re.findall(f'([\u0621-\u064a\u0671])([{HR}]*)',w)
        if len(L)==1 or w in('هـ','اه'):continue   # ه، م (tarih kısaltması)
        for n,(c,h) in enumerate(L):
            if h or c in 'اآٱى':continue
            on=L[n-1] if n else ('','')
            if c=='و' and '\u064f' in on[1] or c=='ي' and '\u0650' in on[1]:continue
            if c=='ي' and on[0]=='ا' and n>1 and '\u0650' in L[n-2][1]:continue   # الِايجاز (nakil)
            if c=='و' and n==len(L)-1 and ('\u064d' in on[1] or '\u064c' in on[1] and on[0]=='ر' or '\u0650' in on[1] and on[0]=='ر'):continue   # عَمْرٍو، عَمْرِو
            if c=='ل' and n and n+1<len(L) and '\u0651' in L[n+1][1] and re.fullmatch('[وف]?لل',''.join(q[0] for q in L[:n+1])):continue   # لِلرَّ
            if c=='ل' and on[0] in('ا','ٱ') and n+1<len(L) and '\u0651' in L[n+1][1]:continue
            if c=='ل' and n+1<len(L) and L[n+1][0]=='ل' and '\u0651' in L[n+1][1]:continue
            k.append(w);break
    return k
def denetle(u,P):
    global ER
    if YR[u]!=len(MT[u]):print('METİN BİTMEDİ',u,' '.join(MT[u][YR[u]:][:12]));ER+=1
    if ' '.join(P).split()!=MT[u]:print('METİN FARKI',u);ER+=1
    if h:=harekesiz(re.sub('﴿.*?﴾|ـ','',' '.join(P))):print('HAREKESİZ',u,h);ER+=1
def renk(u,p,t):   # metinde kaç Cüveynî parçası varsa tercümede de bulunur; iç içe veya açık kalan işaret olmaz
    global ER
    for x,a,b in((p,'(',')'),(t,'{','}')):
        y=re.sub('[^'+re.escape(a+b)+']','',x)
        if y!=(a+b)*(len(y)//2):print('RENK İŞARETİ',u,x[:60]);ER+=1
    if ('(' in p)!=('{' in t):print('RENK İKİ DİLDE TUTMUYOR',u,p[:50]);ER+=1
def isk(s):
    s=re.sub('[ىی]ٰ(?=[ء-ي])','',s)   # mushafta kelime ortası ىٰ = elif
    s=re.sub('وٰ(?=[ةهك]|تُك)','',s);s=re.sub('رَ?ءَ?ا(?![ء-ي])','رى',s);s=re.sub('ؤ[ٌُ]ا?[\u06df]?(?= |$)','أ',s)   # الحيوٰة، رءا، نبؤا
    s=re.sub('ئُ?(?=و)','',s)   # مستهزءون
    s=re.sub('ئِ(?= ?ذِ)','',s)   # وإيتائ ذي
    s=re.sub('فَإِي[\u06df\u06e1\u0652\u0670]*(?=ن)','فَإِ',s)   # أفإين
    s=re.sub('طَغَا(?= ?ٱ?[ا]?لْمَ)','طَغَى',s)   # طغا الماء
    s=re.sub('[\u0610-\u061a\u064b-\u0655\u0657-\u066f\u0670\u06d6-\u06ed\u0640\u0656{}]','',s);return re.sub('[اأإآٱءى\u06cc\u0649]',lambda m:'ي' if m[0] in 'ى\u06cc' else '',s).replace('ؤ','و').replace('ئ','ي').replace(' ','').replace('يي','ي').replace('لل','ل')
def ayetbak(u,b):
    global ER
    R=[r for l in b for r in re.findall(r'\[\[A (\d+:\d+)\]\]',l)]
    for l in b:
        for q in re.findall('﴿(.+?)﴾',l) if l[:2]!='N ' else []:
            if not any(isk(q) in isk(aye(r)) for r in R) and not any(isk(q) in isk(aye(r)+aye(z)) for r,z in zip(R,R[1:])):print('ÂYET',u,q,R);ER+=1
F=sorted([f for f in glob.glob(KL+'[0-9]*.txt') if os.path.basename(f)!='00.txt'],key=lambda f:int(os.path.basename(f)[:-4]));T={};dip=0
for f in F:
    u=os.path.basename(f)[:-4];L=[l.rstrip() for l in open(f,encoding='utf8') if l.strip()];bas=[];B=[];son=[]
    L2=L;L=[];NN={}
    for l in L2:
        if l[:4]=='bs: ':NN={}
        ek=[]
        def ic(x):
            y=[q.strip() for q in x[1].split('|')]
            if y[0][:2]=='A ':
                r=y[0][2:]
                if r not in MEAL:print('MEÂL YOK',u,r);global ER;ER+=1
                if y[0] not in NN:NN[y[0]]=['','']
                if y[0] not in ek:ek.append(y[0])
                return f'[[{y[0]}]]'
            if len(y)==3:
                if y[0] in NN:ek.append(None);NN[y[0]][0]+='; '+y[1];ky(y[0],y[2],u)   # ikinci ibare de sayfasında aranır
                else:NN[y[0]]=[y[1],y[2]];ek.append(y[0])
            return f'[[{y[0]}]]'
        L.append(re.sub(r'\[\[(.+?)\]\]',ic,l));L+=[('N',q,NN[q]) for q in ek if q]
    L=[l if isinstance(l,str) else f'N {l[1]} | {l[2][0]} | {l[2][1]}' for l in L]
    for l in L:
        if l[:4]=='bs: ':B.append([l])
        elif re.match('(oz|al|s): ',l):son.append(l)
        elif B:B[-1].append(l)
        else:bas.append(l)
    for b in B:b[:]=['p: '+metin(l[5:],int(u)) if l[:5]=='p: > ' else l for l in b]
    denetle(int(u),[l[3:] for b in B for l in b if l[:3]=='p: '])
    cik=[]
    for b in B:   # öbekte önce metin, altında tercümesi, sonra izah
        z=[l[:3] for l in b if l[:3] in('p: ','t: ')]
        if z!=['p: ','t: ']*(len(z)//2) or not z:print('HER p: ALTINDA BİR t: OLUR',u,b[0],z);ER+=1
        pp=[l[3:] for l in b if l[:3]=='p: '];tt=[l[3:] for l in b if l[:3]=='t: ']
        for x,y in zip(pp,tt):renk(u,x,y)
    for b in B:
        ayetbak(u,b)
        N={}
        for l in b:
            if l[:2]=='N ':
                x=[y.strip() for y in l[2:].split('|')]
                if len(x)<2:sys.exit(f'{u}: {l}')
                N[x[0]]=(x[1],x[2] if len(x)>2 else '')
        b=[l for l in b if l[:2]!='N ']
        for l in b:
            if not re.match(r'(bs|b|p|t|sm|st|k|mh|ms|kd|dk|or|hd|tb|lg|sn): |\|',l):sys.exit(f'{u} satır: {l[:80]}')
            pass   # izahta her paragraf atıf taşımaz: ibareyi açan söz el-Mihrâb'ındır, başkasının görüşü mutlaka dipnotludur
        srh=[l for l in b if l[:4] in('sm: ','st: ')];sira=srh+[l for z in('k: ','mh: ','ms: ','kd: ','dk: ') for l in b if l.startswith(z)];b=[l for l in b if not re.match('(sm|st|k|mh|ms|kd|dk): ',l)];i=max(j for j,l in enumerate(b) if l[:3]=='t: ' or l[:4] in('lg: ','sn: ','bs: '))+1;b=b[:i]+sira+b[i:];m={}
        def gg(x):
            if x[1] not in N:print('NOTU YOK',u,b[0][:40],x[1]);N[x[1]]=('?','')
            m.setdefault(x[1],len(m)+1);return '[^%d]'%m[x[1]]
        b=[l for l in b if l!='bs: ·']
        yz_=''.join(l for l in b if l[:2]=='p:');tz=''.join(l for l in b if l[:2]=='t:')
        if not any(l[:3] in('k: ','kd:','sm:') for l in b) :print('ŞERHSİZ ÖBEK',u,tz[:60]);ER+=1
        PP=[l for l in b if l[:3]=='p: '];TT=[l for l in b if l[:3]=='t: ']
        if len(PP)!=len(TT) and not(not PP and len(TT)==1 and any(l[:3]=='b: ' for l in b)):print('ÇİFT SAYISI',u,b[0][:50],len(PP),len(TT));ER+=1
        if PP and any(l[:3]=='b: ' for l in b):print('BEYİT AYRI ÖBEKTE OLUR',u,b[0][:50]);ER+=1   # PDF beyti nesrin üstüne basar
        if any(l[:4]=='t: ¶' for l in b):b=[l for l in b if l[:4]=='bs: ']+[l for l in b if l[:3]=='p: ']+[l for l in b if l[:4]!='bs: ' and l[:3]!='p: ']   # ¶: uzun öbek; her p: kendi t: parçasıyla yan yana basılır
        par=[re.sub(r'\[\[(.+?)\]\]',gg,l) for l in b]
        if set(N)-set(m):print(u,'kullanılmayan not:',set(N)-set(m));ER+=1
        dip+=len(m);cik+=par+[f'ky: {SRA[int(k[2:].split(":")[0])]} {k[2:].replace(":","/")} | ﴿{aye(k[2:])}﴾ “{re.sub("[“”]","’",MEAL.get(k[2:],"?").replace("“","‘"))}”' if k[:2]=='A ' else f'ky: {ky(k,N[k][1],u)} | {N[k][0]}' for k in m]
    S=[len([l for l in son if l.startswith(z)]) for z in('oz: ','al: ','s: ')]
    KN=len({b[0] for b in B if b[0]!='bs: ·'})
    if not(3<=S[0]<=6 and S[1:]==[0,0]):print('SAYI',u,S,'konu',KN);ER+=1
    if y:=[l[:40] for l in L if re.match('(or|hd|al|s|b|lg|sn|sm|st|w): ',l)]:print('BU KİTAPTA YOK',u,y);ER+=1
    T.setdefault((int(u)-1)//AY.get('basi',5),[]).extend(bas+cik+son+[''])
mk=[l.rstrip('\n') for l in open(KL+'00.txt',encoding='utf8') if l.strip()];T[0]=mk+T[0];assert max(T)<10,'basi değerini büyüt: en çok 10 dosya'
for q in sorted(KUL):
    if KAY[q][0] not in {l.strip('| ').split(' ')[0] for l in mk if l[0]=='|'}:print('MUKADDİMEDE RUMUZ YOK',q);ER+=1
for g,x in T.items():open(f'tools/medreseler/serh/{K}{g}.txt','w',encoding='utf8').write(f"# {AY['ad']} — {g+1}. kısım. kaynak/{K}-unite'den varakat-kur.py ile derlenir, elle değiştirilmez\n"+'\n'.join(x).rstrip('\n')+'\n')
print(len(F),'ünite',dip,'dipnot · hata',ER)
