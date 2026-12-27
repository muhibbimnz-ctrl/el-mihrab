"""Safvet Dirâsesi Türkçe tefsirini Dünya Medreseleri'ne kitap olarak koyar (el-Mihrâb Tefsiri, anahtarı "mihrab").
Kullanım (depo kökünden, kur.py'den sonra): python3 tools/medreseler/kaynak/safvet/mds.py
YAYIN.txt sırası korunur (Fâtiha ve Amme cüzü, sonra Bakara …); ünite numarası okuyucunun kaydıdır, bu yüzden yeni üniteler hep sona eklenir ve eski sınırlar bozulmaz.
Yazar: data/medreseler/serh/mihrab.json, serh/mihrab/<n>.json; medreseler-veri.js OKU, SERH, KEL, TEF; medrese.js rafındaki sayı."""
import json,re,os
D='tools/medreseler/kaynak/safvet/';K='mihrab';Y='data/medreseler/serh/';AZ=1500   # bir ünitenin en çok kelimesi
oku=lambda f:open(f,encoding='utf-8-sig').read()
SURE=json.loads(re.search(r'^const SURE=(\[.*?\]);',oku('medreseler.js'),re.M)[1].replace('"',r'\"').replace("'",'"'))
SAR=re.search(r'const S_AR="(.*?)"',oku('safvet.html'))[1].split('|')
S=[];CI=[]
for l in oku(D+'YAYIN.txt').splitlines():
    if not l.strip() or l[0]==';':continue
    a=l.split(' | ');CI.append(a[2].strip())
    for x in a[0].split():
        i,_,j=x.partition('-');S+=range(int(i),int(j or i)+1)
esk=json.loads(oku(Y+K+'.json')) if os.path.exists(Y+K+'.json') else [];SN={}
for u in esk:SN.setdefault(u['s'],[]).append(u['b'])
def kel(x):return len(re.sub(r'\[\^\d+\]','',' '.join(x)).split())
okel=lambda o:kel([y if isinstance(y,str) else y[1] for z in('nu','lu','te','be','fa') for y in o.get(z,[])])
Z=[];ar=tr=0
for s in S:
    d=json.loads(oku(f'data/safvet-tr/{s}.json'));A=json.loads(oku(f'data/kk/{s}.json'))['a'];M=json.loads(oku(f'data/q/tr.yazir/{s}.json'))['a'];G=[]
    for o in d['o']:
        ye=o['n']==1 or (o['n']-1 in SN[s] if s in SN else sum(map(okel,G[-1]))+okel(o)>AZ)
        G.append([o]) if ye else G[-1].append(o)
    for i,g in enumerate(G):
        O=[]
        for o in g:
            y=[[' '.join(w[0].replace(' ','\u00a0') for w in A[n-1]['w']),M[n-1]['t'],[w[3] for w in A[n-1]['w']]] for n in range(o['n'],o['m']+1)]
            O.append({'n':o['n'],'m':o['m'],'bs':o['t'],'y':y,**{z:o[z] for z in('nu','lu','te','be','fa') if z in o},'d':o['d']});ar+=sum(len(q[0].split()) for q in y);tr+=okel(o)
        a,b=g[0]['n'],g[-1]['m'];ad=SURE[s];t=(ad+' sûresi' if len(G)==1 else f'{ad} {a}–{b}: {"; ".join(o["t"] for o in g[:2])}')
        Z.append({'s':s,'a':a,'b':b,'t':t,**({'h':'','ad':SAR[s-1]} if i==0 else {}),'g':d['g'] if i==0 else [],'d':d['d'] if i==0 else [],'o':O})
Y2=[{q:z[q] for q in('s','a','b','t')} for z in Z]
assert Y2[:len(esk)]==esk or all(p[q]==r[q] for p,r in zip(Y2,esk) for q in 'sab'),'eski ünite sınırı değişti'
os.makedirs(Y+K,exist_ok=True);W=lambda f,x:open(f,'w',encoding='utf8').write(x);J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
W(Y+K+'.json',J(Y2))
for n,z in enumerate(Z):W(f'{Y}{K}/{n}.json',J(z))
f='medreseler-veri.js';t=oku(f)
for a,v in(('OKU',len(Z)),('SERH',round((ar*2+tr)/130)),('KEL',ar)):
    m=re.search(r'const '+a+r'=(\{.*?\})',t);o=json.loads(m[1]);o[K]=v;t=t[:m.start(1)]+J(dict(sorted(o.items())))+t[m.end(1):]
c="mihrab:["+','.join("'"+x.replace("'",'’')+"'" for x in CI)+']';m=re.search(r'^const TEF=\{(.*)\};',t,re.M);b=re.sub(r",?mihrab:\[[^\]]*\]",'',m[1]);t=t[:m.start(1)]+b+','+c+t[m.end(1):];W(f,t)
f='medrese.js';t=oku(f);t,n=re.subn(r"(cSerh\('mihrab', '.*?', '.*?', )\d+\)",lambda m:f'{m[1]}{len(Z)})',t);W(f,t)
print(len(Z),'ünite',len(S),'sûre',ar,'Arapça',tr,'Türkçe kelime · cilt',len(CI),'· raf',n)
