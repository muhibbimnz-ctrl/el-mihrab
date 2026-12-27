#!/usr/bin/env python3
# Nihâye (veya başka şerh) sayfalarında Tuhfe + Muğnî'de geçmeyen yerleri gösterir; geçenler … olur.
# kullanım: minhactalib-nihfark.py 'nih 3/408 3/423' 'thf 4/250 4/272' 'mug 2/352 2/363'
import sys,re,subprocess
def al(a):return subprocess.run([sys.executable,'minhactalib-oku.py',a],capture_output=True,text=True).stdout
n=lambda s:re.sub(r'[^ء-ي ]',' ',re.sub('ى','ي',re.sub('ة','ه',re.sub('[أإآ]','ا',re.sub('[ًٌٍَُِّْـ]','',s))))).split()
havuz=set()
for a in sys.argv[2:]:
    w=n(al(a))
    havuz|={tuple(w[i:i+3]) for i in range(len(w)-2)}
for sat in al(sys.argv[1]).split('\n'):
    cl=re.split(r'(?<=[،,.؛:؟])\s+',sat);out=[]
    for c in cl:
        w=n(c);g=[tuple(w[i:i+3]) for i in range(len(w)-2)]
        ay=sum(x in havuz for x in g)/len(g) if g else 0
        if g and ay>=.6:
            if not out or out[-1]!='…':out.append('…')
            m=re.match(r'\[\d+/\d+\]',c)
            if m:out.insert(len(out)-1,m.group(0))
        else:out.append(c)
    print(' '.join(out))
