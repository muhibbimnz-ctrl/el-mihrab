# okumada bulunan düzeltmeyi üniteye işler: stdin'de "NNN|eski|yeni" satırları; eski ibare o ünitede tam bir kere geçmelidir (cilt: ilk arg., yoksa 1)
import sys
c=sys.argv[1] if len(sys.argv)>1 else '1'
for l in sys.stdin:
    if '|' not in l:continue
    n,a,b=l.rstrip('\n').split('|');p=f'unite/{c}-{n}.txt';s=open(p,encoding='utf8').read()
    if s.count(a)!=1:print('OLMADI',n,s.count(a),a);continue
    open(p,'w',encoding='utf8').write(s.replace(a,b));print('tamam',n)
