"""es-Süllemü’l-münevrak ünitelerini derler (depo kökünden; sullem-kur.py'den uyarlandı): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/sullem-kur.py
kaynak/sullem.txt (numaralı, harekeli nazım: `no | sadr | acz`), kaynak/sullem-unite/00.txt (mukaddime mk:/mt:), NN.txt (üniteler), kaynak.json → serh/sullem0..9.txt. Serh dosyaları elle değiştirilmez.
Ünitede beyit elle yazılmaz: `b: 9-10` o beyitleri sullem.txt'den alır. Ünitenin her beyti sırasıyla ve bir kere geçmelidir; eksik, fazla veya harekesiz beyitte hata verir. Öbek başına tek `t:`.
Dipnot satır içinde: [[ser 7|ne alındı|sayfadaki Arapça ibare]]; aynı öbekte ikinci defa [[ser 7]]. İbare sayfada yoksa hata verir. Çok ciltli: [[arus 2/36|…|…]].
Âyet dipnotu [[A 2:18]]: tamamı data/kk'dan, meâli sullem-meal.txt'den gelir. İzahtaki ﴿…﴾ sözü, öbekte [[A s:n]] ile gösterilen bir âyette bulunmalıdır. Hadis: [[buh 3382|…|…]], [[msl 1171|…|…]] (sayı, hadis numarasıdır).
Şerh: `sm:` nâzımın kendi şerhinden harekeli Arapça paragraf, hemen altında `st:` tam tercümesi. Harekesi atılınca kaynak/sullem-serhmetni.txt'deki ünitenin kelimesi kelimesine aynısı olmalıdır. Yalnız şerhten ibaret öbekte (mukaddime, fâide) b: ve t: bulunmaz.
İzah içinde şiir şahidi: {sadr ~ acz}. oz: 3–6 özet maddesi. Soru, temrin, ezber, kelime listesi yoktur."""
import sys,re,glob,importlib.util,os,json
K='sullem';KL=f'tools/medreseler/kaynak/{K}-unite/';AY=json.load(open(KL+'kaynak.json',encoding='utf8'))
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/sullem-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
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
# Metin kuralı: p: ve b: satırları harekeli yazılır; harekesi atılınca kaynak/sullem.txt'deki ünitenin aynısı olmalı
import difflib
BYT={};UB={}
for l in open(f'tools/medreseler/kaynak/{K}.txt',encoding='utf8'):
    if m:=re.match(r'# (\d+)\.',l):un=int(m[1]);UB[un]=[]
    elif l.strip():
        n,a,b=[x.strip() for x in l.split('|')];assert int(n) not in BYT,n;BYT[int(n)]=(a,b);UB[un].append(int(n))
if o:=os.environ.get('ORNEK'):   # örnek safhası: ORNEK=12:82-89 → o ünitenin yalnız bu beyitleri aranır
    a,b,c=map(int,re.split('[:-]',o));UB[a]=list(range(b,c+1))
SMT={}
for l in open(f'tools/medreseler/kaynak/{K}-serhmetni.txt',encoding='utf8'):   # şerhin esas metni (harekesiz), ünite ünite
    if m:=re.match(r'# (\d+)\.',l):sn_=int(m[1]);SMT[sn_]=[]
    elif l.strip() and l[0]!='#':SMT[sn_].append(l.strip())
FRS='پچژگکی';MEAL={};AYE={}
for l in open('tools/medreseler/kaynak/sullem-meal.txt',encoding='utf8'):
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
def denetle(u,N):
    global ER
    if N!=UB[u]:print('EKSİK/FAZLA/SIRASIZ BEYİT',u,'eksik',sorted(set(UB[u])-set(N)),'fazla',sorted(set(N)-set(UB[u])),'tekrar',sorted({n for n in N if N.count(n)>1}));ER+=1
    for n in N:
        if h:=harekesiz(' '.join(BYT.get(n,('','')))):print('HAREKESİZ',u,n,h);ER+=1
def serhmetni(u,S):   # şerhte eksik, fazla veya harekesiz kelime kalmasın
    global ER
    gz=lambda t:[y for x in re.split('(﴿.*?﴾)',t) for y in (['﴿'+isk(x[1:-1])+'﴾'] if x[:1]=='﴿' else dizi(x))]   # âyet: mushaf imlâsı ile yazılışı bir sayılır
    P,Q=gz(' '.join(SMT.get(u,[]))),gz(' '.join(S))
    for o,i,j,a,c in difflib.SequenceMatcher(None,P,Q,autojunk=False).get_opcodes():
        if o!='equal':print('ŞERH METNİ FARKI',u,'kaynak:',' '.join(P[i:j]),'→ sende:',' '.join(Q[a:c]),'|',' '.join(Q[max(0,a-4):c+3]));ER+=1
    if h:=harekesiz(re.sub('﴿.*?﴾|ـ','',' '.join(S))):print('ŞERHTE HAREKESİZ',u,h);ER+=1
def ac(l):   # b: 9-10 → beyit satırları
    a,_,b=l[3:].strip().partition('-');return [int(x) for x in range(int(a),int(b or a)+1)]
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
    denetle(int(u),[n for b in B for l in b if l[:3]=='b: ' for n in ac(l)])
    serhmetni(int(u),[l[4:] for b in B for l in b if l[:4]=='sm: '])
    for b in B:b[:]=[y for l in b for y in ([f'b: {BYT[n][0]} | {BYT[n][1]} | {n}' for n in ac(l) if n in BYT] if l[:3]=='b: ' else [l])]
    cik=[]
    for b in B:   # öbekte önce metin ve tercüme, sonra izah: önce bütün p:, sonra bütün t: (ikinciden itibaren ¶); ekranda çift çift basılır
        if re.search(r'[tk].*b',''.join(l[0] for l in b if l[:3] in('b: ','t: ','k: '))):print('İZAHTAN SONRA METİN (yeni bs: aç)',u,b[0]);ER+=1
        z=[l[:2] for l in b if l[:4] in('sm: ','st: ')]
        if z!=['sm','st']*(len(z)//2):print('HER sm: ALTINDA BİR st: OLUR',u,b[0],z);ER+=1
        if z and not any(l[:3] in('b: ','t: ') for l in b):continue   # yalnız şerhten ibaret öbek
        if sum(l[:3]=='t: ' for l in b)!=1 or not any(l[:3]=='b: ' for l in b):print('ÖBEKTE BEYİT VE TEK TERCÜME OLUR',u,b[0]);ER+=1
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
    if y:=[l[:40] for l in L if re.match('(or|hd|al|s|p|lg|sn|w): ',l)]:print('BU KİTAPTA YOK',u,y);ER+=1
    T.setdefault((int(u)-1)//AY.get('basi',5),[]).extend(bas+cik+son+[''])
mk=[l.rstrip('\n') for l in open(KL+'00.txt',encoding='utf8') if l.strip()];T[0]=mk+T[0];assert max(T)<10,'basi değerini büyüt: en çok 10 dosya'
for q in sorted(KUL):
    if KAY[q][0] not in {l.strip('| ').split(' ')[0] for l in mk if l[0]=='|'}:print('MUKADDİMEDE RUMUZ YOK',q);ER+=1
for g,x in T.items():open(f'tools/medreseler/serh/{K}{g}.txt','w',encoding='utf8').write(f"# {AY['ad']} — {g+1}. kısım. kaynak/{K}-unite'den sullem-kur.py ile derlenir, elle değiştirilmez\n"+re.sub(r'\{([^{}~\n]+?)(?: ~)? ?\}',r'«\1»',re.sub(r'\(([أ-ي]) ([أ-ي])\)','(\\1\u00a0\\2)','\n'.join(x).rstrip('\n')))+'\n')   # (ج ب) satır sonunda bölünmez; tek mısra ve kısa ibare «…» içinde; {sadr ~ acz} beyit kalır
print(len(F),'ünite',dip,'dipnot · hata',ER)
