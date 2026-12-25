#!/usr/bin/env python3
# Ünite sonundaki tek ky: listesini, dipnotların geçtiği sr: öbeklerine dağıtır ve numaraları öbek içinde 1'den başlatır.
# Kullanım: python3 bulug-dag.py taslak.txt > hazir.txt   (sr:'si tek olan üniteye dokunmaz)
import re,sys
t=open(sys.argv[1],encoding='utf8').read()
out=[]
for u in re.split(r'(?m)^(?=## )',t):
    L=u.split('\n');sr=[i for i,l in enumerate(L) if l.startswith('sr: ')]
    if len(sr)<2: out.append(u);continue
    ky=[l for l in L if l.startswith('ky: ')]
    if not ky: out.append(u);continue
    son=next((i for i,l in enumerate(L) if i>sr[-1] and l[:4] in('oz: ','al: ') or i>sr[-1] and l.startswith('s: ')),len(L))
    bas=L[:sr[0]];ku=[l for l in L[son:]];yeni=bas;kul=set()
    for a,b in zip(sr,sr[1:]+[son]):
        par=[l for l in L[a:b] if not l.startswith('ky: ')];m={}
        def f(x):
            n=int(x[1]);m.setdefault(n,len(m)+1);return '[^%d]'%m[n]
        par=[re.sub(r'\[\^(\d+)\]',f,l) for l in par]
        yeni+=par+[ky[n-1] for n in m];kul|=set(m)
    if kul!=set(range(1,len(ky)+1)): sys.exit('ky uyuşmuyor: '+L[0]+str(sorted(set(range(1,len(ky)+1))^kul)))
    out.append('\n'.join(yeni+ku))
sys.stdout.write(''.join(out))
