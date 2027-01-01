"""teshilt-oku.py <bölüm> <ilk satır> <son satır> [-n]: metin satırları (dosya satır no ile), o sayfalardaki nüsha farkları; -n muhakkikin dipnotlarını da gösterir"""
import sys,re,os,json,importlib.util
D=os.path.dirname(os.path.abspath(__file__))+'/';sp=importlib.util.spec_from_file_location('MT',D+'teshilt-metin.py');MT=importlib.util.module_from_spec(sp);sp.loader.exec_module(MT)
k=f'{int(sys.argv[1]):03d}';a,b=map(int,sys.argv[2:4]);P=[];n=0
for i,l in enumerate(open(f'{D}metin/{k}.txt',encoding='utf8'),1):
    if a<=i<=b:
        t,_,p=l.rstrip('\n').partition('\t');print(i if t[:1]!='@' else ' ',t)
        if p:P.append(int(p))
        if t[:1]!='@':n+=len(t.split())
sa=importlib.util.spec_from_file_location('AR',D+'teshilt-ara.py');AR=importlib.util.module_from_spec(sa);sa.loader.exec_module(AR)
I=json.load(open(MT.K+'islenen.json',encoding='utf8'));print('KELİME',n,'· SAYFA',P and (P[0],P[-1]))
for q in range(P[0],P[-1]+1) if P else []:
    for d,r in I.get(str(q),[]):print('NÜSHA',d,q,r[0],'[',r[1],'→',r[5],']',r[3],r[4])
    if '-n' in sys.argv:
        y='\n'.join(x[:900] for x in MT.N.govde(q)[2].split('\n') if x.strip() and not re.match(r'(\([\u0660-\u0669]+\) )?(كذا )?(في|وفي|زيادة) (هامش |مغربي )?(أ|ب|ج|د|هـ)(?![\u0621-\u064a])',x.strip()))
        if y:print('· sal %d/%d'%AR.cs(q),y)
