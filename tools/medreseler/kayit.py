"""Biten geniş şerhli kitabı sayfalara kaydeder: medreseler-veri.js (SERH, OKU, KEL) ve medreseler.js (FAR/URD dil kümesi), medrese.js (CALISMALAR rafı).
Kullanım: python3 tools/medreseler/kayit.py <kitap> <raf: sarf|nahiv|mantik…> <dil: ar|fa|ur> "<ad>" "<Arapça ad>"   · tekrar çalıştırılabilir"""
import json,re,sys
k,raf,dil,ad,ar=sys.argv[1:6];oku=lambda f:open(f,encoding='utf8').read()
def yaz(f,t):open(f,'w',encoding='utf8').write(t)
Z=json.loads(oku(f'data/medreseler/serh/{k}.json'));M=json.loads(oku(f'data/medreseler/metin/{k}.json'));n=len(Z)
D={'SERH':round(len(re.sub(r'[{}"\[\]:,]',' ',json.dumps(Z,ensure_ascii=False)).split())/47),'OKU':n,'KEL':sum(len(p.split()) for b in M for p in b[1])}
f='medreseler-veri.js';t=oku(f)
for a,d in D.items():
    m=re.search(r'const '+a+r'=(\{.*?\})',t);o=json.loads(m[1]);o[k]=d;t=t[:m.start(1)]+json.dumps(dict(sorted(o.items())),ensure_ascii=False,separators=(',',':'))+t[m.end(1):]
yaz(f,t)
f='medreseler.js';t=oku(f)
if 'URD=new Set' not in t:t=t.replace("dil=k=>KUR","URD=new Set(['cemal']),dil=k=>KUR").replace("k==='cemal'?'ur'","URD.has(k)?'ur'");assert 'URD.has(k)' in t
S={'fa':'FAR','ur':'URD'}.get(dil)
if S:
    m=re.search(S+r"=new Set\(\[(.*?)\]\)",t);L=re.findall(r"'(\w+)'",m[1])
    if k not in L:t=t[:m.start(1)]+','.join(f"'{x}'" for x in L+[k])+t[m.end(1):]
yaz(f,t)
f='medrese.js';t=oku(f)
if raf=='mantik' and "['mantik', 'Mantık'" not in t:t=t.replace("  ['tecvid', 'Tecvid'","  ['mantik', 'Mantık', 'المنطق', '#4e2b66', [], 'siyah'],\n  ['tecvid', 'Tecvid'",1)
s=f"cSerh('{k}', '{ad}', '{ar}', {n})";t2=re.sub(r"cSerh\('"+k+r"', .*?, \d+\)",lambda m:s,t)
if t2==t and s not in t:
    m=re.search(r"\n  \['"+raf+r"', .*?'#\w+', \[(.*)\], '\w+'\],?\n",t);assert m,raf;t2=t[:m.end(1)]+(', ' if m[1] else '')+s+t[m.end(1):]
yaz(f,t2);print(k,D)
