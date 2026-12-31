"""60 kelimeyi geçen hadisler için bölme yeri önerir: python3 …/bol.py [kutu …] → mesarik-bol.txt'ye eklenir; her biri ünite okunurken gözden geçirilir."""
import re,sys,os
P='tools/medreseler/kaynak/mesarik';W=re.compile('[\u0621-\u064a\u0671][\u0621-\u0652\u0670\u0671]*')
wa=lambda a:len(W.findall(a))
var={l.split('|')[0].strip() for l in open(P+'-bol.txt')} if os.path.exists(P+'-bol.txt') else set()
ist=set(sys.argv[1:]);L=[];cur=None
for l in open(P+'.txt'):
    if l[0]=='@':cur=l.split('|')[1].strip()
    elif l[:2]=='A ':a=l[2:].strip()
    elif l[:2]=='T ' and wa(a)>60 and (not ist and cur not in var or cur in ist):L.append((cur,a,l[2:].strip()))
def yer(s,ar):
    r=[]
    for m in re.finditer(r'[.؟!?؛;،,:](?:[»”’]+[.،,]?)?(?= )|[»”](?= )',s):
        c=m[0];p=3 if re.search('[.؟!?]',c) else 2 if re.search('[؛;»”]',c) else 0 if c==':' else 1
        r.append((m.end()/len(s),p,m.end()))
    return r
def tek(s,e):   # sondan geriye, metinde bir kez geçen en kısa söz
    n=2
    while True:
        i=e
        for _ in range(n):i=s.rfind(' ',0,i)
        if i<0:return s[:e]
        if s.count(s[i+1:e])==1:return s[i+1:e]
        n+=1
o=[]
for k,a,t in L:
    n=wa(a);d=-(-n//48);YA=yer(a,1);YT=yer(t,0);sa=st=0
    for j in range(1,d):
        h=j/d;ca=[y for y in YA if y[2]>sa and abs(y[0]-h)<.6/d]
        if not ca:print('YER YOK',k);continue
        b=None
        for y in ca:
            for z in YT:
                if z[2]<=st:continue
                s=abs(y[0]-h)*1.2+abs(z[0]-y[0])*2.5-.03*min(y[1],z[1])+.02*abs(y[1]-z[1])
                if y[1]==0 or z[1]==0:s+=.05
                if b is None or s<b[0]:b=(s,y,z)
        if not b:print('YER YOK',k);continue
        sa,st=b[1][2],b[2][2];o.append(f'{k} | {tek(a,sa)} | {tek(t,st)}')
open(P+'-bol.txt','a').write('\n'.join(o)+'\n' if o else '');print(len(L),len(o))
