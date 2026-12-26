import csv,re,os,subprocess,json
csv.field_size_limit(10**9)
W='''merah 0855ShamsDinDikunquz.SharhCalaMarahArwah.Shamela0023140-ara1
lamiye 0672IbnMalik.NazmLamiyyatAfcal.ShamAY0037033-ara1
sacur 1304Dahlan.SharhAjrumiyya.ShamAY0037050-ara1
imriti 0989SharafDinCimriti.DurraBahiyya.Shamela0002084-ara1
mutem 0954HattabRucayniMaghribi.MutammimatAjrumiyya.Shamela0004234-ara1
suzur 0761JamalDinIbnHisham.MatnShudhurDhahab.Shamela0096770-ara1
elfiyye 0672IbnMalik.Alfiyya.Shamela0008522-ara1
akil 0769IbnCaqilBahaDinMisri.SharhCalaAlfiyya.JK001328-ara1
mugni 0761JamalDinIbnHisham.MughniLabib.JK001131-ara1
kafiye 0646IbnCumarIbnHajibKurdi.KafiyaFiCilmNahw.Sham19Y0122234-ara1
cami 0898NurDinJami.FawaidDiyaiyya.ShamAY0037081-ara1
cevahir 1362AhmadHashimi.JawahirBalagha.Hindawi085925824-ara1
meani 0792IbnCumarTaftazani.MukhtasarMacani.Shia003956-ara1
makamat 0516IbnCaliHariri.Maqamat.JK009202-ara1
tuhfe 1208SulaymanJamzuriAffandi.TuhfatAtfal.JK000963-ara1
berahin 0895AbuCabdAllahSanusi.MatnSanusiyya.JK001240-ara1
tahavi 0321Tahawi.MatnCaqida.JK000126-ara1
bhidaye 0505Ghazali.BidayatHidaya.Shamela0012718-ara1
sefine 1271SalimHadrami.MatnSafinatNaja.ShamAY0037367-ara1
gaye 0593IbnHusaynShihabDinIsbahani.GhayaWaTaqrib.Shamela0011370-ara1
karib 0918IbnQasimShamsDinGhazzi.FathQarib.Shamela0035120-ara1
muin 0987ZaynDinMalibari.FathMucin.JK000228-ara1
salik 0769IbnLuluShihabDinIbnNaqibShafici.CumdatSalik.Shamela0037344-ara1
ikna 0977KhatibShirbini.Iqnac.JK000291-ara1
ahdari 0983IbnMuhammadSahgirAkhdari.MukhtasarFiCibadat.JK009285-ara1
asmavi 1000CabdBariAshmawi.MatnCashmawiyya.Shamela0037326-ara1
rahbiyye 0577IbnMutafannina.BughyatBahith.Shamela0011372-ara1
varakat 0864IbnAhmadJalalDinMahalli.SharhWaraqatFiUsulFiqh.Shamela0021547-ara1
kavaidf 1035AbuBakrAhdal.FaraidBahiyya.ShamAY0037469-ara1
beykuni 1080IbnMuhammadBayquniDimashqi.ManzumaBayquniyya.JK010967-ara1
celaleyn 0911Suyuti.TafsirJalalayn.JK000818-ara1
sifa 0544QadiCiyad.Shifa.Shamela0023645-ara1
luma 0786ShahidAwwal.LumcaDimashqiyya.Shia000120-ara1
mealim 1011IbnShahidThani.MacalimDin.Shia002755-ara1
kifaye 1329MuhammadKazimAkhundKhurasani.KifayatUsul.Shia002773-ara1
resail 1281MurtadaAnsari.FaraidUsul.Shia002766Vols-ara1
mekasib 1281MurtadaAnsari.Makasib.Shia000376Vols-ara1
siir 0486IbnAhmadZuzani.SharhMucallaqat.Shamela0011253-ara1
mursid 1072IbnAhmadMayyaraFasi.DurrThamin.Sham19Y0014249-ara1
nesefiar 0710IbnAhmadHafizDinNasafi.Tafsir.JK000876-ara1'''
R={r['versionUri']:r['url'] for r in csv.DictReader(open('m.csv',encoding='utf8'),delimiter='\t')}
os.makedirs('ham',exist_ok=True)
P=[]
for l in W.split('\n'):
    k,v=l.split(); P.append((k,subprocess.Popen(['curl','-sSL','-m','100','-o',f'/tmp/ham/{k}.txt','-w','%{http_code}',R[v]],stdout=subprocess.PIPE)))
    if len(P)%8==0: [p.wait() for _,p in P]
for k,p in P: print(k,p.communicate()[0].decode(),os.path.getsize(f'/tmp/ham/{k}.txt'),end=' · ')
