import json,re
from collections import Counter
K='/home/user/mesarik-kaynak/'
KS=json.load(open(K+'js/kes.json'));H=json.load(open(K+'js/H.json'))
tek=lambda t:re.sub(r'[\W\d_]+','',re.sub(r'\[\[\d+\]\]','',t)).lower()
T={c:[tek(re.sub(r'[\u0600-\u06ff\ufb50-\ufeff]','',p)) for p in open(f'{K}kpdf/c{c}.t').read().split('\f')] for c in range(1,6)}
OF={1:11,2:6,3:6,4:6,5:6};lat=lambda t:tek(re.sub(r'[\u0600-\u06ff]','',t))
yeni=[];ilk={}
son={}
for k in range(1,len(H)+1):
    c=H[k-1][0];t=lat(re.sub(r'^.*?radıyallahu an\w+(?:’d[ae]n)?','',H[k-1][4],count=1)) or lat(H[k-1][4])
    p0=son.get(c,1);W=[t[w:w+14] for w in range(0,max(1,len(t)-13),4)]
    best=None
    for p in range(p0,p0+70):
        i=p+OF[c]
        if i>=len(T[c]):break
        y=T[c][i]+(T[c][i+1][:0] if i+1<len(T[c]) else '')
        s=sum(x in y for x in W)/len(W)
        if s>.3 and (best is None or s>best[0]+.12):best=(s,p)
        if best and best[0]>.9:break
    yeni.append(best and best[1])
    son[c]=max(p0,best[1] if best else p0)
d=[(k+1,KS[k],yeni[k]) for k in range(len(KS)) if yeni[k]!=KS[k]]
print(len(d),d[:150])
