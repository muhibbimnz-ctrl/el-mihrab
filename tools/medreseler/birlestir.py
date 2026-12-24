"""Hazır kitabı (metin + şerh + çalışma kitabı) TEK KİTAP hâline getirir; hiçbir şey yeniden yazılmaz.
Kullanım (depo kökünden):  python3 tools/medreseler/birlestir.py <kitap>|hepsi [--esleme] [--fark]
 Girdi : data/kitap/<k>.json, data/kitap/serh/<k>.json, data/kitap/calisma/<k>.json, (Binâ) bina_cetvel.json, (Emsile) medrese.js motoru
         tools/medreseler/tek/<k>.txt → yalnız eksik küçük parçalar ve düzeltmeler (aşağıda)
 Çıktı : data/medreseler/metin/<K>.json, data/medreseler/serh/<K>.json, data/medreseler/serh/<K>-et-<n>.json (10 ünitelik etkinlik parçaları)
         K: medreseler-veri.js anahtarı (ajurrumiyye→acur, kavaid→kavirab)
tek/<k>.txt:
 @@ 3                       ünite (0'dan)
 m: 0.4-0.7, 1.2            bu üniteye düşen paragraflar (bölüm.paragraf). Yazılmazsa şerh ve boşluk metinlerinden kendisi eşler
 q: 4, 7                    bu üniteye düşen kitap soruları (data/kitap/<k>.json > sorular sırası). Yazılmazsa benzerlikle eşler
 g: ünite girişi · oz: özet maddesi · w: 0.4 | كلمة = mânâ; كلمة = mânâ · s: soru | doğru | yanlış | yanlış | yanlış || izah
 h: 0.4 | paragrafın tamamı, harekeli  (kaynak metin harekesizse; harfleri kaynakla aynı olmalıdır, denetlenir)
 @@ duzelt
 cevap 1.4.0 | Alâmeti | doğru şık   (tahlil sorusunun cevabı: ünite.etkinlik.madde, 0'dan) · aciklama 7.1 | . | .   (kt notu şerh paragrafına döner)
 irab 3.9 | kelime: eski | yeni   (yalnız o kelimenin i‘râb satırında, hücre tam uyuşursa)
 metin 0.4 | eski | yeni    (tr, serh, not <bölüm>, baslik <bölüm>, cal <ünite>, soru <no>, unite <ünite>, giris, tanitim aynı biçimde; Emsile şerhinde yer adı bölüm anahtarıdır)
"""
import json,re,sys,os,subprocess,collections as C,math
AN={'ajurrumiyye':'acur','kavaid':'kavirab'};HEP='emsile bina maksud izzi avamil birgivi izhar zuruf kavaid ajurrumiyye katr kafiye'.split()
SARF={'emsile','bina','maksud','izzi'};PARCA=10
HR=re.compile('[\u0610-\u061a\u064b-\u065f\u0670\u0640]')
yal=lambda t:' '.join(re.findall('[\u0621-\u064a]+',HR.sub('',t)))
oku=lambda y:json.loads(open(y,encoding='utf8').read().replace('i\u0307','i'))   # Python'un İ→i̇ küçültmesinden kalan fazla nokta
def yazj(y,v):
    os.makedirs(os.path.dirname(y),exist_ok=True);json.dump(v,open(y,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
EMS=['muhtelife','mazi','maziM','maziN','maziMN','muz','muzM','muzN','muzMN','lam','lamM','lamma','lammaM','lan','lanM','emrG','emrGM','nehy','nehyM','emr','tekS','tekH','emrT','fail','meful','zaman','alet','tafdil','teaccub']
def tek(k):
    y=f'tools/medreseler/tek/{k}.txt';U=C.defaultdict(lambda:C.defaultdict(list));D=[];c=None
    if not os.path.exists(y):return U,D
    for no,l in enumerate(open(y,encoding='utf8'),1):
        l=l.strip()
        if not l or l[0]=='#':continue
        if l[:2]=='@@':c=l[2:].strip();continue
        if c=='duzelt':
            p=[x.strip() for x in l.split(' | ')];assert len(p)==3,f'{y}:{no}: üç alan ister';D.append(p+[no]);continue
        m=re.match(r'(m|q|g|oz|w|s|h): *(.*)',l);assert m and c is not None,f'{y}:{no}: tanınmayan satır';U[int(c)][m[1]].append((m[2],no))
    return U,D
def aralik(t):
    L=[]
    for x in t.split(','):
        x=x.strip()
        if not x:continue
        a,_,b=x.partition('-');a=tuple(map(int,a.split('.')));b=tuple(map(int,b.split('.'))) if b else a;assert a[0]==b[0],x;L+=[(a[0],j) for j in range(a[1],b[1]+1)]
    return L
def degis(v,a,b):
    if isinstance(v,str):return v.replace(a,b),v.count(a)
    if isinstance(v,list):r=[degis(x,a,b) for x in v];return [x[0] for x in r],sum(x[1] for x in r)
    if isinstance(v,dict):r={q:degis(x,a,b) for q,x in v.items()};return {q:x[0] for q,x in r.items()},sum(x[1] for x in r.values())
    return v,0
DOK=None
def dok():
    global DOK
    if DOK is None:DOK=json.loads(subprocess.run(['node','tools/medreseler/tek/emsile_dok.js'],capture_output=True,check=True).stdout)
    return DOK
def emsile_metin():
    """Emsile'nin metni motordan: her bölüm bir paragraf; altı model fiilin çekimi tablo"""
    O=dok();M=O['model'];N=M['نصر'];B=[];T={};SG=O['siga']
    for key in EMS:
        if key=='muhtelife':
            mh=N['mh'];B.append({'b':'الأمثلة المختلفة','tr_b':'Emsile-i muhtelife','p':[' '.join(x['f'] for x in mh)],'tr':['Kalıplar sırasıyla: '+', '.join(x['ad'] for x in mh)+'.']})
            R=list(M);ad=[[x['ad'],x['k']] for x in mh];z=[['Kalıp']+[M[r]['mh'][0]['f'] for r in R]]
            for i,(a,_) in enumerate(ad):z.append([a]+[next((y['f'] for y in M[r]['mh'] if y['ad']==a),'—') for r in R])
            T[0]=[{'b':'Muhtelife satırı, altı model fiille','t':z,'ck':1}];continue
        s=next(x for x in N['sec'] if x['key']==key);r=s['rows']
        B.append({'b':s['ar'],'tr_b':s['tr'],'p':['، '.join(x['f'] for x in r)+'.'],'tr':[s.get('note') or '; '.join(x['t'] for x in r)+'.']})
        L=[{'b':s['tr']+': «نَصَرَ»','t':[['Sîga','Arapçası']+([] if s.get('isim') else ['Türkçesi'])]+[[(x.get('lbl') or SG[x['si']][0]),x['f']]+([] if s.get('isim') else [x['t']]) for x in r],'ck':1}]
        R=[q for q in M if any(x['key']==key for x in M[q]['sec'])];Y={q:next(x for x in M[q]['sec'] if x['key']==key)['rows'] for q in R}
        L.append({'b':'Aynı kalıp, model fiillerle','t':[['Sîga']+[M[q]['mh'][0]['f'] for q in R if q!='نصر']]+[[(x.get('lbl') or SG[x['si']][0])]+[Y[q][i]['f'] for q in R if q!='نصر'] for i,x in enumerate(r)],'ck':1});T[len(B)-1]=L
    return B,T
def cekim_tablo(E):
    """çalışma kitabındaki 'cekim' etkinliği uygulama motoruna bağlıydı; aynı satırlar hazır tabloya yazılır"""
    s=dok()['cekim']['|'.join([E['kok'],str(E['bab']),E['bolum']])];SG=dok()['siga'];R=[]
    for r in s['rows']:
        a=r.get('si') or r['lbl'];bos=E['bos']=='hepsi' or a in E['bos'];R.append([SG[r['si']][0]+' '+SG[r['si']][1] if r.get('si') else r['lbl'],('?' if bos else '')+r['f']])
    return {**{q:E[q] for q in('tip','baslik','yon') if q in E},'alt':f'Kök: {" ".join(E["kok"])} · Bâb: {s["bab"]} · {s["tr"]}','satirlar':[['Sîga','Kelime']]+R}
def benzer(a,B):
    """a'ya en çok benzeyen B (tf-idf)"""
    kel=lambda t:[w for w in re.findall(r'\w+',HR.sub('',t).lower()) if len(w)>2]
    X=[C.Counter(kel(b)) for b in B];df=C.Counter(w for x in X for w in x);q=set(kel(a));n=len(B)
    p=[sum(math.log(1+n/df[w])*min(x[w],2) for w in q if w in x)/math.sqrt(1+sum(x.values())) for x in X];return max(range(n),key=lambda i:p[i])
def duz(v):
    if isinstance(v,str):return v
    if isinstance(v,(list,tuple)):return ' '.join(duz(x) for x in v)
    if isinstance(v,dict):return ' '.join(duz(x) for x in v.values())
    return ''
def birlestir(k,ayrinti=False,fark=False):
    U,DZ=tek(k);cal=oku(f'data/kitap/calisma/{k}.json');X=cal['uniteler'];sj=oku(f'data/kitap/serh/{k}.json');T={};TN=dict(dok()['tan'][k])
    if k=='emsile':B,T0=emsile_metin();S=[[sj[a]] for a in EMS];T={(i,0):v for i,v in T0.items()};Q=[];assert set(EMS)==set(sj)
    else:
        kj=oku(f'data/kitap/{k}.json');B=kj['bolumler'];S=sj['b'];Q=kj['sorular']
        if k=='bina':
            for G in oku('data/kitap/bina_cetvel.json')['gruplar']:
                for x in G['babs']:
                    a=tuple(map(int,x['ref'].split('.')));T.setdefault(a,[]).append({'b':f'{x["ad"]}: bâb cetveli','t':[['Özellik','Bu bâbda'],['Vezin',x['vezin']],['Misal',x['misal']],['Aslı',x['asl']]]+([['İlhâk',f'«{x["ilhak"]}» bâbına mülhak']] if x.get('ilhak') else [])+[['Ziyade',x['ziyade']],['Binâsı','Lâzım' if x['lazim'] else 'Müteaddî (çoğunlukla)']]+[[a_,b_] for a_,b_ in x['mh']],'ck':1})
    # eski sayfa düzenini anlatan hatırlatma cümlesi ("… altındaki Şerh kutusundadır") tek kitapta yersizdir
    for x in X:
        for e in x['etkinlik']:
            if e['tip']=='bilgi':e['p']=[t for t in e['p'] if not re.search(r'altındaki \*\*Şerh\*\* kutu',t)]
    for yer,a,b,no in DZ:
        t,_,r=yer.partition(' ');n=0
        if t in('metin','tr','serh'):
            i,j=(EMS.index(r),0) if r in EMS else tuple(map(int,r.split('.')))
            if t=='serh':S[i][j],n=degis(S[i][j],a,b)
            else:h=B[i]['p' if t=='metin' else 'tr'];h[j],n=degis(h[j],a,b)
        elif t=='irab':   # irab 3.9 | kelime: eski | yeni → yalnız o kelimenin i‘râb satırında
            i,j=map(int,r.split('.'));kl,_,es=a.partition(': ')
            for c in S[i][j]['ir']:
                for x in c['k']:
                    if x[0]==kl:
                        for q in range(1,len(x)):
                            if x[q]==es:x[q]=b;n+=1
        elif t=='cevap':   # cevap ünite.etkinlik.madde | alan adı | doğru şık → tahlil cevabını düzeltir, izahtaki eski sözü de değiştirir
            u_,e_,m_=map(int,r.split('.'));m=X[u_]['etkinlik'][e_]['maddeler'][m_]
            for y in m.get('alan',[]):
                if y[0]==a:
                    es=y[1][y[2]]
                    if b not in y[1]:y[1][next(q for q in range(len(y[1])) if q!=y[2])]=b
                    y[2]=y[1].index(b);m['a']=m.get('a','').replace(es,b);n+=1
        elif t=='aciklama':   # aciklama 7.1 | . | . → soru olmayan “kontrol” notu şerh paragrafı olur
            i,j=map(int,r.split('.'));q=S[i][j].pop('kt',[]);S[i][j].setdefault('k',[]).extend(q);n=len(q)
        elif t=='baslik':B[int(r)],n=degis({**B[int(r)]},a,b)
        elif t=='cal':X[int(r)]['etkinlik'],n=degis(X[int(r)]['etkinlik'],a,b)
        elif t=='unite':
            for q in('ad','ar','hedef','grup'):
                if q in X[int(r)]:X[int(r)][q],m=degis(X[int(r)][q],a,b);n+=m
        elif t=='soru':Q[int(r)],n=degis(Q[int(r)],a,b)
        elif t=='not':B[int(r)]['n'],n=degis(B[int(r)]['n'],a,b)
        elif t=='tanitim':TN,n=degis(TN,a,b)
        elif t=='giris':cal['giris'],n=degis(cal['giris'],a,b)
        else:raise SystemExit(f'tek/{k}.txt:{no}: tanınmayan yer {t}')
        if not n:raise SystemExit(f'tek/{k}.txt:{no}: bulunamadı: {a[:60]}')
    # sâkin harfin sonu iltikâ sebebiyle harekelenince (مِنَ الْ، عَنِ الْ، أَوِ الْ) alâmet yine sükûndur; «إِنِّي»deki kesre de yâ içindir, aslı fethtir
    AL={**{w:'sükûn üzere' for w in('مِنَ','مِنِ','عَنِ','أَنِ','أَوِ','أَمِ','قَدِ','هَلِ','بَلِ','لَكِنِ')},'إِنِّ':'feth üzere'}
    def alamet(v):
        if isinstance(v,dict):
            if isinstance(v.get('alan'),list) and v.get('k') in AL:
                for y in v['alan']:
                    e_=y[1][y[2]];d_=AL[v['k']]
                    if y[0]=='Alâmeti' and e_ in('feth üzere','kesr üzere') and e_!=d_:
                        if d_ in y[1]:y[2]=y[1].index(d_)
                        else:y[1][y[2]]=d_
                        v['a']=v.get('a','').replace(e_,d_);SAY[0]+=1
            for q in v.values():alamet(q)
        elif isinstance(v,list):
            if len(v) in(5,6) and v[0].__class__ is str and v[0] in AL and v[3] in('feth üzere','kesr üzere') and v[3]!=AL[v[0]]:v[3]=AL[v[0]];SAY[0]+=1
            for q in v:alamet(q)
    SAY=[0];alamet(S);alamet(X)
    P=[(i,j) for i,b in enumerate(B) for j in range(len(b['p']))];HL=[]
    for u in U:
        for t,no in U[u]['h']:
            a,_,v=t.partition('|');i,j=map(int,a.strip().split('.'));e_=yal(B[i]['p'][j]);y_=yal(v)
            if e_!=y_:
                import difflib;raise SystemExit(f'tek/{k}.txt:{no}: {a}harfleri kaynaktan farklı: '+str([(' '.join(e_.split()[p:q]),' '.join(y_.split()[r:s_])) for o_,p,q,r,s_ in difflib.SequenceMatcher(None,e_.split(),y_.split(),autojunk=False).get_opcodes() if o_!='equal'][:6]))
            HL.append((e_.split(),re.findall('[\u0621-\u0652\u0670]+',v)));B[i]['p'][j]=v.strip()
    if HL:   # metinden boşluk etkinlikleri de aynı harekeyi alsın
        HS=[[yal(w) for w in v] for _,v in HL]
        for x in X:
            for e in x['etkinlik']:
                if e['tip']!='bosluk' or not e.get('ar'):continue
                for m in e['maddeler']:
                    tam=m['s'].replace('___',' '+m['c'].split('|')[0]+' ');w=yal(tam).split()
                    for hv,(_,v) in zip(HS,HL):
                        q=next((q for q in range(len(hv)-len(w)+1) if hv[q:q+len(w)]==w),None)
                        if w and q is not None:
                            it=iter(v[q:q+len(w)]);say_=[0];n_=len(yal(m['c'].split('|')[0]).split());on=len(yal(m['s'].split('___')[0]).split());V=v[q:q+len(w)]
                            f=lambda t,L:(lambda I:re.sub('[\u0621-\u0652\u0670]+',lambda _:next(I),t))(iter(L))
                            m['s']=f(m['s'].split('___')[0],V[:on])+'___'+f(m['s'].split('___',1)[1],V[on+n_:]);m['c']='|'.join([f(m['c'].split('|')[0],V[on:on+n_])]+m['c'].split('|')[1:]);break
    # 1) metin → ünite
    yer={}
    if k=='emsile':yer={(i,0):i for i in range(len(EMS))}
    else:
        ix=C.defaultdict(set);DU={a:yal(B[a[0]]['p'][a[1]]) for a in P};E=C.defaultdict(C.Counter)
        for a in P:
            for q in('k','kd','is','sb','mi','ht','ns'):
                for x in S[a[0]][a[1]].get(q,[]):ix[x].add(a)
        for u,x in enumerate(X):
            if x.get('bolum') is None:continue
            for e in x['etkinlik']:
                if e['tip']=='bilgi':
                    for t in e['p']+e.get('kaide',[])+e.get('istisna',[]):
                        if len(ix.get(t,()))==1:E[next(iter(ix[t]))][u]+=3
                if e['tip']=='bosluk':
                    for m in e['maddeler']:
                        z=yal(m['s'].replace('___',m['c'].split('|')[0]));L=[a for a in P if len(z)>9 and z in DU[a]]
                        if len(L)==1:E[L[0]][u]+=1
        for a,c in E.items():yer[a]=max(sorted(c),key=lambda u:c[u])
        elle=set()
        for u in U:
            for t,_ in U[u]['m']:
                for a in aralik(t):assert a in set(P),(k,u,a);assert a not in elle,f'{k}: {a} iki üniteye yazılmış';elle.add(a);yer[a]=u
        UB=[x.get('bolum') for x in X]
        for n,a in enumerate(P):
            if a in yer:continue
            o=next((yer[b] for b in reversed(P[:n]) if b in yer and b[0]==a[0]),None);s=next((yer[b] for b in P[n:] if b in yer and b[0]==a[0]),None)
            if o is None and s is None:   # bölümü başlatan ünite; yoksa bölümden önce başlayan son ünite
                L=[i for i,x in enumerate(UB) if x==a[0]] or [max((i for i,x in enumerate(UB) if x is not None and x<=a[0]),key=lambda i:(UB[i],-i),default=0)];yer[a]=L[0]
            else:yer[a]=s if o is None else o
    PU=[[a for a in P if yer[a]==u] for u in range(len(X))]
    # 2) kitap soruları → ünite
    QU=[[] for _ in X];qe={}
    for u in U:
        for t,_ in U[u]['q']:
            for n in t.split(','):
                if n.strip():assert int(n) not in qe,(k,'soru iki kere',n);qe[int(n)]=u
    for n,q in enumerate(Q):
        if n not in qe:
            L=[u for u in range(len(X)) if any(a[0]==q['b'] for a in PU[u])];qe[n]=L[0] if len(L)==1 else L[benzer(q['s']+' '+q['k'][q['d']]+' '+q.get('a',''),[duz([[B[a[0]]['p'][a[1]],B[a[0]]['tr'][a[1]],S[a[0]][a[1]].get('k',[]),S[a[0]][a[1]].get('kd',[])] for a in PU[u]]) for u in L])]
        QU[qe[n]].append(n)
    # 3) üniteler
    Z=[];ET=[];G=[]
    for u,x in enumerate(X):
        o=[];W=C.defaultdict(list)
        for t,no in U[u]['w']:
            a,_,v=t.partition('|');a=(EMS.index(a.strip()),0) if a.strip() in EMS else tuple(map(int,a.strip().split('.')));assert a in PU[u],f'tek/{k}.txt:{no}: {a} bu ünitede değil ({PU[u]})'
            L=[[y.strip() for y in z.split(' = ')] for z in re.split(r'; *(?=[\u0621-\u064a])',v.strip())];assert all(len(z)==2 for z in L),f'tek/{k}.txt:{no}: w biçimi';W[a]+=L
        for a in PU[u]:
            s=S[a[0]][a[1]] or {};c={'p':[B[a[0]]['p'][a[1]]],'t':B[a[0]]['tr'][a[1]],'k':s.get('k',[])}
            if a[1]==0 or a==PU[u][0]:c['h']=[B[a[0]]['b'],B[a[0]]['tr_b']]
            if a[1]==0 and B[a[0]].get('n'):c['n']=[re.sub('</?b>','**',y) for y in B[a[0]]['n']]
            if W[a]:c['w']=W[a]
            for q in('kd','is','sb','mi','ht','ns','ir','th','kt'):
                if s.get(q):c[q]=s[q]
            tb=T.get(a,[])+s.get('tb',[])
            if tb:c['tb']=tb
            assert not set(s)-{'k','kd','is','sb','mi','ht','ns','ir','th','kt','tb'},set(s);o.append(c)
        s=[[Q[n]['s'],Q[n]['k'][Q[n]['d']]]+[y for i,y in enumerate(Q[n]['k']) if i!=Q[n]['d']]+[Q[n].get('a','')] for n in QU[u]]
        et=[];ko='';or_=[];ara=None
        for e in x['etkinlik']:
            t=e['tip']
            if t=='dy':ko+='d';s+=[[m['s'],'Doğru' if m['d'] else 'Yanlış','Yanlış' if m['d'] else 'Doğru',m.get('a','')] for m in e['maddeler']];continue
            if t=='ornek':ko+='o';or_.append(e);continue
            sorulu=t not in('bilgi','ara') and not(t=='ilal' and not any(str(y[2])[:1]=='?' for y in e['adimlar']));ko+='e' if sorulu else '-'
            et.append(cekim_tablo(e) if t=='cekim' else {q:v for q,v in e.items() if q!='irab'})
        for t,no in U[u]['s']:
            q,_,z=t.partition('||');q=[y.strip() for y in q.split('|')];assert len(q)>=4,f'tek/{k}.txt:{no}: şık az';s.append(q+[z.strip()])
        z={'a':x.get('ar') or '','t':x['ad'],'gr':x.get('grup',''),'he':x.get('hedef',[]),'g':[t for t,_ in U[u]['g']],'o':o,'s':s,'oz':[t for t,_ in U[u]['oz']],'al':[],'e':u//PARCA}
        if or_:z['om']=or_
        if not o:z['bl']=[e for e in x['etkinlik'] if e['tip']=='bilgi']
        if u==0:z['kg']=cal['giris'];z['pr']=cal['program'];z['tn']=TN
        Z.append(z);ET.append(et);G.append([sorted({a[0] for a in PU[u]}),ko])
    K=AN.get(k,k)
    for f in os.listdir('data/medreseler/serh'):
        if re.fullmatch(K+r'-et-\d+\.json',f):os.remove('data/medreseler/serh/'+f)
    yazj(f'data/medreseler/metin/{K}.json',[[z['a'] or z['t'],[p for q in z['o'] for p in q['p']]] for z in Z]);yazj(f'data/medreseler/serh/{K}.json',Z)
    for i in range(0,len(ET),PARCA):yazj(f'data/medreseler/serh/{K}-et-{i//PARCA}.json',ET[i:i+PARCA])
    if ayrinti:
        for u,x in enumerate(X):
            print(f'{u:>2} {x["ad"]} · bölüm {x.get("bolum")} · metin '+' '.join(f'{a[0]}.{a[1]}' for a in PU[u])+' · soru '+','.join(map(str,QU[u])))
    if fark:
        A=C.Counter(' '.join(yal(p) for b in B for p in b['p']).split());N=C.Counter(' '.join(yal(p) for z in Z for q in z['o'] for p in q['p']).split());print(k,'metin kelimesi: eski',sum(A.values()),'yeni',sum(N.values()),'eksik',dict(A-N),'fazla',dict(N-A))
    return dict(K=K,B=B,S=S,X=X,Q=Q,Z=Z,ET=ET,G=G,PU=PU,T=T,yeni={q:sum(len(U[u][q]) for u in U) for q in('g','oz','w','s','h')},duz=len(DZ),al=SAY[0])
def topla(L,q):return sum(len(x.get(q,[])) for x in L)
def say(k,r):
    """eski ↔ yeni sayımı; ayrıca eskideki her metin parçasının yenide aynen durduğunu denetler"""
    S=[x for b in r['S'] for x in b if x];O=[o for z in r['Z'] for o in z['o']];E=[e for x in r['X'] for e in x['etkinlik']];Y=[e for u in r['ET'] for e in u];s=[q for z in r['Z'] for q in z['s']]
    eskiT=C.Counter(e['tip'] for e in E);yeniT=C.Counter(e['tip'] for e in Y);dy=sum(len(e['maddeler']) for e in E if e['tip']=='dy');ek=sum(len(v) for v in r['T'].values())
    t={'metin paragrafı':(sum(len(b['p']) for b in r['B']),len(O)),'şerh izahı':(sum(topla(S,q) for q in('k','sb','mi','ns','ht')),sum(topla(O,q) for q in('k','sb','mi','ns','ht'))),'kaide':(topla(S,'kd'),topla(O,'kd')),'istisna':(topla(S,'is'),topla(O,'is')),'kelime tahlili':(topla(S,'th'),topla(O,'th')),'tam i‘râb':(topla(S,'ir'),topla(O,'ir')),'tablo':(topla(S,'tb')+ek,topla(O,'tb')),
       'etkinlik':(len(E),len(Y)+sum(len(z.get('om',[])) for z in r['Z'])+eskiT['dy']),'soru (kitap + doğru-yanlış)':(len(r['Q'])+dy,len(s)-r['yeni']['s'])}
    esk=set();
    def top(v,H):
        if isinstance(v,str):H.add(v)
        elif isinstance(v,(list,tuple)):[top(x,H) for x in v]
        elif isinstance(v,dict):[top(x,H) for q,x in v.items() if q not in('tip','kok','bolum','irab')]
    top([re.sub('</?b>','**',y) for b in r['B'] for y in b.get('n',[])],set());yen=set();top([r['B'],r['S'],r['X'],r['Q']],esk);top([r['Z'],r['ET']],yen);kay=[x for x in esk if re.sub('</?b>','**',x) not in yen and x.strip() and not x.startswith('Doğru mu, yanlış mı?')]
    return t,kay
def veri(R):
    """medreseler-veri.js: SERH (tahmini dakika), OKU, KEL ve GOC (eski adres ve kayıtlar için ünite haritası)"""
    y='medreseler-veri.js';s=open(y,encoding='utf8').read();O={q:json.loads(re.search(rf'^const {q}=(\{{.*?\}});',s,re.M)[1]) for q in('SERH','OKU','KEL')};m=re.search(r'^const GOC=(\{.*\});',s,re.M);G=json.loads(m[1]) if m else {}
    for k,r in R.items():
        K=r['K'];O['OKU'][K]=len(r['Z']);O['KEL'][K]=sum(len(p.split()) for z in r['Z'] for o in z['o'] for p in o['p']);O['SERH'][K]=round(len(duz([[{q:v for q,v in o.items() if q!='h'} for o in z['o']]+z['g']+z['oz'] for z in r['Z']]).split())/110+sum(len(e) for e in r['ET'])*1.5)
        G[K]={'c':k,'u':r['G']}
        if k=='emsile':G[K]['a']=EMS
        if k=='kafiye':   # OpenITI metninin eski 103 bölümü → yeni ünite
            A=json.loads(subprocess.run(['git','show','96b92419947d39502f008c9e574324b931fb51eb:data/medreseler/metin/kafiye.json'],capture_output=True,check=True).stdout);U_=[yal(' '.join(p for o in z['o'] for p in o['p'])) for z in r['Z']];W=[C.Counter(zip(u.split(),u.split()[1:],u.split()[2:])) for u in U_];E=[];son=0
            for a in A:
                w=yal(' '.join(a[1])).split();t=list(zip(w,w[1:],w[2:]));p=[sum(x in c for x in t) for c in W];b=max(range(len(p)),key=lambda i:p[i]) if t and max(p) else son;son=b;E.append(b)
            G[K]['e']=E
    for q,v in O.items():s=re.sub(rf'^const {q}=\{{.*?\}};',lambda m:f'const {q}='+json.dumps(dict(sorted(v.items())),ensure_ascii=False,separators=(',',':'))+';',s,count=1,flags=re.M)
    g='const GOC='+json.dumps(G,ensure_ascii=False,separators=(',',':'))+';'
    s=re.sub(r'^const GOC=.*$',lambda m:g,s,flags=re.M) if m else s.rstrip()+'\n/* tek kitap hâline getirilen çalışma kitapları (birlestir.py --veri yazar): c eski kimlik · u ünite başına [metnin eski bölümleri, eski etkinlik türleri: d doğru-yanlış, e cevaplı, o Kur’an örnekleri, - okunan] · a Emsile bölüm anahtarları · e Kâfiye’nin eski bölümleri */\n'+g+'\n'
    open(y,'w',encoding='utf8').write(s)
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x[0]!='-']
    R={}
    for k in(HEP if a==['hepsi'] else a):
        r=R[k]=birlestir(k,'--esleme' in sys.argv,'--fark' in sys.argv);t,kay=say(k,r)
        print(f'{k}: {len(r["Z"])} ünite ·',' · '.join(f'{q} {x}→{y}{"" if x==y else " !!"}' for q,(x,y) in t.items()),'· yeni yazılan',r['yeni'],'· düzeltme',r['duz'],'· alâmet',r['al'])
        bos=[u for u,z in enumerate(r['Z']) if not z['o']];eks=[u for u,z in enumerate(r['Z']) if z['o'] and not any(o.get('w') for o in z['o'])];print('  metinsiz ünite:',bos,'· kelimesiz:',len(eks),'· özetsiz:',sum(not z['oz'] for z in r['Z']),'· girişsiz:',sum(not z['g'] for z in r['Z']))
        if kay:print('  YENİDE BULUNMAYAN:',len(kay),[x[:50] for x in kay[:12]])
    if '--veri' in sys.argv:veri(R)
