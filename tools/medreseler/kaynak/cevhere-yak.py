"""Sayfada aynen bulunmayan anahtar ibareyi, aynı sayfadaki en yakın 2–4 kelimeyle değiştirir (benzerlik ≥ .72); bulamazsa söyler: python3 cevhere-yak.py <kitap> <ünite>"""
import re,sys,importlib.util,os,difflib
D=os.path.dirname(os.path.abspath(__file__));s=importlib.util.spec_from_file_location('a',D+'/cevhere-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
kat=lambda x:' '.join(w for w in x.replace('ؤ','و').replace('ئ','ي').split() if len(w)>1)
f=f'{D}/{sys.argv[1]}-unite/{int(sys.argv[2]):02d}.txt';t=open(f,encoding='utf8').read();H={}
def ara(m):
    k,p,n,an=m.groups();a=kat(A.nz(an))
    if k not in H:H[k]={x:kat(y) for x,y in A.yukle(k).items()}
    B=H[k];c=tuple(map(int,p.split('/'))) if '/' in p else None
    P=[x for x in B if (x==c if c else x[1]==int(p))]
    if any(a in B[x] for x in P):return m[0]
    en=(0,'',None)
    for x in P+[x for x in B if P and x[0]==P[0][0] and abs(x[1]-P[0][1])==1]:
        w=B[x].split();L=len(a.split())
        for q in {max(2,L-1),L}:
            for i in range(len(w)-q+1):
                y=' '.join(w[i:i+q]);r=difflib.SequenceMatcher(None,a,y).ratio()-(0 if x in P else .06)
                if r>en[0]:en=(r,y,x)
    if en[0]<.72 or len(en[1])<7:print('BULUNAMADI',k,p,'|',a,'| en yakın',en);return m[0]
    pp=p if en[2] in P else ('%d/%d'%en[2] if c else str(en[2][1]))
    print('değişti',k,p,'→',pp,'|',a,'→',en[1],round(en[0],2));return f'[[{k} {pp}|{n}|{en[1]}]]'
t=re.sub(r'\[\[(\w+) ([\d/]+)\|([^|\]]*)\|([^|\]]*)\]\]',ara,t);open(f,'w',encoding='utf8').write(t)
