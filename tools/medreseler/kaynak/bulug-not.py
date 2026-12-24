"""Şerhte dipnot verilen sayfaların listesi → kaynak/bulug-serh-notlar.txt (sayfanın başı + ne alındığı). Klasör: $KAY. Depo kökünden çalıştırılır."""
import glob,importlib.util,re,sys
def al(n):
    s=importlib.util.spec_from_file_location(n.replace('-','_'),f'tools/medreseler/kaynak/{n}.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
O=al('bulug-oku');K={v:k for k,v in al('bulug-kur').KAY.items()};o=['# BULÛĞU’L-MERÂM: okunan şerh sayfaları (dipnot listesi). Her satır: kaynak cilt/sayfa · ne alındı · sayfanın ilk sözleri','# Metinler: OpenITI (Şâmile numaralı). Bir sayfayı görmek için: bulug-oku.py KEY c/s'];X=0
for f in sorted(glob.glob('tools/medreseler/serh/bulug[0-9].txt')):
    for l in open(f,encoding='utf8'):
        if l[:2]=='##':o.append('\n'+l.strip())
        m=re.match(r'ky: (.*?), (?:s\. )?(\d+/\d+) \| (.*)',l)
        if m and m[1] in K:
            v,p=map(int,m[2].split('/'));t=[O.temiz(x) for a,b,x in O.yukle(K[m[1]]) if (a,b)==(v,p)]
            if not t:print('SAYFA YOK',l.strip());X=1;continue
            o.append(f'{K[m[1]]} {m[2]} · {m[3]} · «{max(t,key=len)[:110]}»')
open('tools/medreseler/kaynak/bulug-serh-notlar.txt','w',encoding='utf8').write('\n'.join(o)+'\n');print(len(o),'satır');sys.exit(X)
