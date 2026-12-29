"""Ünitenin çalışma dosyası (depo kökünden): KAY=… python3 tools/medreseler/kaynak/ibnsalah-oku.py 12 [kaynaklar: ira,nuk,zer,bin,ebn,ted,feth] [sınır: harf]
Harekeli metin, nüsha farkları ve şerhlerin o üniteye düşen sayfaları; müellifin metniyle aynı olan yerler 〔…〕 ile atlanır. {c/s} o parçanın bittiği sayfadır."""
import json,re,os,sys,pickle,bisect,importlib.util,subprocess
from collections import Counter
K=os.environ.get('KAY','/home/claude/kay')+'/'
s=importlib.util.spec_from_file_location('m','tools/medreseler/kaynak/ibnsalah-metin.py');M=importlib.util.module_from_spec(s);s.loader.exec_module(M);nz=M.nz
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/ibnsalah-ara.py');AR=importlib.util.module_from_spec(s);s.loader.exec_module(AR)
def hizala(k,e):
    t=open(K+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=AR.numara(t);t=re.sub(r'ms\d+','',t).replace('\n~~',' ');W=[]
    P=re.split(r'PageV(\d+)P(\d+)',t)
    for i in range(0,len(P)-1,3):
        pg=(int(P[i+1]),int(P[i+2]));g=P[i].replace('\n#',' ¶ ').replace('###','').replace('|',' ')
        W+=[(w,nz(w),pg) for w in g.split()]
    x=[(j,w[1]) for j,w in enumerate(W) if w[1]];n=4
    G=lambda L:{};ce=Counter(tuple(e[q:q+n]) for q in range(len(e)-n+1));xs=[w for _,w in x];cx=Counter(tuple(xs[q:q+n]) for q in range(len(xs)-n+1))
    ge={tuple(e[q:q+n]):q for q in range(len(e)-n+1)};A=sorted((ge[t],q) for q in range(len(xs)-n+1) for t in [tuple(xs[q:q+n])] if ce.get(t)==1 and cx[t]==1)
    ys=[];idx=[];pr=[]
    for q,(a,b) in enumerate(A):
        r=bisect.bisect_left(ys,b)
        if r==len(ys):ys.append(b);idx.append(q)
        else:ys[r]=b;idx[r]=q
        pr.append(idx[r-1] if r else -1)
    q=idx[-1];Z=[]
    while q>=0:Z.append(A[q]);q=pr[q]
    Z=Z[::-1];ort=set()
    S=set(ce)
    for q in range(len(xs)-n+1):
        if tuple(xs[q:q+n]) in S:ort.update(x[q+z][0] for z in range(n))
    return dict(W=W,Z=[(a,x[b][0]) for a,b in Z],ort=ort)
def yukle():
    p=K+'ibnsalah-hiza.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    U=M.uniteler();e=[];S=[]
    for u in U:S.append(len(e));e+=[nz(w) for w in u[0].split() if nz(w)]
    D={'U':U,'S':S+[len(e)]}
    for k in('ira','nuk','zer','bin','ebn','ted','feth','tak'):D[k]=hizala(k,e)
    pickle.dump(D,open(p,'wb'));return D
if __name__=='__main__':
    D=yukle();u=int(sys.argv[1]);KS=(sys.argv[2] if len(sys.argv)>2 else 'ira,nuk,zer,bin').split(',');SN=int(sys.argv[3]) if len(sys.argv)>3 else 9000
    t=M.uniteler()[u-1];print(f'═══ {u}. {t[3]} | Itr {t[1]}–{t[2]} | {len(t[0].split())} kelime')
    if KS!=['-']:print(t[0])
    f=K+'../fark.txt'
    if os.path.exists(f) and len(sys.argv)<5:
        for l in open(f,encoding='utf8'):
            m=re.match(r'\[(\d+)\]',l)
            if m and t[1]<=int(m[1])<=t[2] and not re.search(r'«(عبد الله|ابن|عبد القاهر|اسحاق|رضي الله عنه|تعالي)» → (bin|jk): \S+$',l) and not re.search(r'«[^»]*» → (bin|jk): [^;]*$',l):print('F',l.strip()[:230])
    a,b=D['S'][u-1],D['S'][u];SF=os.environ.get('SON');SD=json.load(open(SF)) if SF and os.path.exists(SF) else {}
    for k in KS:
        if k=='-':continue
        H=D[k];Z=H['Z'];i=bisect.bisect_left(Z,(a,0));j=bisect.bisect_left(Z,(b,0))
        if i>=len(Z):print('##',k,'YOK (kaynak burada bitmiş)');continue
        x=Z[i-1][1] if i and Z[i][0]-a>25 else Z[i][1];y=Z[j][1] if j<len(Z) else len(H['W'])
        if SF and k in SD and SD[k]<=y+1 and x-SD[k]<9000:x=SD[k]   # SON=<dosya>: önceki ünitede okunan yerden sonrası
        o=[];at=0;pg=None;top=0;son=y
        for q in range(x,y):
            if o:top+=len(o[-1])+1
            if top>SN+200:son=q;break
            w,_,p=H['W'][q]
            if pg and p!=pg:o.append('{%d/%d}'%pg)
            pg=p
            if q in H['ort']:
                if not at:o.append('〔')
                at+=1
                if at<=4:o.append(w)
                continue
            if at:o.append('…〕' if at>4 else '〕');at=0
            if w!='¶':o.append(w)
        s=' '.join(o)+(' {%d/%d}'%pg if pg else '');s=re.sub(r' ¶ ',' ',s);print(f'## {k}',s[:SN]+(' ……KESİLDİ' if len(s)>SN else ''));SD[k]=max(son,0)
    if SF:json.dump(SD,open(SF,'w'))
