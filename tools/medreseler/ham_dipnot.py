"""ham <klasör>/mN.txt → serh/<kitap>N.txt (python3 ham_dipnot.py <klasör> <kitap>): satır içi {{L 11|ne alındı}} dipnotlarını [^n] + ky: yapar"""
import re,glob,sys
KIS={'L':'Kutbüddîn er-Râzî, Levâmiu’l-esrâr, s. ','D':'Ahmednagerî, Düstûru’l-ulemâ, ','T':'Seyyid Şerîf el-Cürcânî, et-Ta‘rîfât, s. ','K':'Kutbüddîn er-Râzî, Tahrîru’l-kavâidi’l-mantıkıyye, s. ','KH':'Seyyid Şerîf el-Cürcânî, Hâşiye ale’t-Tahrîr, s. ','M':'Mağnisî, Muğni’t-tullâb, s. ','MK':'Teftâzânî, Şerhu’l-Makāsıd, 1/','MV':'Seyyid Şerîf el-Cürcânî, Şerhu’l-Mevâkıf, ','KS':'Tehânevî, Keşşâfü ıstılâhâti’l-fünûn, ','TC':'Nasîrüddîn et-Tûsî, Tecrîdü’l-mantık, s. ','B':'İbn Sehlân es-Sâvî, el-Basâiru’n-Nasîriyye, s. ','TL':'Teftâzânî, et-Telvîh, ','X':''}
for f in sorted(glob.glob(''+sys.argv[1]+'/m[0-9].txt')):
    O=[];buf=[];ky=[]
    def bos():
        global ky
        if ky:
            i=max(j for j,l in enumerate(O) if l[:2] in('k:','kd','dk','or','hd','| ') or l[:3] in('tb:',))
            O[i+1:i+1]=[f'ky: {a} | {b}' for a,b in ky];ky=[]
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if l.startswith('##') or l.startswith('oz:') or (l.startswith('p:') and O and not O[-1].startswith('p:')):bos()
        def r(m):
            s,_,w=m[1].partition('|');a,_,b=s.strip().partition(' ');t=(KIS[a]+b,w.strip())
            assert w.strip(),l
            if t not in ky:ky.append(t)
            return f'[^{ky.index(t)+1}]'
        O.append(re.sub(r' ?\{\{(.+?)\}\}',r,l))
    bos()
    n=re.search(r'm(\d)',f.split('/')[-1])[1]
    open(f'tools/medreseler/serh/{sys.argv[2]}{n}.txt','w',encoding='utf8').write('\n'.join(O)+'\n')
