"""metin-kur.py'den sonra çalışır: kelime ortasından bölünen parçaları birleştirir, metin-duzelt.txt'teki elle düzeltmeleri uygular.
metin-duzelt.txt:  s:a | eski => yeni   (yalnız müellif sözünde; boş 'yeni' siler)   veya  s:a = {âyet} müellif sözü …  (bütün âyet, kelime sayısıyla)
 s:a ~ {âyet} müellif sözü …  (bütün âyet; {…} harekesiz mushaf imlâsıyla, harf harf eşlenir)   ·   s:a < metin  (âyetin başına müellif sözü ekler)
'|' eşlemesinde hareke dikkate alınmaz."""
import json,re
D='tools/medreseler/kaynak/celaleyn/';M=json.load(open(D+'metin.json',encoding='utf8'));H='[\u064b-\u065f\u0670\u06d6-\u06ed]*'
def d(t):return re.sub('[\u064b-\u065f\u0670\u06d6-\u06ed]','',t)
SY={}
def ayt(k):
    s,a=map(int,k.split(':'))
    if s not in SY:SY[s]={z['n']:z['t'].lstrip('\ufeff') for z in json.load(open(f'data/q/quran-uthmani/{s}.json',encoding='utf-8-sig'))['a']}
    return SY[s][a]
n=0
for k,P in M.items():
    if k[:2]=='0:':continue
    K=[i for i,p in enumerate(P) if p[0]=='k']
    for i,j in zip(K,K[1:]):
        w=P[i][1].split(' ')[-1];b=P[j][1]
        m=re.match(f'^((?:[وفأبلك]{H})?)([إٱأءا]{H})$',w)
        if m and (w+b.split(' ')[0]) in ayt(k).split(' ') and w not in ayt(k).split(' '):
            u=P[i][1].split(' ')[:-1]+([m[1]] if m[1] else []);P[i][1]=' '.join(u);P[j][1]=m[2]+b;n+=1
        elif (w+b.split(' ')[0]) in ayt(k).split(' ') and w not in ayt(k).split(' '):
            m=re.match(f'^([وفأبلك]{H}|مِن?|عَن?)(.*)$',w)
            print('BÖLÜK',k,w,'|',b[:20])
    # sonraki parçanın başına kaymış kelime artıkları: الرب|وا
    for i,j in zip(K,K[1:]):
        w=P[i][1].split(' ')[-1];h=P[j][1].split(' ')[0]
        if d(h) in('وا','و۟ا') and (w+h) in ayt(k).split(' '):
            P[i][1]+=h;P[j][1]=P[j][1][len(h):].strip();n+=1
    M[k]=[p for p in P if p[1].strip()]
c=0
try:L=open(D+'metin-duzelt.txt',encoding='utf8').read().splitlines()
except FileNotFoundError:L=[]
for l in L:
    if not l.strip() or l[0]=='#':continue
    m=re.match(r'(\d+:\d+) (\||=|~|<) (.*)$',l);k=m[1]
    if m[2]=='=':
        W=ayt(k).split(' ');i=0;Q=[]
        for x in re.findall(r'\{[^}]*\}|[^{}]+',m[3]):
            if not x.strip():continue
            if x[0]!='{':Q.append(['m',x.strip()]);continue
            z=len(x.strip('{} ').split());g=[]
            while i<len(W) and (z or len(d(W[i]))==0 or not re.search('[\u0621-\u064a]',W[i])):
                if re.search('[\u0621-\u064a\u0671]',W[i]):z-=1
                g.append(W[i]);i+=1
            Q.append(['k',' '.join(g)])
        if i!=len(W):print('KELİME SAYISI TUTMADI',k,W[i:])
        M[k]=Q;c+=1;continue
    if m[2]=='<':
        if M[k][0]!=['m',m[3]]:M[k].insert(0,['m',m[3]])
        c+=1;continue
    if m[2]=='~':
        A=ayt(k)
        if int(k.split(':')[1])==1 and k.split(':')[0] not in('1','9') and len(A.split(' '))>4:A=' '.join(A.split(' ')[4:])
        i=0;Q=[]
        for x in re.findall(r'\{[^}]*\}|[^{}]+',m[3]):
            if not x.strip():continue
            if x[0]!='{':Q.append(['m',x.strip()]);continue
            z=d(x.strip('{}')).replace(' ','').replace('ـ','');g=''
            while i<len(A) and (z or d(A[i])in('','ـ') or A[i] in ' \u06d6\u06d7\u06d8\u06d9\u06da\u06db'):
                h=d(A[i]).replace('ـ','').strip()
                if h:
                    if h!=z[:1]:print('HARF TUTMADI',k,g[-20:],'|',A[i:i+12],'|',z[:12]);break
                    z=z[1:]
                g+=A[i];i+=1
            Q.append(['k',g.strip()])
        if A[i:].strip():print('ÂYET ARTTI',k,A[i:])
        M[k]=Q;c+=1;continue
    e,y=m[3].split('=>') if '=>' in m[3] else (m[3],'');e=e.strip();y=y.strip()
    for p in M[k]:
        if p[0]!='m':continue
        I=[i for i,x in enumerate(p[1]) if d(x)];z=d(p[1]);a=z.find(d(e))
        if a>=0 and not(y and d(y) in z and len(d(y))>len(d(e))):
            q=a+len(d(e));p[1]=re.sub(' +',' ',p[1][:I[a]]+y+(p[1][I[q]:] if q<len(I) else '')).strip();c+=1;break
    else:
        if not any(y and d(y) in d(p[1]) for p in M[k]):print('BULUNAMADI',l[:80])
    M[k]=[p for p in M[k] if p[1].strip()]
# {أ}ن{ألا …}: mushaf bitişik yazar; ayrılan hemze parçası düşürülür, 'ن' notu okunur hâle getirilir
for k,P in M.items():
    for i,p in enumerate(P):
        if p[0]=='m' and i+1<len(P) and P[i+1][0]=='k' and re.match('[أفإ]?[أإ]?ل[انم]',d(P[i+1][1])) :
            t=d(p[1])
            if re.match('(ن|أي بأن|بأن)( |$)',t):
                p[1]=re.sub('^ن[\u064b-\u0652]*( |$)',lambda m:'أن ' if re.match('ن مخفف',t) else '',p[1]).strip()
                if i and P[i-1][0]=='k':P[i-1][1]=re.sub('(^| )أ[\u064b-\u0652]*$','',P[i-1][1])
        if p[0]=='m':
            if i and P[i-1][0]=='k':p[1]=re.sub('^ه([\u064b-\u0652]*)(?=[ .،]|$)',r'ـه\1',p[1])
            p[1]=re.sub(r'(^| )(في|من|على|بن|إلى|عن)\. ',r'\1\2 ',p[1])
            if i==len(P)-1:p[1]=re.sub(r'((?:قال|كما قال)(?: الله)? تعالى|وهو)\.$',r'\1:',p[1])
    M[k]=[p for p in P if p[1].strip()]
json.dump(M,open(D+'metin.json','w',encoding='utf8'),ensure_ascii=False,indent=0,separators=(',',':'))
print('birleşen',n,'düzeltme',c)
