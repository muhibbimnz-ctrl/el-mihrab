# isk.py : stdin satırları `eski => yeni` ; eski harekesiz (noktalama dâhil) aranır, yeni aynen konur (24900. kelimeden sonra)
import re,sys
F='/root/n/sk/ham3.txt';t=open(F).read();A=[m for m in re.finditer(r'\S+',t)][int(sys.argv[1])].start()
H='[\u064b-\u0652\u0670]*'
for l in sys.stdin:
    if '=>' not in l: continue
    a,b=[x.strip() for x in l.split('=>')]
    r=''.join(re.escape(c)+(H if '\u0621'<=c<='\u064a' or c=='ٱ' else '') for c in re.sub('[\u064b-\u0652\u0670]','',a))
    r=re.sub(r'(\\ )+',r'\\s+',r)
    m=list(re.finditer(r,t[A:]))
    if len(m)!=1: print('ADET',len(m),a); continue
    t=t[:A+m[0].start()]+b+t[A+m[0].end():]
open(F,'w').write(t)
