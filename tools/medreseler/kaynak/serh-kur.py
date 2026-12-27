"""Rumuzlu kitapların ünitelerini derler (depo kökünden): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/serh-kur.py <kitap>
kaynak/<kitap>-unite/00.txt (mukaddime mk:/mt:), NN.txt (üniteler), kaynak.json → serh/<kitap>0..9.txt. Serh dosyaları elle değiştirilmez.
kaynak.json: {"ad":"KİTABIN ADI","basi":8 (bir dosyadaki ünite sayısı; en çok 10 dosya),"kaynak":{"anahtar":["rumuz","Müellif, Eser",1 veya 0 (tek cilt mi)]}}
Metin elle yazılmaz, kaynak/<kitap>.txt'den gelir: nesirde `p: > son kelimeler` (kalınan yerden bu kelimelerin sonuna kadar), manzumede `b: > 4` (sıradaki 4 beyit; kaynakta satır ~sadr~acz).
Dipnot: şerhte [[anahtar 1/42]] (tek ciltte [[anahtar 42]]); öbeğin sonunda `N anahtar 1/42 | ne alındı | o sayfada geçen Arapça ibare`. İbare sayfada yoksa haber verir."""
import sys,re,glob,importlib.util,os,json
K=sys.argv[1];KL=f'tools/medreseler/kaynak/{K}-unite/';AY=json.load(open(KL+'kaynak.json',encoding='utf8'))
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/serh-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
KAY=AY['kaynak']
TEK={x for x in KAY if KAY[x][2]}
ER=0;KUL=set()
def ky(key,an,yer):
    global ER
    k,p=key.split(' ',1);B=A.yukle(k);c=tuple(map(int,p.split('/'))) if '/' in p else (1,int(p));an=A.nz(an)
    if c not in B:print('SAYFA YOK',yer,key);ER+=1
    elif not an:print('anahtarsız',yer,key);ER+=1
    elif an not in B[c]:print('ANAHTAR YOK',yer,key,'|',an,'→',[A.ad(x) for x in B if an in B[x]][:6]);ER+=1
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
F=sorted([f for f in glob.glob(KL+'[0-9]*.txt') if re.fullmatch(r'\d{2,3}\.txt',os.path.basename(f)) and os.path.basename(f)!='00.txt'],key=lambda f:int(os.path.basename(f)[:-4]));T={};dip=0
for f in F:
    u=os.path.basename(f)[:-4];L=[l.rstrip() for l in open(f,encoding='utf8') if l.strip()];bas=[];B=[];son=[]
    for l in L:
        if l[:5]=='b: > ':
            n=int(l[5:]);q=BY[by:by+n];by+=n
            if len(q)<n:print('BEYİT BİTTİ',u);ER+=1
            if B and not any(x[:3]=='t: ' for x in B[-1]):B[-1]+=['b: '+' | '.join(x) for x in q]
            else:B.append(['b: '+' | '.join(x) for x in q])
            continue
        if l[:5]=='p: > ':l='p: '+metin(l[5:],u)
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
        if any(l[:4]=='t: ¶' for l in b):b=[l for l in b if l[:4]=='bs: ']+[l for l in b if l[:3]=='p: ']+[l for l in b if l[:4]!='bs: ' and l[:3]!='p: ']   # ¶: uzun öbek; her p: kendi t: parçasıyla yan yana basılır
        par=[re.sub(r'\[\[(.+?)\]\]',gg,l) for l in b]
        if set(N)-set(m):print(u,'kullanılmayan not:',set(N)-set(m));ER+=1
        dip+=len(m);cik+=par+[f'ky: {ky(k,N[k][1],u)} | {N[k][0]}' for k in m]
    S=[len([l for l in son if l.startswith(z)]) for z in('oz: ','al: ','s: ')]
    if not(3<=S[0]<=6 and S[1]>=3 and S[2]>=4):print('SAYI',u,S)
    T.setdefault((int(u)-1)//AY.get('basi',8),[]).extend(bas+cik+son+[''])
mk=[l.rstrip('\n') for l in open(KL+'00.txt',encoding='utf8') if l.strip()];T[0]=mk+T[0];assert max(T)<10,'basi değerini büyüt: en çok 10 dosya'
for q in sorted(KUL):
    if KAY[q][0] not in {l.strip('| ').split(' ')[0] for l in mk if l[0]=='|'}:print('MUKADDİMEDE RUMUZ YOK',q);ER+=1
for g,x in T.items():open(f'tools/medreseler/serh/{K}{g}.txt','w',encoding='utf8').write(f"# {AY['ad']} — {g+1}. kısım. kaynak/{K}-unite'den serh-kur.py ile derlenir, elle değiştirilmez\n"+'\n'.join(x).rstrip('\n')+'\n')
print(len(F),'ünite',dip,'dipnot · hata',ER,'· kalan metin',len(W)-yer,'kelime:',' '.join(W[yer:yer+8]),'· kalan beyit',len(BY)-by)
