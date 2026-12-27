"""Metni en çok 60 kelimelik öbeklere böler: ihtiyar-bol.py <cilt> → kaynak/ihtiyar-metin/<cilt>.obek (satır: no<TAB>ilk sayfa<TAB>son sayfa<TAB>metin; # b başlık).
Bölünme yeri paragraf ve cümle sonudur; âyetin içinden bölünmez. Bölme bir defa yapılır; ünite dosyaları öbekleri numarasıyla çağırır, sonradan metin düzeltilirse numaralar kaymasın diye --koru ile eski sınırlar kelime sayısıyla korunur."""
import re,sys,os
c=sys.argv[1];K='tools/medreseler/kaynak/ihtiyar-metin/';UST=60
kel=lambda w:bool(re.search('[\u0621-\u064a]',w)) and not re.fullmatch(r'‹.*›[،.؛:)]*',w)
W=[];pg='';bol=[]   # (kelime, sayfa, sonrası maliyeti, başlık)
bas=None
for l in open(K+c+'.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if l[:4]=='# s ':pg=l[4:];continue
    if l[:4]=='# b ':bas=l[4:];
    if l[0]=='#':continue
    l=re.sub(r' ?⁅.*?⁆','',l);T=l.split(' ')
    for i,w in enumerate(T):W.append([w,pg,None,bas if i==0 else None]);bas=None if i==0 else bas
    W[-1][2]=0
ay=0
for i,x in enumerate(W):
    w=x[0];ay+=w.count('﴿')-w.count('﴾')
    son=i+1<len(W) and W[i+1][0]
    if x[2]==0 and not re.search(r'[.؟»)﴾؛:]$',w):x[2]=8   # sayfa ortasında kesilen paragraf
    if x[2] is None:x[2]=1 if re.search(r'[.؟]$',w) else 3 if w[-1]=='؛' else 7 if w[-1] in '،:' else 60
    if x[2]==0 and w[-1]==':':x[2]=12
    if son and re.match(r'\(|قَالَ:$',son) and x[2]>2 and x[2]<60:x[2]-=2
    if ay>0:x[2]=500
# başlıkta zorunlu bölme
def dp(A):
    n=len(A);P=[0]
    for a in A:P.append(P[-1]+kel(a[0]))
    B=[(0,0)]+[(1e9,0)]*n
    for j in range(1,n+1):
        for i in range(j-1,-1,-1):
            L=P[j]-P[i]
            if L>UST:break
            m=B[i][0]+(A[j-1][2] if j<n else 0)+((L-46)/14)**2*(1 if L>46 else .8)+1
            if m<B[j][0]:B[j]=(m,i)
    r=[];j=n
    while j:r.append((B[j][1],j));j=B[j][1]
    return r[::-1]
S=[];seg=[]
for x in W:
    if x[3] and re.match('بَاب|كِتَاب|فَصْل|فصل|باب|كتاب',x[3]) and seg:S.append(seg);seg=[]
    seg.append(x)
S.append(seg);no=0
if '--koru' in sys.argv and os.path.exists(K+c+'.obek'):
    E=[len([w for w in l.rstrip('\n').split('\t')[3].split(' ') if kel(w)]) for l in open(K+c+'.obek',encoding='utf8') if l[0]!='#'];print('eski',len(E),'öbek',sum(E),'yeni',sum(kel(x[0]) for x in W))
    if sum(E)!=sum(kel(x[0]) for x in W):sys.exit('kelime sayısı değişti: eski sınırlar elle ayarlanmalı')
with open(K+c+'.obek','w',encoding='utf8') as f:
    if '--koru' in sys.argv:
        i=0
        for n in E:
            j=i;k=0
            while j<len(W) and (k<n or not kel(W[j][0])):k+=kel(W[j][0]);j+=1
            for x in W[i:j]:
                if x[3]:f.write(f'# {x[3]}\n')
            no+=1;f.write(f"{no}\t{W[i][1]}\t{W[j-1][1]}\t{' '.join(x[0] for x in W[i:j])}\n");i=j
    else:
        for s in S:
            for i,j in dp(s):
                for x in s[i:j]:
                    if x[3]:f.write(f'# {x[3]}\n')
                no+=1;f.write(f"{no}\t{s[i][1]}\t{s[j-1][1]}\t{' '.join(x[0] for x in s[i:j])}\n")
print(c,no,'öbek')
