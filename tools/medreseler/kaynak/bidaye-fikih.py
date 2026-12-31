"""Fıkıh bölümünün Bidâye verisi (depo kökünden): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/bidaye-fikih.py
Girdi: bidaye-unite/NN.txt (metin, tercüme, şerh; ml: satırları), bidaye-fikih/NN.txt (öbür sekmeler), bolumler.txt, terimler.txt.
Çıktı: data/fikih/ders/<bölüm>.json, data/fikih/terimler.json; data/fikih/meseleler.json'da yalnız bu meselelerin kayıtları (id değişmez, `ders` = bölüm anahtarı).
Her dipnot ibaresi sayfada, her âyet mushafta, her hadis kitabında, her sebep ibaresi metinde ve tercümede aranır; bulunamazsa yazılmaz, hata verir.
Yazı içi işaret: ⟦s|sebep ibaresi⟧ ⟦k|kaynak⟧. Terim ve imam adı sayfada (fikih-ders.js) işaretlenir."""
import re,json,os,sys,importlib.util
K='tools/medreseler/kaynak/';F=K+'bidaye-fikih/'
s=importlib.util.spec_from_file_location('a',K+'bidaye-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
KIS={'bid':'Bidâye','vai':'Vâilî','gum':'Gumârî','ist':'İstizkâr','hid':'Hidâye','bed':'Bedâi‘','mec':'Mecmû‘','mug':'Mugnî','kes':'Keşşâf','des':'Desûkī'}
HAD={'bukhari':'Buhârî','muslim':'Müslim','abudawud':'Ebû Dâvûd','tirmidhi':'Tirmizî','nasai':'Nesâî','ibnmajah':'İbn Mâce','malik':'Muvatta’'}
SURE=json.loads(re.sub(r"'",'"',re.search(r"SURE=(\[[^\]]*\])",open('medreseler.js',encoding='utf8').read())[1])) if re.search(r"SURE=(\[[^\]]*\])",open('medreseler.js',encoding='utf8').read()) else None
ER=0;SY={}
def hata(*x):
    global ER;ER+=1;print('HATA',*x)
kat=lambda x:' '.join(w for w in x.replace('ؤ','و').replace('ئ','ي').split() if len(w)>1)
def kay(t,yer):   # [[vai 1/79|ne|ibare]] → ⟦k|Vâilî 1/79⟧
    def f(m):
        y=[q.strip() for q in m[1].split('|')];k,p=y[0].split(' ')
        if len(y)==3:
            if k not in SY:SY[k]={a:kat(b) for a,b in A.yukle(k).items()}
            c=tuple(map(int,p.split('/')));an=kat(A.nz(y[2]))
            if an not in SY[k].get(c,''):hata(yer,y[0],y[2],[f'{a}/{b}' for (a,b),x in SY[k].items() if an in x][:5])
        return f' ⟦k|{KIS[k]} {p}⟧'
    return re.sub(r' ?\[\[(.+?)\]\]',f,t)
def isk(s):
    s=re.sub('[\u0610-\u061a\u064b-\u0655\u0657-\u066f\u0670\u06d6-\u06ed\u0640\u0656]','',s);return re.sub('[اأإآٱءى\u06cc\u0649]',lambda m:'ي' if m[0] in 'ى\u06cc' else '',s).replace('ؤ','و').replace('ئ','ي').replace(' ','')
KK={}
def ayet(r,q,yer):
    s,a=map(int,r.split(':'));KK.setdefault(s,json.load(open(f'data/kk/{s}.json',encoding='utf8'))['a']);W=[w[0] for w in KK[s][a-1]['w']];h=isk(q)
    for i in range(len(W)):
        for j in range(i+1,min(len(W),i+24)+1):
            if isk(''.join(W[i:j]))==h:return ' '.join(W[i:j])
    hata(yer,'ÂYET',r,q);return q
HA={}
def hd(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return ' '.join(re.findall('[\u0621-\u064a]+',t))
def hadis(k,q,yer):
    if k not in HA:HA[k]=[(x[0][-1] if isinstance(x[0],list) else x[0],' '+hd(x[1])+' ') for x in json.load(open(f'data/hadis/ara/{k}.json',encoding='utf8'))]
    n=next((a for a,t in HA[k] if ' '+hd(q)+' ' in t),None)
    if n is None:hata(yer,'HADİS',k,q)
    return n
def isaret(L,q,ar,yer):   # q ibaresini L'deki bir parçada bulup ⟦s|…⟧ içine alır
    sd=(lambda w:re.sub('[^\u0621-\u064a]','',re.sub('[أإآٱ]','ا',re.sub('[\u064b-\u065f\u0670\u0640]','',w)).replace('ى','ي').replace('ة','ه'))) if ar else (lambda w:re.sub(r'[^\w’‘]','',w))
    h=[x for x in map(sd,q.split()) if x]
    for i,t in enumerate(L):
        W=[(m.start(),m.end(),sd(m[0])) for m in re.finditer(r'\S+',t)];W=[w for w in W if w[2]]
        for j in range(len(W)-len(h)+1):
            if [w[2] for w in W[j:j+len(h)]]==h:
                a,b=W[j][0],W[j+len(h)-1][1];b-=len(re.search(r'[.,:;،؛]*$',t[a:b])[0]);L[i]=t[:a]+'⟦s|'+t[a:b]+'⟧'+t[b:];return
    hata(yer,'SEBEP İBARESİ YOK',q)
# 1) ünitelerden metin
def unite(u):
    O=[];m='-';o=None
    for l in open(f'{K}bidaye-unite/{u:02d}.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if l[:4]=='ml: ':m=l[4:].strip()
        elif l[:4]=='bs: ':o={'m':m if m!='-' else '','b':l[4:],'p':[],'t':[],'k':[]};O.append(o)
        elif l[:3]=='p: ':o['p'].append(l[3:])
        elif l[:3]=='t: ':o['t'].append(re.sub('^¶ ','',l[3:]))
        elif l[:3]=='k: ' or l[:4]=='kd: ':o['k'].append(kay(l.split(': ',1)[1].strip(),f'{u} ş'))
    return O
def meseleler(u):
    M={};x=None
    for l in open(f'{F}{u:02d}.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l or l[:2]=='# ':continue
        if l[:3]=='## ':
            i,b,a,alt=[q.strip() for q in l[3:].split('|')];x={'id':i,'b':b,'ar':a,'alt':alt,'u':u};M[i]=x;continue
        z,v=l.split(': ',1);y=f'{u} {x["id"]} {z}';P=[q.strip() for q in re.split(r'\|(?![^\[]*\]\])',v)]
        if z in('ak','it','mb'):x[z]=kay(v,y)
        elif z=='us':x.setdefault('us',[]).append(kay(v,y))
        elif z=='mz':assert len(P)==3 and P[0] in('hanefi','maliki','safii','hanbeli'),l;x.setdefault('mz',[]).append([P[0],P[1],kay(P[2],y)])
        elif z=='ob':assert len(P)==2,l;x.setdefault('ob',[]).append(P)
        elif z=='sb':x['sb']=P
        elif z=='st':assert len(P)==3,l;x.setdefault('st',[]).append(P)
        elif z=='dl':
            if P[0]=='ayet':assert len(P)==4,l;s,a=P[1].split(':');x.setdefault('dl',[]).append({'t':'ayet','ad':f'{SURE[int(s)]} {s}:{a}','u':f'./#{s}-{a}','ar':ayet(P[1],P[2],y),'iz':kay(P[3],y)})
            else:assert len(P)==5,l;n=hadis(P[1],P[2],y);x.setdefault('dl',[]).append({'t':'hadis','ad':f'{HAD[P[1]]} {n}','u':f'hadis.html#k={P[1]}&n={n}','ar':P[2],'tr':P[3],'iz':kay(P[4],y)})
        else:sys.exit('satır: '+l)
    for x in M.values():
        if [q[0] for q in x.get('mz',[])] not in([],['hanefi','maliki','safii','hanbeli']):hata(x['id'],'mezhep sırası')
        if bool(x.get('sb'))!=bool(x.get('st')):hata(x['id'],'sb ile st birlikte olur')
    return M
B=[];HEP={}
# kitaptaki sıra (medreseler.html#o-bidaye-<n>): metni olan ünite dosyaları
NO={u:n for n,u in enumerate(sorted(int(f[:2]) if len(f)==6 else int(f[:-4]) for f in os.listdir(K+'bidaye-unite') if f.endswith('.txt') and '\np: ' in open(K+'bidaye-unite/'+f,encoding='utf8').read()))}
for l in open(F+'bolumler.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip():continue
    i,ad,ar,ust,us=[q.strip() for q in l.split('|')];D={'id':i,'ad':ad,'ar':ar,'ust':ust,'o':[],'M':{},'n':{}}
    for u in map(int,us.split(',')):
        D['n'][u]=NO[u]
        O=unite(u);M=meseleler(u)
        for m,x in M.items():
            L=[o for o in O if o['m']==m]
            if not L:hata(m,'ünitede ml: yok')
            x['k']=[k for o in L for k in o.pop('k')]
            if x.get('sb'):
                for q,z,ara in((x['sb'][0],'p',1),(x['sb'][1],'t',0)):
                    T=[t for o in L for t in o[z]];isaret(T,q,ara,m);n=0
                    for o in L:o[z]=T[n:n+len(o[z])];n+=len(o[z])
                del x['sb']
            D['M'][m]=x;HEP[m]=(x,i,ust,L)
        for o in O:
            o['u']=u
            if o['m'] and o['m'] not in M:hata(u,o['m'],'meselesi yazılmamış')
            if not o.get('k'):o.pop('k',None)
        D['o']+=O
    B.append(D)
T=[]
for l in open(F+'terimler.txt',encoding='utf8'):
    if l[0]=='#' or not l.strip():continue
    P=[q.strip() for q in re.split(r'\|(?![^\[]*\]\])',l)];assert len(P)==7,l;T.append({'id':P[0],'ad':P[1],'ar':P[2],'tr':[q.strip() for q in P[3].split(',')],'ab':[q.strip() for q in P[4].split(',')],'m':P[5],'k':re.search(r'⟦k\|(.+?)⟧',kay(P[6],'terim '+P[0]))[1]})
if ER:sys.exit(f'{ER} hata, yazılmadı')
# 2) eski biçimdeki liste: soru.html, fetva, hac, siyer ve arama bu alanları okur
yal=lambda t:re.sub(r'\*\*','',re.sub(r' ?⟦k\|.+?⟧','',re.sub(r'⟦s\|(.+?)⟧',r'\1',t)));MS=json.load(open('data/fikih/meseleler.json',encoding='utf8'));ID={x['id']:x for x in MS};BD=json.load(open('data/fikih/bidaye.json',encoding='utf8'))['s'];NB=[hd(s[0]+' '+s[1]) for s in BD]
SIRA=[o['m'] for D in B for o in D['o'] if o['m']];SIRA=list(dict.fromkeys(SIRA));yeni=0
for n,m in enumerate(SIRA):
    x,bol,ust,L=HEP[m];mz={q[0]:q for q in x['mz']};nk=lambda t:t if t[-1] in '.!?' else t+'.'
    q=' '.join(re.findall('[\u0621-\u064a]+',re.sub('[\u064b-\u065f\u0670\u0640]','',yal(L[0]['p'][0])))[:9]);z=next((i for i,t in enumerate(NB) if hd(q) in t),None)
    if z is None:z=next((i for i,t in enumerate(NB) if hd(' '.join(q.split()[4:9])) in t),None)
    e=ID.get(m) or {};y={'id':m,'yol':[ust,x['alt']],'baslik':x['b'],'ar':x['ar'],'hanefi':nk(mz['hanefi'][1])+' '+yal(mz['hanefi'][2]),'mez':{k:[mz[k][1],yal(mz[k][2])] for k in('maliki','safii','hanbeli')},
      'sebep':' '.join(nk(s[0])+' '+s[1] for s in x.get('st',[])),'delil':[[d['t'],d['ad']+(' — '+d['tr'].split('.”')[0].rstrip('”')+'”' if d.get('tr') else ''),d['u'],yal(d['iz'])] for d in x.get('dl',[])],'usul':' '.join(yal(u) for u in x.get('us',[])),
      'metin':[k for k in e.get('metin',[]) if k[0]!='bidaye']+([['bidaye',z,q]] if z is not None else [])}
    if z is None:print('bidaye.json yeri bulunamadı',m)
    if e.get('ibare'):y['ibare']=e['ibare']
    y['ders']=bol
    if m in ID:MS[MS.index(ID[m])]=y
    else:
        yeni+=1;on=next((i for i,a in enumerate(MS) if n and a['id']==SIRA[n-1]),None);i=on+1 if on is not None else next(i for i,a in enumerate(MS) if a['yol'][0]==ust);MS.insert(i,y)
    ID[m]=y
yz=lambda f,v:open(f,'w',encoding='utf8').write(json.dumps(v,ensure_ascii=False,separators=(',',':')))
os.makedirs('data/fikih/ders',exist_ok=True)
for D in B:yz(f'data/fikih/ders/{D["id"]}.json',D)
yz('data/fikih/terimler.json',T);yz('data/fikih/ders/liste.json',[[D['id'],D['ad'],D['ar'],D['ust'],list(D['M'])] for D in B]);yz('data/fikih/meseleler.json',MS)
print(len(B),'bölüm',len(HEP),'mesele',yeni,'yeni',len(T),'terim · hata 0')
