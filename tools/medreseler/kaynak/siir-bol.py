"""Uzun p/t çiftini böler: python3 siir-bol.py <ünite> "<Arapça ikinci parçanın ilk kelimeleri>" "<Türkçe ikinci parçanın ilk kelimeleri>"; -l: uzun parçaları listeler."""
import sys,re,glob
if sys.argv[1]=='-l':
    for f in sorted(glob.glob('tools/medreseler/kaynak/siir-unite/[0-9]*.txt')):
        for l in open(f,encoding='utf8'):
            if l[:2]=='p:' and len(l.split())>int(sys.argv[2] if len(sys.argv)>2 else 55):print(f.split('/')[-1],len(l.split()),l[3:60])
    sys.exit()
f=f'tools/medreseler/kaynak/siir-unite/{sys.argv[1]}.txt';s=open(f,encoding='utf8').read()
for h,t in zip(('p','t'),sys.argv[2:4]):assert s.count(' '+t)==1,(h,s.count(' '+t))
L=s.split('\n')
for n,l in enumerate(L):
    if l[:3]=='p: ' and ' '+sys.argv[2] in l:
        a,b=l[3:].split(' '+sys.argv[2]);c,d=L[n+1][3:].split(' '+sys.argv[3]);c=re.sub(r'\s*//$','',c)
        L[n:n+2]=['p: '+a,'t: '+c,'p: '+sys.argv[2]+b,'t: '+sys.argv[3]+d];break
open(f,'w',encoding='utf8').write('\n'.join(L))
