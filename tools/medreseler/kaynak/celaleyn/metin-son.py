"""metin-kur.py'den sonra çalışır: kelime ortasından bölünen parçaları birleştirir, metin-duzelt.txt'teki elle düzeltmeleri uygular.
metin-duzelt.txt:  s:a | eski => yeni   (yalnız müellif sözünde; boş 'yeni' siler)   veya  s:a = {âyet} müellif sözü …  (bütün âyet)"""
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
    m=re.match(r'(\d+:\d+) (\||=) (.*)$',l);k=m[1]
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
    e,y=m[3].split('=>') if '=>' in m[3] else (m[3],'');e=e.strip();y=y.strip()
    for p in M[k]:
        if p[0]=='m' and e in p[1] and not(y and y in p[1] and len(y)>len(e)):p[1]=re.sub(' +',' ',p[1].replace(e,y)).strip();c+=1;break
    else:
        if not any(y and y in p[1] for p in M[k]):print('BULUNAMADI',l[:80])
    M[k]=[p for p in M[k] if p[1].strip()]
json.dump(M,open(D+'metin.json','w',encoding='utf8'),ensure_ascii=False,indent=0,separators=(',',':'))
print('birleşen',n,'düzeltme',c)
