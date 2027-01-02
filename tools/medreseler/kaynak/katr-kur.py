"""Katru’n-nedâ ve İbn Hişâm’ın şerhi: katr-unite/NN.txt → serh/katr.json ve metin/katr.json (varakat-kur.py'den uyarlandı, tek adımda derler).
Kullanım (depo kökünden): KAY=<Şâmile/neşir sayfaları> [ESKI=<eski katr.json>] [CIKTI=<deneme>/data/medreseler] python3 tools/medreseler/kaynak/katr-kur.py [--fark N] 
Satırlar: `## Arapça | Türkçe` · g: giriş · bs: ara başlık (yeni öbek) · p:/t: metin ve tercümesi · sm:/st: şerh ve tam tercümesi (ikişer ikişer) · k: izah (ş değil مح) · oz: özet · s: soru
Şerh satırında ﴿2:285 قالوا سمعنا﴾ → harekesi mushaftan (data/q/quran-simple) alınır; tercümede sırası gelen [A] o âyetin dipnotudur. ﴿2:214K …﴾ = İbn Hişâm’ın verdiği kıraat: harekeli yazılır, mushafta aranmaz.
Dipnot: [[ayn 1/120|ne söylendiği|sayfadaki ibare]] · [[N|neşir ve lafız notu]] · [[A 4:48]]. İbare sayfada yoksa hata verir. {صدر ~ عجز} beyit."""
import sys,re,glob,os,json,difflib,functools
K='katr';B='tools/medreseler/kaynak/';KL=B+K+'-unite/';CK=os.environ.get('CIKTI','data/medreseler');KAYD=os.environ.get('KAY','/root/k/kay')+'/'
KY=json.load(open(KL+'kaynak.json',encoding='utf8'));ER=0
def hata(*a):
    global ER;ER+=1;print('HATA',*a)
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed«»]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي').replace('ﷺ','').replace('ک','ك').replace('ی','ي')
    return ' '.join(re.findall('[\u0621-\u064a]+',t))
import html
@functools.lru_cache(None)
def sayfalar(k):
    S={}
    if k in HAD:return {(1,x[0][-1] if isinstance(x[0],list) else x[0]):nz(x[1]) for x in json.load(open(f'data/hadis/ara/{HAD[k]}.json',encoding='utf8'))}
    f=KAYD+k+'.jsonl'
    if os.path.exists(f):
        for l in sorted((json.loads(l) for l in open(f,encoding='utf8')),key=lambda x:x['id']):
            a=(l['c'],l['s']);S[a]=S.get(a,'')+' '+html.unescape(re.sub('<[^>]+>',' ',re.sub(r'<a [^>]*btn_tag.*?</a>','',l['h'],flags=re.S)))
    for l in open(B+K+'-el-kaynak.txt',encoding='utf8') if os.path.exists(B+K+'-el-kaynak.txt') else []:
        if (m:=re.match(r'(\w+) (?:(\d+)/)?(\d+)\| *(.*)',l)) and m[1]==k:a=(int(m[2] or 1),int(m[3]));S[a]=S.get(a,'')+' '+m[4]
    return {a:nz(t) for a,t in S.items()}
HAD={'buh':'bukhari','msl':'muslim','tir':'tirmidhi','edv':'abudawud','nes':'nasai','ibm':'ibnmajah','ahm':'ahmed','mlk':'malik','byh':'beyhaki'}
OCR={'mhy','sec','muc'}
def bul(k,c,s,an):
    T=sayfalar(k).get((c,s))
    if T is None:return None
    a=nz(an)
    if a in T or a.replace(' ','') in T.replace(' ',''):return True
    if k in OCR:   # makineyle okunmuş neşir: harflerin en az dörtte üçü aynı yerde tutmalı
        x=a.replace(' ','');y=T.replace(' ','');n=len(x);best=0
        for i in range(0,max(1,len(y)-n+1),3):
            r=difflib.SequenceMatcher(None,x,y[i:i+n+3],autojunk=False)
            if r.quick_ratio()>.7:best=max(best,r.ratio())
        return best>.72
    return False
Q={};ML={}
def icirt(t):   # mealin içindeki tırnaklar tek tırnak olur; kapanmayan kalırsa kapatılır
    t=re.sub('"([^"]*)"',r'‘\1’',t.replace('“','‘').replace('”','’'));return re.sub('^"','‘',t).replace('"','’')
def aye(s,a):
    if s not in Q:
        Q[s]={x['n']:x['t'].replace('\ufeff','') for x in json.load(open(f'data/q/quran-simple/{s}.json',encoding='utf8'))['a']};ML[s]={x['n']:x['t'] for x in json.load(open(f'data/q/tr.yazir/{s}.json',encoding='utf8'))['a']}
        b=Q[1][1] if 1 in Q else None
        if s not in(1,9) and len(Q[s][1].split())>4 and nz(' '.join(Q[s][1].split()[:4]))==nz('بسم الله الرحمن الرحيم'):Q[s][1]=' '.join(Q[s][1].split()[4:])
    return re.sub(' ?[\u06d6-\u06ed]','',Q[s][a]).replace('\ufeff','')
qn=lambda t:nz(re.sub('[\u06d6-\u06ed]','',t))
def mushaf(r,lf,yer):   # harekesiz lafız → mushaftan harekeli
    s,a=map(int,r.split(':'));W=aye(s,a).split();N=[qn(w) for w in W];L=qn(lf).split()
    if not L:return ' '.join(W)
    for i in range(len(N)-len(L)+1):
        if N[i:i+len(L)]==L:return ' '.join(W[i:i+len(L)]).replace('\u0670ن','\u0670ن')
    # bitişik/ayrı yazım farkı: harf dizisinde ara
    j=''.join(N);h=''.join(L);p=j.find(h)
    if p>=0:
        q=0;x=y=None
        for i,n in enumerate(N):
            if q==p:x=i
            q+=len(n)
            if q==p+len(h):y=i
        if x is not None and y is not None:return ' '.join(W[x:y+1])
    hata('ÂYET',yer,r,lf,'|',' '.join(W)[:160]);return lf
SRA=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',open('medreseler.js',encoding='utf8').read())[1])
HR='\u064b-\u0652\u0670\u0653'
def harekesiz(t):
    k=[]
    for w in re.findall('[\u0621-\u0653\u0670\u0671]+',t):
        L=re.findall(f'([\u0621-\u064a\u0671])([{HR}]*)',w)
        if len(L)==1:continue
        for n,(c,h) in enumerate(L):
            if h or c in 'اآٱى':continue
            if c=='و' and n==len(L)-1 and 'ع' in (L[0][0],L[n-3][0] if n>2 else '') and '\u0652' in L[n-2][1]:continue   # عَمْرٍو
            on=L[n-1] if n else ('','')
            if c=='و' and '\u064f' in on[1] or c=='ي' and '\u0650' in on[1]:continue
            if c=='ل' and n and n+1<len(L) and '\u0651' in L[n+1][1] and re.fullmatch('[وفب]?لل',''.join(q[0] for q in L[:n+1])):continue
            if c=='ل' and on[0] in('ا','ٱ') and n+1<len(L) and '\u0651' in L[n+1][1]:continue
            if c=='ل' and n+1<len(L) and L[n+1][0]=='ل' and '\u0651' in L[n+1][1]:continue
            k.append(w);break
    return k
ESKI=json.load(open(os.environ.get('ESKI','data/medreseler/serh/katr.json'),encoding='utf8'))
IR=json.load(open(B+K+'-irab.json',encoding='utf8')) if os.path.exists(B+K+'-irab.json') else {}
RW={z:[w for b in json.load(open('data/kitap/serhkatr.json',encoding='utf8'))['bolumler'] for p,t in zip(b['p'],b['pt']) if t==z for w in nz(p).split()] for z in 'ms'}
FK=[l.rstrip('\n').split(' | ') for l in open(B+K+'-fark.txt',encoding='utf8') if ' | ' in l] if os.path.exists(B+K+'-fark.txt') else []
FK={(x[0],x[1],x[2]) for x in FK}
F=sorted(f for f in glob.glob(KL+'[0-9]*.txt') if not f.endswith('/00.txt'));OUT=[];MT=[];ptr={'m':0,'s':0};dip=0;KUL=set();YF=[];SAY={}
for f in F:
    u=int(os.path.basename(f)[:2]);L=[l.strip() for l in open(f,encoding='utf8') if l.strip()];Z={'a':'','t':''};O=[];oz=[];g=[];S=[];MINE=[];sonA=[];o=None
    for l in L:
        if l[:2]=='##':Z['a'],Z['t']=[x.strip() for x in l[2:].split('|')];continue
        m=re.match(r'(\w+): ?(.*)',l)
        if not m:hata('SATIR',u,l[:60]);continue
        t,v=m[1],m[2]
        if t=='g':g.append(v);continue
        if t=='oz':oz.append(v);continue
        if t=='s':S.append([x.strip() for x in v.split('|')]);continue
        if t=='bs':o={'h':['',v],'N':[],'R':[]};O.append(o);continue
        if o is None:hata('BAŞLIKSIZ',u,l[:50]);continue
        if t in('p','sm','b'):
            R=o['R']
            def ay(x):
                r=x[1];kr=r.endswith('K');r=r.rstrip('K');R.append(r)
                if kr:return f'﴿{x[2]}﴾'
                return f'﴿{mushaf(r,x[2],u)}﴾'
            v=re.sub(r'﴿(\d+:\d+K?) ?([^﴾]*)﴾',ay,v)
            if h:=harekesiz(re.sub('﴿.*?﴾|ـ','',v)):hata('HAREKESİZ',u,h)
            if '﴿' in v and len(re.findall('﴿',v))>len(R):pass
            if t=='p':o.setdefault('p',[]).append(v);sonA=o
            else:o.setdefault('su',[]).append(v);MINE.append(v)
            o['son']=t;continue
        if t in('t','st','k','dk','tb'):
            def dn(x):
                global dip
                y=[q.strip() for q in x[1].split('|')]
                if y[0]=='A':
                    if not o['R']:hata('[A] FAZLA',u,v[:60]);return ''
                    y=['A '+o['R'].pop(0)]
                if y[0][:2]=='A ':
                    s,a=map(int,y[0][2:].split(':'));ad=f'{SRA[s]} {s}/{a}';tam=aye(s,a);mt=' '.join(MINE+o.get('p',[]))
                    say=f'﴿{tam}﴾ “{icirt(ML[s][a])}”'
                    if any(qn(tam)==qn(q) for q in re.findall('﴿(.*?)﴾',mt)):say=''
                    n=[ad,say]
                elif y[0]=='N':n=['*',y[1]]
                else:
                    k,p=y[0].split(' ',1);c,s=(p.split('/') if '/' in p else (1,p))
                    if k not in KY:hata('KAYNAK YOK',u,y[0]);return ''
                    if len(y)<3:hata('İBARESİZ',u,y[0]);return ''
                    r=bul(k,int(c),int(s),y[2])
                    if not r:
                        yr=[f'{a}/{b}' for (a,b),T in sayfalar(k).items() if nz(y[2]) in T][:5];hata('SAYFA YOK' if r is None else 'İBARE YOK',u,y[0],y[2],yr)
                    KUL.add(k);n=[KY[k][0]+' '+(p if KY[k][2]==0 else str(s)),y[1]]
                if n in o['N']:return f'[^{o["N"].index(n)+1}]'
                o['N'].append(n);dip+=1;return f'[^{len(o["N"])}]'
            v=re.sub(r'\[\[(.+?)\]\]|\[(A)\]',lambda x:dn([0,x[1] or 'A']),v)
            if t in('t','st'):
                if o.get('son')!={'t':'p','st':'sm'}[t]:hata('SIRA',u,l[:60])
                if o['R']:hata('[A] EKSİK',u,o['R'],v[:60]);o['R'].clear()
                if t=='t':o['t']=o['t']+'\n¶'+v if o.get('t') else v   # her metin parçası kendi tercümesiyle
                else:o['su'].append(v)
                o['son']=t
            elif t=='tb':
                b,*r=v.split('||');o.setdefault('tb',[]).append({'b':b.strip(),'t':[[c.strip() for c in x.split('|')] for x in r]})
            else:o.setdefault({'k':'mh','dk':'dk'}[t],[]).append(v)
    for o in O:
        if len(o.get('su',[]))%2:hata('TERCÜMESİZ ŞERH',u,o['h'][1])
        if o.get('p') and len(o['p'])>1 and len(o['p'])!=len(o['t'].split('\n¶')):hata('METİN–TERCÜME SAYISI',u,o['h'][1])
        if o.get('p') and not o.get('t'):hata('TERCÜMESİZ METİN',u,o['h'][1])
        o.pop('son',0);o.pop('R');N=o.pop('N')
        if N:o['ky']=N
        for v in o.get('mh',[]):
            n=len(re.findall(r'[.!?](?=\s|$|\[|”)',re.sub(r'\b(b|s|ö|yy|Hz)\.','',v)))
            if n>3:print('  izah uzun',u,n,v[:50])
    if not 2<=len(oz)<=5:hata('ÖZET',u,len(oz))
    MT.append([ESKI[u-1]['a'],[p for o in O for p in o.get('p',[])]])
    # şerh + metin, Şâmile'deki metinle kelime kelime
    ED=[]
    for z,MI in(('s',MINE),('m',[p for o in O for p in o.get('p',[])])):
        me=nz(' '.join(re.sub(r'[{}~]',' ',x) for x in MI)).split();raw=RW[z][ptr[z]:ptr[z]+int(len(me)*1.25)+150];ops=difflib.SequenceMatcher(None,raw,me,autojunk=False).get_opcodes()
        while ops and ops[-1][0]=='delete':ops.pop()
        for i,(c,a,b,x,y) in enumerate(ops):
            if c=='equal':continue
            if i==len(ops)-1 and c=='replace' and b-a>(y-x)+3:b=a+(y-x)
            r,n=''.join(raw[a:b]),''.join(me[x:y])
            if r!=n:
                k=(str(u)+z,' '.join(raw[a:b]),' '.join(me[x:y]));YF.append(k)
                if k not in FK:ED.append((' '.join(raw[max(0,a-3):a]),k))
        ptr[z]+=ops[-1][2] if ops else 0
    if ED:
        hata('METİN FARKI',u,len(ED))
        if '--fark' in sys.argv and (sys.argv[-1]==str(u) or sys.argv[-1]=='--fark'):
            for c,k in ED:print(f'   {k[0]} …{c} [{k[1]}] ⇒ [{k[2]}]')
    Z.update({'gr':ESKI[u-1].get('gr'),'g':g,'o':[{k:v for k,v in o.items()} for o in O],'s':S or ESKI[u-1]['s'],'oz':oz,'al':[],'e':ESKI[u-1]['e']})
    for k in('kg','pr','tn','bl'):
        if k in ESKI[u-1]:Z[k]=ESKI[u-1][k]
    if str(u) in IR:Z['ib']=IR[str(u)]
    SAY[u]=sum(len(o.get('ky',[])) for o in O);OUT.append(Z)
if '--kabul' in sys.argv:   # farklar neşrin sayfasına bakılıp görüldükten sonra
    open(B+K+'-fark.txt','w',encoding='utf8').write('# ünite | Şâmile 6970 | esas neşir (Muhyiddin, sqnws); her satır sayfanın resmine bakılarak kabul edildi\n'+'\n'.join(' | '.join(k) for k in YF)+'\n')
if os.path.exists(KL+'00.txt') and OUT:
    mk=[];
    for l in open(KL+'00.txt',encoding='utf8'):
        l=l.rstrip('\n')
        if not l.strip():continue
        if l[:4]=='mk: ':mk.append(l[4:])
        elif l[:4]=='mt: ':mk.append({'b':l[4:],'t':[]})
        elif l[0]=='|':mk[-1]['t'].append([c.strip() for c in l.strip().strip('|').split('|')])
        elif l[0]=='#':mk.append(l)
    OUT[0]['mk']=mk;j=json.dumps(mk,ensure_ascii=False)
    for q in KUL:
        if f'"{KY[q][0]}"' not in j:hata('MUKADDİMEDE RUMUZ YOK',q)
if len(OUT)==len(ESKI)-1:OUT.append(ESKI[-1]);MT.append([ESKI[-1]['a'],[p for o in ESKI[-1]['o'] for p in o.get('p',[])]])
if len(OUT)==len(ESKI) and not ER or os.environ.get('CIKTI'):
    for d,x in(('serh',OUT),('metin',MT)):os.makedirs(f'{CK}/{d}',exist_ok=True);json.dump(x,open(f'{CK}/{d}/{K}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(F),'ünite',dip,'dipnot · hata',ER,'· alınan kelime',ptr,'/',{z:len(v) for z,v in RW.items()},SAY)
