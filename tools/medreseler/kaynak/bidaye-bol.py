"""Taslaktan ünite dosyası: python3 tools/medreseler/kaynak/bidaye-bol.py <ünite> <taslak>  → bidaye-unite/NN.txt
Taslakta `p: > ilk kelimeler` (harekesiz) yazılır; öbek bir sonraki `p: >` yerine kadar metinden harekeli doldurulur. Öbür satırlar aynen geçer."""
import sys,re,os,importlib.util
B=os.path.dirname(os.path.abspath(__file__))+'/';s=importlib.util.spec_from_file_location('m',B+'bidaye-metin.py');M=importlib.util.module_from_spec(s);s.loader.exec_module(M)
u=int(sys.argv[1]);L=open(sys.argv[2],encoding='utf8').read().split('\n');T=' '.join(M.unite(u))
W=[(m.start(),re.sub('[^\u0621-\u064a]','',M.n(m[0]))) for m in re.finditer(r'\S+',T)];W=[w for w in W if w[1]]
Y=[];i=0
for j,l in enumerate(L):
    if l.startswith('p: >'):
        q=re.findall('[\u0621-\u064a]+',M.n(l[4:]));k=i
        while k<len(W) and [w[1] for w in W[k:k+len(q)]]!=q:k+=1
        if k>=len(W):sys.exit(f'YER BULUNAMADI: {l}')
        Y.append((j,W[k][0]));i=k+1
if Y[0][1]!=0:sys.exit('ilk öbek metnin başından başlamıyor')
for n,(j,a) in enumerate(Y):L[j]='p: '+T[a:Y[n+1][1] if n+1<len(Y) else len(T)].strip()
open(B+f'bidaye-unite/{u:02d}.txt' if u else B+'bidaye-unite/0.txt','w',encoding='utf8').write('\n'.join(L));print(len(Y),'öbek')
