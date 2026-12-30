"""Ünite yazmaya hazırlık: KAY=… HD=<harekeli hadis json klasörü> python3 tarikat-hazir.py <çıktı klasörü> [ilk son]
Her ünitenin metnini en çok 60 kelimelik parçalara böler; harekeyi şahitli yerden alır: âyet mushaftan (data/kk), geri kalanı harekeli hadis ve kitap
metinlerinde aynı komşularla geçen kelimeden. Şahidi olmayan kelime ⟦ ⟧ içinde gösterilir, elle yazılır (tarikat-ac.py). Âyetin yeri ve hadisin depodaki numarası aranır."""
import json,re,os,sys,glob,pickle
from collections import defaultdict,Counter
OUT=sys.argv[1]+'/';D=os.path.dirname(os.path.abspath(__file__))+'/';R=os.path.abspath(D+'../../..')+'/';HD=os.environ['HD']+'/'
HAR='\u064b-\u0652\u0670';sil=lambda t:re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed]','',t)
def nk(w):return re.sub('[أإآٱ]','ا',sil(w)).replace('ى','ي')
def harekesiz(w):
    L=re.findall(f'([\u0621-\u064a\u0671])([{HAR}]*)',w)
    for n,(c,h) in enumerate(L):
        if h or c in 'اآٱى':continue
        on=L[n-1] if n else ('','')
        if c=='و' and '\u064f' in on[1] or c=='ي' and '\u0650' in on[1]:continue
        if c=='و' and n==len(L)-1 and ('\u064d' in on[1] or '\u0650' in on[1] and on[0]=='ر'):continue
        if c=='ل' and n and n+1<len(L) and '\u0651' in L[n+1][1] and (re.fullmatch('[وف]?لل',''.join(q[0] for q in L[:n+1])) or on[0] in 'اٱ' or L[n+1][0]=='ل'):continue
        if c=='ل' and n+1<len(L) and L[n+1][0]=='ل' and '\u0651' in L[n+1][1]:continue
        return True
    return False
def duz(w):   # hareke sırası ve yazım birliği
    w=re.sub('([\u064b-\u0650])\u0651','\u0651\\1',w);w=re.sub('ا\u064b','\u064bا',w);w=re.sub('\u0640','',w)
    w=re.sub('ل\u0651\u064eه','ل\u0651\u0670ه',w) if sil(w) in('الله','لله','والله','بالله','فالله','تالله') else w
    w=re.sub('(?<=.)ا[\u064e\u0652]','ا',w);w=re.sub('(?<=\u064f)و\u0652','و',w);w=re.sub('(?<=\u0650)ي\u0652','ي',w);w=re.sub('ى(?=[\u064b-\u0652]*[\u0621-\u064a])|(?<=\u0650)ى(?=[\u064b-\u0652])|(?<=\u0652)ى(?=[\u064b-\u0652])|ى(?=\u0651)','ي',w);w=re.sub('ى[\u064e\u0652\u0670]','ى',w)
    return w
def met(): # harekeli metinler
    for f in glob.glob(HD+'*.json'):
        for x in json.load(open(f,encoding='utf8'))['hadiths']:yield x['text']
    for f in glob.glob(R+'data/hadis/ahmed/*.json'):
        for x in json.load(open(f,encoding='utf8')):yield x[1]
    for f in glob.glob(R+'data/medreseler/metin/*.json'):
        t=open(f,encoding='utf8').read()
        if 'tarikat' in f or len(re.findall('[\u064b-\u0652]',t))<.7*len(re.findall('[\u0621-\u064a]',t)):continue
        def yur(o):
            if isinstance(o,str):yield o
            elif isinstance(o,list):
                for q in o:yield from yur(q)
            elif isinstance(o,dict):
                for q in o.values():yield from yur(q)
        yield from yur(json.loads(t))
    for f in glob.glob(D+'tarikat-unite/[0-9]*.txt'):   # kendi yazdığımız harekeli metin (üç kere sayılır)
        for l in open(f,encoding='utf8'):
            if l[:3]=='p: ':
                for _ in range(3):yield l[3:]
def hemze(w,v):   # metindeki hemze ve ى yazımı aynen kalır; aday aykırıysa reddedilir
    L=re.findall(f'([\u0621-\u064a\u0671])([{HAR}]*)',v);H=list(sil(w))
    if len(L)!=len(H):return None
    r=''
    for n,((c,h),k) in enumerate(zip(L,H)):
        if c!=k:
            if k in 'أإآ':return None
            if c in 'أإآ' and k=='ا' and n:return None
        r+=(k if k!='ا' or c not in 'أإآ' else c)+h
    return r
def vasl(V,W):   # sükûnlu harf vasıl elifinden önce harekelenir
    for i in range(len(V)-1):
        a,b=V[i],V[i+1] or W[i+1]
        if a and a.endswith('\u0652') and re.match('ا(?![\u064b-\u0650])',b) and sil(a)[-1] not in 'اي' :
            s=sil(a);V[i]=a[:-1]+('\u064f' if re.search('(هم|كم|تم)$',s) or s[-1]=='و' else '\u064e' if s in('من','ومن','فمن') and re.match('\u064e?$','') is not None and a.startswith(('مِ','وَمِ','فَمِ')) and re.match('ال',sil(b)) else '\u0650')
UN=[(int(m[1]),m[2],m[3]) for m in re.finditer(r'(?m)^# (\d+)\. (.*)\n(.*)$',open(D+'tarikat.txt',encoding='utf8').read())]
KEL=re.compile('[\u0621-\u0652\u0670\u0671]+')
def sozluk():
    G1=set();G2=set();G3=set()
    for _,_,t in UN:
        w=[nk(x) for x in KEL.findall(t)]
        G1|=set(w);G2|=set(zip(w,w[1:]));G3|=set(zip(w,w[1:],w[2:]))
    U=defaultdict(Counter);S=defaultdict(Counter);P=defaultdict(Counter);T=defaultdict(Counter)
    for t in met():
        W=[duz(x) for x in KEL.findall(t)];w=[nk(x) for x in W];n=len(w)
        for i in range(n):
            a=w[i]
            if a not in G1 or harekesiz(W[i]) or re.search('لا\u064e?\u0651|^[وفبك]?[\u064e\u0650]?ا[\u064e\u064f\u0650]',W[i]) or re.match('[وف]?[\u064e]?(ان|الى|الا|اذا|او|ام|انما|انه)$',re.sub('[\u064b-\u0652]','',W[i])) and 'أ' not in W[i] and 'إ' not in W[i]:continue
            U[a][W[i]]+=1
            if i and (w[i-1],a) in G2:S[w[i-1],a][W[i]]+=1
            if i+1<n and (a,w[i+1]) in G2:P[a,w[i+1]][W[i]]+=1
            if 0<i<n-1 and (w[i-1],a,w[i+1]) in G3:T[w[i-1],a,w[i+1]][W[i]]+=1
    return U,S,P,T
ONB='/tmp/tarikat-sozluk.pkl'
if not os.path.exists(ONB):pickle.dump(sozluk(),open(ONB,'wb'))
U,S,P,T=pickle.load(open(ONB,'rb'))
# Halep dizgisindeki kısmî hareke: aday buna aykırı olamaz
YK=json.load(open(os.environ['KAY']+'/hlp.json',encoding='utf8'));YARI=defaultdict(list)
YL=[x for p in sorted(map(int,YK)) if 12<=p<=428 for x in KEL.findall(YK[str(p)]['m'])];YN=[nk(x) for x in YL]
import difflib
def yarihar():   # bütün metnin kelimeleri ↔ dizgi kelimeleri
    a=[(u,i) for u,_,t in UN for i,_ in enumerate(KEL.findall(t))];aw=[nk(x) for _,_,t in UN for x in KEL.findall(t)];r={};j=0
    for i,w in enumerate(aw):
        for k in range(j,min(j+400,len(YN))):
            if YN[k]==w and (k==j or aw[i+1:i+3]==YN[k+1:k+3]):r[a[i]]=YL[k];j=k+1;break
    return r
YH=yarihar()
def uyar(aday,yari):
    if not yari:return True
    A=re.findall(f'([\u0621-\u064a\u0671])([{HAR}]*)',aday);B=re.findall(f'([\u0621-\u064a\u0671])([{HAR}]*)',yari)
    if len(A)!=len(B):return True
    for n,((c,h),(d,k)) in enumerate(zip(A,B)):
        if n==0 and '\u0651' in k:continue
        if '\u0651' in k and '\u0651' not in h and n:return False
        k2=k.replace('\u0651','')
        if k2 and k2[0] in '\u064b\u064c\u064d\u064e\u064f\u0650' and h.replace('\u0651','')[:1] not in(k2[0],'\u0670') and c not in 'اى':return False
    return True
SB={w[0]:w[1] for w in (x.split('=') for x in 'وإلا=وَإِلَّا;إلا=إِلَّا;إلى=إِلَى;على=عَلَى;وعلى=وَعَلَى;أو=أَوْ;إذا=إِذَا;وإذا=وَإِذَا;هو=هُوَ;وهو=وَهُوَ;فهو=فَهُوَ;هي=هِيَ;وهي=وَهِيَ;فهي=فَهِيَ;قال=قَالَ;وقال=وَقَالَ;فقال=فَقَالَ;تعالى=تَعَالَى;إنما=إِنَّمَا;وإنما=وَإِنَّمَا;ثم=ثُمَّ;كما=كَمَا;هذا=هٰذَا;وهذا=وَهٰذَا;فهذا=فَهٰذَا;هذه=هٰذِهِ;وهذه=وَهٰذِهِ;ذلك=ذٰلِكَ;وذلك=وَذٰلِكَ;كذلك=كَذٰلِكَ;فلا=فَلَا;ولا=وَلَا;لا=لَا;ما=مَا;وما=وَمَا;في=فِي;وفي=وَفِي;بل=بَلْ;حتى=حَتَّى;كان=كَانَ;وكان=وَكَانَ;فيه=فِيهِ;وفيه=وَفِيهِ;فيها=فِيهَا;عنه=عَنْهُ;به=بِهِ;له=لَهُ;عليه=عَلَيْهِ;إليه=إِلَيْهِ;لأنه=لِأَنَّهُ;فإنه=فَإِنَّهُ;الذي=الَّذِي;التي=الَّتِي;الذين=الَّذِينَ;والله=وَاللّٰهُ;عند=عِنْدَ;وعند=وَعِنْدَ;بعد=بَعْدَ;فإن=فَإِنْ?;وضده=وَضِدُّهُ;أيضا=أَيْضًا;مثل=?'.split(';')) if '?' not in w[1]}
def sec(w,i,yari,ham=None):
    if ham and sil(ham[i]) in SB and w[i]!='عند' and w[i]!='بعد':return SB[sil(ham[i])]
    if w[i]=='بن' and i>1 and w[i-2]=='عن':return 'بْنِ'
    a=w[i];o=w[i-1] if i else None;s=w[i+1] if i+1<len(w) else None
    def en(C,esik,az):
        C=Counter({k:v for k,v in C.items() if uyar(k,yari)});n=sum(C.values())
        if n>=az:
            k,v=C.most_common(1)[0]
            if v>=esik*n:return k
    if len(sil(a))<2:return None
    if a=='عن':return 'عَنِ' if s and re.match('ال|ابن',s) else 'عَنْ'
    r=(en(T[o,a,s],.9,2) if (o,a,s) in T else None) or (en(T[o,a,s],1,1) if (o,a,s) in T and U[a] and U[a][T[o,a,s].most_common(1)[0][0]]>.4*sum(U[a].values()) else None)
    if r:return r
    u=en(U[a],.985,4) if a in U else None
    if u:return u
    x=en(S[o,a],.93,3) if (o,a) in S else None;y=en(P[a,s],.93,3) if (a,s) in P else None
    if x and x==y:return x
    x=en(S[o,a],.97,8) if (o,a) in S else None;y=en(P[a,s],.97,8) if (a,s) in P else None
    if x and y and x!=y:return None
    return x or y
# mushaf
KW=[];KS=''
isk=lambda s:re.sub('[اٱأإآءىي\u06cc]','',sil(re.sub('[\u06e5\u06e6]','',s))).replace('ؤ','').replace('ئ','').replace('و','')
IDX=[]
for s in range(1,115):
    for ai,a in enumerate(json.load(open(R+f'data/kk/{s}.json',encoding='utf8'))['a']):
        for w in a['w']:
            z=isk(w[0]);IDX+= [len(KW)]*len(z);KS+=z;KW.append((s,ai+1,w[0]))
def ayet(t):
    h=isk(''.join(KEL.findall(t)))
    if len(h)<4:return None
    y=[m.start() for m in re.finditer(re.escape(h),KS)];y=[p for p in y if p==0 or IDX[p]!=IDX[p-1]]
    if not y:return None
    p=y[0];return KW[IDX[p]:IDX[p+len(h)-1]+1],len(y)
def aktar(k,m):   # k: yazılı kelime (harekesiz), m: mushaf kelimesi
    m=re.sub('[\u06d6-\u06ed]','',m);A=re.findall('([\u0621-\u064a\u0671])([\u064b-\u0655\u0670]*)',m);r='';i=0
    K=list(sil(k));hz='ءأإؤئ'
    for n,c in enumerate(K):
        if i<len(A):
            d,h=A[i];h=h.replace('\u0653','')
            if n==0 and len(h) and '\u0651' in h:h=h.replace('\u0651','')
            if '\u0654' in h or '\u0655' in h:h=h.replace('\u0654','').replace('\u0655','')
            if c=='آ' and d in hz and i+1<len(A) and A[i+1][0] in 'اٱ':r+='آ';i+=2;continue
            if c=='آ' and d in hz and '\u0670' in h:r+='آ';i+=1;continue
            es=c==d or (c in hz and d in hz+'اٱويى') or (c=='ا' and d in 'ٱ') or (c in 'يى' and d in 'يى') or (c=='ا' and d in 'وى' and '\u0670' in h)
            if es:
                if c=='ا' and d in 'وىٱ':h=''
                if '\u0670' in h and n+1<len(K) and K[n+1] in 'اى':h=h.replace('\u0670','')
                r+=c+h;i+=1;continue
        if c=='ا' and r:continue_=True;r=r.replace('\u0670','') if r.endswith('\u0670') else r;r+='ا';continue
        return None
    if i<len(A):return None
    r=re.sub('(?<![\u064e])\u0670','\u064e\u0670',r);r=duz(r)
    L=re.findall(f'([\u0621-\u064a\u0671])([{HAR}]*)',r);z=''
    for n,(c,h) in enumerate(L):z+=c+(h or ('\u0652' if harekesiz(''.join(a+b for a,b in L[:n])+c) and not(c=='ل' and n+1<len(L) and '\u0651' in L[n+1][1]) else ''))
    return z if nk(z)==nk(k) and not harekesiz(z) else None
RM={'خ':'bukhari','م':'muslim','د':'abudawud','ت':'tirmidhi','س':'nasai','مج':'ibnmajah','ه':'ibnmajah','حك':'mustedrek','طك':'taberanikebir','طب':'taberanikebir','طص':'taberanisagir','حد':'ahmed','هق':'beyhaki','ط':'malik','قط':'darekutni','خز':'ibnhuzeyme'}
AD={'bukhari':'Buhârî','muslim':'Müslim','abudawud':'Ebû Dâvûd','tirmidhi':'Tirmizî','nasai':'Nesâî','ibnmajah':'İbn Mâce','malik':'Muvatta','ahmed':'Ahmed','darimi':'Dârimî','beyhaki':'Beyhakî','darekutni':'Dârekutnî','mustedrek':'Hâkim','taberanikebir':'Taberânî, Kebîr','taberanisagir':'Taberânî, Sagîr','ibnhuzeyme':'İbn Huzeyme','ibnebiseybe':'İbn Ebî Şeybe','aladab_almufrad':'Edebü’l-müfred','ibnmubarek':'İbnü’l-Mübârek','saidmansur':'Saîd b. Mansûr','shamail_muhammadiyah':'Şemâil','ibnrahuye':'İbn Râhûye','humeydi':'Humeydî','safii':'Şâfiî'}
def hn(t):t=nk(t).replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return t
def kur():
    IX=defaultdict(list);NO=[]
    for b in AD:
        for x in json.load(open(R+f'data/hadis/ara/{b}.json',encoding='utf8')):
            w=x[1].split();i=len(NO);NO.append((b,x[0][-1] if isinstance(x[0],list) else x[0],len(w)))
            for g in set(zip(w,w[1:],w[2:])):
                if g in GER:IX[g].append(i)
    return IX,NO
VH={}
def voc(b,num):   # hadisin harekeli metni
    if b not in VH:
        VH[b]={}
        if os.path.exists(HD+b+'.json'):
            for x in json.load(open(HD+b+'.json',encoding='utf8'))['hadiths']:VH[b][str(x.get('hadithnumber'))]=x['text']
        elif b=='ahmed':
            for f in glob.glob(R+'data/hadis/ahmed/*.json'):
                for x in json.load(open(f,encoding='utf8')):VH[b][str(x[0])]=x[1]
    return VH[b].get(str(num),'')
def parcala(t):
    c=re.split(r'(?<=[.؟!:»}])\s+(?=\S)|\s+(?=\((?:خ|م|د|ت|س|ط|حك|حب|هق|طك|طب|طص|طط|حد|ز|صف|دنيا|سني|قطن|شيخ|يعلى|مج|بر|ديلم)\b)',t);P_=[];kes=lambda q:len(KEL.findall(q))
    D_=[]
    for q in c:
        while kes(q)>55:
            v=[m.end() for m in re.finditer(r'[،؛]\s|\} \{|\.\s',q)];v=[z for z in v if 15<=kes(q[:z])<=52];z=v[-1] if v else [m.end() for m in KEL.finditer(q)][44]
            D_.append(q[:z].strip());q=q[z:].strip()
        if q:D_.append(q)
    for q in D_:
        had=re.match(r'\((?:خ|م|د|ت|س|ط|حك|حب|هق|طك|طب|طص|طط|حد|ز|صف|دنيا|سني|قطن|شيخ|يعلى|مج|بر|ديلم)\b',q)
        if P_ and kes(P_[-1])+kes(q)<=55 and not(had and kes(P_[-1])>=12):P_[-1]+=' '+q
        else:P_.append(q)
    return P_
RUM=r'\((?:(?:خ|م|د|ت|س|ه|ط|قط|خز|حك|حب|هق|طك|طب|طص|طط|حد|ز|صف|دنيا|سني|قطن|شيخ|يعلى|مج|بر|صب|قش|هب|ك|نع|عد|غ|ر|ع|خط|دى|در|ص|ش|حا|عس|ن|زر|ديلم|وحك)[. ،]*)+\)'
a,b=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (1,len(UN))
GER=set()
for no,_,t in UN:
    if a<=no<=b:
        w=[hn(x) for x in KEL.findall(t)];GER|=set(zip(w,w[1:],w[2:]))
SAY={int(m[1]):m[2]+'-'+m[3] for m in re.finditer(r'(?m)^\| (\d+) \|.*\| (\d+)–(\d+) \|$',open(R+'tools/medreseler/serh/DEVAM-TARIKAT.md',encoding='utf8').read())}
IX,NO=kur();top=bos=0
for no,ad,t in UN:
    if not a<=no<=b:continue
    PR=parcala(t);sat=[f'# {no}. {ad}'];kay=[];g=0;W=[nk(x) for x in KEL.findall(t)];Y=KEL.findall(t)
    hz=[None]*len(W)
    for i in range(len(W)):hz[i]=sec(W,i,YH.get((no,i)),Y)
    yer={};KX=set();DF=set()
    for m in re.finditer(r'[{(]([^{}()]*)[})]',t):
        bz=len(KEL.findall(t[:m.start()]));k=KEL.findall(m[1])
        if m[0][0]=='(' and len(k)<3:continue
        r=ayet(m[1])
        if not r:sat.append('ÂYET YOK '+m[1][:60]);continue
        if len({(q[0],q[1]) for q in r[0]})>12:continue
        yer[bz+len(k)-1]=f'{r[0][0][0]}:{r[0][0][1]}'+(f'-{r[0][-1][1]}' if r[0][-1][1]!=r[0][0][1] else '')+('*' if r[1]>1 else '')
        KX|=set(range(bz,bz+len(k)))
        # kelime eşleme (mushafta يا أيها bitişik olabilir)
        Q=[q[2] for q in r[0]];j=0;kk=0
        while kk<len(k) and j<len(Q):
            v=aktar(k[kk],Q[j]);
            if v is None and kk+1<len(k):
                v2=aktar(k[kk]+k[kk+1],Q[j])
                if v2:
                    n=len(sil(k[kk]));c=0;z=0
                    while z<len(v2) and (c<n or not re.match('[\u0621-\u064a]',v2[z])):
                        c+=bool(re.match('[\u0621-\u064a]',v2[z]));z+=1
                    hz[bz+kk],hz[bz+kk+1]=v2[:z],v2[z:];kk+=2;j+=1;continue
            if v is None and j+1<len(Q):
                v2=aktar(k[kk],Q[j]+Q[j+1])
                if v2:hz[bz+kk]=v2;kk+=1;j+=2;continue
            hz[bz+kk]=v;kk+=1;j+=1
    for pn,p in enumerate(PR,1):
        n=len(KEL.findall(p));c=[g];kay.append([]);
        w=[hn(x) for x in KEL.findall(p)];C=Counter()
        for q in set(zip(w,w[1:],w[2:])):
            I=IX.get(q,[])
            if len(I)<400:
                for i in I:C[i]+=1
        nw=[nk(x) for x in KEL.findall(p)]
        for i,v in [q for q in C.most_common(60) if NO[q[0]][0] in('ahmed','bukhari','muslim','abudawud','tirmidhi','nasai','ibnmajah','malik')][:6]:
            if v<5:break
            V=[duz(x) for x in KEL.findall(voc(NO[i][0],NO[i][1]))]
            for A_,B_,L_ in difflib.SequenceMatcher(None,nw,[nk(x) for x in V],autojunk=False).get_matching_blocks():
                if L_>=3:
                    for z in range(L_):
                        if z==L_-1 and A_+L_<len(nw) and L_<5:continue
                        if not hz[g+A_+z] and not harekesiz(V[B_+z]) and uyar(V[B_+z],YH.get((no,g+A_+z))):hz[g+A_+z]=V[B_+z] if hemze(Y[g+A_+z],V[B_+z]) else None
        for i in range(g,g+n):
            if hz[i] and i not in KX:hz[i]=hemze(Y[i],hz[i])
        for i in range(g,g+n):   # sık edatların varsayılanı (çıktıda tam harekeyle görünür)
            if not hz[i] and i not in KX and i+1<len(Y):
                x=sil(Y[i]);s=sil(Y[i+1]);fl=bool(re.match('[يتن]',s)) and not s.startswith(('تعالى','نفس','نبي','توب','تقو','تكب','يوم','يد')) or s in('كان','كانت','لم')
                z={'من':'مِنْ','ومن':'وَمِنْ','بين':'بَيْنَ','وبين':'وَبَيْنَ','بعد':'بَعْدَ','وبعد':'وَبَعْدَ','عند':'عِنْدَ','ولو':'وَلَوْ','وأما':'وَأَمَّا','وإما':'وَإِمَّا','إما':'إِمَّا','أي':'أَيْ','لأن':'لِأَنَّ','وإلا':'وَإِلَّا','أيها':'أَيُّهَا','أنه':'أَنَّهُ','وأنه':'وَأَنَّهُ','إنه':'إِنَّهُ','وإنه':'وَإِنَّهُ','أقول':'أَقُولُ','وقوله':'وَقَوْلُهُ','غير':None,'لم':'لَمْ','قد':'قَدْ','وقد':'وَقَدْ','أنت':'أَنْتَ'}.get(x) or ({'أن':'أَنْ','وأن':'وَأَنْ','إن':'إِنْ','وإن':'وَإِنْ','فإن':'فَإِنْ','بأن':'بِأَنْ'} if fl else {'أن':'أَنَّ','وأن':'وَأَنَّ','إن':'إِنَّ','وإن':'وَإِنَّ','فإن':'فَإِنَّ','بأن':'بِأَنَّ'}).get(x)
                if z and uyar(z,YH.get((no,i))):hz[i]=z;DF.add(i)
        hp=hz[g:g+n];vasl(hp,Y[g:g+n]);hz[g:g+n]=hp
        def son(w,v,i):   # gösterilen kelimeye son hareke (i'rab gözle denetlenir)
            if v and i in DF:return v
            if not v or i in KX or sil(w) in SB or len(sil(w))<3:return w
            L=re.findall(f'([\u0621-\u064a\u0671])([{HAR}]*)',v);k=1
            if m_:=re.search('(هما|هم|ها|كم|نا|ه|ك|ا)$',sil(w)):
                if len(L)>len(m_[1])+1:k=len(m_[1])+1
            return ''.join(c+(h if len(L)-n_==k else '') for n_,(c,h) in enumerate(L))
        def ic(m):
            i=c[0];c[0]+=1;w=m[0];v=hz[i];v=w if any(x<=m.start()<y_ for x,y_ in RZ) else v;hz[i]=v;y=f' [{yer[i]}]' if i in yer else '';kay[-1].append([w,v])
            return (son(w,v,i) if v else f'⟦{w}⟧')+y
        RZ=[m.span() for m in re.finditer(RUM,p)];s=KEL.sub(ic,p)
        rm=[RM[x] for m in re.findall(r'\(([^()]{1,25})\)',p) for x in re.findall('[\u0621-\u064a]+',m) if x in RM];hd=[];gor=set()
        for i,v in C.most_common(60):
            bk,num,ln=NO[i]
            if (v>=max(4,.35*min(n,ln)) or bk in rm and v>=5) and bk not in gor and (bk in rm or len(gor-set(rm))<2):gor.add(bk);hd.append(f'{AD[bk]} {num} ({v})')
        sat.append(f'@{pn} ({n}) {s}'+('\n   = '+'; '.join(hd) if hd else ''));g+=n
        kay[-1]={'t':p,'w':kay[-1]}
        top+=n;bos+=sum(1 for q in kay[-1]['w'] if not q[1])
    sy=[int(z) for z in SAY[no].split('-')]
    for z in range(sy[0],sy[1]+1):
        if YK[str(z)]['d'].strip():sat.append(f'[dip {z}] '+re.sub(r'\s+',' ',re.sub(r'\(\d+\) سورة [^().]*\.','',sil(YK[str(z)]['d'])))[:1400])
    json.dump(kay,open(OUT+f'{no}.json','w',encoding='utf8'),ensure_ascii=False);open(OUT+f'{no}.txt','w',encoding='utf8').write('\n'.join(sat)+'\n')
print('kelime',top,'şahitsiz',bos)
