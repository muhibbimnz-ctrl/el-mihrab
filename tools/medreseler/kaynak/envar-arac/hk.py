"""Hareke düzeltmesi: stdin satırı `ünite| eski => yeni`; iki kitabın p: satırlarında uygular, bulunma sayısını basar."""
import sys,glob
for r in sys.stdin.read().splitlines():
    if not r.strip():continue
    u,z=r.split('|',1);e,y=[x.strip() for x in z.split('=>')];o=[]
    for k in('envar','menar'):
        f=f'tools/medreseler/kaynak/{k}-unite/{u.strip()}.txt';L=open(f,encoding='utf8').read().split('\n');n=0
        for i,l in enumerate(L):
            if l.startswith('p: ') and e in l:n+=l.count(e);L[i]=l.replace(e,y)
        if n:open(f,'w',encoding='utf8').write('\n'.join(L))
        o.append(n)
    print('' if o[0]==1 else '?',u,e,o)
