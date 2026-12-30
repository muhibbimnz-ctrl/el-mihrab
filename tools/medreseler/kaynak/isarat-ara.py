"""İşârâtü'l-merâm şerhinin kaynaklarında arama: isarat-ara.py "mak|ibare1.*ibare2|adet|önce|sonra" …   (harekesiz, hemzesiz; ه = ة, ي = ى)
Sayfa okuma: isarat-ara.py "mak|s 1/128" (harekesiz) · "mak|h 1/128,1/129" (asıl harfleriyle) · Kaynak klasörü $KAY (yoksa /home/claude/kay), adları isarat-kur.py KAY sözlüğünde. İndirme: isarat-ara.py indir"""
import sys,re,os,pickle
D=os.environ.get('KAY','/home/claude/kay')+'/'
URI={'ebs':'0150AbuHanifa.FiqhAbsat.Shamela0006387-ara1','ekb':'0150AbuHanifa.FiqhAkbar.Shamela0006388-ara1','vas':'0150AbuHanifa.Wasiyya.ShamAY0035261-ara1','mus':'0150AbuHanifa.Musnad.Shamela0029120-ara1','tvh':'0333AbuMansurMaturidi.Tawhid.Shamela0006365-ara1','tev':'0333AbuMansurMaturidi.Tafsir.Shamela0095590-ara1','bhr':'0508AbuMucinNasafi.BahrKalam.Kraken22021606121700-ara1','tmh':'0508AbuMucinNasafi.TamhidFiUsulDin.Kraken22021606122004-ara1','bdy':'0580NurDinSabuni.BidayaMinKifaya.Kraken220216061233-ara1','gaz':'0593IbnMuhammadJamalDinGhaznawi.UsulDin.Shamela0006371-ara1','min':'1014MullaCaliQari.MinahRawdAzhar.Kraken220216061221-ara1','trk':'0733ShujacDinTurkistani.SharhCaqidaTahawiyya.Kraken22021606122501-ara1','mak':'0792IbnCumarTaftazani.SharhMaqasid.ShamAY0033884-ara1','mev':'0816IbnMuhammadSharifJurjani.SharhMawaqif.Kraken22021606123102Vols-ara1','iji':'0756CadudDinIji.Mawaqif.ShamAY0033881-ara1','tlv':'0792IbnCumarTaftazani.TalwihCalaTawdih.Shamela0009508-ara1','ikt':'0505Ghazali.Iqtisad.Shamela0009217-ara1','mil':'0548Shahrastani.MilalWaNihal.Shamela0011812-ara1','nih':'0548Shahrastani.NihayatAqdam.ShamAY0033895-ara1','mkl':'0324Ashcari.MaqalatIslamiyyin.Shamela0037614-ara1','iba':'0324Ashcari.Ibana.Shamela0008178-ara1','lum':'0324Ashcari.LamcFiRadd.Rafed0003452-ara1','ins':'0403AbuBakrBaqillani.Insaf.ShamAY0035407-ara1','bak':'0403AbuBakrBaqillani.TamhidAwail.Shamela0006389-ara1','erb':'0606FakhrDinRazi.ArbacinFiUsulDin.Rafed0003314Vols-ara1','mlm':'0606FakhrDinRazi.MacalimUsulDin.Shamela0006372-ara1','mtl':'0606FakhrDinRazi.MatalibCaliya.Rafed0003630Vols-ara1','raz':'0606FakhrDinRazi.MafatihGhayb.Shamela0023635-ara1','est':'0606FakhrDinRazi.AsasTaqdis.JK001259-ara1','hal':'0403AbuCabdAllahHalimi.MinhajFiShucabIman.Sham19Y0018567-ara1','tbk':'0571IbnCasakir.TabyinKadhib.Shamela0006549-ara1','kes':'0730IbnAhmadCalaDinBukhari.KashfAsrar.Shamela0009062-ara1','bez':'0482IbnMuhammadBazdawi.KanzWusul.JK000173-ara1','cev':'0775IbnAbiWafa.JawahirMudiya.Shamela0006725BK1-ara1','tac':'0879IbnQutlubugha.TajTarajim.Shamela0010925-ara1','hul':'1111MuhammadAminMuhibbi.KhulasatAthar.Shamela0006678-ara1','say':'0436HusaynSaymari.AkhbarAbiHanifa.Shamela0006651-ara1','hat':'0463KhatibBaghdadi.TarikhBaghdad.Shamela0000736-ara2','sub':'0771TajDinSubki.TabaqatShaficiyyaKubra.Shamela0006739-ara1','ned':'0385IbnNadim.Fihrist.Shamela0007642-ara3','ens':'0562Samcani.Ansab.Shamela0012317-ara1','kzn':'1067HajjiKhalifa.KashfZunun.Shamela0002118-ara1','zir':'1396KhayrDinZirikli.Aclam.Shamela0012286-ara1','mrk':'1014MullaCaliQari.MirqatMafatih.Shamela0008176-ara1','fth':'0861IbnHumam.FathQadir.Shamela0021744-ara1','far':'0429IbnTahirBaghdadi.FarqBaynaFiraq.Shamela0006520-ara1','tar':'0816IbnMuhammadSharifJurjani.Tacrifat.Shamela0007312-ara1','mky':'0395IbnFarisQazwini.MucjamMaqayis.Shamela0021710-ara1','rag':'0502RaghibIsbahani.Mufradat.Shamela0023636-ara1','msb':'0770IbnMuhammadFayyumiHamawi.MisbahMunir.Shamela0012145-ara1','mnk':'0748Dhahabi.ManaqibAbiHanifa.Shamela0010461BK1-ara1','siy':'0748Dhahabi.SiyarAclamNubala.Sham30K0010906-ara1','miz':'0748Dhahabi.MizanIctidal.Shamela0001692-ara3','lsm':'0852IbnHajarCasqalani.LisanMizan.Shamela0036357-ara1','isb':'0852IbnHajarCasqalani.IsabaFiTamyiz.Shamela0009767-ara4','mec':'0807NurDinHaythami.MajmacZawaid.Shamela0000061-ara1','hly':'0430AbuNucaymIsbahani.HilyatAwliya.Shamela0010495-ara1','tis':'0430AbuNucaymIsbahani.TarikhIsbahan.Shamela0001714-ara1','kss':'1158IbnCaliFaruqiTahanawi.KashshafIstalahat.Shamela0002573-ara1','fey':'1031CabdRaufMunawi.FaydQadir.Shamela0021660-ara1','teh':'0742Mizzi.TahdhibKamal.Shamela0003722-ara1'}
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
def oku(k):   # OpenITI metni + isarat-samila.py'nin eklediği sayfalar (aynı sayfada ek olan geçerlidir)
    t=open(D+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=numara(t);e=D+k+'.ek.txt'
    if os.path.exists(e):
        y=open(e,encoding='utf8').read();v=set(re.findall(r'PageV\d+P\d+',y));q=re.split(r'(PageV\d+P\d+)',t);t=''.join(q[i]+q[i+1] for i in range(0,len(q)-1,2) if q[i+1] not in v)+y
    return t
def yukle(k):
    p=D+k+'.isarat.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    t=oku(k);t=re.sub(r'ms\d+','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t);S={}
    for i in range(0,len(q)-1,3):a=(int(q[i+1]),int(q[i+2]));S[a]=(S.get(a,'')+' '+nz(q[i])).strip()
    pickle.dump(S,open(p,'wb'));return S
def ham(k,v,p):   # sayfanın asıl harfleri
    f=D+k+'.isarat-ham.pkl'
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
