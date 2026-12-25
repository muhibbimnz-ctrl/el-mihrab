"""Bir ibarenin sayfasını bulur: erbain-ara.py cam "regex@adet@önce@sonra" … (hemzesiz, ه ve ي ile)"""
import sys,re,importlib.util
s=importlib.util.spec_from_file_location('o','tools/medreseler/kaynak/bulug-oku.py');O=importlib.util.module_from_spec(s);s.loader.exec_module(O)
k=sys.argv[1];S=O.yukle(k)
for q in sys.argv[2:]:
    r,n,a,b=(q.split('@')+['1','120','420'][len(q.split('@'))-1:])[:4];n=int(n);print('##',r)
    for v,p,x in S:
        x=O.norm(O.temiz(re.sub('[\u064b-\u0652\u0670\u0640]','',x)));m=re.search(r,x)
        if m:
            print(f'[{k} {v}/{p}]',x[max(0,m.start()-int(a)):m.end()+int(b)]);n-=1
            if n<=0:break
