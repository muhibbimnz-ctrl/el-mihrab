# ayrac1.py cilt/sayfa 'baş' 'son' ['yeni']: metindeki tam yazımı bulup metin-duzelt.txt'ye ekler; 'yeni' yoksa yalnız ayraçları kaldırır ('+)' = sonda kapanan ayraç bırakılır)
import re,sys,os,unicodedata as u
D=os.path.dirname(os.path.abspath(__file__))+'/../'
s,a,b=sys.argv[1:4];y=sys.argv[4] if len(sys.argv)>4 else ''
t=open(D+f'metin-{s[0]}.txt',encoding='utf8').read();t=t[t.index('@@'+s+'\n'):];t=t[:t.find('\n@@',5)]
h='[\u0610-\u061a\u064b-\u065f\u0670\u0640\u200b-\u200f]*'
p=lambda w:''.join(re.escape(c)+h for c in w if not re.match(h[:-1],c))
t2='\n'.join(l for l in t.split('\n') if l[:2]!='%%')
m=re.search(p(a)+'[^\n]{0,400}?'+p(b),t2)
if not m:sys.exit('YOK '+a)
x=m[0]
z=x.replace('(','').replace(')','') if y in('','+)') else y
if y=='+)':z+=')'
open(D+'metin-duzelt.txt','a',encoding='utf8').write(f'{s}|{x}|{z}|nâşir ayracı\n' if y in('','+)') else f'{s}|{x}|{z}|yazım\n');print(x,'→',z)
