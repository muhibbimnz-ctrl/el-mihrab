"""Makāmât beyitlerinin vezni: python3 makamat-vezin.py 7 [-v]; siir-vezin.py'nin takti'ini kullanır."""
import re,sys,os,importlib.util as U
B=os.path.dirname(os.path.abspath(__file__))+'/';sp=U.spec_from_file_location('v',B+'siir-vezin.py');V=U.module_from_spec(sp);sp.loader.exec_module(V)
n=sys.argv[1]
for l in open(B+'makamat-metin.txt',encoding='utf8'):
    m=re.match(r'\[(\d+)\.(\d+)\] \{(.*~.*)\}',l)
    if not m or n not in(m[1],'hepsi'):continue
    x=[V.uyan(re.sub('(^| )[وفبكل]\u064e(?=ال[\u064b-\u0650\u0651])',lambda z:z[1]+'ت\u064e',q.strip())) for q in m[3].split('~')];k=set.intersection(*[q[0] for q in x])
    if not k:print('UYMUYOR',m[1]+'.'+m[2],m[3],[(sorted(y[0]),y[1]) for y in x])
    elif '-v' in sys.argv:print(m[2],sorted(k))
