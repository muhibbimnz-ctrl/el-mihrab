"""kaynak/envar.txt'yi kurar: $KAY/nur-ham.txt (Şâmile 1383, Nûru'l-envâr tarafı) + envar-plan.txt (üniteler) + envar-duzelt.txt (düzeltmeler)
envar-plan.txt: `cilt/sayfa | ünitenin ilk kelimeleri | Türkçe başlık`. envar-duzelt.txt: `ünite| eski => yeni # sebep` (harekesiz yazılabilir; ünitede bir yerde geçmeli; `=> -` siler)"""
import re,os
K=os.environ.get('KAY','/home/user/envar-kaynak')+'/';C='tools/medreseler/kaynak/envar'
s=open(K+'nur-ham.txt',encoding='utf8').read();s=re.sub(r'_{5,}[^⟦]*','\n',s)   # Şâmile'nin sayfa altı notları
s=re.sub(r'(?<=[}﴾»]) ?\(\d+\)','',s)   # Şâmile'nin not numaraları
s=s.replace('{','﴿').replace('}','﴾').replace('ک','ك').replace('ی','ي').replace('ھ','ه');HR='[\u0610-\u061a\u064b-\u065f\u0670\u0640]*'
def kal(e):
    e=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',e);return re.compile('(?<![\u0621-\u0652])'+''.join(r'(?:[\s:،؛.\-()«»]|⟦[^⟧]*⟧)+' if c==' ' else ('[اأإآٱ]' if c in 'اأإآٱ' else re.escape(c))+HR for c in e)+'(?![\u0621-\u064a])')
P=[]
for l in open(C+'-plan.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip():continue
    a,b,t=[x.strip() for x in l.split('|')];i=s.find(f'⟦{a}⟧');
    if i<0:print('SAYFA YOK',a);i=0
    m=kal(b).search(s,i);
    if not m:print("BULUNAMADI",l.strip()[:60]);continue
    P.append((m.start(),t))
    q=s.rfind('(',i,m.start()+1)
    if q>=0 and not s[q+1:m.start()].strip():P[-1]=(q,t)
[print('SIRA BOZUK',a[1],b[1]) for a,b in zip(P,P[1:]) if a[0]>=b[0]]
X={}
for l in open(C+'-duzelt.txt',encoding='utf8'):
    if l[0]!='#' and l.strip():u,r=l.split(' # ')[0].split('|',1);X.setdefault(int(u),[]).append([x.strip() for x in r.split('=>')])
o=["# Nûru'l-envâr, Molla Cîven (ö. 1130/1718); ( ) Nesefî'nin Menâr'ı. envar-metin.py kurar, elle değiştirilmez"]
for n,(a,t) in enumerate(P,1):
    x=s[a:P[n][0]] if n<len(P) else s[a:]
    for e,y in X.get(n,[]):
        r=kal(e);c=len(r.findall(x))
        if c!=1:print('DÜZELTME',n,'yer sayısı',c,e)
        x=r.sub(lambda _:'' if y=='-' else y,x,count=1)
    o.append(f'# {n}. {t}\n'+re.sub(r'\s+',' ',re.sub('⟦[^⟧]*⟧',' ',x)).strip())
    if __name__=='__main__' and n==len(P):print(len(P),'ünite')
open(C+'.txt','w',encoding='utf8').write('\n'.join(o)+'\n')
