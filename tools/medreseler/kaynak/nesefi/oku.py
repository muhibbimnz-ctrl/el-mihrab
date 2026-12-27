"""oku.py <sûre veya sûre-parça, ör. 3 / 3-96> a b : metin satırları (dosya satır no ile) ve ilgili nüsha farkları"""
import sys,re,importlib.util
s,_,ek=sys.argv[1].partition("-");s=int(s);a,b=map(int,sys.argv[2:4]);MF=f"{s:03d}"+(f"-{int(ek):03d}" if ek else "");D='tools/medreseler/kaynak/nesefi/metin/'
sp=importlib.util.spec_from_file_location('MK','tools/medreseler/kaynak/nesefi/metin-kur.py');MK=importlib.util.module_from_spec(sp);sp.loader.exec_module(MK)
c=None;T=[];n=0
for i,l in enumerate(open(f'{D}{MF}.txt',encoding='utf8'),1):
    l=l.strip();m=re.match(r'@\d+:(\d+)(?:-(\d+))?$',l)
    if m:c=(int(m[1]),int(m[2] or m[1]))
    if c and c[0]>=a and c[0]<=b:
        print(i,l) if not m else print(l);T+=MK.nz(l) if not m else [];n+=0 if m else len(l.split())
J=' '.join(T);print('KELİME',n);print('FARK')
for l in open(f'{D}{s:03d}.fark.txt',encoding='utf8'):
    k,_,x=l.strip().partition('\t');m=re.match(r'(.*?) ?\[(.*?)\] → \[(.*?)\] ?(.*)',x)
    if not m:continue
    o=m[1]
    if len(m[3].split())>7 or len(m[2].split())>7:continue
    if (o+' '+m[2]).strip() in J and (m[2]+' '+m[4]).strip() in J:print(k,x)
