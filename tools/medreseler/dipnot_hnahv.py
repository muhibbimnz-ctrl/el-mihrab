# (Molla Câmî)/(İbn Akīl) atıflarını [^n] dipnotuna çevirir. Kullanım: dipnot_hnahv.py serh/hnahvN.txt yerler.txt
# yerler.txt satırı: "satırno|kaynak kısaltması|yer|ne alındı"; C = Molla Câmî, A = İbn Akīl, K = Kâfiye
import sys,re
AD={'C':'Molla Câmî, el-Fevâidü’z-Ziyâiyye, c. ','A':'İbn Akīl, Şerhu’l-Elfiyye, ','K':'İbn Hâcib, el-Kâfiye, '}
f,y=sys.argv[1:]
L=open(f,encoding='utf8').read().split('\n')
Y={}
for l in open(y,encoding='utf8').read().split('\n'):
    if l.strip():
        n,k,yer,ne=l.split('|');Y[int(n)]=(k,yer,ne)
out=[];ky=[]
def bosalt():
    global ky
    out.extend(ky);ky=[]
for i,l in enumerate(L,1):
    if re.match(r'(## |p:|b:|oz:|g:)',l) or (l.startswith('# s.')):bosalt()
    if i in Y:
        k,yer,ne=Y[i]
        assert re.match(r'(k|kd|dk):',l),(i,l[:60])
        m=re.compile({'C':r' \(Molla Câmî\)\.?','A':r' \(İbn Akīl\)\.?','K':r'\.(?=\s|$)'}[k]).findall(l)
        ky.append(f"ky: {AD[k]}{yer} | {ne}");d=f'[^{len(ky)}]'
        if k=='K':l=l+d
        else:
            s=m[0];assert len(m)==1,(i,m)
            j=l.index(s);l=l[:j]+('.' if s.endswith('.') else '')+d+l[j+len(s):]
    out.append(l)
bosalt()
open(f,'w',encoding='utf8').write('\n'.join(out))
kalan=[i for i,l in enumerate(out,1) if re.search(r'\((Molla Câmî|İbn Akīl)\)',l)]
print('dipnot',len(Y),'kalan atıf',kalan)
