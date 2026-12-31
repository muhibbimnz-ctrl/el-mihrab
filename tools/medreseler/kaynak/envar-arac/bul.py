# stdin: `unite| harekesiz ibare` -> unitedeki harekeli hali (p: satirlari)
import re,sys
from pathlib import Path
B=Path(__file__).resolve().parent.parent/'envar-unite'
s=lambda x:re.sub('[\u064b-\u0652\u0670]','',x)
for r in sys.stdin:
    if '|' not in r: continue
    u,p=[x.strip() for x in r.split('|',1)]
    n=0
    for l in (B/f'{u}.txt').read_text().split('\n'):
        if not l.startswith('p:'): continue
        k=[i for i,c in enumerate(l) if s(c)]; t=s(l); a=t.find(p)
        while a>=0:
            e=a+len(p); print(u,'|',l[k[a]:(k[e] if e<len(k) else len(l))]); n+=1; a=t.find(p,e)
    if not n: print(u,'| YOK',p)
