"""Dipnot sayfalarını doğrular ve düzeltir (depo kökünden): KAY=… python3 tools/medreseler/kaynak/hallaf-coz.py 12 13 …
[[kar ?|ne alındı|ibare]] veya yanlış sayfa: ibare kaynakta tek yerde geçiyorsa sayfa yazılır (aynı öbekteki [[kar ?]] tekrarları da). Hiç bulunmayan ibarenin en yakın yeri gösterilir."""
import re,sys,importlib.util,difflib
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/hallaf-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
kat=lambda x:' '.join(w for w in x.replace('ؤ','و').replace('ئ','ي').split() if len(w)>1);TEK={'mus','nuc','isn','sas','tnk','met','dav','kal','mes','ris','ahm','fih','dlm','trf','buh','msl','ebd','tir','nes','mac','drm','byh','hkm','mlk','dkt'};SY={}
def yuk(k):
    if k not in SY:SY[k]={a:kat(b) for a,b in A.yukle(k).items()}
    return SY[k]
for u in sys.argv[1:]:
    f=f'tools/medreseler/kaynak/hallaf-unite/{int(u):02d}.txt';t=open(f,encoding='utf8').read();O=re.split(r'(?m)^(?=bs: )',t);kot=0
    for i,o in enumerate(O):
        for m in re.findall(r'\[\[(\w+) ([^\]|]+)\|([^\]|]*)\|([^\]]*)\]\]',o):
            k,p,ne,ib=m;B=yuk(k);q=kat(A.nz(ib))
            try:c=tuple(map(int,p.split('/'))) if '/' in p else (1,int(p))
            except ValueError:c=None
            if c in B and q in B[c]:continue
            y=[x for x in B if q in B[x] and x!=(0,0)]
            if c and len(y)>1:y=[min(y,key=lambda x:abs(x[0]-c[0])*999+abs(x[1]-c[1]))]
            if len(y)>=1:
                g=str(y[0][1]) if k in TEK else '%d/%d'%y[0]
                if len(y)>1:print('ÇOK YER',u,k,ib[:40],y[:6])
                O[i]=O[i].replace(f'[[{k} {p}|{ne}|{ib}]]',f'[[{k} {g}|{ne}|{ib}]]')
                if f'[[{k} {p}|' not in O[i]:O[i]=O[i].replace(f'[[{k} {p}]]',f'[[{k} {g}]]')
            else:
                kot+=1;w=q.split();en=(0,None,'')
                for x,b in B.items():
                    if c and abs(x[1]-c[1])>3 and c[0]!=1:continue
                    for z in range(len(w)-1):
                        r=b.find(' '.join(w[z:z+2]))
                        if r>=0:
                            n=0
                            while z+n<len(w) and ' '.join(w[z:z+n+1]) in b:n+=1
                            if n>en[0]:en=(n,x,b[max(0,r-60):r+110])
                print('YOK',u,k,p,'|',q,'→',en[1],en[2])
    open(f,'w',encoding='utf8').write(''.join(O));print(u,'bulunmayan',kot)
