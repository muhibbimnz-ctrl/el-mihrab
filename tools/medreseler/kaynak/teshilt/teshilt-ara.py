"""Teshîl izahlarının kaynakları (depo kökünden; KAY=<klasör>).  İndirme: teshilt-ara.py indir
Arama: teshilt-ara.py "aty|ibare1.*ibare2|adet|önce|sonra" …   Sayfa: teshilt-ara.py "aty|s 1/58"   (harekesiz, hemzesiz; ه = ة, ي = ى)
tah: asıl baskının (Sâlihî, 2. tahkik) sayfaları, resimden okunmuş metin · tyr: Müsâid et-Tayyâr'ın mukaddime şerhi · öbür adlar AD'dadır"""
import sys,os,csv,subprocess,runpy,re,json,gzip,glob
H=os.path.dirname(os.path.abspath(__file__));K=os.environ.get('KAY','/home/claude/kay')+'/'
I='0741IbnAhmadGharnatiKalbi.'
URI={'tsh':I+'TashilLiCulumTanzil.Shamela0023626-ara1','kav':I+'QawaninFiqhiyya.Shamela0006193-ara1','tkr':I+'TaqribWusul.Sham19Y0017874-ara1','aty':'0541IbnCatiyyaAndalusi.MuharrarWajiz.Shamela0023632-ara1','ksf':'0538JarAllahZamakhshari.Kashshaf.Shamela0023627-ara1','arb':'0543IbnCarabiIshbili.AhkamQuran.Shamela0001464-ara1','krt':'0671AbuCabdAllahQurtubi.JamicLiAhkamQuran.Shamela0020855-ara1','dan':'0444AbuCamrDani.TaysirFiQiraatSabc.Shamela0005527-ara1','nsr':'0833IbnJazari.Nashr.Shamela0022642-ara1','bhm':'0745AbuHayyanGharnati.TafsirBahrMuhit.Shamela0023591-ara1','tab':'0310Tabari.JamicBayan.Shamela0000043-ara1','ksr':'0774IbnKathir.TafsirQuran.Shamela0008473-ara1','dur':'0911Suyuti.DurrManthur.Shamela0012884-ara1','zky':'0762IbnYusufZaylaci.TakhrijAhadith.Shamela0008636-ara1','vah':'0468IbnAhmadWahidiNaysaburi.AsbabNuzul.Shamela0011314-ara1','itk':'0911Suyuti.Itqan.Shamela0011728-ara1','mlk':'0708IbnIbrahimAbuJacfarGharnati.MalakTawilQatic.Shamela0001419-ara1','bdy':'0595IbnRushdHafid.BidayatMujtahid.Shamela0021739-ara1','mec':'0676Nawawi.Majmuc.Shamela0002186-ara1','hvi':'0450AbuHasanMawardi.HawiKabir.Shamela0006157-ara1','mgn':'0620IbnQudamaMaqdisi.Mughni.Shamela0008463-ara1','hid':'0593BurhanDinFarghaniMarghinani.HidayaFiSharhBidaya.Shamela0011820-ara1','bed':'0587IbnMascudCalaDinKasani.BadaicSanaic.Shamela0008183-ara1','lis':'0711IbnManzurIfriqi.LisanCarab.Shamela0001687-ara1','buh':'0256Bukhari.Sahih.Shamela0001681-ara1','mus':'0261Muslim.Sahih.Shamela0001727-ara1','tir':'0279Tirmidhi.Sunan.Shamela0001435-ara1','ebd':'0275AbuDawudSijistani.Sunan.Shamela0001726-ara1','nes':'0303Nasai.SunanSughra.Shamela0000829-ara1','mac':'0273IbnMaja.Sunan.Shamela0001198-ara1','muv':'0179MalikIbnAnas.Muwatta.Shamela0001699-ara1','mnd':'0241IbnHanbal.Musnad.Shamela0025794-ara1','hak':'0405HakimNaysaburi.Mustadrak.Shamela0002266-ara1','ftb':'0852IbnHajarCasqalani.FathBari.Shamela0001673-ara1'}
AD={'tah':'et-Teshîl, Sâlihî tahkiki','sal':'Sâlihî’nin dipnotu','tyr':'Tayyâr, Şerhu Mukaddimeti’t-Teshîl','kav':'İbn Cüzey, el-Kavânînü’l-fıkhiyye','tkr':'İbn Cüzey, Takrîbü’l-vusûl','aty':'İbn Atıyye, el-Muharrerü’l-vecîz','ksf':'Zemahşerî, el-Keşşâf','arb':'İbnü’l-Arabî, Ahkâmü’l-Kur’ân','krt':'Kurtubî, el-Câmi‘','dan':'Dânî, et-Teysîr','nsr':'İbnü’l-Cezerî, en-Neşr','bhm':'Ebû Hayyân, el-Bahrü’l-muhît','tab':'Taberî, Câmiu’l-beyân','ksr':'İbn Kesîr, Tefsîr','dur':'Süyûtî, ed-Dürrü’l-mensûr','zky':'Zeylaî, Tahrîcü ehâdîsi’l-Keşşâf','vah':'Vâhidî, Esbâbü’n-nüzûl','itk':'Süyûtî, el-İtkān','mlk':'İbnü’z-Zübeyr, Milâkü’t-te’vîl','bdy':'İbn Rüşd, Bidâyetü’l-müctehid','mec':'Nevevî, el-Mecmû‘','hvi':'Mâverdî, el-Hâvi’l-kebîr','mgn':'İbn Kudâme, el-Muğnî','hid':'Mergīnânî, el-Hidâye','bed':'Kâsânî, Bedâi‘','lis':'İbn Manzûr, Lisânü’l-Arab','buh':'Buhârî, es-Sahîh','mus':'Müslim, es-Sahîh','tir':'Tirmizî, es-Sünen','ebd':'Ebû Dâvûd, es-Sünen','nes':'Nesâî, es-Sünen','mac':'İbn Mâce, es-Sünen','muv':'Mâlik, el-Muvatta’','mnd':'Ahmed, el-Müsned','hak':'Hâkim, el-Müstedrek','ftb':'İbn Hacer, Fethu’l-bârî'}
TEK={'tyr','tkr','dan','kav'}   # tek ciltlik eserler: s. N
def cs(n):   # Şâmile sayfası → 1. basımın cildi ve sayfası
    b=max(x for x in(8,596,1432,2227,-9) if x<=n);v={8:1,596:2,1432:3,2227:4}.get(b,1);q=open(f'{K}teshil/sh30186/{n}.txt',encoding='utf8').readline().strip();return v,int(q) if q.isdigit() else n
def indir():
    R={r['versionUri']:r['url'] for r in csv.DictReader(open(K+'meta.csv',encoding='utf8'),delimiter='\t')}
    for k,u in URI.items():
        if u not in R:print('YOK',k,u)
    for p in [subprocess.Popen(['curl','-sS','-o',K+k+'.txt',R[u]]) for k,u in URI.items() if u in R and (not os.path.exists(K+k+'.txt') or k in('nes',))]:p.wait()
    # asıl baskının sayfaları: basılı sayfa = resim sırası - 1
    o='#META#Header#End#\n'
    for v in '123':
        P=json.loads(gzip.open(f'{K}teshil/pi{v}.gz').read());T=gzip.open(f'{K}teshil/st{v}.gz').read().decode()
        for i,q in enumerate(P):o+=re.sub('ئ(?![\u0621-\u0652])','ى',T[q[0]:q[1]].replace('\n',' '))+f'\nPageV0{v}P{i:03d}\n'
    open(K+'tah.txt','w',encoding='utf8').write(o);o='#META#Header#End#\n'
    for f in sorted(glob.glob(K+'teshil/sh13892/*.txt'),key=lambda f:int(os.path.basename(f)[:-4])):
        n,_,t=open(f,encoding='utf8').read().partition('\n')
        if n.strip().isdigit():o+=t.replace('\n',' ')+f'\nPageV01P{int(n):03d}\n'
    open(K+'tyr.txt','w',encoding='utf8').write(o);o='#META#Header#End#\n'
    for n in range(1,3031):o+=open(f'{K}teshil/sh30186/{n}.txt',encoding='utf8').read().partition('\n')[2].replace('\n',' ')+'\nPageV%02dP%03d\n'%cs(n)
    open(K+'sal.txt','w',encoding='utf8').write(o)
if __name__=='__main__':
    if sys.argv[1:]==['indir']:indir()
    else:runpy.run_path(H+'/../sasi-ara.py',run_name='__main__')
