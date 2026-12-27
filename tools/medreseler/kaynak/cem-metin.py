"""Metni kurar (depo kökünden): KAY=… python3 tools/medreseler/kaynak/cem-metin.py → kaynak/cem.txt
Girdi: $KAY/cem-hiza.pkl (cem-hizala.py), cem-plan.txt (üniteler), cem-duzelt.txt (eski => yeni # sebep; harekeli metinde, ünite numarasıyla: `12| eski => yeni # sebep`).
Her ünite önce Sübkî'nin ibaresini bütün olarak (hepsi parantez içinde), sonra şerhle birlikte verir. ( ) Sübkî, dışı Mahallî, ﴿﴾ âyet."""
import re,pickle,os,sys
K=os.environ.get('KAY','/home/claude/kay')+'/';C='tools/medreseler/kaynak/cem'
D=pickle.load(open(K+'cem-hiza.pkl','rb'));T=D['T'];mno=D['mno'];pg=D['pg']
def nz(w):
    w=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',w);w=re.sub('[أإآٱ]','ا',w).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return ''.join(re.findall('[\u0621-\u064a]',w))
N=[nz(x[0]) for x in T];MI=[i for i,x in enumerate(T) if x[1]];MN=[N[i] for i in MI]
P=[]
for l in open(C+'-plan.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip():continue
    a,b,c=[x.strip() for x in l.split('|')];a=int(a)
    if b=='-':P.append((0,c));continue
    q=''.join(nz(x) for x in b.split());ad=[]
    for j in range(len(MI)):
        if MI[j]<=P[-1][0]:continue
        if MI[j]>a+900:break
        t='';u=j
        while len(t)<len(q) and u<len(MI):t+=MN[u];u+=1
        if t==q:ad.append(MI[j])
    ok=min(ad,key=lambda x:abs(x-a)) if ad else None
    if ok is None:print('PLAN YERİ YOK',l.strip());continue
    P.append((ok,c))
if any(P[i][0]>=P[i+1][0] for i in range(len(P)-1)):print('SIRA BOZUK',[P[i+1] for i in range(len(P)-1) if P[i][0]>=P[i+1][0]])
def kur(a,b):
    o='';mt=ay=0
    for i in range(a,b):
        w,m,y,n,bk=T[i][:5];s=' ' if o else ''
        if ay and not y:o+='﴾';ay=0
        if mt and not m:o+=')';mt=0
        o+=pend if i>a else '';o+=s
        if m and not mt:o+='(';mt=1
        if y and not ay:o+='﴿';ay=1
        o+=bk+w;pend=n
        if ay and i in D['ref']:o+='﴾';ay=0
    if ay:o+='﴾'
    if mt:o+=')'
    return o+pend
U=[kur(a,(P[i+1][0] if i+1<len(P) else len(T))) for i,(a,_) in enumerate(P)]
HR='[\u0610-\u061a\u064b-\u065f\u0670\u0640]*'
def kal(e):   # eski söz harekesiz de yazılabilir; harekeye bakılmadan aranır
    e=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',e)
    return re.compile('(?<![\u0621-\u0652])'+''.join(re.escape(c)+HR for c in e)+'(?![\u0621-\u064a])')
X={}
if os.path.exists(C+'-duzelt.txt'):
    for no,l in enumerate(open(C+'-duzelt.txt',encoding='utf8'),1):
        l=l.rstrip('\n')
        if not l.strip() or l[0]=='#':continue
        l=l.split(' # ')[0];u,r=l.split('|',1);X.setdefault(int(u),[]).append((no,*[x.strip() for x in r.split('=>')]))
MX={}
for i in range(len(U)):
    for no,e,y in X.get(i+1,[]):
        if e[:3]=='ص: ':MX.setdefault(i,[]).append((no,e[3:],y));continue
        r=kal(e);c=len(r.findall(U[i]))
        if c!=1:print('DÜZELTME',i+1,no,'yer sayısı',c,e[:70])
        U[i]=r.sub(lambda _:y,U[i],count=1)
    U[i]=re.sub(r'\)( ?[،.؛:]?) ?\(',lambda m:m[1].strip()+' ',U[i]) if 0 else U[i]
def matn(i):
    L=re.findall(r'\(([^()]*)\)',U[i]);s=re.sub(r'\s+',' ',' '.join(L)).strip()
    s=re.sub(r'(^| )([وف])[\u064b-\u0652]? (?=[\u0621-\u064a])',lambda m:m[1]+m[2]+'َ',s)
    for no,e,y in MX.get(i,[]):
        r=kal(e)
        if len(r.findall(s))!=1:print('METİN DÜZELTMESİ',i+1,no,len(r.findall(s)),e[:60])
        s=r.sub(lambda _:y,s,count=1)
    return s
if __name__=='__main__':
    o=["# Cem'u'l-cevâmi' (جمع الجوامع), Tâceddîn es-Sübkî (ö. 771/1370); Celâleddîn el-Mahallî'nin (ö. 864/1459) şerhiyle","# ( ) Sübkî, dışı Mahallî. Nüshalar ve farklar: cem-notlar.txt. cem-metin.py kurar, elle değiştirilmez."]
    for i,(a,c) in enumerate(P):
        m=matn(i);o+=[f'# {i+1}. {c}']+([f'({m})'] if m else [])+[U[i]]
    open(C+'.txt','w',encoding='utf8').write('\n'.join(o)+'\n')
    W=[len(u.split()) for u in U];print(len(P),'ünite',sum(W),'kelime; en büyük',sorted(((w,i+1) for i,w in enumerate(W)),reverse=True)[:12],'en küçük',sorted((w,i+1) for i,w in enumerate(W))[:8])
