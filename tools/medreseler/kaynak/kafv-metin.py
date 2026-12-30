"""Kafvü'l-eser'in metnini kurar: KAY=<klasör> python3 tools/medreseler/kaynak/kafv-metin.py [kur|plan]
Esas $KAY/kfs.jsonl (Şâmile 1531, sayfa sayfa), düzeltmeler kaynak/kafv-duzelt.txt, ünite başları kaynak/kafv-plan.txt → kaynak/kafv.txt (harekesiz, ünite ünite).
Harekeli metin ünitelerin p:/b: satırlarındadır; kafv-kur.py harekesini atıp bu dosyayla kelime kelime karşılaştırır."""
import json,os,re,html,sys
D=os.path.dirname(os.path.abspath(__file__))+'/';K=os.environ['KAY']+'/'
hk=lambda t:re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t)
S={}
for l in open(K+'kfs.jsonl',encoding='utf8'):
    x=json.loads(l);h=re.sub(r'<a [^>]*btn_tag.*?</a>','',x['h'],flags=re.S);P=[re.sub(r'\s+',' ',hk(html.unescape(re.sub('<[^>]+>','',p)))).strip(' -') for p in re.split(r'</p>|<br ?/?>',h)]
    S[x['s']]=' ¶ '.join(p for p in P if p)
for s in S:
    S[s]=re.sub(r' ?/ ?',' ',S[s]).replace('(والنجم','والنجم').replace(')','').replace('(','')
    S[s]=re.sub(r' ?\.\.\. ?',' ~ ' if s==42 else ' ',S[s]);S[s]=re.sub(' +',' ',S[s]).strip()
E=0
for l in open(D+'kafv-duzelt.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip():continue
    p,r=l.split('|',1);a,b=r.split('#')[0].split('=>');a,b=a.strip(),b.strip();p=int(p);n=S[p].count(a)
    if n<1:print('DÜZELTME YERİ YOK',p,a);E+=1
    S[p]=S[p].replace(a,b)
T=' '.join(('¶ ' if re.match('فصل ',S[s]) else '')+f'[{s}] '+S[s] for s in S)
nz=lambda t:re.sub('[أإآ]','ا',re.sub(r'\[\d+\]|[¶~]',' ',t))
U=[l.rstrip('\n').split('|') for l in open(D+'kafv-plan.txt',encoding='utf8') if l.strip() and l[0]!='#'];B=[0]
for no,(ad,bas) in enumerate(U):
    if no:
        q=r'\s+(?:¶\s+)?(?:\[\d+\]\s+)?(?:¶\s+)?'.join(map(re.escape,bas.split()));m=[x.start() for x in re.finditer(q,T)]
        if len(m)!=1:print('ÜNİTE BAŞI',no+1,len(m),bas);E+=1
        B.append(m[0] if m else B[-1])
B.append(len(T));C=[]
for i,(ad,_) in enumerate(U):
    x=T[B[i]:B[i+1]];s0=[int(q) for q in re.findall(r'\[(\d+)\]',T[:B[i]+6])];s1=[int(q) for q in re.findall(r'\[(\d+)\]',T[:B[i+1]])]
    w=len(re.findall('[\u0621-\u064a]+',x));C.append((i+1,ad,w,s0[-1] if s0 else 35,s1[-1]));x=re.sub(r'\s*\[\d+\]\s*',' ',x);U[i].append('\n'.join(q.strip() for q in x.split('¶') if q.strip()))
if 'plan' in sys.argv:print('| Ünite | Kelime | Baskı sayfası | Durum |\n|---|---|---|---|\n'+'\n'.join(f'| {a}. {b} | {c} | {d}–{e} | |' for a,b,c,d,e in C))
print('kelime',sum(c[2] for c in C),'ünite',len(C),'hata',E)
if 'kur' in sys.argv and not E:open(D+'kafv.txt','w',encoding='utf8').write('# Kafvü’l-eser fî safvi ulûmi’l-eser: harekesiz metin (kafv-metin.py kurar, elle değiştirilmez)\n'+'\n'.join(f'# {i+1}. {u[0]}\n{u[2]}' for i,u in enumerate(U))+'\n')
