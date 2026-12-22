"""Ana metin paragraflarının sonuna cümle ekler.  python3 tools/arapca/ekle.py c1-05 < ek.txt
ek.txt satırı:  paragrafNo|Arapça|Türkçe   (okuma için O1|…)"""
import sys
u=sys.argv[1];p=f'tools/arapca/kaynak/{u}.txt'
L=open(p,encoding='utf-8').read().split('\n')
h=next(i for i,l in enumerate(L) if l.startswith('#H '));o=next(i for i,l in enumerate(L) if l.startswith('#L '))
for s in sys.stdin.read().strip().split('\n'):
    n,a,t=s.split('|');i=(o+int(n[1:])) if n[0]=='O' else h+int(n)
    x,y=L[i].split('|');L[i]=x.strip()+' '+a.strip()+'|'+y.strip()+' '+t.strip()
open(p,'w',encoding='utf-8').write('\n'.join(L))
