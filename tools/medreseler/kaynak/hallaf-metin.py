"""Hallâf, İlmü usûli'l-fıkh'ın metnini kurar: KAY=<klasör> python3 tools/medreseler/kaynak/hallaf-metin.py [kur|plan]
Esas $KAY/met.jsonl (Şâmile 12380, birinci kitap, dijital sayfa 5-204), düzeltmeler hallaf-duzelt.txt (basılı sayfadan), ünite başları hallaf-plan.txt → hallaf.txt (harekesiz, ünite ünite).
Köşeli parantezli başlıklar Şâmile'nindir, atılır; basılı kitapta bulunan başlık düzeltme dosyasında ⟦…⟧ ile gösterilip metne alınır.
Müellifin dipnotu, işaretinin geçtiği paragrafın ardına ayrı satır olarak konur. Harekeli metin ünitelerin p: satırlarındadır; hallaf-kur.py harekesini atıp bu dosyayla karşılaştırır."""
import json,os,re,html,sys
D=os.path.dirname(os.path.abspath(__file__))+'/';K=os.environ['KAY']+'/'
hk=lambda t:re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t)
RK='\u0660-\u0669';E=0;S={}
for l in open(K+'met.jsonl',encoding='utf8'):
    x=json.loads(l)
    if not 5<=x['id']<=204:continue
    h=re.sub(r'<a [^>]*btn_tag.*?</a>','',x['h'],flags=re.S);h=re.sub(r'<hr[^>]*>|<p class="hamesh"[^>]*>','</p>‖',h)
    P=[re.sub(r'\s+',' ',hk(html.unescape(re.sub('<[^>]+>','',p)))).strip() for p in re.split(r'</p>|<br ?/?>',h)]
    P=[p for p in P if re.search('[\u0621-\u064a]',p) and not re.fullmatch(r'\[.*\]',p)]
    DN={};G=[];son=None
    for p in P:
        if '‖' in p or son:
            p=p.replace('‖','').strip();m=re.match(f'([{RK}]) (.*)',p)
            if m:son=m[1];DN[son]=m[2]
            elif son:DN[son]+=' '+p
            else:DN[son:='=']=p
        else:G.append(p)
    S[x['s']]=(G,DN)
DZ={}
for l in open(D+'hallaf-duzelt.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip():continue
    p,r=l.rstrip('\n').split('|',1);a,b=r.split('#')[0].split('=>');DZ.setdefault(int(p),[]).append((a.strip(),b.strip()))
T=''
for s in sorted(S):
    G,DN=S[s];t=' ¶ '.join(G)
    for a,b in DZ.get(s,[]):
        n=t.count(a);d=[k for k in DN if a in DN[k]]
        if n+len(d)!=1:print('DÜZELTME YERİ',s,n+len(d),a);E+=1
        t=t.replace(a,b)
        for k in d:DN[k]=DN[k].replace(a,b)
    R=[]
    for q in t.split(' ¶ '):
        m=re.findall(f'(?<=[\u0621-\u064a])([{RK}])(?![{RK}])',q);q=re.sub(f'(?<=[\u0621-\u064a])[{RK}](?![{RK}])','',q)
        z=re.search(f'(?<=[\u0621-\u064a]) ([{RK}]):?$',q)   # başlıkta işaret aralıklıdır: «الإجماع ١»
        if not m and z and z[1] in DN and len(q.split())<9:m=[z[1]];q=q[:z.start()]
        R.append(q)
        for k in m:
            if DN.get(k):R.append('‡ '+DN.pop(k))
    if [v for v in DN.values() if v]:print('DİPNOTUN İŞARETİ YOK',s,DN);E+=(s<=int(os.environ.get('SON','0')))
    T+=f' [{s}] '+' ¶ '.join(R)+('' if re.search(r'[.:؟»"]\s*$',R[-1]) else ' ~')
T=re.sub(r' ~( \[\d+\]) ',r'\1 ',T);T=re.sub(r'([.:؟»"])( \[\d+\]) ',r'\1\2 ¶ ',T);T=T.replace('⟦','').replace('⟧','')
U=[l.rstrip('\n').split('|') for l in open(D+'hallaf-plan.txt',encoding='utf8') if l.strip() and l[0]!='#'];B=[0]
for no,(ad,bas) in enumerate(U):
    if no:
        q=r'\s+(?:¶\s+)?(?:\[\d+\]\s+)?(?:¶\s+)?'.join(map(re.escape,bas.split()));m=[x.start() for x in re.finditer(q,T)]
        if len(m)!=1:print('ÜNİTE BAŞI',no+1,len(m),bas);E+=1
        B.append(m[0] if m else B[-1])
B.append(len(T));C=[]
for i,(ad,_) in enumerate(U):
    x=T[B[i]:B[i+1]];s0=[int(q) for q in re.findall(r'\[(\d+)\]',T[:B[i]+6])];s1=[int(q) for q in re.findall(r'\[(\d+)\]',T[:B[i+1]])]
    w=len(re.findall('[\u0621-\u064a]+',x));C.append((i+1,ad,w,s0[-1] if s0 else 9,s1[-1]));x=re.sub(r'\s*\[\d+\]\s*',' ',x);U[i].append('\n'.join(q.strip() for q in x.split('¶') if q.strip()))
if 'plan' in sys.argv:print('| Ünite | Bahis | Kelime | Sayfa |\n|---|---|---|---|\n'+'\n'.join(f'| {a} | {b} | {c} | {d}–{e} |' for a,b,c,d,e in C))
print('kelime',sum(c[2] for c in C),'ünite',len(C),'hata',E)
if 'kur' in sys.argv and not E:open(D+'hallaf.txt','w',encoding='utf8').write('# İlmü usûli’l-fıkh (Abdülvehhâb Hallâf): harekesiz metin (hallaf-metin.py kurar, elle değiştirilmez)\n'+'\n'.join(f'# {i+1}. {u[0]}\n{u[2]}' for i,u in enumerate(U))+'\n')
