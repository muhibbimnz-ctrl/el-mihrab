"""Nesefî Tefsiri şerhinin kaynakları. İndirme: python3 tools/medreseler/kaynak/nesefi-ara.py indir   · Arama ve sayfa okuma sasi-ara.py ile aynıdır:
nesefi-ara.py "ksf|ibare1.*ibare2|adet|önce|sonra" …  ·  nesefi-ara.py "ksf|s 1/12"   (harekesiz, hemzesiz; ه = ة, ي = ى). Adlar nesefi-kur.py KAY sözlüğünde; nes = Medârik'in kendisi"""
import sys,os,csv,subprocess,runpy
H=os.path.dirname(os.path.abspath(__file__));D=os.environ.get('KAY','/home/claude/kay')+'/'
URI={'nes':'0710IbnAhmadHafizDinNasafi.Tafsir.Shamela0001394-ara1','ksf':'0538JarAllahZamakhshari.Kashshaf.Shamela0023627-ara1','byz':'0685NasirDinBaydawi.AnwarTanzil.Shamela0023588-ara1','ebs':'0982IbnMuhammadAbuSucud.IrshadCaqlSalim.Shamela0001429-ara1','tib':'0743SharafDinTibi.FutuhGhayb.Sham19Y0020891-ara1','raz':'0606FakhrDinRazi.MafatihGhayb.Shamela0023635-ara1','krt':'0671AbuCabdAllahQurtubi.JamicLiAhkamQuran.Shamela0020855-ara1','slb':'0427AbuIshaqThaclabi.KashfWaBayan.Shamela0023578-ara1','bhm':'0745AbuHayyanGharnati.TafsirBahrMuhit.Shamela0023591-ara1','zky':'0762IbnYusufZaylaci.TakhrijAhadith.Shamela0008636-ara1','itk':'0911Suyuti.Itqan.Shamela0011728-ara1','nsr':'0833IbnJazari.Nashr.Shamela0022642-ara1','lis':'0711IbnManzurIfriqi.LisanCarab.Shamela0001687-ara1','mbs':'0483IbnAhmadSarakhsi.Mabsut.Shamela0005423-ara1','fev':'1304CabdHayyLaknawi.FawaidBahiyya.Sham19Y0132617-ara1','kzn':'1067HajjiKhalifa.KashfZunun.Shamela0002118-ara1'}
if sys.argv[1:]==['indir']:
    subprocess.run([sys.executable,H+'/sasi-ara.py','indir'],check=True)   # hid, bed, red, ser, kef ve meta.csv
    R={r['versionUri']:r['url'] for r in csv.DictReader(open(D+'meta.csv',encoding='utf8'),delimiter='\t')}
    for p in [subprocess.Popen(['curl','-sS','-o',D+k+'.txt',R[u]]) for k,u in URI.items() if not os.path.exists(D+k+'.txt')]:p.wait()
else:runpy.run_path(H+'/sasi-ara.py',run_name='__main__')
