"""Nesefî metnini nüshalardan kurar (depo kökünden): KAY=<klasör> python3 tools/medreseler/kaynak/nesefi/metin-kur.py <sûre> [--yaz]
Esas: altafsir (n_af, noktalamalı). Karşılaştırılan: Dârü'n-Nefâis (n_ay) ile Şâmile 1394 (nes), uygulamadaki metnin kolu (n_jk).
Çıktı: metin/SSS.txt → '@s:a[-b]' altında her satır bir parça; {…} o âyetin lafzı, ﴿…﴾ başka yerden iktibas. Elle düzeltilir; var olan dosyanın üstüne yazılmaz.
Nüsha farkları metin/SSS.fark.txt'ye yazılır."""
import re,sys,os,json,difflib,csv,subprocess
D='tools/medreseler/kaynak/nesefi/';KD=os.environ.get('KAY','/home/claude/kay')+'/'
N={'n_af':'Tafsir02017-ara1','n_ay':'ShamAY0034061-ara1','n_jk':'JK000876-ara1','nes':'Shamela0001394-ara1'}
def indir():
    R={r['versionUri']:r['url'] for r in csv.DictReader(open(KD+'meta.csv',encoding='utf8'),delimiter='\t')}
    for k,u in N.items():
        if not os.path.exists(KD+k+'.txt'):subprocess.run(['curl','-sS','-o',KD+k+'.txt',R['0710IbnAhmadHafizDinNasafi.Tafsir.'+u]],check=True)
HR='[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u08d3-\u08ff]'
def isk(t):
    """iskelet: hareke, elif, hemze ve yazım farkı atılır; mushaf hattı ile imlâ hattı buluşur"""
    t=re.sub(HR,'',t).replace('الليل','اليل');t=re.sub('[أإآٱاءىيئؤوﻻ]','',t).replace('ة','ت');return re.sub('[^\u0621-\u064a]','',t)
def nz(t):
    t=re.sub(HR,'',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ء','');return re.findall('[\u0621-\u064a]+',t)
def ham(k):
    t=open(KD+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=re.sub(r' ?ms\d+','',t);return t
def duz(t):
    t=re.sub(r'\n~~',' ',t);t=re.sub(r'\n+#? ?',' ',t);t=re.sub(r'" ?([^"]{2,900}?) ?"',r'«\1»',t);t=t.replace('قرىء','قرئ').replace('امرىء','امرئ').replace('امريء','امرئ')
    a=[0]
    def tir(m):a[0]^=1;return '«' if a[0] else '»'
    t='\n'.join(re.sub('[«»]',tir,x) if x.count('«')+x.count('»')&1==0 and not a.__setitem__(0,0) else x for x in re.split(r'(?<=[.:]) (?=[^«»]*[«»])',t)).replace('\n',' ')
    t=re.sub(r'«\s+','«',re.sub(r'\s+»','»',t))
    return re.sub(r'\s+',' ',t).strip()
SAD=None
def iktibas(t):
    """… [Sûre: n] → ﴿…﴾ [Sûre: n]: iktibasın başı o âyette aranarak bulunur"""
    global SAD
    if SAD is None:SAD=['']+re.search(r'(الفاتحة\|البقرة[^"\']*)',open('index.html',encoding='utf8').read())[1].split('|')
    def f(m):
        ad=m[2].strip();
        if ad not in SAD or m[1].rstrip().endswith('﴾'):return m[0]
        try:Y=' '.join(isk(w) for w in ' '.join(mushaf(SAD.index(ad))[n] for n in range(int(m[3]),int(m[4] or m[3])+1)).split())
        except KeyError:return m[0]
        W=m[1].rstrip().split(' ');k=0
        for j in range(1,min(len(W),60)+1):
            if '﴾' in W[-j] or '}' in W[-j]:break
            if ' '.join(isk(w) for w in W[-j:]).strip() in Y:k=j
            else:break
        if not k:return m[0]
        return ' '.join(W[:-k]+['﴿'+' '.join(W[-k:])+'﴾'])+f' [{ad}: {m[3]}'+(f'-{m[4]}' if m[4] else '')+']'
    return re.sub(r'([^\[\]]*)\[ ?([^\]\d:]+?) ?: ?(\d+)(?:-(\d+))?\]',f,t)
def bloklar(s):
    t=ham('n_af');R=[]
    for m in re.finditer(r'\n### \|\| \[(\d+)\.(\d+)(?:-(\d+))?\]([^\n]*)\n(.*?)(?=\n###|\Z)',t,re.S):
        if int(m[1])==s:R.append((int(m[2]),int(m[3] or m[2]),duz('\n'+m[5])))
    return R
MU={}
def mushaf(s):
    if s not in MU:MU[s]={x['n']:x['t'].lstrip('\ufeff') for x in json.load(open(f'data/q/quran-uthmani/{s}.json',encoding='utf-8-sig'))['a']}
    return MU[s]
def kelimeler(s,a,b):
    return [(n,w,isk(w)) for n in range(a,b+1) for w in mushaf(s)[n].split() if isk(w) or re.search('[\u0621-\u064a]',re.sub(HR,'',w))]
def bul(W,i,L,ara=60):
    """L iskelet listesi W'de i'den itibaren nerede bitişik geçer"""
    for j in range(i,min(len(W),i+ara)):
        if j+len(L)<=len(W) and all(W[j+x][2]==L[x] for x in range(len(L))):return j
    return -1
def parcala(P,en=62):
    """P: [(tür,metin)] → satırlar. Cümle sonunda veya âyet lafzından önce bölünür; çok uzun cümle ؛ yahut "، و" yerinde bölünür; lafız tek başına kalmaz"""
    B=[]
    for tur,x in P:
        for y in ([('{'+x+'}')] if tur=='k' else re.split(r'(?<=[.؟!؛]) ',x)):
            while len(y.split())>85:
                W=y.split(' ');c=[i for i in range(25,len(W)-15) if W[i-1][-1] in '،؛' ]
                if not c:break
                i=min(c,key=lambda i:abs(i-55));B.append((tur,' '.join(W[:i])));y=' '.join(W[i:])
            B.append((tur,y))
    S=[];c='';n=0;k=False
    for tur,y in B:
        w=len(y.split())
        if n and not k and (n+w>en or (tur=='k' and n>en*.4)):S.append(c.strip());c='';n=0
        c+=' '+y;n+=w;k=tur=='k'
    if c.strip():S.append(c.strip())
    if len(S)>1 and len(S[-1].split())<9:z=S.pop();S[-1]+=' '+z
    return S
def kur(s):
    """sûre tek akış olarak okunur; blok başlıkları yalnız kaymayı düzeltir (altafsir'in bazı bloklarında âyet numarası kayık, lafız ﴿…﴾ içindedir)"""
    G=[];B=bloklar(s);son=max(mushaf(s));W=kelimeler(s,1,son);BAS={}
    for k,w in enumerate(W):BAS.setdefault(w[0],k)
    i=0;P=[];lo=hi=B[0][0]
    def ekle():
        if P:G.append((lo,hi,P[:]))
        P.clear()
    for a,b,t in B:
        if i>BAS.get(b+1,len(W)):i=BAS[a]
        T=re.split(r'\{ ?(.*?) ?\}',re.sub(r'\} ?\{','} {',re.sub('﴿([^﴿﴾{}]*)﴾',r'{\1}',t)))
        for j,x in enumerate(T):
            x=x.strip()
            if not x:continue
            if j%2==0:
                x=x.replace(' ،','،').replace(' .','.')
                if P and P[-1][0]=='m':P[-1]=('m',P[-1][1]+' '+x)
                else:P.append(('m',x))
                continue
            L=[isk(w) for w in x.replace('*',' ').split() if isk(w) or re.search('[\u0621-\u064a]{2}',w)];p=-1
            sonra=T[j+1].strip() if j+1<len(T) else '';once=T[j-1].strip() if j else ''
            kay=re.match(r'[\[(]',sonra) or re.search(r'(قوله|كقوله|لقوله|بقوله|وقوله|تعالى|تعالى:|قوله:|قال:|يقال|قرأ|أو|على)\s*:?$',once)
            if L:
                p=bul(W,i,L,70 if len(L)>2 else 45 if len(L)>1 else 14)
                if kay and p>i+3:p=-1
                if p<0 and i<BAS[a] and not kay:p=bul(W,BAS[a],L,30)
            if p<0:
                y='﴿'+x+'﴾'
                if P and P[-1][0]=='m':P[-1]=('m',P[-1][1]+' '+y)
                else:P.append(('m',y))
                continue
            f,l=W[p][0],W[p+len(L)-1][0]
            if f>hi or not G and not any(q[0]=='k' for q in P) and f>hi:
                if P:ekle();lo=hi+1
                hi=f
            if l>hi:hi=l
            i=p+len(L);P.append(('k',x))
    if hi<son:hi=son
    ekle()
    return G
def karsilastir(s,G):
    """esas metin ile öbür nüshalar arasındaki kelime farkları"""
    A=[w for g in G for _,x in g[2] for w in nz(x)];R=[]
    for k in('n_ay','nes','n_jk'):
        t=re.sub(r'PageV\d+P\d+|@QB@|@QE@|\n### [^\n]*|\n# \| [^\n]*|جزء : \d+ رقم الصفحة : \d+','\n',ham(k));B=nz(t);a0,a1=' '.join(A[3:9]),' '.join(A[-8:-2]);J=' '.join(B)
        x=next(((J.find(' '.join(A[z:z+5])),z) for z in range(0,80) if J.find(' '.join(A[z:z+5]))>=0),None);y=next(((J.find(' '.join(A[-z-5:-z])),z) for z in range(1,80) if J.find(' '.join(A[-z-5:-z]),x[0] if x else 0)>=0),None)
        if not x or not y:R.append(f'# {k}: sınır bulunamadı');continue
        y0=J.find(' '.join(A[-y[1]-5:-y[1]]),x[0]);C=J[x[0]:y0+len(' '.join(A[-y[1]-5:-y[1]]))].split();A0=A;A=A[x[1]:-y[1]]
        for op,i,j,p,q in difflib.SequenceMatcher(None,A,C,autojunk=False).get_opcodes() if len(A)<9000 else parcali(A,C):
            if op=='equal' or j-i>40 or q-p>40:continue
            R.append(f'{k}\t{" ".join(A[max(0,i-3):i])} [{" ".join(A[i:j])}] → [{" ".join(C[p:q])}] {" ".join(A[j:j+3])}')
        A=A0
    return R
def parcali(A,C,n=4000):
    i=p=0
    while i<len(A):
        S=difflib.SequenceMatcher(None,A[i:i+n],C[p:p+n+600],autojunk=False);B=[z for z in S.get_matching_blocks() if z.size>12] or [None]
        if B[-1] is None:return
        e=B[-1];
        for op,a,b,c,d in S.get_opcodes():
            if a>e.a:break
            yield op,i+a,i+b,p+c,p+d
        ni,np=i+e.a+e.size,p+e.b+e.size
        if ni==i:return
        i,p=ni,np
def oyla(R):
    """aynı yerde en az iki öbür nüshanın birleştiği farklar"""
    from collections import defaultdict
    H=defaultdict(set)
    AT=lambda z:re.sub(' ','',z)
    for r in R:
        if '\t' not in r:continue
        k,x=r.split('\t');m=re.match(r'(.*?)\[(.*?)\] → \[(.*?)\](.*)',x)
        if AT(m[2])==AT(m[3]) or isk(m[2])==isk(m[3]):continue
        H[(m[1].strip(),m[2],m[3],m[4].strip())].add('A' if k=='n_ay' else 'B')
    n=defaultdict(int)
    return [f'{"".join(sorted(v))}\t{a} [{b}] → [{c}] {d}' for (a,b,c,d),v in H.items() if c not in ADL and b not in ADL and not (len(v)==1 and 'A' in v and not b)]
ADL=set()
if __name__=='__main__':
    ADL|=set(nz(' '.join(re.search(r'(الفاتحة\|البقرة[^"\']*)',open('index.html',encoding='utf8').read())[1].split('|'))))
    indir();s=int(sys.argv[1]);G=kur(s);f=f'{D}metin/{s:03d}.txt';n=0;O=[]
    for a,b,P in G:
        O.append(f'@{s}:{a}'+(f'-{b}' if b>a else ''));L=parcala([(k,x if k=='k' else iktibas(x)) for k,x in P]);O+=L;n+=sum(len(x.split()) for x in L)
    print(s,'sûre',len(G),'âyet öbeği',n,'kelime; öbekler:',' '.join(o for o in O if o[0]=='@')[:1500])
    if '--yaz' in sys.argv:
        if os.path.exists(f):sys.exit('var olan metnin üstüne yazılmaz: '+f)
        open(f,'w',encoding='utf8').write('\n'.join(O)+'\n');open(f[:-4]+'.fark.txt','w',encoding='utf8').write('\n'.join(oyla(karsilastir(s,G)))+'\n')
