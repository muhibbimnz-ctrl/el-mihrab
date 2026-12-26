"""metin yaması: yama.py SSS < json-benzeri satırlar.  'n§eski§yeni' (\\n satır böler) · 'n§=§yeni satır' · 'n§-' siler · 'n§<' önceki satıra ekler"""
import sys
s,_,ek=sys.argv[1].partition('-');f=f'tools/medreseler/kaynak/nesefi/metin/{int(s):03d}'+(f'-{int(ek):03d}' if ek else '')+'.txt';L=open(f,encoding='utf8').read().split('\n');H=0
for r in sys.stdin.read().split('\n'):
    if not r.strip():continue
    p=r.split('§');n=int(p[0])-1
    if p[1]=='-':L[n]=None
    elif p[1]=='=':L[n]=p[2].replace('\\n','\n')
    elif p[1]=='<':
        q=n-1
        while L[q] is None:q-=1
        L[q]+=' '+L[n];L[n]=None
    else:
        if L[n] is None or L[n].count(p[1])<1:print('YOK',r);H=1;continue
        L[n]=L[n].replace(p[1],p[2].replace('\\n','\n'),1)
if H:sys.exit(1)
open(f,'w',encoding='utf8').write('\n'.join(x for x in L if x is not None))
