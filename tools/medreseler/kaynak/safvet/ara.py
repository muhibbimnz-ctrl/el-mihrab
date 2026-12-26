"""Safvet Dirâsesi Türkçe tefsirinin kaynaklarında arama (depo kökünden; kaynak klasörü $KAY, yoksa /home/claude/kay):
 ara.py indir                     kaynakları OpenITI'den indirir (Şâmile nüshaları, basılı cilt/sayfa numaralı)
 ara.py s <kısa> <c/s> [n]        sayfa oku (n sayfa)
 ara.py h <bhr|msl|trm|ebd|mac> <no…>   hadis oku · ara.py hb <kitap> "ibare" [adet]   hadis ara
 ara.py <kısa> "regex" [adet] [önce] [sonra] [c/s-c/s]      harekesiz ve hemzesiz ara (ه = ة, ي = ى)"""
import re,sys,pickle,os,csv,subprocess
D=os.environ.get('KAY','/home/claude/kay').rstrip('/')+'/'
U={'tbr':'0310Tabari.JamicBayan.Shamela0007798-ara1','kes':'0774IbnKathir.TafsirQuran.Shamela0008473-ara1','ksf':'0538JarAllahZamakhshari.Kashshaf.Shamela0023627-ara1','byz':'0685NasirDinBaydawi.AnwarTanzil.Shamela0023588-ara1','ebs':'0982IbnMuhammadAbuSucud.IrshadCaqlSalim.Shamela0001429-ara1','raz':'0606FakhrDinRazi.MafatihGhayb.Shamela0023635-ara1','krt':'0671AbuCabdAllahQurtubi.JamicLiAhkamQuran.Shamela0020855-ara1','bhm':'0745AbuHayyanGharnati.TafsirBahrMuhit.Shamela0023591-ara1','nes':'0710IbnAhmadHafizDinNasafi.Tafsir.Shamela0001394-ara1','hid':'0593BurhanDinFarghaniMarghinani.HidayaFiSharhBidaya.Shamela0011820-ara1','nasb':'0762IbnYusufZaylaci.NasbRaya.Shamela0011428-ara1','zky':'0762IbnYusufZaylaci.TakhrijAhadith.Shamela0008636-ara1','nsr':'0833IbnJazari.Nashr.Shamela0022642-ara1','rag':'0502RaghibIsbahani.Mufradat.Shamela0023636-ara1','vah':'0468IbnAhmadWahidiNaysaburi.AsbabNuzul.Shamela0011314-ara1','lub':'0911Suyuti.LubabNuqul.Shamela0002247-ara1','ati':'0541IbnCatiyyaAndalusi.MuharrarWajiz.Shamela0023632-ara1','drm':'0756IbnYusufSaminHalabi.DurrMasun.Shamela0009057-ara1','bhr':'0256Bukhari.Sahih.Shamela0001681-ara1','msl':'0261Muslim.Sahih.Shamela0001727-ara1','trm':'0279Tirmidhi.Sunan.Shamela0007895-ara2','ebd':'0275AbuDawudSijistani.Sunan.Shamela0001726-ara1','mac':'0273IbnMaja.Sunan.Shamela0001198-ara1','fth':'0852IbnHajarCasqalani.FathBari.Shamela0001673-ara1','ces':'0370IbnCaliJassas.AhkamQuran.Shamela0007370-ara1'}
HR='[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed]'
def nz(t):
    t=re.sub(HR,'',t);t=re.sub('[أإآٱ]','ا',t);return t.replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
def dz(t):return ' '.join(re.findall('[\u0621-\u064a]+',nz(t)))
def yukle(k):
    f=D+k+'.sfv.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    t=open(D+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=re.sub(r'ms\d+','',t);R={}
    P=re.split(r'PageV(\d+)P(\d+)',t)   # sayfa işareti sayfanın sonundadır
    for i in range(0,len(P)-1,3):
        v,p=int(P[i+1]),int(P[i+2]);Q=re.split(r'PageEndV\d+P(\d+)',P[i])   # Taberî: PageEnd = o sayfanın sonu; son parça bir sonraki sayfadadır
        for j in range(0,len(Q),2):
            n=int(Q[j+1]) if j+1<len(Q) else int(Q[j-1])+1 if j else p
            x=re.sub(r'\s+',' ',re.sub(r'\n(~~|#+)?',' ',Q[j])).strip('# =');R[(v,n)]=(R.get((v,n),'')+' '+x).strip()
    pickle.dump(R,open(f,'wb'));return R
HNO={'bhr':r'\n### \|+ (\d+) - ','msl':r'\n#+ (?:\$ \d+ -\s*)?(?:\n?# )?\((\d+)\)','trm':r'\n### \|+ ([٠-٩]+) - ','ebd':r'\n### \| (\d+) - ','mac':r'\n### \| (\d+) - '}
def had(k):
    """hadis kitabı: numara → metin (Buhârî ve ötekiler müteselsil numara, Müslim Abdülbâkī numarası)"""
    f=D+k+'.had.pkl'
    if os.path.exists(f):return pickle.load(open(f,'rb'))
    t=open(D+k+'.txt',encoding='utf8').read();t=re.sub(r'PageV\d+P\d+|ms\d+','',t);P=re.split(HNO[k],t);R={}
    for i in range(1,len(P)-1,2):n=int(P[i]);R[n]=(R.get(n,'')+' '+re.sub(r'\s+',' ',re.sub(r'\n(~~|#+)?',' ',P[i+1]))).strip()
    pickle.dump(R,open(f,'wb'));return R
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='h':   # hadis oku: ara.py h bhr 4474
        for n in a[2:]:print(f'[{a[1]} {n}]',re.sub(HR,'',had(a[1]).get(int(n),'YOK'))[:3000])
        sys.exit()
    if a[0]=='hb':  # hadis ara: ara.py hb bhr "ibare" [adet]
        rx=re.compile(nz(a[2]));c=0
        for n,x in had(a[1]).items():
            y=nz(x);m=rx.search(y)
            if m:print(f'[{a[1]} {n}] …{y[max(0,m.start()-200):m.end()+300]}…');c+=1
            if c>=int(a[3] if len(a)>3 else 3):break
        if not c:print('  YOK')
        sys.exit()
    if a[0]=='indir':
        os.makedirs(D,exist_ok=True);m=D+'meta.csv'
        if not os.path.exists(m):subprocess.run(['curl','-sS','-o',m,'https://raw.githubusercontent.com/OpenITI/kitab-metadata-automation/master/output/OpenITI_Github_clone_metadata_light.csv'],check=True)
        R={r['versionUri']:r['url'] for r in csv.DictReader(open(m,encoding='utf8'),delimiter='\t')}
        for p in [subprocess.Popen(['curl','-sSf','-o',D+k+'.txt',R[u]]) for k,u in U.items() if not os.path.exists(D+k+'.txt')]:p.wait()
    elif a[0]=='s':
        R=yukle(a[1]);v,p=map(int,a[2].split('/'))
        for i in range(int(a[3]) if len(a)>3 else 1):print(f'[{a[1]} {v}/{p+i}]',re.sub(HR,'',R.get((v,p+i),'YOK')))
    else:
        R=yukle(a[0]);n=int(a[2]) if len(a)>2 else 3;o=int(a[3]) if len(a)>3 else 150;s=int(a[4]) if len(a)>4 else 400;rx=re.compile(nz(a[1]));c=0
        lo,hi=(tuple(map(int,z.split('/'))) for z in a[5].split('-')) if len(a)>5 else ((0,0),(99,9999))
        for (v,p),x in R.items():
            if not lo<=(v,p)<=hi:continue
            y=re.sub(r'\s+',' ',nz(x));m=rx.search(y)
            if m:
                print(f'[{a[0]} {v}/{p}] …{y[max(0,m.start()-o):m.end()+s]}…');c+=1
                if c>=n:break
        if not c:print('  YOK')
