"""el-Fevzü’l-kebîr ünitelerini derler (depo kökünden): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/fevzkebir-kur.py
kaynak/fevzkebir-unite/00.txt (mukaddime mk:/mt:), NN.txt (üniteler), kaynak.json → serh/fevzkebir0..9.txt. Serh dosyaları elle değiştirilmez.
Metin `p:` (nesir) ve `b:` (beyit, ayrı öbek) satırlarına harekeli yazılır, harekesi atılıp kaynak/fevzkebir.txt ile kelime kelime denetlenir. Metin tek renktir. Parça 60 kelimeyi geçerse hata verir.
Bir şerhin altında birkaç metin parçası: p:/t: çiftleri art arda yazılır, ikinciden itibaren tercüme `t: ¶ …` ile başlar.
Dipnot satır içinde: [[kar 137|ne alındı|sayfadaki Arapça ibare]]; aynı öbekte ikinci defa [[kar 137]]. İbare sayfada yoksa hata verir. Çok ciltli: [[mun 1/207|…|…]].
Bu kitaba mahsus (hallaf-kur.py'den farkı): dipnot tercüme satırında da (t:, lg:, sn:) olur · Farsça metin parçası (پ چ گ ک ی taşıyan) harekesizdir · âyet dipnotu [[A 2:106]]: tamamı data/kk'dan, meâli fevzkebir-meal.txt'den gelir
5. bâb: `lg: sûre:âyet | âyetteki kelime | müellifin tefsiri | kelimenin meâli | tefsirin tercümesi` (lugat cetveli), `sn: sûre:âyet | Arapça | tercüme` (sebeb-i nüzûl ve rivayet, ayrı satır)."""
import sys,re,glob,importlib.util,os,json
K='fevzkebir';KL=f'tools/medreseler/kaynak/{K}-unite/';AY=json.load(open(KL+'kaynak.json',encoding='utf8'))
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/fevzkebir-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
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
# Metin kuralı: p: ve b: satırları harekeli yazılır; harekesi atılınca kaynak/fevzkebir.txt'deki ünitenin aynısı olmalı
import difflib
UM={int(re.match(r'(\d+)\.',q)[1]):q.split('\n',1)[1] for q in re.split(r'(?m)^# (?=\d+\. )',open(f'tools/medreseler/kaynak/{K}.txt',encoding='utf8').read())[1:]}
FRS='پچژگکی';MEAL={};AYE={}
for l in open('tools/medreseler/kaynak/fevzkebir-meal.txt',encoding='utf8'):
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
        if len(L)==1 or w=='هـ':continue   # ه، م (tarih kısaltması)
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
def parca(l):   # lg: ve sn: satırlarının Arapçası
    x=[y.strip() for y in re.sub(r'\[\[.+?\]\]','',l)[4:].split('|')]
    return ['‖'.join(x[1:3])] if l[:4]=='lg: ' else [x[1]] if l[:4]=='sn: ' else []
def denetle(u,P):
    global ER
    a=dizi(UM[u]);b=dizi(' '.join(P))
    for o,i,j,x,y in difflib.SequenceMatcher(None,a,b,autojunk=False).get_opcodes():
        if o!='equal':print('METİN FARKI',u,' '.join(a[i:j]),'→',' '.join(b[x:y]));ER+=1
    for p in P:
        if (nk:=len(dizi(p)))>60:print('UZUN ÖBEK',u,nk,p[:50]);ER+=1
        if p.count('(')!=p.count(')'):print('PARANTEZ',u,p[:50]);ER+=1
        if not re.search('['+FRS+']',p) and (h:=harekesiz(p.split('‖')[-1].replace('ـ',''))):print('HAREKESİZ',u,h[:12]);ER+=1   # lg: âyeti mushaf yazısıyla basılır
def isk(s):
    s=re.sub('[ىی]ٰ(?=[ء-ي])','',s)   # mushafta kelime ortası ىٰ = elif
    s=re.sub('وٰ(?=[ةهك])','',s);s=re.sub('رَ?ءَ?ا(?![ء-ي])','رى',s);s=re.sub('ؤ[ٌُ]ا?[\u06df]?(?= |$)','أ',s)   # الحيوٰة، رءا، نبؤا
    s=re.sub('[\u0610-\u061a\u064b-\u0655\u0657-\u066f\u0670\u06d6-\u06ed\u0640\u0656{}]','',s);return re.sub('[اأإآٱءى\u06cc\u0649]',lambda m:'ي' if m[0] in 'ى\u06cc' else '',s).replace('ؤ','و').replace('ئ','ي').replace(' ','').replace('يي','ي').replace('لل','ل')
def ayetbak(u,b):   # metinde ﴿…﴾ içindeki her söz, aynı öbekte [[A s:n]] ile gösterilen bir âyette bulunmalıdır
    global ER
    R=[r for l in b for r in re.findall(r'\[\[A (\d+:\d+)\]\]',l)]
    for l in b:
        if l[:3]=='p: ':
            for q in re.findall('﴿(.+?)﴾',l):
                if not any(isk(q) in isk(aye(r)) for r in R):print('ÂYET',u,q,R);ER+=1
BAB5=20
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
                if y[0] in NN:ek.append(None);NN[y[0]][0]+='; '+y[1]
                else:NN[y[0]]=[y[1],y[2]];ek.append(y[0])
            return f'[[{y[0]}]]'
        L.append(re.sub(r'\[\[(.+?)\]\]',ic,l));L+=[('N',q,NN[q]) for q in ek if q]
    L=[l if isinstance(l,str) else f'N {l[1]} | {l[2][0]} | {l[2][1]}' for l in L]
    for l in L:
        if l[:4]=='bs: ':B.append([l])
        elif re.match('(oz|al|s): ',l):son.append(l)
        elif B:B[-1].append(l)
        else:bas.append(l)
    denetle(int(u),[x for b in B for l in b for x in ([l[3:]] if l[:3] in('p: ','b: ') else parca(l))])
    cik=[]
    for b in B:   # öbekte önce metin ve tercüme, sonra izah: önce bütün p:, sonra bütün t: (ikinciden itibaren ¶); ekranda çift çift basılır
        if re.search(r'k(?:.*)p',''.join(l[0] for l in b if l[:3] in('p: ','t: ','k: '))):print('İZAHTAN SONRA METİN (yeni bs: aç)',u,b[0]);ER+=1
        P=[l for l in b if l[:3]=='p: '];TT=[l[3:].lstrip('¶ ') for l in b if l[:3]=='t: ']
        b[:]=[l for l in b if l[:4]=='bs: ']+P+[('t: ¶' if n else 't: ')+q for n,q in enumerate(TT)]+[l for l in b if l[:3] not in('p: ','t: ') and l[:4]!='bs: ']
    for b in B:
        ayetbak(u,b);b[:]=[re.sub('﴿([^{}]+?)﴾',r'﴿{\1}﴾',l) if l[:3]=='p: ' else l for l in b]
        N={}
        for l in b:
            if l[:2]=='N ':
                x=[y.strip() for y in l[2:].split('|')]
                if len(x)<2:sys.exit(f'{u}: {l}')
                N[x[0]]=(x[1],x[2] if len(x)>2 else '')
        b=[l for l in b if l[:2]!='N ']
        for l in b:
            if not re.match(r'(bs|b|p|t|k|mh|ms|kd|dk|or|hd|tb|lg|sn): |\|',l):sys.exit(f'{u} satır: {l[:80]}')
            pass   # izahta her paragraf atıf taşımaz: ibareyi açan söz el-Mihrâb'ındır, başkasının görüşü mutlaka dipnotludur
        sira=[l for z in('k: ','mh: ','ms: ','kd: ','dk: ') for l in b if l.startswith(z)];b=[l for l in b if not re.match('(k|mh|ms|kd|dk): ',l)];i=max(j for j,l in enumerate(b) if l[:3]=='t: ' or l[:4] in('lg: ','sn: '))+1;b=b[:i]+sira+b[i:];m={}
        def gg(x):
            if x[1] not in N:print('NOTU YOK',u,b[0][:40],x[1]);N[x[1]]=('?','')
            m.setdefault(x[1],len(m)+1);return '[^%d]'%m[x[1]]
        b=[l for l in b if l!='bs: ·']
        yz_=''.join(l for l in b if l[:2]=='p:');tz=''.join(l for l in b if l[:2]=='t:')
        if not any(l[:3] in('k: ','kd:') for l in b) :print('ŞERHSİZ ÖBEK',u,tz[:60]);ER+=1
        PP=[l for l in b if l[:3]=='p: '];TT=[l for l in b if l[:3]=='t: ']
        if len(PP)!=len(TT) and not(not PP and len(TT)==1 and any(l[:3]=='b: ' for l in b)):print('ÇİFT SAYISI',u,b[0][:50],len(PP),len(TT));ER+=1
        if PP and any(l[:3]=='b: ' for l in b):print('BEYİT AYRI ÖBEKTE OLUR',u,b[0][:50]);ER+=1   # PDF beyti nesrin üstüne basar
        if any(l[:4]=='t: ¶' for l in b):b=[l for l in b if l[:4]=='bs: ']+[l for l in b if l[:3]=='p: ']+[l for l in b if l[:4]!='bs: ' and l[:3]!='p: ']   # ¶: uzun öbek; her p: kendi t: parçasıyla yan yana basılır
        par=[re.sub(r'\[\[(.+?)\]\]',gg,l) for l in b]
        if set(N)-set(m):print(u,'kullanılmayan not:',set(N)-set(m));ER+=1
        dip+=len(m);cik+=par+[f'ky: {SRA[int(k[2:].split(":")[0])]} {k[2:].replace(":","/")} | ﴿{aye(k[2:])}﴾ “{re.sub("[“”]","’",MEAL.get(k[2:],"?").replace("“","‘"))}”' if k[:2]=='A ' else f'ky: {ky(k,N[k][1],u)} | {N[k][0]}' for k in m]
    S=[len([l for l in son if l.startswith(z)]) for z in('oz: ','al: ','s: ')]
    KN=len({b[0] for b in B if b[0]!='bs: ·'})
    # komut §10–11: soru ve temrin yok; özet 3–6 madde, 5. bâbda (BAB5'ten itibaren) özet yok
    if (S!=[0,0,0] if int(u)>=BAB5 else not(3<=S[0]<=6 and S[1:]==[0,0])):print('SAYI',u,S,'konu',KN);ER+=1
    if y:=[l[:40] for l in L if re.match('(or|hd|al|s): ',l)]:print('BU KİTAPTA YOK',u,y);ER+=1
    T.setdefault((int(u)-1)//AY.get('basi',20),[]).extend(bas+cik+son+[''])
mk=[l.rstrip('\n') for l in open(KL+'00.txt',encoding='utf8') if l.strip()];T[0]=mk+T[0];assert max(T)<10,'basi değerini büyüt: en çok 10 dosya'
for q in sorted(KUL):
    if KAY[q][0] not in {l.strip('| ').split(' ')[0] for l in mk if l[0]=='|'}:print('MUKADDİMEDE RUMUZ YOK',q);ER+=1
for g,x in T.items():open(f'tools/medreseler/serh/{K}{g}.txt','w',encoding='utf8').write(f"# {AY['ad']} — {g+1}. kısım. kaynak/{K}-unite'den fevzkebir-kur.py ile derlenir, elle değiştirilmez\n"+'\n'.join(x).rstrip('\n')+'\n')
print(len(F),'ünite',dip,'dipnot · hata',ER)
