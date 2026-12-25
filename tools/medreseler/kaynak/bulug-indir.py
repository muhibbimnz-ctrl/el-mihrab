"""Bulûğ şerhinin kaynak metinlerini OpenITI’den indirir: bulug-indir.py <klasör>. Kısa adlar bulug-kur.py KAY ile aynıdır."""
import csv,io,os,subprocess,sys
D=sys.argv[1];os.makedirs(D,exist_ok=True);C=lambda u,f:subprocess.run(['curl','-sS','-m','300','-o',f,'-w','%{http_code} %{size_download}\n',u])
C('https://raw.githubusercontent.com/OpenITI/kitab-metadata-automation/master/output/OpenITI_Github_clone_metadata_light.csv',D+'/meta.csv')
R={r['versionUri']:r['url'] for r in csv.DictReader(open(D+'/meta.csv',encoding='utf8'),delimiter='\t')}
S='''fahl 0852IbnHajarCasqalani.BulughMaram.Sham19Y0017757-ara3
yaz 0852IbnHajarCasqalani.BulughMaram.ShamAY0034283-ara2
zuh 0852IbnHajarCasqalani.BulughMaram.Shamela0009111-ara1
bt 1119IbnMuhammadMaghribi.BadrTamam.Sham19Y0017747-ara1
feth 0852IbnHajarCasqalani.FathBari.Shamela0001673-ara1
umde 0855BadrDinCayni.CumdatQari.Shamela0005756-ara1
nasb 0762IbnYusufZaylaci.NasbRaya.Shamela0011428-ara1
tel 0852IbnHajarCasqalani.TalkhisHabir.Sham19Y0123608-ara1
mug 0977KhatibShirbini.MughniMuhtaj.Shamela0011444BK2-ara1
mec 0676Nawawi.Majmuc.Shamela0002186-ara1
kud 0620IbnQudamaMaqdisi.Mughni.Shamela0008463-ara1
kes 1051IbnYunusBuhutiHanbali.KashshafQinac.Shamela0021642-ara1
ins 0885CalaDinMardawi.Insaf.Shamela0021609-ara1
zah 0684ShihabDinQarafi.Dhakhira.Shamela0001717-ara1
rus 0595IbnRushdHafid.BidayatMujtahid.Shamela0021739-ara1
bed 0587IbnMascudCalaDinKasani.BadaicSanaic.Shamela0008183-ara1
hid 0593BurhanDinFarghaniMarghinani.HidayaFiSharhBidaya.Shamela0011820-ara1
bin 0855BadrDinCayni.BinayaSharhHidaya.Shamela0000427BK2-ara1
kad 0861IbnHumam.FathQadir.Shamela0021744-ara1
hat 0954HattabRucayniMaghribi.MawahibJalil.Shamela0000569-ara1
red 1252IbnCabidinDimashqi.RaddMukhtar.Shamela0021613-ara1
ist 0463IbnCabdBarr.IstidhkarJamic.Shamela0001722-ara1
hatt 0388AbuSulaymanKhattabi.MacalimSunan.Shamela0001442-ara1
subul 1182IbnIsmacilSancani.SubulSalam.Shamela0021590-ara1
tak 0852IbnHajarCasqalani.TaqribTahdhib.Shamela0008609-ara1
isa 0852IbnHajarCasqalani.IsabaFiTamyiz.Shamela0009767-ara4
zur 1122MuhammadZurqani.SharhCalaMuwatta.Shamela0000551-ara1
nev 0676Nawawi.MinhajFiSharhMuslim.Shamela0001711-ara1
erb 0676Nawawi.ArbacunaNawawiyya.Shamela0012836-ara1
erb2 0676Nawawi.ArbacunaNawawiyya.Sham19Y0147927-ara2
dak 0702IbnDaqiqCidQushayri.SharhArbacinaNawawiyya.Shamela0011244-ara1
cam 0795IbnRajabHanbali.JamicCulumWaHikam.Shamela0010443-ara1
tuf 0716NajmDinTufi.Tacyin.Sham19Y0018568-ara1'''
for l in S.split('\n'):
    a,u=l.split()
    if len(sys.argv)>2 and a not in sys.argv[2:]:continue   # yalnız istenen kitaplar
    print(a,end=' ',flush=True);C(R[u],f'{D}/{a}.txt')
