"""Kudûrî kaynaklarını indirir: kuduri-indir.py /home/claude/kay (kud, lub, cev, hid, rad). Metinler depoya konmaz."""
import os,subprocess,sys
D=sys.argv[1];os.makedirs(D,exist_ok=True)
S='''kud 0450AH 0428AbuHusaynQuduri Mukhtasar Sham19Y0124336-ara1
lub 1300AH 1298IbnTalibDimashqiMaydani LubabFiSharhKitab Shamela0021496-ara1
cev 0800AH 0800IbnCaliYamaniZabidi JawharaNayyira Shamela0021596-ara1
hid 0600AH 0593BurhanDinFarghaniMarghinani HidayaFiSharhBidaya Shamela0011820-ara1
rad 1275AH 1252IbnCabidinDimashqi RaddMukhtar Shamela0021613-ara1'''
for l in S.split('\n'):
    k,y,m,b,v=l.split()
    u=f'https://raw.githubusercontent.com/OpenITI/{y}/master/data/{m}/{m}.{b}/{m}.{b}.{v}'
    print(k,subprocess.run(['curl','-sS','-m','300','-o',f'{D}/{k}.txt','-w','%{http_code} %{size_download}',u],capture_output=True,text=True).stdout)
