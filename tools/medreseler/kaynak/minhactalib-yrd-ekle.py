# kullanım: ekle.py dosya ; satırlar: ünite|çapa|yeni  (çapa satır başı, yeni satır(lar) onun ÖNÜNE gelir; R|: değiştir)
import sys
for bl in open(sys.argv[1]).read().split('\n@@\n'):
    bl=bl.strip('\n')
    if not bl: continue
    u,tip,rest=bl.split('|',2)
    f=f'minhactalib-unite/{u}.txt'; s=open(f).read()
    a,b=rest.split('\n=>\n')
    n=s.count(a)
    if n!=1: print('SAYI',u,n,a[:60]); continue
    s=s.replace(a,b if tip=='R' else b+'\n'+a)
    open(f,'w').write(s)
