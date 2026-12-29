"""Mukaddimetü İbni's-Salâh ünitelerini derler (depo kökünden): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/ibnsalah-kur.py
kaynak/ibnsalah-unite/00.txt (mukaddime mk:/mt:), NNN.txt (üniteler), kaynak.json → serh/ibnsalah0..9.txt. Serh dosyaları elle değiştirilmez.
Metin elle yazılmaz, kaynak/ibnsalah.txt'den gelir: `p: > son kelimeler` (kalınan yerden bu kelimelerin sonuna kadar). Öbek 60 kelimeyi geçerse haber verir.
Bir şerhin altında birkaç metin parçası: p:/t: çiftleri art arda yazılır, ikinciden itibaren tercüme `t: ¶ …` ile başlar.
Dipnot satır içinde: [[ira 25|ne alındı|sayfadaki Arapça ibare]]; aynı öbekte ikinci defa [[ira 25]]. İbare sayfada yoksa hata verir. Çok ciltli: [[nuk 1/234|…|…]].
Istılahlar ünitenin en sonunda: `w: harekeli terim = Türkçe terim: mânâsı` (her satırda bir terim); kelime bölümü olarak derlenir."""
import sys,re,glob,importlib.util,os,json
K='ibnsalah';KL=f'tools/medreseler/kaynak/{K}-unite/';AY=json.load(open(KL+'kaynak.json',encoding='utf8'))
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/ibnsalah-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
KAY=AY['kaynak']
nz0=A.nz;kat=lambda x:' '.join(w for w in x.replace('ؤ','و').replace('ئ','ي').split() if len(w)>1);A.nz=lambda x:kat(nz0(x));SY={}   # ؤ=و, ئ=ي sayılır
def yuk(k):
    if k not in SY:SY[k]={a:kat(b) for a,b in A.yukle(k).items()}
    return SY[k]
TEK={x for x in KAY if KAY[x][2]}
ER=0;KUL=set()
def ky(key,an,yer):
    global ER
    k,p=key.split(' ',1);B=yuk(k);p=p if p[0].isdigit() else '0';c=tuple(map(int,p.split('/'))) if '/' in p else (1,int(p));an=A.nz(an)
    if c not in B:print('SAYFA YOK',yer,key);ER+=1
    elif not an:print('anahtarsız',yer,key);ER+=1
    elif an not in B[c]:print('ANAHTAR YOK',yer,key,'|',an,'→',[f'{x[0]}/{x[1]}' for x in B if an in B[x]][:6]);ER+=1
    KUL.add(k);return KAY[k][0]+' '+(str(c[1]) if k in TEK else p)
W=' '.join(l.strip() for l in open(f'tools/medreseler/kaynak/{K}.txt',encoding='utf8') if l.strip() and l[0] not in '#~').split(' ');WN=[A.nz(w) for w in W];yer=0
BY=[[y.strip() for y in l.strip()[1:].split('~')] for l in open(f'tools/medreseler/kaynak/{K}.txt',encoding='utf8') if l[0]=='~'];by=0
def metin(son,u):
    global yer,ER
    q=[x for x in A.nz(son).split() if x];i=yer
    while i<len(W):
        j=i;k=0
        while j<len(W) and k<len(q):
            if not WN[j]:j+=1;continue
            if WN[j]!=q[k]:break
            j+=1;k+=1
        if k==len(q):
            while j<len(W) and not WN[j]:j+=1
            r=' '.join(W[yer:j]);yer=j;return re.sub('،$','.',r)
        i+=1
    print('METİN YERİ YOK',u,son);ER+=1;return son
F=sorted([f for f in glob.glob(KL+'[0-9]*.txt') if os.path.basename(f)!='00.txt'],key=lambda f:int(os.path.basename(f)[:-4]));T={};dip=0
for f in F:
    u=os.path.basename(f)[:-4];L=[l.rstrip() for l in open(f,encoding='utf8') if l.strip()];bas=[];B=[];son=[]
    L2=[];mt=0
    for l in L:
        if l[:5]=='m: > ':
            L2+=(['bs: Sübkî’nin metni'] if not mt else ['bs: ·'])+['p: >m '+l[5:]];mt=2;continue
        if mt==2 and l[:3]=='t: ':l='t: {'+l[3:].replace('{','').replace('}','')+'}';mt=1
        L2.append(l)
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
        if l[:5]=='b: > ':
            n=int(l[5:]);q=BY[by:by+n];by+=n
            if len(q)<n:print('BEYİT BİTTİ',u);ER+=1
            if B and not any(x[:3]=='t: ' for x in B[-1]):B[-1]+=['b: '+' | '.join(x) for x in q]
            else:B.append(['b: '+' | '.join(x) for x in q])
            continue
        if l[:5] in('p: > ','p: >m'):
            sm=l[4]=='m';l=metin(l[5:],u);l='p: '+('('+re.sub('[()]','',l)+')' if sm else l);nk=len([x for x in l.split() if A.nz(x)])-1
            if nk>62:print('UZUN ÖBEK',u,nk,l[:50])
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
        yz_=''.join(l for l in b if l[:2]=='p:');tz=''.join(l for l in b if l[:2]=='t:')
        if not any(l[:3] in('k: ','kd:') for l in b) :print('ŞERHSİZ ÖBEK',u,tz[:60]);ER+=1
        if any(l[:4]=='t: ¶' for l in b):b=[l for l in b if l[:4]=='bs: ']+[l for l in b if l[:3]=='p: ']+[l for l in b if l[:4]!='bs: ' and l[:3]!='p: ']   # ¶: uzun öbek; her p: kendi t: parçasıyla yan yana basılır
        par=[re.sub(r'\[\[(.+?)\]\]',gg,l) for l in b]
        if set(N)-set(m):print(u,'kullanılmayan not:',set(N)-set(m));ER+=1
        dip+=len(m);cik+=par+[f'ky: {ky(k,N[k][1],u)} | {N[k][0]}' for k in m]
    S=[len([l for l in son if l.startswith(z)]) for z in('oz: ','al: ','s: ')]
    if not(3<=S[0]<=6 and S[1]>=3 and S[2]>=4):print('SAYI',u,S);ER+=1
    T.setdefault((int(u)-1)//AY.get('basi',20),[]).extend(bas+cik+(['sr: Bu ünitenin ıstılahları','w: '+'; '.join(IST)] if IST else [])+son+[''])
mk=[l.rstrip('\n') for l in open(KL+'00.txt',encoding='utf8') if l.strip()];T[0]=mk+T[0];assert max(T)<10,'basi değerini büyüt: en çok 10 dosya'
for q in sorted(KUL):
    if KAY[q][0] not in {l.strip('| ').split(' ')[0] for l in mk if l[0]=='|'}:print('MUKADDİMEDE RUMUZ YOK',q);ER+=1
for g,x in T.items():open(f'tools/medreseler/serh/{K}{g}.txt','w',encoding='utf8').write(f"# {AY['ad']} — {g+1}. kısım. kaynak/{K}-unite'den ibnsalah-kur.py ile derlenir, elle değiştirilmez\n"+'\n'.join(x).rstrip('\n')+'\n')
print(len(F),'ünite',dip,'dipnot · hata',ER,'· kalan metin',len(W)-yer,'kelime:',' '.join(W[yer:yer+8]),'· kalan beyit',len(BY)-by)
