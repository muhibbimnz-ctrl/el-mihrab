"""Fethu bâbi'l-inâye derleyicisi (depo kökünden): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/fethbab/kur.py [cilt]
unite/C-NNN.txt → data/medreseler/serh/fethbab/<n>.json + serh/fethbab.json. Arapça metin metin-<cilt>.txt'den gelir, elle yazılmaz.
Biçim:  # Ünite adı            · mk: / mt: el-Mihrâb mukaddimesi (yalnız ilk ünite; mt: başlık)
 h: > son kelimeler | Türkçe başlık     (şerhin kendi ara başlığı)
 m: harekeli en-Nukāye parçası          (depodaki %% metniyle ve şerhteki parantezlerle kelime kelime karşılaştırılır)
 mt: parçanın tercümesi
 a: > son kelimeler                     (şerhten sıradaki parça, bu kelimelerin sonuna kadar; a: > +N = sıradaki N paragraf)
 t: tercüme; {…} = en-Nukāye'nin sözü   · k: izah … [[anahtar c/s|sayfadaki ibare]]  ·  [[h:bukhari 71|ibare]]
 oz: özet · al: mesele | cevabı"""
import json,re,sys,os,glob,importlib.util
D='tools/medreseler/kaynak/fethbab/';os.environ.setdefault('KAY','/home/claude/kay')
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/serh-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A);nz=A.nz
AD=json.load(open(D+'kaynak.json',encoding='utf8'));HK={'bukhari':'Buhârî','muslim':'Müslim','abudawud':'Ebû Dâvûd','tirmidhi':'Tirmizî','nasai':'Nesâî','ibnmajah':'İbn Mâce','malik':'Muvatta','ahmed':'Ahmed, Müsned','darekutni':'Dârekutnî','mustedrek':'Hâkim, el-Müstedrek','beyhaki':'Beyhakī','darimi':'Dârimî','ibnhuzeyme':'İbn Huzeyme'}
HATA=[];OB=D+'dogrulanan.json';OK=set(json.load(open(OB,encoding='utf8'))) if os.path.exists(OB) else set();HD={};YK={}
def dip(q,y):
    r,_,ib=q.partition('|');z=nz(ib)
    if r[:2]=='h:':
        k,n=r[2:].split(' ')
        if q not in OK:
            if k not in HD:HD[k]={str(a if not isinstance(a,list) else a[-1]):nz(b[1]) for b in json.load(open(f'data/hadis/ara/{k}.json',encoding='utf8')) for a in [b[0]]}
            if len(z)<8 or z not in HD[k].get(n,''):HATA.append(f'{y} HADİS YOK {q}')
            else:OK.add(q)
        return f'{HK[k]}, {n}'
    k,p=r.split(' ');c=tuple(map(int,p.split('/')))
    if k not in AD:HATA.append(f'{y} KAYNAK? {q}');return'?'
    if q not in OK:
        if k not in YK:
            try:YK[k]=A.yukle(k)
            except FileNotFoundError:YK[k]={}
        if len(z)<8 or z not in YK[k].get(c,''):HATA.append(f'{y} İBARE YOK {q} → {[a for a in YK[k] if z in YK[k][a]][:4]}')
        else:OK.add(q)
    return AD[k][0]+', '+(p if not AD[k][1] else 's. '+p.split('/')[1])
PC=[[y.strip() for y in x.split('|')] for x in open(D+'pdf-cilt.txt',encoding='utf8') if x.strip() and x[0]!='#']   # PDF ciltleri
Z=[];say=dict(a=0,t=0,d=0,k=0,m=0)
for C in (sys.argv[1:] or sorted({os.path.basename(f)[0] for f in glob.glob(D+'unite/*.txt')})):
    T=[];M=[];pg=''
    for l in open(f'{D}metin-{C}.txt',encoding='utf8'):
        l=l.strip()
        if l[:2]=='@@':pg=l[2:]
        elif l[:3]=='%% ':M+=[nz(w) for w in l[3:].split() if nz(w)]
        else:
            w=l.split(' ')
            T+=[(x,pg,i==0) for i,x in enumerate(w) if x]
    TN=[nz(x[0]) for x in T];yer=0;my=0;py=0   # py: şerh parantezlerinde kalınan en-Nukāye kelimesi
    MM=[]
    def al(son,y):
        global yer
        q=nz(son).split();i=yer
        if son[0]=='+':   # +N = sıradaki N paragraf
            n=int(son[1:]);j=yer+1
            while j<len(T):
                if T[j][2] and T[j-1][1]==T[j][1]:
                    n-=1
                    if not n:break
                j+=1
            r=T[yer:j];yer=j;return r
        while i<len(T):
            j=i;k=0
            while j<len(T) and k<len(q):
                w=TN[j].split()
                if not w:j+=1;continue
                if w!=q[k:k+len(w)]:break
                j+=1;k+=len(w)
            if k==len(q):
                while j<len(T) and not TN[j]:j+=1
                if j-yer>1500:HATA.append(f'{y} METİN YERİ ÇOK UZAK {son}');return []
                r=T[yer:j];yer=j;return r
            i+=1
        HATA.append(f'{y} METİN YERİ YOK {son}');return []
    for f in sorted(glob.glob(f'{D}unite/{C}-*.txt')):
        U={'t':'','o':[],'oz':[],'al':[]};mk=[];o=None;n=0;bek=None
        def not_(t,o,y):
            def g(m):
                o['d'].append([len(o['d'])+1,dip(m[1],y)]);say['d']+=1;return f'[^{len(o["d"])}]'
            t=re.sub(r'\s*\[\[(.+?)\]\]',g,t)
            return t
        for no,l in enumerate(open(f,encoding='utf8'),1):
            l=l.strip();y=f'{os.path.basename(f)}:{no}'
            if not l:continue
            if l[:2]=='# ':U['t']=l[2:];continue
            k,v=l.split(': ',1)
            if k=='mk' or k=='mb':mk.append([k,v] if k=='mb' else [k,v]);continue
            if k=='mn':U.setdefault('md',{'d':[]});mk.append(['mk',not_(v,U['md'],y)]);continue
            if k=='m':
                w=nz(v).split();MM+=w;say['m']+=len(w)
                if M[my:my+len(w)]!=w:HATA.append(f'{y} METİN DEPODAN AYRI: {[ (a,b) for a,b in zip(M[my:my+len(w)],w) if a!=b][:3]}')
                my+=len(w);bek=[bek[0]+(' ' if bek[0][-1] in '.،؛:' else '. ')+v,bek[1]] if bek else [v,''];continue # art arda iki m: birleşir
            if k=='mt':bek[1]=(bek[1]+' '+v).strip();continue
            if k in('a','h'):
                son,_,bas=v[2:].partition(' | ');r=al(son,y)
                if not r:
                    o=o or {'c':[],'t':[],'k':[],'d':[],'s':''};continue
                say['a']+=len(r);o={'c':[],'t':[],'k':[],'d':[],'s':r[0][1] if r[0][1]==r[-1][1] else r[0][1]+'–'+r[-1][1].split('/')[1]}
                if bek:o['m'],o['mt']=bek;bek=None
                if k=='h' and len(r)>30:HATA.append(f'{y} BAŞLIK ŞERH YUTMUŞ {len(r)} kelime')
                if k=='h':o['h']=[' '.join(x[0] for x in r).strip('()'),bas];U['o'].append(o);continue
                par=[[]]
                for j,x in enumerate(r):
                    if x[2] and j and r[j-1][1]==x[1]:par.append([])   # yeni satır = yeni paragraf; sayfa geçişi paragraf bölmez
                    par[-1].append(x[0])
                for P in par:
                    c=[]
                    for g in re.split(r'(\([^()]*\))',' '.join(P)):
                        if not g.strip():continue
                        w=nz(g).split();a=g.strip()
                        if a[0]=='(' and w and ''.join(MM).startswith(''.join(w),py):py+=len(''.join(w));c.append(['k',a[1:-1]])
                        else:
                            if a[0]=='(' and w:HATA.append(f'{y} PARANTEZ METİNDE YOK {a} (beklenen {''.join(MM)[py:py+25]})')
                            if c and c[-1][0]=='m':c[-1][1]+=' '+a
                            else:c.append(['m',a])
                    c=[[x,re.sub(r' (?=[.،؛:؟!])','',y)] for x,y in c]   # noktalama satır başına düşmesin
                    o['c'].append(c)
                U['o'].append(o);continue
            if k=='t':
                if v.count('{')!=v.count('}'):HATA.append(y+' süslü parantez')
                o['t'].append(v);say['t']+=len(v.split())
            elif k=='k':
                if '[[' not in v:HATA.append(y+' DİPNOTSUZ İZAH')
                o['k'].append(not_(v,o,y));say['k']+=1
            elif k=='oz':U['oz'].append(v)
            elif k=='al':U['al'].append([x.strip() for x in v.split(' | ')])
            else:HATA.append(f'{y} satır türü? {k}')
        for o in U['o']:
            ar=sum(len(x[1].split())-2*x[1].count('صلى الله عليه وسلم')-x[1].count('عليه الصلاة والسلام') for c in o['c'] for x in c);tr=sum(len(x.split()) for x in o['t'])
            if o['c'] and (not tr or ar>12 and tr<ar*.8):HATA.append(f'{os.path.basename(f)} KISA TERCÜME {tr}/{ar} {o["s"]}')
            if o['c'] and len(o['t'])!=len(o['c']):HATA.append(f'{os.path.basename(f)} paragraf sayısı {len(o["c"])}≠{len(o["t"])} {o["s"]} {o["t"][0][:40] if o["t"] else ""}')
        if len(U['al'])<3 or not U['oz']:HATA.append(os.path.basename(f)+' özet/mesele eksik')
        if mk:U['mk']=mk
        ad=os.path.basename(f)[:-4];U['p']=next((i for i,x in enumerate(PC,1) if x[1]<=ad<=x[2]),0)
        if not U['p']:HATA.append(ad+' hiçbir PDF cildinde değil')
        U['c']=int(C);sy=[o['s'] for o in U['o']] or ['0/0'];U['sf']=sy[0].split('–')[0]+'–'+re.split('[/–]',sy[-1])[-1];Z.append(U)
    if py!=len(''.join(MM)):HATA.append(f'{C}. cilt: şerh parantezlerinde geçmeyen metin: {"".join(MM)[py:py+40]}')
    print(f'{C}. cilt: kalan şerh {len(T)-yer} kelime, kalan metin {len(M)-my} kelime · sıradaki:',' '.join(x[0] for x in T[yer:yer+8]))
os.makedirs('data/medreseler/serh/fethbab',exist_ok=True);W=lambda f,v:json.dump(v,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
for i,u in enumerate(Z):W(f'data/medreseler/serh/fethbab/{i}.json',u)
W('data/medreseler/serh/fethbab.json',[{'t':u['t'],'c':u['c'],'p':u['p'],'sf':u['sf']} for u in Z]);json.dump(sorted(OK),open(OB,'w',encoding='utf8'),ensure_ascii=False,indent=0)
print(len(Z),'ünite ·',say,'· hata',len(HATA));[print('  ',h) for h in HATA[:60]]
