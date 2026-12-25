"""Celâleyn metnini beş nüshadan kurar → kaynak/celaleyn/metin.json  {"s:a":[["k"|"m", metin],…]}  (k: âyet lafzı, mushaf harekesiyle; m: müellifin sözü)
Esas: kaynak/celaleyn/esas-1/2.json (önceden data/medreseler/metin/celaleyn-1/2.json) (JK). Karşılaştırılan: ar.jalalayn (Tanzil), altafsir 1008 (cl3), Şâmile 12876 (cl2), Shia 2669 (cl4).
Esasın ayrıldığı yerde ötekilerin birleştiği okuyuş alınır; her değişiklik nusha-farklari.txt'ye yazılır. KAY=<openiti klasörü>"""
import json,re,os,sys,collections
from rapidfuzz.distance import Levenshtein as Lv
K=os.environ['KAY']+'/';D='tools/medreseler/kaynak/celaleyn/'
SAY=[len(json.load(open(f'data/q/quran-uthmani/{s}.json',encoding='utf-8-sig'))['a']) for s in range(1,115)]
HR='[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed]'
def nz(w):
    w=re.sub(HR,'',w);w=re.sub('[أإآٱاىءئؤ]',lambda m:{'ى':'ي','ئ':'','ؤ':'','ء':''}.get(m[0],''),w).replace('ة','ه').replace('ي','ي')
    return re.sub('[^\u0621-\u064a]','',w)
def ek(w):  # harf aynı, hemze/elif ayrı olanları ayırt etmeyen anahtar; boş kalırsa kendisi
    return nz(w) or re.sub('[^\u0621-\u064a]','',re.sub(HR,'',w)) or ''
def ton(t,ac,ka):
    """metin → [(kelime,q)]"""
    o=[];q=0
    for p in re.split(f'({re.escape(ac)}|{re.escape(ka)})',t):
        if p==ac:q=1;continue
        if p==ka:q=0;continue
        for w in p.split():
            if o and o[-1][1]==q and re.sub(HR,'',o[-1][0]) in('يا','ويا','فيا'):o[-1]=(o[-1][0]+' '+w,q)
            elif re.search('[\u0621-\u064a0-9]',w):o.append((w,q))
            elif o and re.fullmatch(r'[.،؛:؟!)\]»"]+',w):o[-1]=(o[-1][0]+w,o[-1][1])
    return o
def tz(t):t=re.sub(r'ms\d+','',t);return re.sub(r'\s+',' ',t.replace('\n~~',' '))
N={}
# Tanzil
T=[[] for _ in range(115)]
for s in range(1,115):
    for a in json.load(open(f'data/q/ar.jalalayn/{s}.json',encoding='utf-8-sig'))['a']:T[s]+=[(w,q,a['n']) for w,q in ton(a['t'],'«','»')]
N['tnz']=T
# altafsir
T=[[] for _ in range(115)];x=open(K+'cl3.txt',encoding='utf8').read().split('#META#Header#End#')[1]
for m in re.finditer(r'### \|\| \[(\d+)\.([\d\-, ]+)\]\n(.*?)(?=\n### |\Z)',x,re.S):
    r=re.findall(r'\d+',m[2]);T[int(m[1])]+=[(w,q,int(r[-1])) for w,q in ton(tz(re.sub(r'^#+ ','',m[3],flags=re.M)),'{','}')]
N['alt']=T
# esas + Şâmile + Shia: sûreye âyet bağlamadan, sûre sırasıyla
def dizi(t,ac,ka):return ton(tz(t),ac,ka)
es=[]
for f in('1','2'):
    d=json.load(open(f'tools/medreseler/kaynak/celaleyn/esas-{f}.json',encoding='utf8'))
    for k in d:es+=dizi(' '.join(re.sub(r'^[>=] ?|= \d+ سورة \S+( \S+)? <','',p) for p in d[k]),'{','}')
x=open(K+'cl2.txt',encoding='utf8').read().split('#META#Header#End#')[1];x=re.sub(r'# PageV\d+P\d+','',x);x=re.sub(r'^#+ ?(\|.*)?','',x,flags=re.M);shm=dizi(x,'{','}')
x=open(K+'cl4.txt',encoding='utf8').read().split('#META#Header#End#')[1];x=re.sub(r'PageV\d+P\d+','',x);x=re.sub(r'^#+ ?(\|.*)?','',x,flags=re.M);x=tz(x).replace('* (','{').replace(') *','}').replace('*',' ');x=re.sub(r'\(\d+\)','',x);sh=dizi(x,'{','}')
# pivot: altafsir+Tanzil'den âyet etiketli tek dizi (altafsir esas; sûre başlıkları yok)
piv=[(w,q,s,a) for s in range(1,115) for w,q,a in N['tnz'][s]]
def bagla(L):
    """L'nin her kelimesine (sûre,âyet)"""
    A=[ek(p[0]) for p in piv];B=[ek(w[0]) for w in L];R=[None]*len(L)
    # parça parça hizala (bellek için): çapalar = iki dizide tek geçen 5'liler
    def g(X):
        d=collections.defaultdict(list)
        for i in range(len(X)-4):d[tuple(X[i:i+5])].append(i)
        return {k:v[0] for k,v in d.items() if len(v)==1}
    ga,gb=g(A),g(B);cp=sorted((ga[k],gb[k]) for k in ga if k in gb)
    # artan alt dizi
    import bisect
    ten=[];ix=[];pr=[]
    for i,(a,b) in enumerate(cp):
        j=bisect.bisect_left(ten,b)
        if j==len(ten):ten.append(b);ix.append(i)
        else:ten[j]=b;ix[j]=i
        pr.append(ix[j-1] if j else -1)
    z=[];i=ix[-1]
    while i>=0:z.append(cp[i]);i=pr[i]
    z=z[::-1];pa=pb=0
    for a,b in z+[(len(A),len(B))]:
        if a<pa or b<pb:continue
        for op in Lv.opcodes(A[pa:a],B[pb:b]):
            if op.tag=='equal':
                for i in range(op.dest_end-op.dest_start):R[pb+op.dest_start+i]=pa+op.src_start+i
        if a<len(A):R[b]=a;pa,pb=a+1,b+1
    # eşleşmeyenler: önceki eşleşenin âyeti; kendisinden sonra gelene daha yakınsa (âyet lafzı ise) sonraki
    return R
U={}
for s in range(1,115):
    for a in json.load(open(f'data/q/quran-uthmani/{s}.json',encoding='utf-8-sig'))['a']:
        t=a['t'].lstrip('\ufeff')
        if a['n']==1 and s not in(1,9):
            t=' '.join(t.split(' ')[4:]) or t
        U[f'{s}:{a["n"]}']=t.strip()
def dag(L):
    yer=[];R=bagla(L);O=collections.defaultdict(list);son=[None]*len(L);l=None
    for i,r in enumerate(R):
        if r is not None:l=piv[r][2:]
        son[i]=l
    ile=[None]*len(L);l=None
    for i in range(len(L)-1,-1,-1):
        if R[i] is not None:l=piv[R[i]][2:]
        ile[i]=l
    for i,(w,q) in enumerate(L):
        a,b=son[i],ile[i];c=a or b
        if i and R[i] is None and a!=b and yer[i-1]==b and b:c=b
        elif q and b and (i==0 or yer[i-1]!=b):   # âyet lafzı sonraki âyetin başıysa oradan itibaren onundur
            y=(a[0],a[1]+1) if a and a[1]<SAY[a[0]-1] else (a[0]+1,1) if a else b
            j=i;z=''
            while j<len(L) and L[j][1] and len(z)<14:z+=nz(L[j][0]);j+=1
            h=nz(U.get(f'{y[0]}:{y[1]}','').replace(' ',''))
            if len(z)>=3 and h.startswith(z[:max(3,min(len(z),14))]) and yer and yer[-1]!=y and (R[i] is None or piv[R[i]][2:]!=a):c=y
        yer.append(c);O[c].append((w,q))
    return O
E_,S_,H_,AL=dag(es),dag(shm),dag(sh),dag([(w,q) for s in range(1,115) for w,q,a in N['alt'][s]])
TN=collections.defaultdict(list)
for s in range(1,115):
    for w,q,a in N['tnz'][s]:TN[(s,a)].append((w,q))
json.dump({ad:{f'{k[0]}:{k[1]}':v for k,v in X.items() if k} for ad,X in(('es',E_),('shm',S_),('shi',H_),('tnz',TN),('alt',AL))},open(os.environ.get('ARA','/tmp')+'/nushalar.json','w',encoding='utf8'),ensure_ascii=False)
for ad,X in(('es',E_),('shm',S_),('shi',H_),('tnz',TN),('alt',AL)):print(ad,len(X),sum(map(len,X.values())))
# ——— ikinci adım: oylama ———
X={'es':E_,'shm':S_,'shi':H_,'tnz':TN,'alt':AL};FARK=[];SON={};UYM=[]
ELLE={l.split(' | ')[0]:ton(l.split(' | ',1)[1].strip(),'{','}') for l in open(D+'metin-elle.txt',encoding='utf8') if l[0]!='#' and ' | ' in l} if os.path.exists(D+'metin-elle.txt') else {}
hk=lambda w:len(re.findall('[\u064b-\u0652\u0670]',w))
harf=lambda w:re.sub('[^\u0621-\u064a0-9]','',re.sub(HR,'',w))
def nokta(w):m=re.search(r'([.،؛:؟])[)"»\]]*$',w);return m[1] if m else ''
def coz(k):
    """bir âyetin kelimeleri"""
    es=[t for t in X['es'].get(k,[])];ot={}
    if not es:es=list(X['tnz'].get(k,[]));FARK.append(f'{k}\tesasta yok, Tanzil nüshasından alındı')
    A=[ek(w) for w,_ in es]
    # her nüsha için: es[i] karşılığı ve es[i]'den önce eklenen kelimeler
    kar={};on={}
    for ad in('shm','shi','tnz','alt'):
        L=X[ad].get(k)
        if not L:continue
        B=[ek(w) for w,_ in L];c=[None]*len(A);e=collections.defaultdict(list)
        for op in Lv.opcodes(A,B):
            i,I,j,J=op.src_start,op.src_end,op.dest_start,op.dest_end
            if op.tag in('equal','replace'):
                for z in range(I-i):c[i+z]=L[j+z]
            elif op.tag=='insert':e[i]+=L[j:J]
        kar[ad]=c;on[ad]=e
    baska=[a for a in('shi','tnz','alt') if a in kar];O=[]
    def kaba(i):
        ay=collections.Counter(tuple(ek(w) for w,_ in on[a].get(i,[])) for a in baska)
        z,n=(ay.most_common(1) or [((),0)])[0]
        if z and n>=2 and (n==3 or 'shi' not in kar or True):
            a=next(a for a in('tnz','alt','shi') if a in baska and tuple(ek(w) for w,_ in on[a].get(i,[]))==z)
            Q=on[a][i]
            if all(q for _,q in Q):return   # âyet lafzı mushaftan tamamlanır
            if len(Q)<40:FARK.append(f'{k}\t+ {" ".join(w for w,_ in Q)}\t[{n}/3]');O.extend(Q)
    for i,(w,q) in enumerate(es):
        kaba(i);yan=[(a,kar[a][i]) for a in kar]
        say=collections.Counter(ek(x[0]) if x else None for a,x in yan if a!='shm');z,n=(say.most_common(1) or [(A[i],0)])[0]
        smx=kar.get('shm');sm=ek(smx[i][0]) if smx and smx[i] else None
        if z!=A[i] and (n==3 or n==2 and sm!=A[i]):
            if z is None:FARK.append(f'{k}\t- {w}\t[{n}/3]');continue
            v=next(x for a,x in yan if a!='shm' and x and ek(x[0])==z)
            FARK.append(f'{k}\t{w} → {v[0]}\t[{n}/3]');w,q=v
        # aynı kelimenin en iyi yazılışı: hemzede çoğunluk, harekede en dolu olan
        ay=[x for a,x in yan if x and ek(x[0])==ek(w)]+[(w,q)]
        hr=collections.Counter(harf(x[0]) for x in ay if not x[1] or 1).most_common(1)[0][0]
        ic=[x[0] for x in ay if harf(x[0])==hr];w2=max(ic,key=hk)
        nk=next((nokta(kar[a][i][0]) for a in('tnz','alt','shi') if a in kar and kar[a][i] and nokta(kar[a][i][0])),'')
        w2=re.sub(r'[.،؛:؟»«"]+$','',w2);pr=re.search(r'[)\]]+$',w2)
        qs=[x[1] for x in ay];q=1 if sum(qs)*2>len(qs) else 0 if sum(qs)*2<len(qs) else q
        O.append((w2+nk,q))
    kaba(len(es));return O
def kume(t):   # harf kümeleri: (küme, sade harf)
    R=[]
    for c in t:
        if re.match('[\u0621-\u063a\u0641-\u064a\u0671]',c):R.append([c,nz(c)])
        elif c==' ':R.append([' ',''])
        elif R:R[-1][0]+=c
        else:R.append([c,''])
    return R
def mushaf(k,O):
    """âyet lafzı parçalarını mushaf metninden harekeli alır"""
    C=kume(U[k]);H=[i for i,c in enumerate(C) if c[1]];A=''.join(C[i][1] for i in H)
    P=[]  # parçalar
    for w,q in O:
        if P and P[-1][0]==q:P[-1][1].append(w)
        else:P.append([q,[w]])
    B='';sn=[]
    for q,W in P:
        if q:
            z=''.join(nz(w) for w in W);sn.append((len(B),len(B)+len(z)));B+=z
    # B→A eşle
    m={}
    for op in Lv.opcodes(B,A):
        if op.tag in('equal','replace'):
            for z in range(op.src_end-op.src_start):m[op.src_start+z]=op.dest_start+z
    kot=set()
    for pi,(x,y) in enumerate(sn):
        if y-x and sum(1 for z in range(x,y) if z in m and B[z]==A[m[z]])<(y-x)*.5:
            kot.add(pi)
            for z in range(x,y):m.pop(z,None)
    d=Lv.distance(A,''.join(B[x:y] for i,(x,y) in enumerate(sn) if i not in kot))
    if d>max(3,len(A)*.12):UYM.append(f'{k}\tuzaklık {d}/{len(A)}')
    elif d:UYM.append(f'{k}\t{d}')
    # her A harfi hangi parçaya: eşleşenler; eksik kalanlar önceki parçaya
    par=[None]*len(A)
    for pi,(x,y) in enumerate(sn):
        for z in range(x,y):
            if z in m:par[m[z]]=pi
    l=next((p for p in par if p is not None),0)
    for i in range(len(par)):
        if par[i] is None:par[i]=l
        l=max(l,par[i]);par[i]=l
    # kümelere yay: harfsiz kümeler (elif, hemze, boşluk): boşluktan sonraki elif sonrakine, kelime içindeki öncekine
    cp=[None]*len(C)
    for j,i in enumerate(H):cp[i]=par[j]
    for i in range(len(C)):
        if cp[i] is None:
            j=i
            while j<len(C) and cp[j] is None and C[j][0]!=' ':j+=1
            b=i
            while b>0 and C[b-1][0]!=' ':b-=1
            bas=all(not C[z][1] for z in range(b,i))   # kelime başı
            if C[i][0]==' ':cp[i]=-1
            elif bas and j<len(C) and C[j][0]!=' ':cp[i]=('s',j)
            else:cp[i]=cp[i-1] if i and cp[i-1] not in(None,-1) else l
    for i in range(len(C)):
        if isinstance(cp[i],tuple):cp[i]=cp[cp[i][1]]
    for i in range(1,len(C)):   # kelime içi bağlaç (وَ|إِذْ) dışında küme sonrası elif öncekine
        pass
    T=collections.defaultdict(str);onc=None
    for c,p in zip(C,cp):
        if p==-1:
            if onc is not None:T[onc]+=' '
            continue
        T[p]+=c[0];onc=p
    R=[];pi=0
    for q,W in P:
        if q:
            t=T.get(pi,'').strip();kt=pi in kot;pi+=1
            if kt:UYM.append(f'{k}\tALINTI {" ".join(W)}');R.append(['m','«'+' '.join(W)+'»'])
            elif t:R.append(['k',t])
            else:UYM.append(f'{k}\tBOŞ PARÇA {" ".join(W)}');R.append(['k',' '.join(W)])
        else:R.append(['m',' '.join(W)])
    return R
BAS_={}
for s in range(1,115):
    for a in range(1,SAY[s-1]+1):
        O=ELLE.get(f'{s}:{a}') or coz((s,a))
        # sûre başlığı: esas nüshada önceki sûrenin son âyetine yapışık
        SON[f'{s}:{a}']=mushaf(f'{s}:{a}',O) if any(q for _,q in O) or a>0 else []
for k in list(SON):
    Z=[]
    for p in SON[k]:
        if Z and Z[-1][0]==p[0]:Z[-1][1]+=' '+p[1]
        else:Z.append(p)
    SON[k]=Z
BSL={}
for s in range(1,115):
    k=f'{s}:{SAY[s-1]}';p=SON[k][-1]
    if s<114 and p[0]=='m':
        m=re.search(r'(?:^|\s)((?:\d+ سورة ?)?\[?(?:مكية|مدنية|مكيه|مدنيه|ومدنية|مختلف).*|بسم الله الرحمن الرحيم.*)$',p[1]) if 'بسم' in p[1] or 'مكية' in p[1] or 'مدنية' in p[1] else None
        if m:BSL[f'{s+1}']=m[1];p[1]=p[1][:m.start()].strip()
        if not p[1]:SON[k].pop()
p=SON['1:2'][0];BSL['1']=p[1];SON['1:2'].pop(0)
json.dump(BSL,open(os.environ.get('ARA','/tmp')+'/basliklar.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
# MUKADDİME (esasta yok; Berrâk, et-Ta‘lîk ve'l-îzâh s. 31'deki metin, Şâmile 288) ve hâtime
SON['0:1']=[['m','بسم الله الرحمن الرحيم. الحمد لله حمدًا موافيًا لنِعَمه مكافئًا لمزيده، والصلاة والسلام على سيدنا محمد وآله وصحبه وجنوده. هذا ما اشتدت إليه حاجة الراغبين في تكملة تفسير القرآن الكريم الذي ألَّفه الإمام المحقق جلال الدين محمد بن أحمد المحلي الشافعي رحمه الله، وتتميم ما فاته، وهو من أول سورة البقرة إلى آخر الإسراء، بتتمة على نمطه من ذكر ما يُفهَم به كلام الله تعالى، والاعتماد على أرجح الأقوال، وإعراب ما يُحتاج إليه، وتنبيه على القراءات المختلفة المشهورة، على وجه لطيف وتعبير وجيز، وترك التطويل بذكر أقوال غير مرضية وأعاريب محلها كتب العربية. والله أسأل النفع به في الدنيا وأحسن الجزاء عليه في العقبى بمنه وكرمه.']]
t=SON['17:111'][-1];i=t[1].index('قال مؤلفه');SON['0:2']=[['m',t[1][i:]]];t[1]=t[1][:i].strip()
SON['8:1'].insert(0,['m',BSL['8'].replace('بسم الله الرحمن الرحيم ','')])
D2=os.environ.get('CIK',D)
json.dump(SON,open(D2+'metin.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
open(D2+'nusha-farklari.txt','w',encoding='utf8').write('# Esas nüshadan (metin/celaleyn-1,2.json) ayrılınan yerler: sûre:âyet, değişiklik, [değişikliği destekleyen nüsha/3]\n'+'\n'.join(f if not f.startswith('(') else re.sub(r'^\((\d+), (\d+)\)',r'\1:\2',f) for f in FARK)+'\n')
open(os.environ.get('ARA','/tmp')+'/uym.txt','w',encoding='utf8').write('\n'.join(UYM))
print('âyet',len(SON),'değişiklik',len(FARK),'mushaf uyumsuz',len(UYM))
