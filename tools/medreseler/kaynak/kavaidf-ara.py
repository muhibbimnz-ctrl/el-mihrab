"""el-Ferâidü'l-behiyye şerhinin kaynaklarında arama: kavaidf-ara.py "mak|ibare1.*ibare2|adet|önce|sonra" …   (harekesiz, hemzesiz; ه = ة, ي = ى)
Sayfa okuma: kavaidf-ara.py "mak|s 1/128" (harekesiz) · "mak|h 1/128,1/129" (asıl harfleriyle) · Kaynak klasörü $KAY (yoksa /home/claude/kay), adları kavaidf-kur.py KAY sözlüğünde. İndirme: kavaidf-ara.py indir"""
import sys,re,os,pickle
D=os.environ.get('KAY','/home/claude/kay')+'/'
URI={'nzm': '1035AbuBakrAhdal.FaraidBahiyya.ShamAY0037469-ara1', 'suy': '0911Suyuti.Ashbah.Shamela0021719-ara1', 'nuc': '0970IbnIbrahimIbnNujaymMisri.AshbahWaNazair.Shamela0001666-ara1', 'hmv': '1098IbnMuhammadShihabDinHamawi.GhamzCuyun.Shamela0021588-ara1', 'mcl': '1300Anonymous.MajallatAhkam.Other0001-ara1', 'mug': '0977KhatibShirbini.MughniMuhtaj.Shamela0011444BK2-ara1', 'tuh': '0974IbnHajarHaytami.TuhfatMuhtaj.Shamela0009059BK1-ara1', 'rvz': '0676Nawawi.RawdatTalibin.Shamela0000499-ara1', 'mns': '0794BadrDinZarkashi.ManthurFiQawacid.Shamela0021592-ara1', 'izz': '0660SultanCulamaCizzDinDimashqi.QawacidAhkam.Shamela0008608-ara1', 'sbk': '0771TajDinSubki.AshbahWaNazair.Shamela0008634-ara1', 'tlh': '0852IbnHajarCasqalani.TalkhisHabir.Shamela0001581-ara1', 'fth': '0852IbnHajarCasqalani.FathBari.Shamela0001673-ara1', 'rdm': '1252IbnCabidinDimashqi.RaddMukhtar.Shamela0021613-ara1', 'hid': '0593BurhanDinFarghaniMarghinani.HidayaFiSharhBidaya.Shamela0011820-ara1', 'bed': '0587IbnMascudCalaDinKasani.BadaicSanaic.Shamela0008183-ara1', 'msb': '0770IbnMuhammadFayyumiHamawi.MisbahMunir.Shamela0012145-ara1', 'tar': '0816IbnMuhammadSharifJurjani.Tacrifat.Shamela0007312-ara1', 'hul': '1111MuhammadAminMuhibbi.KhulasatAthar.Shamela0006678-ara1', 'zir': '1396KhayrDinZirikli.Aclam.Shamela0012286-ara1', 'keh': '1408CumarKahhala.MucjamMuallifin.Shamela0003901-ara1', 'kzn': '1067HajjiKhalifa.KashfZunun.Shamela0002118-ara1', 'nhc': '1004ShamsDinRamli.NihayatMuhtaj.JK007135-ara1', 'nvm': '0676Nawawi.Majmuc.Shamela0002186-ara1'}
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ﷺ','');return ' '.join(re.findall('[\u0621-\u064a]+',t))
def numara(t):   # numarasız sayfa (V00P000): komşu iki sayfanın arasındaki boşluğu tam dolduruyorsa sıradan numaralanır
    P=[[int(a),int(b)] for a,b in re.findall(r'PageV(\d+)P(\d+)',t)];i=0
    while i<len(P):
        if P[i][1]==0:
            j=i
            while j<len(P) and P[j][1]==0:j+=1
            if i and j<len(P) and P[i-1][0]==P[j][0] and P[j][1]-P[i-1][1]==j-i+1:
                for q in range(i,j):P[q]=[P[i-1][0],P[i-1][1]+q-i+1]
            i=j
        else:i+=1
    it=iter(P);return re.sub(r'PageV\d+P\d+',lambda m:'PageV%02dP%03d'%tuple(next(it)),t)
def oku(k):   # OpenITI metni + kavaidf-samila.py'nin eklediği sayfalar (aynı sayfada ek olan geçerlidir)
    t=open(D+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=numara(t);e=D+k+'.ek.txt'
    if os.path.exists(e):
        y=open(e,encoding='utf8').read();v=set(re.findall(r'PageV\d+P\d+',y));q=re.split(r'(PageV\d+P\d+)',t);t=''.join(q[i]+q[i+1] for i in range(0,len(q)-1,2) if q[i+1] not in v)+y
    return t
def yukle(k):
    p=D+k+'.kavaidf.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    t=oku(k);t=re.sub(r'ms\d+','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t);S={}
    for i in range(0,len(q)-1,3):a=(int(q[i+1]),int(q[i+2]));S[a]=(S.get(a,'')+' '+nz(q[i])).strip()
    pickle.dump(S,open(p,'wb'));return S
def ham(k,v,p):   # sayfanın asıl harfleri
    f=D+k+'.kavaidf-ham.pkl'
    if not os.path.exists(f):
        t=oku(k);q=re.split(r'PageV(\d+)P(\d+)',t);S={}
        for i in range(0,len(q)-1,3):a=(int(q[i+1]),int(q[i+2]));S[a]=S.get(a,'')+q[i]
        pickle.dump(S,open(f,'wb'))
    return re.sub(r'\s*\n(#\s*)?(~~)?',lambda m:'\n' if m[1] else ' ',re.sub(r'ms\d+','',pickle.load(open(f,'rb')).get((v,p),'YOK'))).strip()
if __name__=='__main__':
    if sys.argv[1]=='indir':
        import subprocess,csv
        os.makedirs(D,exist_ok=True);C=lambda u,f:subprocess.run(['curl','-sS','-o',f,u]);C('https://raw.githubusercontent.com/OpenITI/kitab-metadata-automation/master/output/OpenITI_Github_clone_metadata_light.csv',D+'meta.csv')
        R={r['versionUri']:r['url'] for r in csv.DictReader(open(D+'meta.csv',encoding='utf8'),delimiter='\t')}
        from concurrent.futures import ThreadPoolExecutor as E
        list(E(10).map(lambda x:os.path.exists(D+x[0]+'.txt') or C(R[x[1]],D+x[0]+'.txt'),URI.items()))
        sys.exit()
    for q in sys.argv[1:]:
        k,r,n,a,b=(q.split('|')+['2','60','420'][len(q.split('|'))-2:])[:5];print('##',k,r)
        if not os.path.exists(D+k+'.txt'):print('  ANAHTAR YOK');continue
        S=yukle(k)
        if r[:2]=='h ':
            for q in r[2:].split(','):print('[',q,']',ham(k,*map(int,q.split('/'))))
            continue
        if r[:2]=='s ':print(S.get(tuple(map(int,r[2:].split('/')))));continue
        n=int(n);g=re.sub('[أإآ]','ا',r).replace('ى','ي').replace('ة','ه')
        for (v,p),x in S.items():
            m=re.search(g,x)
            if m:
                print(f'[{v}/{p}]',x[max(0,m.start()-int(a)):m.end()+int(b)]);n-=1
                if n<=0:break
        else:
            if n==int(q.split('|')[2]) if q.count('|')>1 else n==2:print('  YOK')
