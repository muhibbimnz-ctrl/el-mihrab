"""Teshîl: birinci basımın dijital metni (Şâmile 30186) ile basılı sayfaların resminden okunan metin (OCR) kelime kelime karşılaştırılır.
KAY=<klasör> python3 tools/medreseler/kaynak/teshilt/teshilt-nusha.py  → $KAY/teshil/nusha.json  {sayfa:[[önce,1.basım,2.basım,sonra,şahit]]}
Klasör: $KAY/teshil/sh30186/<n>.txt (Şâmile sayfaları), t-2 t-4 t-6 (2. tahkik, 1-3. cilt), j-8 (4. cilt, 1. basım), mun-2 (Müntedâ), ../tsh.txt (Erkam).
Şahit: m Müntedâ, e Erkam, i İlmiyye 2. tahkikin okuyuşunu destekler; M E I birinci basımınkini destekler."""
import re,os,json,sys,glob,collections
from difflib import SequenceMatcher
K=os.environ.get('KAY','/home/claude/kay')+'/teshil/'
LFZ='##'
def nz(t):
    t=t.replace('ءلء','ڮ')
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u200e\u200f]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ئ','ي').replace('ة','ه').replace('ؤ','و').replace('ء','');return [LFZ if x=='ڮ' else x for x in re.findall('ڮ|[\u0621-\u064a]+',t)]
def ham(t):
    """nz ile aynı sıradaki kelimeler, harfleri değiştirilmeden (resimden okumadaki علئ → على)"""
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u200e\u200f]','',t)
    return [re.sub('ئ$','ى',w) for w in re.findall('[\u0621-\u064a]+',t) if nz(w)]
def govde(n):
    """Şâmile sayfası → (cilt sayfası, müellifin metni, dipnotlar)"""
    p=open(f'{K}sh30186/{n}.txt',encoding='utf8').read();no,_,t=p.partition('\n');t=t.lstrip('=\n') if t.startswith('=') else t
    a,_,d=t.partition('\n=====\n');a=re.sub(r'\n_{5,}[\s\S]*','',a)
    return no.strip(),a,d
def temiz(a):
    a=re.sub(r'\[﴿[^﴾]*﴾ ?[.]?\]?\.?','',a);a=re.sub(r'\s*\([\u0660-\u0669]+\)','',a);a=re.sub(r'\[[\u0660-\u0669]+ ?-? ?\]','',a);return a
def sayfalar():
    return sorted(int(os.path.basename(f)[:-4]) for f in glob.glob(K+'sh30186/*.txt'))
def duz(a):return re.sub(r'﴿[^﴾]*﴾|\[[^\]]*\]',' ءلء ',a)
def hizala(S,O,n=5):
    """iki dizide de tek geçen n'li dizilerden demir atılır, aralar difflib ile"""
    def tek(X):
        c=collections.Counter(tuple(X[i:i+n]) for i in range(len(X)-n));return {tuple(X[i:i+n]):i for i in range(len(X)-n) if c[tuple(X[i:i+n])]==1}
    a,b=tek(S),tek(O);P=sorted((i,b[k]) for k,i in a.items() if k in b);import bisect
    T=[];ix=[];geri=[-1]*len(P)
    for q,(i,j) in enumerate(P):
        z=bisect.bisect_left(T,j)
        if z==len(T):T.append(j);ix.append(q)
        else:T[z]=j;ix[z]=q
        geri[q]=ix[z-1] if z else -1
    q=ix[-1];L=[]
    while q>=0:L.append(P[q]);q=geri[q]
    return L[::-1]
def fark(S,O,A):
    i=j=0;R=[]
    for (p,q) in A+[(len(S),len(O))]:
        if p<=i and q<=j:continue
        if p>i or q>j:
            if S[i:p]!=O[j:q]:
                if (p-i)<1500 and (q-j)<4000:
                    for o,a,b,c,d in SequenceMatcher(None,S[i:p],O[j:q],autojunk=False).get_opcodes():
                        if o!='equal':R.append((i+a,i+b,j+c,j+d))
                else:R.append((i,p,j,q))
        i,j=max(i,p),max(j,q)
    return R
def isle(ad,f,S,Y):
    SAH={k:' '.join(nz(open(K+g,encoding='utf8').read())) for k,g in(('m','mun-2.txt'),('i','ilm-2.txt'),('e','../tsh.txt'))}
    OT=' '.join(open(K+x,encoding='utf8').read() for x in f);O=nz(OT);H=ham(OT);assert len(O)==len(H);A=hizala(S,O);R=fark(S,O,A);OUT={}
    for a,b,p,q in R:
        x,y=S[a:b],O[p:q]
        if LFZ in x or (a and S[a-1]==LFZ) or (b<len(S) and S[b]==LFZ):   # âyet lafzına bitişik: resimden okunan mushaf hattı güvenilmez
            x=[w for w in x if w!=LFZ]
            if len(y)>3 or not x and len(y)!=1 or not y:continue
        X,YY=''.join(x),''.join(y)
        if X==YY or not x and len(y)>12 or len(y)>25:continue
        on,sn=' '.join(w for w in S[max(0,a-3):a]),' '.join(w for w in S[b:b+3])
        bir=lambda *z:' '.join(k for k in z if k);s1=bir(' '.join(on.replace(LFZ,'').split()[-2:]),*x,' '.join(sn.replace(LFZ,'').split()[:2]));s2=bir(' '.join(on.replace(LFZ,'').split()[-2:]),*y,' '.join(sn.replace(LFZ,'').split()[:2]))
        w=''.join(k if s2 in t and s1 not in t else k.upper() if s1 in t and s2 not in t else '' for k,t in SAH.items())
        if not re.search('[mie]',w):
            if re.search('[MIE]',w) and (len(w)>1 or len(x)+len(y)<3):continue
            if x and y and SequenceMatcher(None,X,YY).ratio()>.5 or not x and all(len(k)<4 for k in y):continue
        OUT.setdefault(Y[min(a,len(Y)-1)],[]).append([on,' '.join(x),' '.join(y),sn,w,' '.join(H[p:q])])
    print(ad,'kelime',len(S),'demir',len(A),'sayfa',len(OUT),'fark',sum(map(len,OUT.values())),'şahitli',sum(bool(re.search('[mie]',r[4])) for v in OUT.values() for r in v),flush=True)
    return OUT
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    SY=[n for n in sayfalar() if n>=42];G={n:nz(duz(temiz(govde(n)[1]))) for n in SY};B=[42]+[round(42+(max(SY)-42)*i/4) for i in(1,2,3)]+[99999];J=[]
    for a,b in zip(B,B[1:]):
        S=[];Y=[]
        for n in SY:
            if a<=n<b:S+=G[n];Y+=[n]*len(G[n])
        J.append((f'{a}-{b}',['t-2.txt','t-4.txt','t-6.txt'],S,Y))
    OUT={}
    with ProcessPoolExecutor(4) as e:
        for o in e.map(isle,*zip(*J)):OUT.update(o)
    json.dump(OUT,open(K+'nusha.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
