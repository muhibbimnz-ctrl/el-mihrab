"""Nesefî Tefsiri (Medârik) ünitelerini derler (depo kökünden): python3 tools/medreseler/kaynak/nesefi-kur.py <cilt>
kaynak/nesefi-unite/<cilt>/NN.txt → serh/nesefi<cilt>0..9.txt (kitap adı: nesefi<cilt>). Serh dosyaları elle değiştirilmez. Dipnot: şerhte [[ksf 1/12]]; aynı öbeğin sonunda
`N ksf 1/12 | ne alındı | o sayfada geçen Arapça ibare`. İbare sayfada yoksa haber verir. Kaynak indirme ve arama: nesefi-ara.py"""
import sys,re,glob,importlib.util,os
s=importlib.util.spec_from_file_location('a','tools/medreseler/kaynak/sasi-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
CILT=sys.argv[1]
KAY={'ksf':'Zemahşerî, el-Keşşâf','byz':'Beyzâvî, Envâru’t-tenzîl','ebs':'Ebüssuûd, İrşâdü’l-akli’s-selîm','tib':'Tîbî, Fütûhu’l-gayb','raz':'Fahreddin er-Râzî, Mefâtîhu’l-gayb','krt':'Kurtubî, el-Câmi‘ li-ahkâmi’l-Kur’ân','slb':'Sa‘lebî, el-Keşf ve’l-beyân','bhm':'Ebû Hayyân, el-Bahru’l-muhît','zky':'Zeylaî, Tahrîcü ehâdîsi’l-Keşşâf','itk':'Süyûtî, el-İtkān','nsr':'İbnü’l-Cezerî, en-Neşr','lis':'İbn Manzûr, Lisânü’l-Arab','mbs':'Serahsî, el-Mebsût','hid':'Merginânî, el-Hidâye','bed':'Kâsânî, Bedâiu’s-sanâi‘','red':'İbn Âbidîn, Reddü’l-muhtâr','ser':'Serahsî, Usûl','kef':'Abdülazîz el-Buhârî, Keşfü’l-esrâr','fev':'Leknevî, el-Fevâidü’l-behiyye','kzn':'Kâtib Çelebi, Keşfü’z-zunûn'}
ER=0
def ky(key,an,yer):
    global ER
    k,p=key.split(' ',1)
    B=A.yukle(k);c=tuple(map(int,p.split('/')));an=A.nz(an)
    if c not in B:print('SAYFA YOK',yer,key);ER+=1
    elif not an:print('anahtarsız',yer,key);ER+=1
    elif an not in B[c]:print('ANAHTAR YOK',yer,key,'|',an,'→',[f'{a}/{b}' for a,b in B if an in B[(a,b)]][:6]);ER+=1
    return f'{KAY[k]}, '+(f's. {c[1]}' if k=='fev' else p)
F=sorted(glob.glob(f'tools/medreseler/kaynak/nesefi-unite/{CILT}/[0-9][0-9].txt'));T={};dip=0
for f in F:
    u=os.path.basename(f)[:2];L=[l.rstrip() for l in open(f,encoding='utf8') if l.strip()];bas=[];B=[];son=[]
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
            if not re.match(r'(bs|p|t|k|kd|dk|or|hd|tb|w): |\|',l):sys.exit(f'{u} satır: {l[:80]}')
        i=next((i for i,l in enumerate(b) if l[:3]=='k: '),len(b));sira=[l for z in('k: ','kd: ','dk: ') for l in b if l.startswith(z)];b=[l for l in b if not re.match('(k|kd|dk): ',l)];i=max(j for j,l in enumerate(b) if l[:3]=='t: ')+1;b=b[:i]+sira+b[i:];m={}
        def gg(x):
            if x[1] not in N:print('NOTU YOK',u,b[0][:40],x[1]);N[x[1]]=('?','')
            m.setdefault(x[1],len(m)+1);return '[^%d]'%m[x[1]]
        par=[re.sub(r'\[\[(.+?)\]\]',gg,l) for l in b]
        if set(N)-set(m):print(u,'kullanılmayan not:',set(N)-set(m));ER+=1
        if not m:print('dipnotsuz öbek',u,b[0])
        dip+=len(m);cik+=par+[f'ky: {ky(k,N[k][1],u)} | {N[k][0]}' for k in m]
    S=[len([l for l in son if l.startswith(z)]) for z in('oz: ','al: ','s: ')]
    if not(3<=S[0]<=6 and S[1]>=3 and S[2]>=4):print('SAYI',u,S)
    T.setdefault((int(u)-1)//8,[]).extend(bas+cik+son+[''])
for g,x in T.items():open(f'tools/medreseler/serh/nesefi{CILT}{g}.txt','w',encoding='utf8').write(f"# NESEFÎ TEFSİRİ {CILT}. cilt, {g+1}. kısım. kaynak/nesefi-unite'den nesefi-kur.py ile derlenir, elle değiştirilmez\n"+'\n'.join(x).rstrip('\n')+'\n')
print(len(F),'ünite',dip,'dipnot · hata',ER)
