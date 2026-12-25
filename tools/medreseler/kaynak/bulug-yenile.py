"""Bir ünitenin şerhini yeniler (depo kökünden): python3 tools/medreseler/kaynak/bulug-yenile.py serh/bulug3.txt 473 yeni.txt
yeni.txt: ilk `sr:` satırından ünite sonuna kadar. Metin (p:) ve tercüme (t:) yerinde kalır; `g:` ve `t: **N.**` satırı verilmişse onlar da değişir.
Dipnot `[[bt 3/477]]` diye yazılır, aynı `sr:` öbeğinde `N bt 3/477 | ne alındı` satırı bulunur; numaralar ve ky: satırları kendiliğinden kurulur."""
import importlib.util,re,sys
s=importlib.util.spec_from_file_location('k','tools/medreseler/kaynak/bulug-kur.py');K=importlib.util.module_from_spec(s);s.loader.exec_module(K)
f='tools/medreseler/'+sys.argv[1];no=sys.argv[2];Y=open(sys.argv[3],encoding='utf8').read().strip('\n').split('\n')
G=[l for l in Y if l.startswith('g: ')];T={re.match(r't: \*\*(\d+)',l)[1]:l for l in Y if l.startswith('t: ')}
B=[];cur=None
for l in Y:
    if l.startswith('sr: '):cur=[l];B.append(cur)
    elif cur is not None:cur.append(l)
cik=[]
for b in B:   # dipnot açıklaması (N) yalnız kendi sr: öbeğinde geçerlidir; aynı sayfa başka öbekte başka şey için kullanılabilir
    N=dict(re.match(r'N (\w+ \S+) \| (.*)',l).groups() for l in b if l.startswith('N '));b=[l for l in b if not l.startswith('N ')];kul=set()
    son=next((i for i,l in enumerate(b) if re.match('(oz|al|s): ',l)),len(b));m={}
    def g(x):
        if x[1] not in N:sys.exit('notu yok: '+x[1])
        kul.add(x[1]);m.setdefault(x[1],len(m)+1);return '[^%d]'%m[x[1]]
    par=[re.sub(r'\[\[(.+?)\]\]',g,l) for l in b[:son]]
    ky=[f'ky: {K.KAY[k.split()[0]]}, {k.split()[1]} | {N[k]}' for k in m];cik+=par+ky+b[son:]
    if set(N)-kul:sys.exit('kullanılmayan not: '+b[0]+str(set(N)-kul))
t=open(f,encoding='utf8').read();U=re.split(r'(?m)^(?=## |# )',t);h=0
for i,u in enumerate(U):
    if f't: **{no}.**' in u:
        L=u.rstrip('\n').split('\n');j=next(k for k,l in enumerate(L) if l.startswith('sr: '));bas=L[:j]
        if G:bas=[G[0] if l.startswith('g: ') else l for l in bas]
        for n,x in T.items():
            assert any(l.startswith(f't: **{n}.**') for l in bas),n
            bas=[x if l.startswith(f't: **{n}.**') else l for l in bas]
        U[i]='\n'.join(bas+cik)+'\n\n';h+=1
assert h==1;open(f,'w',encoding='utf8').write(''.join(U).rstrip('\n')+'\n')
