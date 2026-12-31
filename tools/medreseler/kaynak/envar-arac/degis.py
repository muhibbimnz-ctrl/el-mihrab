"""Ünite dosyalarında tek tek düzeltme.  Girdi (stdin): kitap/ünite| eski => yeni"""
import sys,re
K='/home/user/el-mihrab/tools/medreseler/kaynak/'
A={'e':'envar','m':'menar'}
for l in sys.stdin:
    l=l.rstrip('\n')
    if not l.strip() or l[0]=='#':continue
    a,b=l.split('| ',1);e,y=b.split(' => ')
    k,u=a.split('/');f=f'{K}{A[k]}-unite/{int(u):02d}.txt'
    s=open(f).read();n=s.count(e)
    if n!=1:print('?',n,a,e[:60]);continue
    open(f,'w').write(s.replace(e,y))
