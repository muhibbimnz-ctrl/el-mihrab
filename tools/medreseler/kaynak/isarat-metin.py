"""İşârâtü'l-merâm: ham metni kurar ve nüshayla karşılaştırır (depo kökünden): KAY=<klasör> python3 tools/medreseler/kaynak/isarat-metin.py [indir | kaynak | kur | 12 13 …]
indir: archive.org'daki .rar ve PDF'leri alır, .bok'ları açar ($KAY/isa; apt: unar mdbtools). kur: kaynak/isarat.txt (harekesiz, düzeltilmiş Halebî metni; hareke ünite dosyalarında konur).
Sayı verilirse o ünitenin okuma dosyası ekrana basılır: metin (|sayfa|), nüsha farkları, muhakkikin dipnotları, el-Usûlü'l-münîfe'nin harekeli ibaresi.
isarat-plan.txt: `sıra tahmini | ilk kelimeler | bölüm | başlık`. isarat-duzelt.txt: `sayfa| eski => yeni # sebep` (yeni boşsa söz çıkar)."""
import re,sys,os,csv,difflib,json,subprocess,urllib.parse,pickle
csv.field_size_limit(10**9)
K=os.environ.get('KAY','/home/claude/kay')+'/isa/';C='tools/medreseler/kaynak/isarat'
nz=lambda w:''.join(re.findall('[\u0621-\u064a]',re.sub('[أإآٱ]','ا',re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',w)).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')))
def indir():
    os.makedirs(K,exist_ok=True)
    for i,k,s,t in(('isharatal-maram_min_ibarat_al-imam','hal','البابي','36040'),('isharatal-maram_min_ibarat_al-imam_abi_hanifa_an-numan','ilm','العلمية','35851'),('al-usul_al-munif_lil-imam_abi_hanifa','usm','01. الأصول المنيفة للإمام أبي حنيفة','36043')):
        d=json.loads(subprocess.run(['curl','-sS','-m','60','https://archive.org/metadata/'+i],capture_output=True,text=True).stdout)
        for f in(x['name'] for x in d['files']):
            if f.endswith((s+'.rar',s+'.pdf')):
                o=K+k+f[-4:]
                for h in(d['d1'],d['d2']):
                    if os.path.exists(o) or subprocess.run(['curl','-sSf','-m','900','-o',o,f"https://{h}{d['dir']}/{urllib.parse.quote(f)}"]).returncode==0:break
        subprocess.run(['unar','-q','-f','-o',K+'bok_'+k,K+k+'.rar']);b=subprocess.run(['find',K+'bok_'+k,'-name','*.bok'],capture_output=True,text=True).stdout.strip()
        for x,y in(('b',''),('t','-t')):open(K+k+y+'.csv','wb').write(subprocess.run(['mdb-export',b,x+t],capture_output=True).stdout)
def yuk(k):
    D={}
    for r in csv.DictReader(open(K+k+'.csv',encoding='utf8')):
        if r['page'].isdigit():D[int(r['page'])]=D.get(int(r['page']),'')+r['nass'].replace('\u200d','').replace('\u200c','')
    return D
def tok(k,a,b,at=()):   # [kelime, sayfa, paragraf başı]
    D=yuk(k);T=[]
    for p in range(a,b+1):
        s=D.get(p,'').split('__________')[0]
        for l in s.split('\n'):
            l=l.strip()
            if not l or any(nz(l)==nz(x) for x in at) or re.fullmatch(r'\(?\d*\s*-?\s*إشارات المرام\)',l) or re.match(r'\(ص\)|مقدمة المصنف$|\[شرح الأصول',l):continue
            l=re.sub(r'^\(ش\):?','',l)
            if re.fullmatch(r'فصل:? ?\[[^\]]*\]',l):l='فصل'
            l=re.sub(r'\(\s*\d+\s*(\)|-)','',l);l=re.sub(r'\s+([،.؛:؟»)\]])',r'\1',l);l=re.sub(r'([«(\[])\s+',r'\1',l);n=1 if T and T[-1][0][-1:] in '.:؟' and T[-1][1]!=p or T and T[-1][1]==p or not T else 0
            for w in l.split():
                if nz(w):T.append([w,p,n]);n=0
                elif T:T[-1][0]+=w if w in '،.؛:؟»)]' else ''
    return T
def taban():
    B=[r['tit'] for r in csv.DictReader(open(K+'hal-t.csv',encoding='utf8'))];B=[re.sub(r'^فصل: ','',x) for x in B if '[' in x and 'فصل في' not in x]+['الله واحد لا من طريق العدد','المحققون من أهل السنة على نفى الجبر والقدر، وإثبات أمر بين الأمرين','الأعمال ثلاثة: فريضة، وفضيلة، ومعصية، وبيان كل منها','كلمة موجزة عن إمام أهل السنة الإمام أبي الحسن الأشعري']
    T=tok('hal',18,339,B)
    return T
def duzelt(T):
    f=C+'-duzelt.txt'
    for no,l in enumerate(open(f,encoding='utf8') if os.path.exists(f) else [],1):
        if not l.strip() or l[0]=='#':continue
        p,r=l.rstrip('\n').split(' # ')[0].split('|',1);e,_,y=r.partition('=>');q=[nz(x) for x in e.split() if nz(x)];y=y.split();p=int(p)
        I=[i for i,t in enumerate(T) if t[1] in(p,p+1) and [nz(x[0]) for x in T[i:i+len(q)]]==q];I=[i for i in I if T[i][1]==p]
        if len(I)>1:   # noktalama da ayırır
            I=[i for i in I if ' '.join(x[0] for x in T[i:i+len(q)])==e.strip()] or I
        if len(I)!=1:print('DÜZELTME',no,'yer',len(I),l.strip());continue
        i=I[0];T[i:i+len(q)]=[[w,p,T[i][2] if n==0 else 0] for n,w in enumerate(y)]
    U=[]   # bitişik ve hemzesiz yazım: لابد، لاشك، يجئ
    for t in T:
        w=re.sub('^([«(]*)([وف]?)لا(بد|شك)(?![\u0621-\u064a])',r'\1\2لا \3',t[0]).replace('يجئ','يجيء').split(' ')
        U+=[[x,t[1],t[2] if n==0 else 0] for n,x in enumerate(w)]
    return U
def plan(T):
    N=[nz(t[0]) for t in T];P=[]
    for l in open(C+'-plan.txt',encoding='utf8'):
        if l[0]=='#' or not l.strip():continue
        a,b,bo,c=[x.strip() for x in l.split('|')];q=[nz(x) for x in b.split()];I=[i for i in range(len(N)) if N[i:i+len(q)]==q and i>(P[-1][0] if P else -1)]
        if not I:print('PLAN YERİ YOK',l.strip());continue
        P.append((min(I,key=lambda x:abs(x-int(a))),bo,c))
    return P
def uniteler():
    T=duzelt(taban());P=plan(T);return T,P,[(T[a:(P[i+1][0] if i+1<len(P) else len(T))],bo,c) for i,(a,bo,c) in enumerate(P)]
if __name__=='__main__':
    if sys.argv[1:]==['indir']:indir();sys.exit()
    if sys.argv[1:]==['kaynak']:   # iki neşrin sayfaları dipnotlarıyla: isarat-ara.py anahtarları hlb (Halebî), ilb (İlmiyye), usm (el-Usûlü'l-münîfe)
        for k,a in(('hal','hlb'),('ilm','ilb'),('usm','usm')):
            open(os.path.dirname(K[:-1])+f'/{a}.txt','w',encoding='utf8').write('#META#Header#End#\n'+''.join(f"# {v.replace(chr(10),chr(10)+'# ')} PageV01P{q:03d}\n" for q,v in sorted(yuk(k).items())))
        sys.exit()
    T,P,U=uniteler()
    if sys.argv[1:]==['kur']:
        o=["# İşârâtü'l-merâm min ibârâti'l-İmâm, Kemâleddîn Ahmed el-Beyâzî (ö. 1098/1687). Esas: Yûsuf Abdürrezzâk neşri, Halebî, Kahire 1368/1949.","# ( ) el-Usûlü'l-münîfe, dışı şerh. isarat-metin.py kurar, elle değiştirilmez; düzeltmeler isarat-duzelt.txt, farklar isarat-notlar.txt"]
        for i,(u,b,c) in enumerate(U):o+=[f'# {i+1}. {c} (Halebî {u[0][1]}–{u[-1][1]})',' '.join(t[0] for t in u)]
        open(C+'.txt','w',encoding='utf8').write('\n'.join(o)+'\n')
        for i,(u,b,c) in enumerate(U):print(f'{i+1}. {c} | {b} | s. {u[0][1]}–{u[-1][1]} | {len(u)} kelime')
        print(len(U),'ünite',len(T),'kelime');sys.exit()
    X=tok('ilm',7,298);p=K+'isarat-fark.pkl'
    if os.path.exists(p) and os.path.getmtime(p)>max(os.path.getmtime(C+x) for x in('-duzelt.txt','-metin.py') if os.path.exists(C+x)):F=pickle.load(open(p,'rb'))
    else:F=difflib.SequenceMatcher(None,[nz(t[0]) for t in T],[nz(t[0]) for t in X],autojunk=False).get_opcodes();pickle.dump(F,open(p,'wb'))
    H=yuk('hal');US=re.sub(r'\s+',' ',' '.join(v.split('__________')[0] for q,v in sorted(yuk('usm').items()) if q>=8));UW=US.split();UN=[nz(x) for x in UW]
    for n in map(int,sys.argv[1:]):
        u,bo,c=U[n-1];a=P[n-1][0];b=a+len(u);o='';s=0
        for w,p_,pr in u:
            if p_!=s:o+=f' |{p_}|';s=p_
            o+=('\n' if pr and o else ' ')+w
        print(f'═══ {n}. {c} | {bo} | {len(u)} kelime\n{o}\n--- İLMİYYE FARKLARI (Halebî sayfası: Halebî → İlmiyye [İlmiyye sayfası])')
        for op,i,j,k,l in F:
            if op!='equal' and a<=i<b:
                e,y=' '.join(t[0] for t in T[i:j]),' '.join(t[0] for t in X[k:l])
                if nz(e.replace(' ',''))==nz(y.replace(' ','')) or nz(e)+nz(y) in('تعالي','رضيالله'):continue
                print(f'{T[i][1]}: {" ".join(t[0] for t in T[max(a,i-2):i])} «{e}» → «{y[:260]}» [{X[min(k,len(X)-1)][1]}]')
        print('--- MUHAKKİKİN DİPNOTLARI')
        for q in range(u[0][1],u[-1][1]+1):
            d=H[q].partition('__________')[2].strip()
            if d:print(f'|{q}|',re.sub(r'\s+',' ',d))
