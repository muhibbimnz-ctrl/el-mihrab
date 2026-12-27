"""Sayfa aralığındaki nüsha farkları: minhactalib-fark.py 1/114 1/138  (A=Dârü'l-Kütübi'l-İlmiyye 1994, B=Dârü'l-Fikr 2005, C=Dârü'l-Ma'rife). Metni de basar: -m"""
import sys,json
p=lambda x:tuple(map(int,x.split('/')));a,b=p(sys.argv[1]),p(sys.argv[2])
if '-m' in sys.argv:
    for y,m in json.load(open('/home/claude/kay/metin-yer.json')):
        if a<=p(y)<=b:print(f'[{y}]',m.replace('\n',' '))
R={}
for l in open('/home/claude/kay/fark.txt'):
    if l[0]=='=':continue
    k,y=l.split(' ',2)[:2]
    if a<=p(y)<=b:R.setdefault(y+' '+l.split('| ',1)[1].strip(),[]).append(k)
for x,k in R.items():print('+'.join(k),x)
