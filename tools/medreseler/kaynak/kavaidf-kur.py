"""el-Ferâidü'l-behiyye ünitelerini derler (depo kökünden): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/kavaidf-kur.py
kaynak/kavaidf-unite/00.txt (mukaddime mk:/mt:), NN.txt (üniteler), kaynak.json → serh/kavaidf0..9.txt. Serh dosyaları elle değiştirilmez.
Beyit elle yazılmaz: `b: > 3` kaynak/kavaidf.txt'den sıradaki 3 beyti alır. Her üniteye kaçıncı beyitten kaçıncıya kadar düştüğü kaynak.json'da "plan" altındadır; tutmazsa hata verir.
kavaidf.txt'deki her `#` başlığı (kaide) bir `bs:` öbeğiyle başlamak zorundadır; bir kaide atlanamaz, iki kaide bir öbekte birleşemez. Öbek 60 kelimeyi geçerse hata verir.
Dipnot satır içinde: [[suy 8|ne alındı|sayfadaki harekesiz ibare]]; aynı başlık altında ikinci defa [[suy 8]]. İbare sayfada yoksa hata verir. mvh, fvd, srh taranmış baskının OCR'ıdır: ibare en az %80 benzerlikle aranır, asıl denetim sayfanın görüntüsüdür.
Istılahlar ünitenin en sonunda: `w: harekeli terim = Türkçe terim: mânâsı`."""
import sys,re,glob,importlib.util,os,json
K='kavaidf';KL=f'tools/medreseler/kaynak/{K}-unite/';AY=json.load(open(KL+'kaynak.json',encoding='utf8'))
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/kavaidf-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
KAY=AY['kaynak']
nz0=A.nz;kat=lambda x:' '.join(w for w in x.replace('ؤ','و').replace('ئ','ي').split() if len(w)>1);A.nz=lambda x:kat(nz0(x));SY={}   # ؤ=و, ئ=ي sayılır
def yuk(k):
    if k not in SY:SY[k]={a:kat(b) for a,b in A.yukle(k).items()}
    return SY[k]
TEK={x for x in KAY if KAY[x][2]}
ER=0;KUL=set()
def ky(key,an,yer):
    global ER
    k,p=key.split(' ',1);B=yuk(k);m=re.match(r'(\d+)(?:/(\d+))?$',p);an=A.nz(an)
    c=(0,0) if not m else (int(m[1]),int(m[2])) if m[2] else (1,int(p))
    if k=='mcl':c=(0,0)   # numara madde numarasıdır; metin tek parça aranır
    if c not in B:print('SAYFA YOK',yer,key);ER+=1
    elif not an:print('anahtarsız',yer,key);ER+=1
    elif k in OCR:
        if (o:=benzer(an,B[c]))<.8:print('İBARE BENZEMİYOR',yer,key,'|',an,'%.2f'%o);ER+=1
    elif an not in B[c]:print('ANAHTAR YOK',yer,key,'|',an,'→',[f'{x[0]}/{x[1]}' for x in B if an in B[x]][:6]);ER+=1
    KUL.add(k);return KAY[k][0]+' '+p
OCR={'mvh','fvd','srh'}
def benzer(an,sy):
    g=an.split();W=sy.split();G=' '.join(g);e=0
    for i in range(max(1,len(W)-len(g)+1)):
        for n in (len(g),len(g)+1,len(g)-1):
            if n>0:e=max(e,difflib.SequenceMatcher(None,G,' '.join(W[i:i+n]),autojunk=False).ratio())
    return e
import difflib
BY=[];BAS={}   # beyitler; başlığın düştüğü ilk beyit
for l in open(f'tools/medreseler/kaynak/{K}.txt',encoding='utf8'):
    if l[0]=='~':BY.append(l[1:].strip().split('~'))
    elif l[0]=='#':BAS[len(BY)]=l[2:].strip()
by=0
F=sorted([f for f in glob.glob(KL+'[0-9]*.txt') if os.path.basename(f)!='00.txt'],key=lambda f:int(os.path.basename(f)[:-4]));T={};dip=0
for f in F:
    u=os.path.basename(f)[:-4];L=[l.rstrip() for l in open(f,encoding='utf8') if l.strip()];bas=[];B=[];son=[]
    L2=[];bu0=by;obek=0
    for l in L:
        if l[:4]=='bs: ':obek=0
        if l[:5]=='b: > ':
            n=int(l[5:]);q=BY[by:by+n]
            for x in range(by,by+n):
                if x in BAS and (x!=by or obek):print('KAİDE BAŞI ÖBEK ORTASINDA',u,x+1,BAS[x]);ER+=1
            by+=n;obek+=n;L2+=['b: '+' | '.join(x) for x in q]
            if (nk:=len(' '.join(' '.join(x) for x in q).split()))>60:print('UZUN ÖBEK',u,nk);ER+=1
            continue
        if l[:3]=='b: ':print('BEYİT ELLE YAZILMIŞ',u,l[:60]);ER+=1
        L2.append(l)
    if AY['plan'][int(u)-1]!=[bu0+1,by]:print('PLAN TUTMUYOR',u,AY['plan'][int(u)-1],[bu0+1,by]);ER+=1
    L=[];NN={}
    for l in L2:
        if l[:4]=='bs: ':NN={}
        ek=[]
        def ic(x):
            y=[q.strip() for q in x[1].split('|')]
            if len(y)==3:
                if y[0] in NN:ek.append(None);NN[y[0]][0]+='; '+y[1]
                else:NN[y[0]]=[y[1],y[2]];ek.append(y[0])
            return f'[[{y[0]}]]'
        L.append(re.sub(r'\[\[(.+?)\]\]',ic,l));L+=[('N',q,NN[q]) for q in ek if q]
    IST=[l[3:].strip() for l in L if isinstance(l,str) and l[:3]=='w: '];L=[l for l in L if not(isinstance(l,str) and l[:3]=='w: ')]
    for q in IST:
        if q.count(' = ')!=1:print('ISTILAH BİÇİMİ',u,q[:60]);ER+=1
    if not IST:print('ISTILAH YOK',u);ER+=1
    L=[l if isinstance(l,str) else f'N {l[1]} | {l[2][0]} | {l[2][1]}' for l in L]
    for l in L:
        if l[:4]=='bs: ':B.append([l])
        elif re.match('(oz|al|s): ',l):son.append(l)
        elif B:B[-1].append(l)
        else:bas.append(l)
    cik=[]
    for b in B:
        N={}
        for l in b:
            if l[:2]=='N ':
                x=[y.strip() for y in l[2:].split('|')]
                if len(x)<2:sys.exit(f'{u}: {l}')
                N[x[0]]=(x[1],x[2] if len(x)>2 else '')
        b=[l for l in b if l[:2]!='N ']
        for l in b:
            if not re.match(r'(bs|b|p|t|k|mh|ms|kd|dk|or|hd|tb|w): |\|',l):sys.exit(f'{u} satır: {l[:80]}')
            if re.match('(k|kd|dk): ',l) and '[[' not in l:print('DİPNOTSUZ',u,l[:70]);ER+=1
        sira=[l for z in('k: ','mh: ','ms: ','kd: ','dk: ') for l in b if l.startswith(z)];b=[l for l in b if not re.match('(k|mh|ms|kd|dk): ',l)];i=max(j for j,l in enumerate(b) if l[:3] in('t: ','w: '))+1;b=b[:i]+sira+b[i:];m={}
        def gg(x):
            if x[1] not in N:print('NOTU YOK',u,b[0][:40],x[1]);N[x[1]]=('?','')
            m.setdefault(x[1],len(m)+1);return '[^%d]'%m[x[1]]
        b=[l for l in b if l!='bs: ·']
        tz=''.join(l for l in b if l[:2]=='t:')
        if not any(l[:3] in('k: ','kd:') for l in b) :print('ŞERHSİZ ÖBEK',u,tz[:60]);ER+=1
        if any(l[:3]=='b: ' for l in b)!=any(l[:3]=='t: ' for l in b):print('BEYİTLE TERCÜME BİRLİKTE DEĞİL',u,b[0][:50]);ER+=1
        par=[re.sub(r'\[\[(.+?)\]\]',gg,l) for l in b]
        if set(N)-set(m):print(u,'kullanılmayan not:',set(N)-set(m));ER+=1
        dip+=len(m);cik+=par+[f'ky: {ky(k,N[k][1],u)} | {N[k][0]}' for k in m]
    S=[len([l for l in son if l.startswith(z)]) for z in('oz: ','al: ','s: ')]
    if not(3<=S[0]<=6 and S[1]>=5 and S[2]>=6):print('SAYI',u,S);ER+=1
    T.setdefault((int(u)-1)//AY.get('basi',20),[]).extend(bas+cik+(['sr: Bu ünitenin ıstılahları','w: '+'; '.join(IST)] if IST else [])+son+[''])
mk=[l.rstrip('\n') for l in open(KL+'00.txt',encoding='utf8') if l.strip()];T[0]=mk+T[0];assert max(T)<10,'basi değerini büyüt: en çok 10 dosya'
for q in sorted(KUL):
    if KAY[q][0] not in {l.strip('| ').split(' ')[0] for l in mk if l[0]=='|'}:print('MUKADDİMEDE RUMUZ YOK',q);ER+=1
for g,x in T.items():open(f'tools/medreseler/serh/{K}{g}.txt','w',encoding='utf8').write(f"# {AY['ad']} — {g+1}. kısım. kaynak/{K}-unite'den kavaidf-kur.py ile derlenir, elle değiştirilmez\n"+'\n'.join(x).rstrip('\n')+'\n')
print(len(F),'ünite',dip,'dipnot · hata',ER)
