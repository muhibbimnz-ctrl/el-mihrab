"""Ünite dosyalarının biçimini derlemeden önce yoklar: her öbekte p=t, k: var, N ile [[ ]] eşleşir, 4 soru, 3 al, öz 3-6."""
import re,glob,sys
for f in sorted(glob.glob(__file__.rsplit('/',1)[0]+'/minhactalib-unite/[1-9]*.txt')):
    n=f.split('/')[-1][:-4];t=open(f).read()
    if len(sys.argv)>1 and int(n)<int(sys.argv[1]): continue
    for b in re.split(r'^bs: ',t,flags=re.M)[1:]:
        b=re.split(r'^(?:oz|al|s): ?',b,flags=re.M)[0];h=b.split('\n')[0];L=b.split('\n')[1:]
        c=lambda k:sum(x.startswith(k+':') for x in L)
        if c('p')!=c('t') or not c('k') or c('p')>1 and '\nt: ¶' not in b: print(n,h,'| p',c('p'),'t',c('t'),'k',c('k'))
        a=set(re.findall(r'\[\[(\S+ \S+?)\]\]',b));N=[' '.join(x.split()[1:3]) for x in L if x.startswith('N ')]
        if a!=set(N) or len(N)!=len(set(N)): print(n,h,'| kaynak farkı',a^set(N),[x for x in N if N.count(x)>1])
    if n=='997': continue   # son ünite: kullanıcının isteğiyle özet, mesele ve soru yok
    for k,m in (('oz',3),('al',3),('s',4)):
        if len(re.findall(rf'^{k}: ',t,flags=re.M))<m: print(n,k,'az')
