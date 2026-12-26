"""Muhtasarü'l-Ahdarî ünitelerini derler (depo kökünden): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/ahdari-kur.py
kaynak/ahdari-unite/NN.txt → serh/ahdari0..9.txt. Serh dosyaları elle değiştirilmez.
Metin elle yazılmaz: `p: > son kelimeler` satırı, kaynak/ahdari.txt'yi kalınan yerden bu kelimelerin sonuna kadar (harekesiz aranır) buraya getirir; böylece kelime atlanmaz.
Dipnot: şerhte [[abi 29]] veya [[semr 1/42]] veya [[umd teyemmüm]]; öbeğin sonunda `N abi 29 | ne alındı | o sayfada geçen Arapça ibare`. İbare sayfada yoksa haber verir."""
import sys,re,glob,importlib.util,os
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/ahdari-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
KAY={'abi':('هد','el-Âbî, Hidâyetü’l-müteabbidi’s-sâlik'),'umd':('عم','Mirdâsî, Umdetü’l-beyân'),'semr':('ثم','el-Âbî, es-Semerü’d-dânî'),'savi':('صا','Sâvî, Bulgatü’s-sâlik'),'dur':('در','Meyyâre, ed-Dürrü’s-semîn'),'fev':('فو','Nefrâvî, el-Fevâkihü’d-devânî'),'des':('دس','Desûkî, Hâşiye ale’ş-Şerhi’l-kebîr'),'kav':('قو','İbn Cüzey, el-Kavânînü’l-fıkhiyye'),'hid':('هن','Mergīnânî, el-Hidâye'),'mer':('مر','Şürünbülâlî, Merâkı’l-felâh')}   # (rumuz, eser); rumuzların anahtarı 00.txt mukaddimesindedir
TEK={'abi','semr','dur','kav','mer'}   # tek cilt: yalnız sayfa
ER=0;KUL=set()
def ky(key,an,yer):
    global ER
    k,p=key.split(' ',1);B=A.yukle(k);c=p if k=='umd' else tuple(map(int,p.split('/'))) if '/' in p else (1,int(p));an=A.nz(an)
    if c not in B:print('SAYFA YOK',yer,key);ER+=1
    elif not an:print('anahtarsız',yer,key);ER+=1
    elif an not in B[c]:print('ANAHTAR YOK',yer,key,'|',an,'→',[A.ad(x) for x in B if an in B[x]][:6]);ER+=1
    KUL.add(k);return KAY[k][0]+' '+(f'({p})' if k=='umd' else str(c[1]) if k in TEK else p)
W=' '.join(l.strip() for l in open('tools/medreseler/kaynak/ahdari.txt',encoding='utf8') if l.strip() and l[0]!='#').split(' ');WN=[A.nz(w) for w in W];yer=0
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
F=[f for f in sorted(glob.glob('tools/medreseler/kaynak/ahdari-unite/[0-9][0-9].txt')) if f[-6:]!='00.txt'];T={};dip=0
for f in F:
    u=os.path.basename(f)[:2];L=[l.rstrip() for l in open(f,encoding='utf8') if l.strip()];bas=[];B=[];son=[]
    for l in L:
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
            if not re.match(r'(bs|p|t|k|mh|ms|kd|dk|or|hd|tb|w): |\|',l):sys.exit(f'{u} satır: {l[:80]}')
            if re.match('(k|kd|dk): ',l) and '[[' not in l:print('DİPNOTSUZ',u,l[:70]);ER+=1
        sira=[l for z in('k: ','mh: ','ms: ','kd: ','dk: ') for l in b if l.startswith(z)];b=[l for l in b if not re.match('(k|mh|ms|kd|dk): ',l)];i=max(j for j,l in enumerate(b) if l[:3] in('t: ','w: '))+1;b=b[:i]+sira+b[i:];m={}
        def gg(x):
            if x[1] not in N:print('NOTU YOK',u,b[0][:40],x[1]);N[x[1]]=('?','')
            m.setdefault(x[1],len(m)+1);return '[^%d]'%m[x[1]]
        par=[re.sub(r'\[\[(.+?)\]\]',gg,l) for l in b]
        if set(N)-set(m):print(u,'kullanılmayan not:',set(N)-set(m));ER+=1
        dip+=len(m);cik+=par+[f'ky: {ky(k,N[k][1],u)} | {N[k][0]}' for k in m]
    S=[len([l for l in son if l.startswith(z)]) for z in('oz: ','al: ','s: ')]
    if not(3<=S[0]<=6 and S[1]>=3 and S[2]>=4):print('SAYI',u,S)
    T.setdefault((int(u)-1)//8,[]).extend(bas+cik+son+[''])
mk=[l.rstrip('\n') for l in open('tools/medreseler/kaynak/ahdari-unite/00.txt',encoding='utf8') if l.strip()];T[0]=mk+T[0]
for q in sorted(KUL):
    if KAY[q][0] not in {l.strip('| ').split(' ')[0] for l in mk if l[0]=='|'}:print('MUKADDİMEDE RUMUZ YOK',q);ER+=1
for g,x in T.items():open(f'tools/medreseler/serh/ahdari{g}.txt','w',encoding='utf8').write(f"# MUHTASARÜ'L-AHDARÎ — {g+1}. kısım. kaynak/ahdari-unite'den ahdari-kur.py ile derlenir, elle değiştirilmez\n"+'\n'.join(x).rstrip('\n')+'\n')
print(len(F),'ünite',dip,'dipnot · hata',ER,'· kalan metin',len(W)-yer,'kelime:',' '.join(W[yer:yer+8]))
