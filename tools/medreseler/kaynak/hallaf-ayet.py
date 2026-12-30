"""Hallâf ünitelerindeki âyetleri mushaftan (data/kk) doğrular (depo kökünden): python3 tools/medreseler/kaynak/hallaf-ayet.py 2 3 …
1) p: içindeki ﴿…﴾ parçalarının sûre/âyetini bulur. 2) [[kur s/a|…|ibare]] ibaresi o âyette varsa hallaf-el-kaynak.txt'ye yazar.
Ünite yerine `m 34`: hallaf.txt'nin o ünitesindeki {…} parçaları."""
import sys,re,json
S={i:[' '.join(w[0] for w in a['w']) for a in json.load(open(f'data/kk/{i}.json',encoding='utf8'))['a']] for i in range(1,115)}
def isk(s):
    s=re.sub('[\u0610-\u061a\u064b-\u0655\u0656-\u066f\u0670\u06d6-\u06ed\u0640]','',s);s=re.sub('[اأإآٱءى\u06cc\u0649]',lambda m:'ي' if m[0] in 'ى\u06cc' else '',s).replace('ؤ','و').replace('ئ','ي')
    return re.sub('[^\u0621-\u064a]','',s).replace('ة','ه')
I={(s,a+1):isk(t) for s,x in S.items() for a,t in enumerate(x)}
gev=lambda x:x.replace('و','').replace('ي','')
def bul(q):
    h=isk(q);r=[k for k,t in I.items() if h in t]
    if not r:   # iki âyete yayılan veya imlâsı ayrı yazılan
        r=[(s,a) for (s,a),t in I.items() if (s,a+1) in I and h in t+I[(s,a+1)]] or [(s,a) for (s,a),t in I.items() if (s,a+2) in I and gev(h) in gev(t+I[(s,a+1)]+I[(s,a+2)])] or [k for k,t in I.items() if gev(h) in gev(t)]
    return r
E='tools/medreseler/kaynak/hallaf-el-kaynak.txt';A=sys.argv[1:]
if A[0]=='m':
    U=dict(re.findall(r'(?ms)^# (\d+)\. (.*?)(?=^# \d+\. |\Z)',open('tools/medreseler/kaynak/hallaf.txt',encoding='utf8').read()))
    for u in A[1:]:
        for q in re.findall(r'\{(.+?)\}',U[u],re.S):print(u,q[:70],bul(q)[:6])
    sys.exit()
el=open(E,encoding='utf8').read()
for u in A:
    t=open(f'tools/medreseler/kaynak/hallaf-unite/{int(u):02d}.txt',encoding='utf8').read()
    for q in re.findall('﴿(.+?)﴾',t):
        r=bul(q);print(u,'YOK' if not r else '',q[:60],r[:5])
        if r and not any(f'[[kur {s}/{a}' in t for s,a in r):print('   YERİ DİPNOTTA YOK')
    for s,a,ib in re.findall(r'\[\[kur (\d+)/(\d+)\|[^|]*\|([^\]]*)\]\]',t):
        ok=gev(isk(ib)) in gev(I[int(s),int(a)])
        if not ok:print('MUSHAFTA YOK',u,s,a,ib);continue
        l=f'kur {s}/{a}| {ib.strip()}'
        if l not in el:el=el.rstrip('\n')+'\n'+l+'\n'
open(E,'w',encoding='utf8').write(el)
