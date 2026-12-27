"""serh-kur.py çıktısındaki ANAHTAR YOK satırları için o sayfadaki en yakın ibareyi bulur: serh-kur.py minhactalib | minhactalib-ibare.py"""
import sys,re,difflib,importlib.util
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/serh-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
for l in sys.stdin:
    l=l.rstrip();print(l[:230]);m=re.match(r'ANAHTAR YOK (\d+) (\w+) (\S+) \| (.*?) →',l)
    if not m:continue
    p=m[3];c=tuple(map(int,p.split('/'))) if '/' in p else (1,int(p));w=A.yukle(m[2])[c].split();q=m[4];n=len(q.split())
    b=max((difflib.SequenceMatcher(None,q,' '.join(w[i:i+n])).ratio(),i) for i in range(len(w)))
    print('   ≈',round(b[0],2),' '.join(w[max(0,b[1]-3):b[1]+n+4]))
