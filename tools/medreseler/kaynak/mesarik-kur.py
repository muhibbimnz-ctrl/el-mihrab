"""Meşâriku'l-envâr ünitelerini derler (depo kökünden): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/mesarik-kur.py
kaynak/mesarik.txt (metin ve tercüme, mesarik-metin.py çıkarır) + mesarik-unite/NN.txt (şerh ve özet) + 00.txt (mukaddime) → serh/mesarik0..9.txt. Serh dosyaları elle değiştirilmez.
Ünite dosyası: “@hadis no” satırından sonra k:/dk: şerh satırları (şerhi olmayan hadis yazılmaz), sonda oz: özet maddeleri. Soru ve temrin yoktur.
Dipnot: [[kes|ne alındı|sayfadaki Türkçe ibare]] Keşfü'l-Meşârik'te o hadisin sayfalarında aranır, cildi ve sayfası kendiliğinden yazılır; bulunamazsa hata. [[mub 1/120|ne alındı|Arapça ibare]] okunan Mebâriku'l-ezhâr sayfası (mesarik-el-kaynak.txt)."""
import sys,re,glob,os,unicodedata
from mesarik_yazim import yazim
K='mesarik';B=f'tools/medreseler/kaynak/{K}';KL=B+'-unite/';KAY=os.environ.get('KAY','/home/user/mesarik-kaynak');ER=0
ONS={1:12,2:7,3:7,4:7,5:7};BASI=15   # Keşf'in ön sayfaları; bir serh dosyasındaki ünite sayısı
def hata(*x):
    global ER;ER+=1;print(*x)
tz=lambda s:re.sub('[^a-z0-9]','',s.lower().translate(str.maketrans('âîûçğıöşüāīūḳṣ','aiucgiosuaiuks')))
SY={}
def sayfa(c,p):
    if c not in SY:
        SY[c]=[];X=open(f'{KAY}/kpdf/c{c}.t',encoding='utf8').read();LT=re.compile('[a-zçğışöüâîûA-ZÇĞİŞÖÜÂÎÛ]{2,}');SZ={}
        for w in LT.findall(X):SZ[w]=SZ.get(w,0)+1
        puan=lambda l:sum(SZ[w]>8 for w in LT.findall(l) if w in SZ)
        duz=lambda l:l[::-1] if puan(l[::-1])>puan(l)+1 else l   # Arapçayla başlayan satır PDF metninde ters çıkar
        for q in X.split('\f'):
            L=[duz(l) for l in q.split('\n') if l.strip()];SY[c].append(tz(' '.join(L[1:-1])))
    i=p+ONS[c]-1;return SY[c][i] if 0<=i<len(SY[c]) else ''
def kes(c,a,z,ib):   # ibarenin sayfası
    n=tz(ib)
    if len(n)<12:hata('KISA İBARE',ib)
    for p in range(a,z+1):
        x,y=sayfa(c,p),sayfa(c,p+1)
        if n in x:return p
        i=(x+y).find(n)
        if 0<=i<len(x):return p
EL={}
for l in (open(B+'-el-kaynak.txt',encoding='utf8') if os.path.exists(B+'-el-kaynak.txt') else []):
    m=re.match(r'(\w+) (\d+/\d+)\| *(.*)',l)
    if m:EL[m[1]+' '+m[2]]=EL.get(m[1]+' '+m[2],'')+' '+m[3]
nzA=lambda t:' '.join(re.findall('[\u0621-\u064a]+',re.sub('[أإآٱ]','ا',re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t))))
AD={'kes':'Keşfü’l-Meşârik','mub':'İbn Melek, Mebâriku’l-ezhâr'}
HR='\u064b-\u0652\u065e\u0670\u06d6-\u06ed\u0657\u0656'
def harekesiz(t):   # harekesi eksik harfi olan kelimeler (med harfleri, elif, vasıl lâmı ve lafzatullah dışında)
    k=[]
    for w in re.findall('[\u0621-\u065f\u0670\u0671\u06d6-\u06ed]+',re.sub('﴿[^﴾]*﴾|\\((?:م|خ|ق)\\)| ك ف ر','',t).replace('ءَا','آ')):
        if w in 'أ ب ج د ه و ز ح ط ي يا يب يج يد'.split():continue   # ebced sıra harfleri
        if w in('عَمْرَو','آلصُّبْحَ','أَلِلصَّلَاةِ'):continue
        if re.search('لله[\u064b-\u0652]?$|لله[\u064b-\u0652]?م|^[وف]?[\u064b-\u0652]?لِلهِ$',w):continue   # lafzatullah şeddesiz yazılır, harfin kendisi gösterir
        L=re.findall(f'([\u0621-\u064a\u0671])([{HR}]*)',w)
        for n,(c,h) in enumerate(L):
            if h or c in 'اآٱى':continue
            on=L[n-1] if n else ('','')
            if c=='و' and '\u064f' in on[1] or c=='ي' and '\u0650' in on[1]:continue
            if c=='و' and n==len(L)-1 and ('\u064d' in on[1] or '\u064c' in on[1] or '\u0650' in on[1] and on[0]=='ر'):continue   # عَمْرٍو، عَمْرِو
            if c=='ل' and n and n+1<len(L) and '\u0651' in L[n+1][1] and re.fullmatch('[وف]?لل',''.join(q[0] for q in L[:n+1])):continue   # لِلرَّ
            if c=='ل' and on[0] in('ا','ٱ') and n+1<len(L) and '\u0651' in L[n+1][1]:continue
            if c=='ل' and n+1<len(L) and L[n+1][0]=='ل' and '\u0651' in L[n+1][1]:continue
            k.append(w);break
    return k
U=[];H=None
for l in open(B+'.txt',encoding='utf8'):
    l=l.rstrip('\n')
    if m:=re.match(r'# (\d+)\. (.*) \| (.*)',l):U.append({'n':int(m[1]),'t':m[2],'a':m[3],'h':[]})
    elif l[:1]=='@':q=[x.strip() for x in l[1:].split('|')];H={'no':int(q[0]),'rm':q[2],'b':q[3],'kf':q[4],'bn':q[5],'bs':q[6],'bu':q[7],'mu':q[8],'A':[],'T':[]};U[-1]['h'].append(H)
    elif l[:2] in('A ','T '):H[l[0]].append(l[2:])
HP=[h for u in U for h in u['h']]
for i,h in enumerate(HP):
    c,p=h['kf'].split('/');h['c']=int(c);h['p']=int(p) if p.isdigit() else None
    s=next((x for x in HP[i+1:] if x['kf'].split('/')[1].isdigit()),None);h['z']=int(s['kf'].split('/')[1]) if s and s['kf'].split('/')[0]==c else (h['p'] or 0)+12
F=sorted([f for f in glob.glob(KL+"[0-9]*.txt") if re.fullmatch(r"\d+.txt",os.path.basename(f)) and os.path.basename(f)!="00.txt"],key=lambda f:int(os.path.basename(f)[:-4]));T={};dip=0;hs=0;sh=0
for f in F:
    u=int(os.path.basename(f)[:-4]);X=U[u-1];SR={};oz=[];cur=None;cik=[f"## {X['a']} | {X['t']}"]
    for l in open(f,encoding='utf8'):
        l=l.strip()
        if not l or l[0]=='#':continue
        if m:=re.fullmatch(r'@(\d+)',l):
            cur=int(m[1])
            if cur in SR:hata('İKİ KERE',u,cur)
            SR[cur]=[]
        elif l[:4]=='oz: ':oz.append(yazim(l))
        elif re.match('(k|dk): ',l):SR[cur].append(l)
        else:sys.exit(f'{f}: {l[:80]}')
    if d:=set(SR)-{h['no'] for h in X['h']}:hata('ÜNİTEDE OLMAYAN HADİS',u,d)
    if not 3<=len(oz)<=6:hata('ÖZET SAYISI',u,len(oz))
    for h in X['h']:
        hs+=1;yer=f"{u}. ünite {h['no']}. hadis";N=[]   # N: [anahtar, [ne alındı]]
        def koy(a,ne):
            for i,x in enumerate(N):
                if x[0]==a:
                    if ne and ne not in x[1]:x[1].append(ne)
                    return i+1
            N.append([a,[ne] if ne else []]);return len(N)
        if not h['b']:hata('RÂVİ YOK',yer)
        isr=[]
        for ad,q in(('Buhârî',h['bu']),('Müslim',h['mu'])):
            if q=='-':continue
            n,_,ne=q.partition(';');isr.append(koy(ad+('' if n.strip()=='0' else ' '+n.strip()),ne.strip()))
        if not isr:hata('NUMARA YOK',yer)
        if h['rm']=='ق' and len(isr)<2 or h['rm']=='خ' and h['bu']=='-' or h['rm']=='م' and h['mu']=='-':hata('RUMUZ-NUMARA',yer,h['rm'],h['bu'],h['mu'])
        if not h['p'] or not h['bs']:hata('YERİ YOK',yer,h['kf'],h['bs'])
        isr.append(koy(f"Keşfü’l-Meşârik {h['kf']}; Meşâriku’l-envâr s. {h['bs']}",f"hadisin metninin yeri (baskıda {h['bn']} numara)" if h['bn'] not in('','-') else 'hadisin metninin yeri (baskıda ayrı numarası yoktur)'))
        if len(h['A'])!=len(h['T']):hata('ÇİFT SAYISI',yer)
        for a in h['A']:
            if (k:=len(re.findall('[\u0621-\u064a\u0671][\u0621-\u0652\u0670\u0671]*',a)))>60:hata('UZUN ÖBEK',yer,k)
            if e:=harekesiz(a):hata('HAREKESİZ',yer,e[:10])
            pass
        t=' '.join(h['T']);a=' '.join(h['A'])
        if a.count('«')!=a.count('»') or a.count('(')!=a.count(')'):hata('TIRNAK',yer,a[:50])
        if t.count('“')!=t.count('”') or t.count('(')!=t.count(')'):hata('TIRNAK',yer,t[:50])
        if re.search('devamı vardır|\\[\\[|الحديث$',t+' '.join(h['A'])):hata('KALINTI',yer)
        SS=[]
        def not_(m):
            q=[x.strip() for x in m[1].split('|')]
            if len(q)!=3:hata('NOT BİÇİMİ',yer,m[1][:60]);return ''
            if q[0]=='kes':
                p=kes(h['c'],max(1,h['p']-1),h['z'],q[2])
                if not p:hata('İBARE YOK',yer,q[2]);return ''
                a=f"{AD['kes']} {h['c']}/{p}"
            else:
                a0=q[0]
                if a0 not in EL or nzA(q[2]) not in nzA(EL[a0]):hata('İBARE YOK',yer,a0,q[2]);return ''
                a=AD[a0.split(' ')[0]]+' '+a0.split(' ')[1]
            return f'[^{koy(a,yazim(q[1]))}]'
        for l in SR.get(h['no'],[]):
            if '[[' not in l:hata('DİPNOTSUZ',yer,l[:60])
            if len(l.split())>75:hata('UZUN ŞERH PARÇASI',yer,len(l.split()),l[:50])
            x=yazim(re.sub(r'\[\[(.+?)\]\]',not_,l));x=re.sub(r'(\[\^\d+\])\1+',r'\1',x);SS.append(x)
        if SS:sh+=1
        h_=f"bs: {h['no']}. {h['b']} · {h['rm']}"
        T_=list(h['T']);T_[-1]+=''.join(f'[^{i}]' for i in sorted(set(isr)))
        cik+=[h_]+['p: '+a for a in h['A']]+['t: '+('¶ ' if i else '')+x for i,x in enumerate(T_)]+[l for z in('k: ','dk: ') for l in SS if l.startswith(z)]+[f"ky: {a} | {'; '.join(ne)}" for a,ne in N];dip+=len(N)
    T.setdefault((u-1)//BASI,[]).extend(cik+oz+[''])
if os.path.exists(KL+'00.txt') and 0 in T:T[0]=[l.rstrip('\n') for l in open(KL+'00.txt',encoding='utf8') if l.strip()]+T[0]
for g,x in T.items():open(f'tools/medreseler/serh/{K}{g}.txt','w',encoding='utf8').write(f"# MEŞÂRİKU’L-ENVÂRİ’N-NEBEVİYYE — {g+1}. kısım. mesarik-kur.py ile derlenir, elle değiştirilmez\n"+'\n'.join(x).rstrip('\n')+'\n')
print(len(F),'ünite',hs,'hadis',sh,'hadiste şerh',dip,'dipnot · hata',ER)
