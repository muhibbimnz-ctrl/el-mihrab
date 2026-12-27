# onbak.py C ilk [son]: şerhin yuvarlak ayraçları en-Nukāye satırlarında sırayla var mı (ünite yazılmadan önce); uymayan yerleri sayfasıyla döker
import sys,re
C,a=sys.argv[1],int(sys.argv[2]);b=int(sys.argv[3]) if len(sys.argv)>3 else 9999
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه');return re.sub('[^ء-ي]','',t)
M='';Ş=[];pg=0;isr=[]
for l in open(f'metin-{C}.txt',encoding='utf8'):
    l=l.rstrip()
    if l[:2]=='@@':pg=int(l.split('/')[1]);continue
    if not a<=pg<=b:continue
    if l[:2]=='%%':isr.append((len(M),pg));M+=nz(l[3:])
    else:Ş.append((pg,l))
i=0
for pg,l in Ş:
    d=0
    for c in l:d+=(c=='(')-(c==')')
    if d:print(pg,'DENGESİZ',l[:70])
    for m in re.finditer(r'\(([^()]*)\)',l):
        w=nz(m[1])
        if not w:continue
        k=M.find(w,i,i+len(w)+40)
        if k<0:
            q=M.find(w,i,i+900);print(pg,'(',m[1][:90],')  bek:',M[i:i+30],'' if q<0 else f'… {q-i} sonra');
            if q>=0 and len(w)>7:i=q+len(w)
        else:
            if k-i>3:print(pg,'ATLANAN',M[i:k],'→',m[1][:30])
            i=k+len(w)
