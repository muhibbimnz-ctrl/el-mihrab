"""Ünite dosyasındaki p:/b: satırlarının harekesiz hâlini <kitap>.txt'ye yazar: python3 cevhere-duz.py <kitap> <ünite> "بيت ٢ إلى ٤". Asıl baskıyla karşılaştırma: cevhere-kars.py"""
import re,sys,os
D=os.path.dirname(os.path.abspath(__file__));k,n,ad=sys.argv[1],int(sys.argv[2]),sys.argv[3]
h=lambda x:re.sub('[\u064b-\u0652\u0670\u0640\u06d6-\u06ed]','',x).replace('ٱ','ا')
L=[f'# {n}. {ad}']
for s in open(f'{D}/{k}-unite/{n:02d}.txt',encoding='utf8'):
    s=s.strip()
    if s[:2] in('p:','b:'):
        x=h(s[2:].strip()).replace(' | ',' / ')
        if s[0]=='b':x=x.strip('()')
        L.append(x)
f=f'{D}/{k}.txt';t=open(f,encoding='utf8').read().rstrip('\n');t=re.split(rf'(?m)^(?=# {n}\. )',t)
r='' if len(t)==1 else ''.join(re.split(r'(?m)^(?=# \d+\. )',t[1])[2:])
open(f,'w',encoding='utf8').write(t[0].rstrip('\n')+'\n'+'\n'.join(L)+'\n'+r)
