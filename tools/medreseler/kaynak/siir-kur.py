"""el-Muallakātü’s-seb‘ (Zevzenî şerhiyle): siir-unite/NN.txt → serh/siir.json ve metin/siir.json. telhis-kur.py’den uyarlandı; satır türleri oradadır.
Farkı: `p:` satırında harekeli metnin kendisi yazılır, siir-ham.txt ile karşılaştırılır. Şairin beyti ({mısra ~ mısra}), şerhteki şâhid {mısra ~ mısra}. `atla:` Zevzenî’nin olmayan söz.
Kullanım: [CIKTI=…] python3 tools/medreseler/kaynak/siir-kur.py siir [--ara]"""
import sys,re,glob,os,json,functools,html,difflib
K=sys.argv[1];B='tools/medreseler/kaynak/';KL=B+K+'-unite/';CK=os.environ.get('CIKTI','data/medreseler');KAYD=os.environ.get('KAY','/home/claude/kay')+'/'
KY=json.load(open(KL+'kaynak.json',encoding='utf8'));ER=0
def hata(*a):
    global ER;ER+=1;print('HATA',*a)
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed«»\u200c]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ﷺ','').replace('ک','ك').replace('ی','ي')
    return ' '.join(re.findall('[\u0621-\u064a]+',t))
# --- metin: ham nüsha (siir-ham.txt) kelime kelime denetler; harekeli metin ünitededir ---
DZ={}
for l in open(B+K+'-duzelt.txt',encoding='utf8') if os.path.exists(B+K+'-duzelt.txt') else []:
    if '|' in l and l[0]!='#':y,a,b,*_=[x.strip() for x in l.split('|')];DZ.setdefault(y,[]).append([a,b,0])
W=[];YR=[]
BY={}
for l in open(B+K+'-ham.txt',encoding='utf8'):
    m=re.match(r'\[([\d.]+)\|(\d+)\] (.*)',l);BY.setdefault(m[1],[]).append((m[2],m[3]))
for y,L in BY.items():
    for d in DZ.get(y,[]):
        for n,(s_,x) in enumerate(L):
            if d[0] in x:L[n]=(s_,x.replace(d[0],d[1],1));d[2]=1;break
        if not d[2]:hata('DÜZELTME YERİ YOK',y,d[0])
    for s_,x in L:
        for w in nz(x).split():W.append(w);YR.append((y,s_))
PT=0
def metin(v,u):
    """p: harekeli metin. Ham nüshada sıradaki kelimelerle aynı olmalı."""
    global PT
    a=''.join(nz(v).split());b='';i=PT
    while i<len(W) and len(b)<len(a):b+=W[i];i+=1
    if a!=b:
        n=next((n for n,(x,y) in enumerate(zip(a,b)) if x!=y),min(len(a),len(b)));hata('METİN NÜSHADAN AYRI',u,YR[min(PT,len(YR)-1)],'biz:',a[max(0,n-15):n+20],'nüsha:',b[max(0,n-15):n+20])
        q=' '.join(nz(v).split()[-4:]).replace(' ','')   # hatadan sonra hizayı bul
        for j in range(max(PT,i-12),min(len(W),i+12)):
            if ''.join(W[max(0,j-9):j]).endswith(q):i=j;break
    PT=i;return re.sub(r'\}([،.؛:؟!]+)(?=\s|$)',r'\1}',v.strip())
def atla(v,u):
    """atla: > son kelimeler | sebep — Zevzenî'ye ait olmayan söz metne alınmaz."""
    global PT
    q=''.join(nz(v.split('|')[0]).split())
    for i in range(PT,min(len(W),PT+700)):
        b='';j=i
        while j<len(W) and len(b)<len(q):b+=W[j];j+=1
        if b==q:print('  atlandı',u,YR[PT],j-PT,'kelime');PT=j;return
    hata('ATLA YERİ YOK',u,v)
HR='\u064b-\u0652\u0670\u0653'
def harekesiz(t):
    k=[]
    for w in re.findall('[\u0621-\u0653\u0670\u0671]+',t):
        L=re.findall(f'([\u0621-\u064a\u0671])([{HR}]*)',w)
        if len(L)==1:continue
        for n,(c,h) in enumerate(L):
            if h or c in 'اآٱى':continue
            on=L[n-1] if n else ('','')
            if c=='و' and '\u064f' in on[1] or c=='ي' and '\u0650' in on[1]:continue
            if c=='و' and n==len(L)-1 and L[0][0] in 'عوفلب':continue   # عَمْرٍو
            if c=='ل' and n and n+1<len(L) and '\u0651' in L[n+1][1] and re.fullmatch('[وفبأ]?لل',''.join(q[0] for q in L[:n+1])):continue
            if c=='ل' and on[0] in('ا','ٱ') and n+1<len(L) and '\u0651' in L[n+1][1]:continue
            if c=='ل' and n+1<len(L) and L[n+1][0]=='ل' and '\u0651' in L[n+1][1]:continue
            k.append(w);break
    return k
# --- kaynaklar ---
HAD={'buh':'bukhari','msl':'muslim','tir':'tirmidhi','edv':'abudawud','nes':'nasai','ibm':'ibnmajah','ahm':'ahmed','mlk':'malik','byh':'beyhaki','drk':'darekutni','ibs':'ibnebiseybe','drm':'darimi','mus':'mustedrek','tbk':'taberanikebir','ade':'aladab_almufrad'}
OCR={'nib','ram','kst','hyl','kor','mvk','bhr','tmd','bid'}   # makineyle okunmuş neşir: harflerin çoğu aynı yerde tutmalı
@functools.lru_cache(None)
def sayfalar(k):
    D={}
    if k in HAD:
        for x in json.load(open(f'data/hadis/ara/{HAD[k]}.json',encoding='utf8')):
            a=(1,int(x[0][-1] if isinstance(x[0],list) else x[0]));D[a]=D.get(a,'')+' '+nz(x[1])
        return D
    if os.path.exists(KAYD+k+'.jsonl'):
        for l in open(KAYD+k+'.jsonl',encoding='utf8'):
            l=json.loads(l);a=(int(l['c']),int(l['s']));D[a]=D.get(a,'')+' '+html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<a [^>]*btn_tag.*?</a>','',l['h'],flags=re.S)))
    if os.path.exists(KAYD+k+'.txt'):
        t=open(KAYD+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=re.sub(r'ms\d+','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t)
        for i in range(0,len(q)-1,3):a=(int(q[i+1]),int(q[i+2]));D[a]=D.get(a,'')+' '+q[i]
    return {a:nz(t) for a,t in D.items()}
def bul(k,c,s,an):
    T=sayfalar(k).get((c,s))
    if T is None:return None
    x=nz(an).replace(' ','');y=T.replace(' ','')
    if x in y:return True
    if k in OCR:
        n=len(x);best=0
        for i in range(0,max(1,len(y)-n+1),3):
            r=difflib.SequenceMatcher(None,x,y[i:i+n+3],autojunk=False)
            if r.quick_ratio()>.7:best=max(best,r.ratio())
        return best>.74
    return False
# --- Kur'ân ---
Q={};ML={}
MD={'birkısmı':'bir kısmı','babalarımızıntaptıklarından':'babalarımızın taptıklarından','hiçbirkınayıcının':'hiçbir kınayıcının','Bunlarıacıklı':'Bunları acıklı','doğuruncaAllah onun ne doğurduğunu bilip dururkenşöyle':'doğurunca —Allah onun ne doğurduğunu bilip dururken— şöyle','ölmünden':'ölümünden','iki yağı üstünde':'iki ayağı üstünde','eziyettir Onun':'eziyettir. Onun','yaklaşın Şüphesiz':'yaklaşın. Şüphesiz','müsade ':'müsaade ','hepsinede':'hepsine de','Onlarda sarfettiklerini':'Onlar da sarfettiklerini','hiç bir şeye muhtaç değildir':'hiç bir şeye muhtaç değildir)','birşey':'bir şey'}   # mealdeki dizgi yanlışları
def icirt(t):
    t=t.replace("'",'’');t=re.sub('"([^"]*)"',r'‘\1’',t.replace('“','‘').replace('”','’'));t=re.sub('^"','‘',t).replace('"','’')
    for a,b in MD.items():t=t.replace(a,b)
    t=t.replace('))',')');t=re.sub(r'(^|[\s(])’(?=[\w(])',r'\1‘',t)
    t=t.replace('Allah’ın vaadi gerçektir. ‘O kıyâmetin geleceğinde','‘Allah’ın vaadi gerçektir, o kıyâmetin geleceğinde').replace('nedir bilmiyoruz.’ Yalnız','nedir bilmiyoruz. Yalnız')
    a,k=t.count('‘'),len(re.findall(r'’(?!\w)',t))
    return '‘'*(k-a>0)+t+'’'*(a-k>0)
def sure(s):
    if s not in Q:
        Q[s]={x['n']:x['t'].replace('\ufeff','') for x in json.load(open(f'data/q/quran-simple/{s}.json',encoding='utf8'))['a']};ML[s]={x['n']:x['t'] for x in json.load(open(f'data/q/tr.yazir/{s}.json',encoding='utf8'))['a']}
        if s not in(1,9) and nz(' '.join(Q[s][1].split()[:4]))==nz('بسم الله الرحمن الرحيم'):Q[s][1]=' '.join(Q[s][1].split()[4:])
    return Q[s]
def aye(s,a):return re.sub(' ?[\u06d6-\u06ed]','',sure(s)[a]).strip()
sk=lambda t:nz(t).replace(' ','').replace('ا','').replace('ء','').replace('و','').replace('ي','')
@functools.lru_cache(None)
def yerler(x):
    h=sk(x);return [(s,a) for s in range(1,115) for a in sure(s) if h in sk(Q[s][a])] or [(s,a) for s in range(1,115) for a in sure(s) if a+1 in Q[s] and h in sk(Q[s][a])+sk(Q[s][a+1])]
SRA=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',open('medreseler.js',encoding='utf8').read())[1])
# --- Muhtasaru'l-meânî'den doğrulanmış notlar ---
MN={}
if K=='telhis':
    for f in glob.glob(B+'meani-unite/[0-9]*.txt'):
        for l in open(f,encoding='utf8'):
            if m:=re.match(r'N (\S+ [\d/]+) \| (.*?) \| (.*)',l):MN.setdefault(m[1],[]).append((int(os.path.basename(f)[:-4]),m[2].strip(),m[3].strip()))
            for m in re.finditer(r'\[\[(\w+ [\d/]+)\|([^|\]]*)\|([^\]]*)\]\]',l):MN.setdefault(m[1],[]).append((int(os.path.basename(f)[:-4]),m[2].strip(),m[3].strip()))
    MB=[z['t'] for z in json.load(open('data/medreseler/serh/meani.json',encoding='utf8'))]
OUT=[];MT=[];dip=0;KUL=set();SAY={};NOT={};SU=0;YER={}
for f in sorted(glob.glob(KL+'[0-9]*.txt'),key=lambda x:int(os.path.basename(x)[:-4])):
    u=int(os.path.basename(f)[:-4])
    if not u:continue
    Z={'a':'','t':'','gr':None};O=[];oz=[];g=[];SO=[];al=[];o=None;MU=0
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l:continue
        if l[:2]=='##':
            x=[x.strip() for x in l[2:].split('|')];Z['a'],Z['t']=x[:2];Z['gr']=x[2] if len(x)>2 else None;continue
        m=re.match(r'(\w+): ?(.*)',l)
        if not m:hata('SATIR',u,l[:60]);continue
        t,v=m[1],m[2]
        if t=='mu':MU=int(v);continue   # notların arandığı meânî ünitesi
        if t=='g':g.append(v);continue
        if t=='oz':oz.append(v);continue
        if t=='s':
            v,_,ac=v.partition('||');so=[x.strip() for x in v.split('|') if x.strip()]
            if not 4<=len(so)<=5 or len(set(so))!=len(so):hata('SORU',u,v[:60])
            SO.append(so+([ac.strip()] if 0 else []));continue
        if t=='al':al.append([x.strip() for x in v.split('|')]);continue
        if t=='bs':o={'h':['',v],'N':[],'R':[]};O.append(o);continue
        if o is None:hata('BAŞLIKSIZ',u,l[:50]);continue
        if t=='atla':atla(v,u);continue
        if t=='p':
            if o.get('dz'):o={'N':[],'R':[]};O.append(o)
            x=metin(v,u)
            if h:=harekesiz(re.sub('﴿.*?﴾|ـ|(?<=عَمْر[ًٌٍ])و(?![ًٌٍَُِّْ])','',x)):hata('HAREKESİZ',u,h)
            o['R']+=re.findall('﴿([^﴾]*)﴾',x);o.setdefault('p',[]).append(x);o['son']='p';continue
        def dn(x):
            global dip
            y=[q.strip() for q in x[1].split('|')]
            if y[0]=='A' or y[0][:2]=='A ':
                if y[0]=='A' :
                    if not o['R']:hata('[A] FAZLA',u,v[:60]);return ''
                    r=o['R'].pop(0);Y=yerler(r)
                    if not Y:hata('ÂYET BULUNAMADI',u,r);return ''
                    if len(Y)>1:hata('ÂYET ÇOK YERDE',u,r,Y[:8]);return ''
                    s,a=Y[0];son=a
                    if sk(r) not in sk(aye(s,a)):son=a+1
                else:
                    s,a=y[0][2:].split(':');s=int(s);a,_,son=a.partition('-');a=int(a);son=int(son or a)
                    if o['R'] and len(y)<3:   # sıradaki âyetin yeri elle verilmiş
                        h=sk(o['R'][0])
                        if h in ''.join(sk(aye(s,i)) for i in range(a,son+1)):o['R'].pop(0)
                    elif o['R'] and sk(o['R'][0]) in sk(aye(s,a)):o['R'].pop(0)
                ad=f'{SRA[s]} {s}/{a}'+(f'–{son}' if son>a else '')
                if len(y)>2:
                    if nz(y[1]) not in nz(aye(s,a)):hata('ÂYET PARÇASI YOK',u,s,a,y[1],aye(s,a))
                    n=[ad,f'﴿{y[1]}﴾ “{y[2]}”']
                else:n=[ad,f'﴿{" ".join(aye(s,i) for i in range(a,son+1))}﴾ “{icirt(" ".join(ML[s][i] for i in range(a,son+1)))}”']
            elif y[0]=='N':n=['*',y[1]]
            elif y[0][:2]=='M ' and K=='telhis':
                i=int(y[0][2:]);n=['مخ '+str(i),f'Muhtasaru’l-Meânî, {i}. ünite: {MB[i-1]}'];KUL.add('muh')
            else:
                k,p=y[0].split(' ',1);c,s=(p.split('/') if '/' in p else (1,p))
                if '/' not in p and (1,int(s)) not in sayfalar(k) and (0,int(s)) in sayfalar(k):c=0
                if k not in KY:hata('KAYNAK YOK',u,y[0]);return ''
                if len(y)<3:
                    if y[0] in NOT and NOT[y[0]][0]==u:y=[y[0],*NOT[y[0]][1]]
                    elif y[0] in MN:b=sorted(MN[y[0]],key=lambda q:abs(q[0]-MU));y=[y[0],y[1] if len(y)>1 else b[0][1],b[0][2]]
                    else:hata('İBARESİZ',u,y[0]);return ''
                NOT[y[0]]=(u,y[1:])
                if not (r:=bul(k,int(c),int(s),y[2])):
                    yr=[f'{a}/{b}' for (a,b),T in sayfalar(k).items() if nz(y[2]).replace(' ','') in T.replace(' ','')][:5];
                    if '--sayfa' in sys.argv and len(yr)==1:   # yanlış sayfa no'sunu üniteye yazar
                        q=open(f,encoding='utf8').read();open(f,'w',encoding='utf8').write(q.replace(f'[[{y[0]}|{y[1]}|{y[2]}]]',f"[[{k} {yr[0] if '/' in p else yr[0].split('/')[1]}|{y[1]}|{y[2]}]]"));print('  sayfa düzeldi',u,y[0],'→',yr[0]);continue_=1
                    hata('SAYFA YOK' if r is None else 'İBARE YOK',u,y[0],y[2],yr)
                KUL.add(k);n=[KY[k][0]+' '+(p if KY[k][2]==0 else str(s)),y[1]]
            if n in o['N']:return f'[^{o["N"].index(n)+1}]'
            o['N'].append(n);dip+=1;return f'[^{len(o["N"])}]'
        v=re.sub(r'\[\[(.+?)\]\]|\[(A(?: [^\]]*)?)\]',lambda x:dn([0,x[1] or x[2]]),v)
        if t=='t':
            if o.get('son')!='p':hata('SIRA',u,l[:60])
            if o['R'] and '[^' not in v:hata('[A] EKSİK',u,o['R'],v[:50])
            if o['R']:hata('[A] KALDI',u,o['R'],v[:50]);o['R'].clear()
            pn=o['p'][-1]
            if pn.count('~')!=v.count(' / '):hata('BEYİT TERCÜMESİ',u,pn.count('~'),v.count(' / '),v[:60])
            if '(' in pn and len(re.findall(r'\(',pn)) and '{' not in v:hata('RENK',u,v[:60])
            if '{' in v and '(' not in pn:hata('RENK FAZLA',u,v[:60])
            v=v.replace(' // ','\n');o['t']=o['t']+'\n¶'+v if o.get('t') else v;o['son']='t'
        elif t=='tb':
            b,*r=v.split('||');T=[[c.strip() for c in x.split('|')] for x in r]
            if len({len(x) for x in T})!=1:hata('CETVEL EŞİT DEĞİL',u,b,[len(x) for x in T])
            o['dz']=o.get('dz','')+'c';o.setdefault('tb',[]).append({'b':b.strip(),'t':T})
        elif t in('k','kd','dk','ms','ara'):
            if t=='ara':t='k';v='**'+v+'**'
            o['dz']=o.get('dz','')+{'k':'h','ms':'s','kd':'q','dk':'d'}[t];o.setdefault({'k':'mh'}.get(t,t),[]).append(v)
        else:hata('SATIR TÜRÜ',u,t)
    for o in O:
        if len(o.get('p',[]))!=len(o.get('t','').split('\n¶') if o.get('t') else []):hata('METİN–TERCÜME SAYISI',u,o.get('h','-'))
        o.pop('son',0);o.pop('R');N=o.pop('N')
        if N:o['ky']=N
    if not 2<=len(oz)<=7:hata('ÖZET',u,len(oz))
    if not al and '--ara' not in sys.argv:print('  alıştırma yok',u)
    Z.update({'g':g,'o':O,'s':SO,'oz':oz,'al':al,'e':0});SU+=len(SO);SAY[u]=sum(len(o.get('ky',[])) for o in O);OUT.append(Z);MT.append([Z['a'],[p for o in O for p in o.get('p',[])]]);YER[u]=PT
if PT!=len(W):
    print('METİN BİTMEDİ: sıradaki',YR[PT],' '.join(W[PT:PT+8])) if '--ara' in sys.argv else hata('METİN BİTMEDİ',YR[PT])
if os.path.exists(KL+'00.txt') and OUT:
    mk=[]
    for l in open(KL+'00.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l.strip():continue
        if l[:4]=='mk: ':mk.append(l[4:])
        elif l[:4]=='mt: ':mk.append({'b':l[4:],'t':[]})
        elif l[0]=='|':mk[-1]['t'].append([c.strip() for c in l.strip().strip('|').split('|')])
    OUT[0]['mk']=mk;j=json.dumps(mk,ensure_ascii=False)
    for q in KUL:
        if f'"{KY[q][0]}"' not in j:hata('MUKADDİMEDE RUMUZ YOK',q)
if not ER or os.environ.get('CIKTI'):
    for d,x in(('serh',OUT),('metin',MT)):os.makedirs(f'{CK}/{d}',exist_ok=True);json.dump(x,open(f'{CK}/{d}/{K}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(OUT),'ünite ·',dip,'dipnot ·',SU,'soru · hata',ER,'·',PT,'/',len(W),'kelime ·',sorted(KUL))
