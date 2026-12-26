"""Muhtasaru'l-meânî metnini kurar (depo kökünden): python3 tools/medreseler/kaynak/meani-metin.py  →  kaynak/meani.txt
Girdi: meani-ham.txt (Hindâvî neşri, Şâmile 147062; yoksa KAY/muh1.txt'den çıkarılır), meani-duzelt.txt (eski => yeni; # sebep), meani-telhis.txt (harekeli Telhîs).
( ) içi Telhîs metnidir. {sadr ~ acz} beyittir. Harekeli Telhîs, parantezli kelimelere sırayla giydirilir; uymayan kelime haber verilir."""
import re,os,difflib,functools
K='tools/medreseler/kaynak/meani';D=os.environ.get('KAY','/home/claude/kay')+'/'
@functools.lru_cache(None)
def nz(w):
    w=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',w);w=re.sub('[أإآٱ]','ا',w).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return ''.join(re.findall('[\u0621-\u064a]',w))
if not os.path.exists(K+'-ham.txt'):
    t=open(D+'muh1.txt',encoding='utf8').read().split('#META#Header#End#')[1];t=re.sub(r'\n~~',' ',t);t=re.sub(r'ms\d+|PageV\d+P\d+|\(\*\)|### \|+[^\n]*','',t)
    t=re.sub(r'\n# ','\n¶',t);t=re.sub(r'\s*\n\s*(?!¶)',' ',t).replace('¶','');t=re.sub(r'[ \t]+',' ',t);t=re.sub(r'\bفى\b','في',t);t=re.sub(r' ([،؛:.)؟])',r'\1',re.sub(r'\( ','(',t))
    # son yâ imlâsı Kum neşrinden (Hindâvî ى yazar): aynı kelimenin karşılığı ي ise ي; شىء → شيء
    u=re.sub(r'ms\d+|PageV\d+P\d+','',re.sub(r'\n~~',' ',open(D+'muh3.txt',encoding='utf8').read().split('#META#Header#End#')[1]))
    R='[\u0621-\u065f\u0670]+';A=list(re.finditer(R,t));B=re.findall(R,u);E={}
    for o,i,j,a,b in difflib.SequenceMatcher(None,[nz(x[0]) for x in A],[nz(x) for x in B],autojunk=False).get_opcodes():
        if o=='equal':
            for q in range(j-i):
                if A[i+q][0][-1]=='ى' and B[a+q][-1]=='ي':E[i+q]=A[i+q][0][:-1]+'ي'
    c=[];p=0
    for i,x in enumerate(A):c+=[t[p:x.start()],E.get(i,x[0])];p=x.end()
    t=re.sub('ىء','يء',''.join(c)+t[p:])
    t=re.sub(r'(?m)^(?!.*%~%.*%~%)([^()\n]{8,75}) %~% ([^()\n]{8,75})$',r'{\1 ~ \2}',t)
    open(K+'-ham.txt','w',encoding='utf8').write('\n'.join(x.strip() for x in t.split('\n') if x.strip())+'\n')
t=open(K+'-ham.txt',encoding='utf8').read()
for n,l in enumerate(re.split(r'(?<= # )[^\n]*\n|(?<=\n)#[^\n]*\n',open(K+'-duzelt.txt',encoding='utf8').read()+'\n'),1):   # “eski” birden çok satır olabilir; kayıt “ # sebep” ile biter
    l=l.split(' # ')[0].strip('\n')
    if not l.strip() or l[0]=='#':continue
    a,b=[x.strip().replace('⌗','#') for x in l.split('=>')]   # ham metindeki # burada ⌗ yazılır
    c=t.count(a)
    if c!=1:print('DÜZELTME',n,'yer sayısı',c,a[:60])
    t=t.replace(a,b,1)
t=re.sub(r'"\s*([^"\n]{1,90}?)\s*"',r'«\1»',t)   # Hindâvî'nin düz tırnağı
t=re.sub(r'\[\s*([^\[\]\n]{1,120}?)\s*\]',r'«\1»',t)   # Hindâvî'nin köşeli ayraçla gösterdiği söz
t=re.sub(r'(?<=[\u0621-\u0652])«',' «',t)
t=re.sub(r'(?<![\u0621-\u0652])(أ|ه|الت|الذ|و?ه)ى(?![\u0621-\u0652])',r'\1ي',t)   # أى، هى، التى، الذى → Kum imlâsı
def ayetler(t):
    """meani-ayet.txt satırlarını sırayla uygular: ibare metinde bulunur, harekeli âyet metniyle değişir."""
    import json
    if not os.path.exists(K+'-ayet.txt'):return t
    k=t.index('(والتهويل، كقراءة')
    for l in open(K+'-ayet.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l.strip() or l[0]=='#':continue
        r,x=[y.strip() for y in l.split('|')];s,a=map(int,r.split(':'));A=[nz(w) for w in re.findall('[\u0621-\u065f\u0670]+',x)]
        V=[];j=json.load(open(f'data/q/quran-simple/{s}.json',encoding='utf8'))['a']
        for y in j[a-1:a+20]:V+=[w for w in re.sub('[\ufeff\u0670\u06d6-\u06ed]','',y['t']).split() if nz(w)]
        n=next((i for i in range(len(V)) if [nz(w) for w in V[i:i+len(A)]]==A),None)
        if n is None:print('ÂYET UYMADI',l);continue
        T=[m for m in re.finditer('[\u0621-\u065f\u0670]+',t[k:k+60000])];N=[nz(m[0]) for m in T]
        i=next((i for i in range(len(N)) if N[i:i+len(A)]==A),None)
        if i is None:print('ÂYET METİNDE YOK',l);continue
        o='﴿'
        for q in range(len(A)):
            o+=V[n+q]
            if q<len(A)-1:
                z=t[k+T[i+q].end():k+T[i+q+1].start()];p=''.join(c for c in z if c in '()')
                o+=(('﴾'+p+' ﴿') if p==')' else ('﴾ '+p+'﴿')) if p else ' '
        b,e=k+T[i].start(),k+T[i+len(A)-1].end();o+='﴾'
        if t[b-1]=='﴿':b-=1
        if t[e:e+1]=='﴾':e+=1
        t=t[:b]+o+t[e:];k=b+len(o)
    return t
t=ayetler(t)
def ayrac(t):
    """Beyân fenninden sonra: ham metinde kapanmamış “(نحو: ﴿…﴾ şerh” ayracını âyetin (yahut beytin) sonunda kapatır."""
    k=t.index('قدمه على البديع');a,r=t[:k],t[k:];o='';p=0;ac=None
    for m in re.finditer('[()]',r):
        if m[0]=='(':
            if ac is not None:
                g=r[ac+1:m.start()];q=re.search('[﴾}]',g)
                if q:o+=r[p:ac+1+q.end()]+')';p=ac+1+q.end()
            ac=m.start()
        else:ac=None
    return a+o+r[p:]
t=ayrac(t)
if os.path.exists(K+'-telhis.txt'):
    H=[w for l in open(K+'-telhis.txt',encoding='utf8') if l.strip() and l[0]!='#' for w in l.split()];HN=[nz(w) for w in H];H=[w for w,n in zip(H,HN) if n];HN=[n for n in HN if n]
    T=re.split(r'(\s+|[(){}~])',t);ic=0;Y=[]
    for i,x in enumerate(T):
        if x=='(':ic=1
        elif x==')':ic=0
        elif ic and nz(x):Y.append(i)
    Y=Y[:int(len(HN)*1.3)+40];P=[nz(T[i]) for i in Y];s=difflib.SequenceMatcher(None,P,HN,autojunk=False);son=0
    for o,i,j,a,b in s.get_opcodes():
        if o=='equal':
            for q in range(j-i):
                h=re.sub('[^\u0621-\u065f\u0670]','',H[a+q]);x=T[Y[i+q]];m=re.search('[\u0621-\u065f\u0670]+',x);T[Y[i+q]]=x[:m.start()]+h+x[m.end():]
            son=b
            continue
        if b>a and j-i>1:   # metinde ayrı yazılan “و” + kelime
            for q in {i,j-2}:
                for g in {a,b-1}:
                    if P[q]=='و' and P[q]+P[q+1]==HN[g]:
                        h=re.sub('[^\u0621-\u065f\u0670]','',H[g]);T[Y[q]]=T[Y[q]].replace('و','وَ',1);x=T[Y[q+1]];m=re.search('[\u0621-\u065f\u0670]+',x);T[Y[q+1]]=x[:m.start()]+h[2:]+x[m.end():]
        if a<len(HN) and (a<b or any(not re.search('[ً-ْ]',T[y]) for y in Y[i:j])):print('TELHÎS FARKI  metin:',' '.join(P[i:j])[:120],'| telhîs:',' '.join(H[a:b])[:120])
    print('harekeli Telhîs',len(HN),'kelime');t=''.join(T)
b='# Muhtasaru\'l-meânî (مختصر المعاني), Sa‘düddîn et-Teftâzânî (ö. 792/1390); metin: Kazvînî, Telhîsü\'l-Miftâh\n# Nüshalar ve farklar: meani-notlar.txt. ( ) içi Telhîs, dışı Teftâzânî; {sadr ~ acz} beyit. meani-metin.py kurar, elle değiştirilmez.\n'
open(K+'.txt','w',encoding='utf8').write(b+t);print(len(t.split()),'kelime')
