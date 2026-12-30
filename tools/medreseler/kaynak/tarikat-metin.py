"""et-Tarîkatü'l-Muhammediyye'nin metnini kurar: KAY=<klasör> python3 tools/medreseler/kaynak/tarikat-metin.py [kur|plan]
Esas $KAY/hlp.json: Halep neşrinin (1423/2002) Şâmile için hazırlanmış dizgisi (tarikat-indir.py hlp; mdbtools ve unar gerekir). Neşredenin dipnotu, köşeli ayraçlı başlığı ve hadis numarası alınmaz.
Düzeltmeler tarikat-duzelt.txt, ünite başları tarikat-plan.txt → tarikat.txt (harekesiz, ünite ünite; elle değiştirilmez)."""
import json,os,re,sys
D=os.path.dirname(os.path.abspath(__file__))+'/';K=os.environ['KAY']+'/'
hk=lambda t:re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t)
O=json.load(open(K+'hlp.json',encoding='utf8'));S={};E=0
for p in sorted(map(int,O)):
    if 12<=p<=428:
        t=re.sub(r'\([\d ]+\)',' ',hk(O[str(p)]['m']));t=re.sub(r'\[[^\[\]]*\]',' ',t);t=re.sub(r'\[[^\[\]]*\]',' ',t).replace('*',' ').replace('شي ء','شيء')
        S[p]=re.sub(r'\s+',' ',re.sub(r'[\[\]]',' ',t)).strip()
for l in open(D+'tarikat-duzelt.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip():continue
    p,r=l.split('|',1);a,b=(q.strip() for q in r.split('#')[0].split('=>'));p=int(p)
    if S[p].count(a)!=1:print('DÜZELTME YERİ',S[p].count(a),p,a);E+=1
    S[p]=S[p].replace(a,b)
T=' '.join(f'[{s}] '+S[s] for s in S)
U=[l.rstrip('\n').split('|') for l in open(D+'tarikat-plan.txt',encoding='utf8') if l.strip() and l[0]!='#'];B=[0]
for no,(ad,bas) in enumerate(U):
    if no:
        q=r'\s+(?:\[\d+\]\s+)?'.join(map(re.escape,bas.split()));m=[x.start() for x in re.finditer(q,T)]
        if len(m)!=1:print('ÜNİTE BAŞI',no+1,len(m),bas);E+=1
        B.append(m[0] if m else B[-1])
        if B[-1]<=B[-2]:print('SIRA',no+1,bas);E+=1
B.append(len(T));C=[]
for i,(ad,_) in enumerate(U):
    x=T[B[i]:B[i+1]];s1=[int(q) for q in re.findall(r'\[(\d+)\]',T[:B[i+1]-6 if i+1<len(U) else len(T)])];s0=[int(q) for q in re.findall(r'\[(\d+)\]',T[:B[i]+1])] or [12]
    x=re.sub(r'\s*\[\d+\]\s*',' ',x).strip();C.append((i+1,ad,len(re.findall('[\u0621-\u064a]+',x)),s0[-1],s1[-1]));U[i].append(x)
if 'plan' in sys.argv:print('| Ünite | Bahis | Kelime | Halep s. |\n|---|---|---|---|\n'+'\n'.join(f'| {a} | {b} | {c} | {d}–{e} |' for a,b,c,d,e in C))
print('kelime',sum(c[2] for c in C),'ünite',len(C),'hata',E,file=sys.stderr)
if 'kur' in sys.argv and not E:open(D+'tarikat.txt','w',encoding='utf8').write('# et-Tarîkatü’l-Muhammediyye: harekesiz metin (tarikat-metin.py kurar, elle değiştirilmez)\n'+'\n'.join(f'# {i+1}. {u[0]}\n{u[2]}' for i,u in enumerate(U))+'\n')
