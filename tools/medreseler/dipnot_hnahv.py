# (Molla Câmî)/(İbn Akīl) atıflarını [^n] dipnotuna çevirir. Kullanım: dipnot_hnahv.py serh/hnahvN.txt yerler.txt
# yerler.txt satırı: "satırno|kaynak kısaltması|yer|ne alındı"; C = Molla Câmî, A = İbn Akīl, K = Kâfiye, F = esas nüshanın Farsça hâşiyesi (yer: 's. 30')
import sys,re
AD={'C':'Molla Câmî, el-Fevâidü’z-Ziyâiyye, c. ','A':'İbn Akīl, Şerhu’l-Elfiyye, ','K':'İbn Hâcib, el-Kâfiye, ','F':'Esas nüshanın Farsça kenar hâşiyesi, '}
f,y=sys.argv[1:]
L=open(f,encoding='utf8').read().split('\n')
Y={}
for l in open(y,encoding='utf8').read().split('\n'):
    if l.strip():
        n,k,yer,ne=l.split('|');Y.setdefault(int(n),[]).append((k,yer,ne))
out=[];ky=[]
def bosalt():
    global ky
    out.extend(ky);ky=[]
for i,l in enumerate(L,1):
    if re.match(r'(## |p:|b:|oz:|g:)',l) or (l.startswith('# s.')):bosalt()
    for k,yer,ne in Y.get(i,[]):   # aynı satırda birden çok atıf olabilir; soldan sağa, K en sonda
        assert re.match(r'(k|kd|dk|g):',l),(i,l[:60])
        ky.append(f"ky: {AD[k]}{yer} | {ne}");d=f'[^{len(ky)}]'
        if k=='K':l=l+d
        else:
            m=re.search({'C':r' \(Molla Câmî\)\.?','A':r' \(İbn Akīl\)\.?','F':r' \(eski Farsça hâşiye\)\.?'}[k],l);assert m,(i,k)
            l=l[:m.start()]+('.' if m.group(0).endswith('.') else '')+d+l[m.end():]
    out.append(l)
bosalt()
open(f,'w',encoding='utf8').write('\n'.join(out))
kalan=[i for i,l in enumerate(out,1) if re.search(r'\((Molla Câmî|İbn Akīl|eski Farsça hâşiye|Molla Câmî, İbn Akīl)\)',l)]
print('dipnot',sum(map(len,Y.values())),'kalan atıf',kalan)
