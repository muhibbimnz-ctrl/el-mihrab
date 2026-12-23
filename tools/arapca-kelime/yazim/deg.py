"""deg.py dosya duzelt.txt : ~kelime|yeni satır  ;  >>paragraf başı (ayraç: yeni iki satır onun önüne)"""
import sys,re
f,g=sys.argv[1:3];L=open(f,encoding='utf-8').read().split('\n')
G=[x for x in open(g,encoding='utf-8').read().split('\n') if x.strip()]
i=0;blok=None
def bul(pre):
    r=[n for n,x in enumerate(L) if x.startswith(pre)]
    if len(r)!=1: print('BULUNAMADI',len(r),pre)
    return r[0] if len(r)==1 else None
while i<len(G):
    l=G[i]
    if l.startswith('~'):
        a,b=l[1:].split('=>',1);n=bul(a+'|')
        if n is not None: L[n]=b
        i+=1
    elif l.startswith('+'):
        a,b=l[1:].split('=>',1);n=bul(a);ar,tr=b.split('|')
        if n is not None: L[n]+=' '+ar;L[n+1]+=' '+tr
        i+=1
    elif l.startswith('!'):
        a,b=l[1:].split('=>',1);t='\n'.join(L)
        if t.count(a)!=1: print('DEGISMEDI',t.count(a),a)
        L=t.replace(a,b).split('\n');i+=1
    elif l.startswith('>>'):
        n=bul(l[2:].strip())
        if n is not None: L[n:n]=G[i+1:i+3]
        i+=3
    else: raise SystemExit('? '+l)
open(f,'w',encoding='utf-8').write('\n'.join(L))
