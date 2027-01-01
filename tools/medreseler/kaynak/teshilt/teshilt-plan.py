"""Ünite planı: metin/*.txt ile nâşirin âyet kümelerinden (bolum.json) → plan.txt   satır: 2:1-5 | Arapça kelime"""
import json,re,os,glob
D=os.path.dirname(os.path.abspath(__file__))+'/';K=os.environ['KAY']+'/teshil/';B=json.load(open(K+'bolum.json',encoding='utf8'));O=[];HZ=str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')
def isk(t):
    import importlib.util;global MT
    try:return MT.isk(t)
    except NameError:
        s=importlib.util.spec_from_file_location('MT',D+'teshilt-metin.py');MT=importlib.util.module_from_spec(s);s.loader.exec_module(MT);return MT.isk(t)
for s in range(1,115):
    f=f'{D}metin/{s:03d}.txt';A=[];c=None
    for l in open(f,encoding='utf8'):
        m=re.match(r'@\d+:(\d+)(?:-(\d+))?$',l.strip())
        if m:c=[int(m[1]),int(m[2] or m[1]),0];A.append(c);continue
        if l.strip():c[2]+=len(l.partition('\t')[0].split())
    isk('');M=MT.mushaf(s);W=[(n,isk(w)) for n,t in sorted(M.items()) for w in t.split() if isk(w)];G=set();i=0
    for a,b,l in B[f'{s:03d}'][1:]:
        if re.match(r'\[ ?﴿',l):
            L=[isk(w) for w in l.split() if isk(w)][:4];p=next((j for j in range(i,len(W)) if [w for _,w in W[j:j+len(L)]]==L),None)
            if p is not None:G.add(W[p][0]);i=p+1
    if A[0][0]==0 and len(A)>1:A[1][2]+=A[0][2];A=A[1:]
    U=[];
    for x in A:
        if U and not (x[0] in G and U[-1][2]>=420) and not U[-1][2]>=1100:U[-1][1]=x[1];U[-1][2]+=x[2]
        else:U.append(x[:])
    if len(U)>1 and U[-1][2]<200:U[-2][1]=U[-1][1];U[-2][2]+=U[-1][2];U.pop()
    O+=[(s,*u) for u in U]
open(D+'plan.txt','w',encoding='utf8').write('\n'.join(f'{s}:{a}-{b} | {n}' for s,a,b,n in O)+'\n')
print(len(O),'ünite',sum(x[3] for x in O),'kelime; en uzun',max(O,key=lambda x:x[3]))
