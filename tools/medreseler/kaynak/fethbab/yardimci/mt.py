# mt.py C ilk son: en-Nukāye metnini sayfa sayfa döker
import sys
C,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);p=0;o=[]
for l in open(f'metin-{C}.txt',encoding='utf8'):
    if l[:2]=='@@':p=int(l.split('/')[1]);o.append(f'[{p}]') if a<=p<=b else 0
    elif l[:2]=='%%' and a<=p<=b:o.append(l[3:].strip())
print(' '.join(o))
