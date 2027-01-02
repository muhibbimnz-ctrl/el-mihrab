# fx.py A B < düzeltmeler : her satır harekeli ibare (iskeleti aynı, A'dan itibaren sırayla aranır) yahut `eski => yeni`
import sys,re
A,B=int(sys.argv[1]),int(sys.argv[2]);F='/root/n/sk/ham3.txt'
t=open(F,encoding='utf8').read()
def nz(x):
    x=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed]','',x);x=re.sub('[أإآٱ]','ا',x).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return ''.join(re.findall('[\u0621-\u064a]',x))
M=list(re.finditer(r'\S+',t));W=[m.group() for m in M];SEP=[t[M[i].end():M[i+1].start()] if i+1<len(M) else '' for i in range(len(M))]
cur=A;n=0;fark=0
L=[q.strip() for l in sys.stdin for q in (l.split('|') if '=>' not in l else [l]) if q.strip()]
for q in L:
    if '=>' in q:
        a,b=[x.strip() for x in q.split('=>')]
    else:a=b=q
    x=[nz(w) for w in a.split()];x=[y for y in x if y];ok=0
    for st in (cur,A):
        for i in range(st,B+fark):
            j=i;k=0
            while j<len(W) and k<len(x):
                y=nz(W[j])
                if not y:j+=1;continue
                if y!=x[k]:break
                j+=1;k+=1
            if k==len(x) and nz(W[i]):ok=1;break
        if ok:break
    if not ok:print('YOK',q);continue
    if a==b and '=>' not in q:
        bw=[w for w in b.split() if nz(w)];p=i
        for w in bw:
            while not nz(W[p]):p+=1
            o=re.match(r'^([^\u0621-\u0652\u0670]*)(.*?)([^\u0621-\u0652\u0670]*)$',W[p]).groups();z=re.match(r'^([^\u0621-\u0652\u0670]*)(.*?)([^\u0621-\u0652\u0670]*)$',w).groups()
            W[p]=(z[0] or o[0])+z[1]+(z[2] or o[2]);p+=1
        cur=j;n+=1
    else:
        W[i:j]=[b] if b else [];SEP[i:j]=[SEP[j-1]] if b else [];fark+=1-(j-i) if b else -(j-i);cur=i+1;n+=1
t=''.join(w+s for w,s in zip(W,SEP))
open(F,'w',encoding='utf8').write(t);print(n,'/',len(L),'kelime',len(t.split()))
