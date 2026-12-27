"""Minhâcü't-tâlibîn kaynaklarını indirir: minhactalib-indir.py /home/claude/kay. Metinler depoya konmaz."""
import os,subprocess,sys
D=sys.argv[1];os.makedirs(D,exist_ok=True)
S='''mtnA 0700AH 0676Nawawi MinhajTalibin Shamela0011444BK1-ara1
mtnB 0700AH 0676Nawawi MinhajTalibin Shamela0012096-ara1
mtnC 0700AH 0676Nawawi MinhajTalibin JK001168-ara1
mtnD 0700AH 0676Nawawi MinhajTalibin ShamAY0034248-ara1
dkk 0700AH 0676Nawawi DaqaiqMinhaj Shamela0006134-ara1
rvz 0700AH 0676Nawawi RawdatTalibin Shamela0000499-ara1
ucl 0825AH 0804IbnMulaqqin CujalatMuhtaj Sham19Y0020561-ara1
tdl 0825AH 0804IbnMulaqqin TuhfatMuhtaj Shamela0005911-ara1
ncm 0825AH 0808MuhammadDamiri NajmWahhaj Sham19Y0013783-ara1
tlh 0875AH 0852IbnHajarCasqalani TalkhisHabir Shamela0001581-ara1
nih 1025AH 1004ShamsDinRamli NihayatMuhtaj Shamela0003565-ara1
mug 1000AH 0977KhatibShirbini MughniMuhtaj Shamela0011444BK2-ara1
thf 0975AH 0974IbnHajarHaytami TuhfatMuhtaj Shamela0009059BK1-ara1
mhl 0875AH 0864IbnAhmadJalalDinMahalli KanzRaghibin Shamela0021843BK1-ara1
kly 1075AH 1069ShihabDinQalyubi HashiyatKanzRaghibin Shamela0021843BK2-ara1
amr 0975AH 0957ShihabDinRamli HashiyatKanzRaghibin Shamela0021843BK3-ara1'''
for l in S.split('\n'):
    k,y,m,b,v=l.split()
    if os.path.exists(f'{D}/{k}.txt') and os.path.getsize(f'{D}/{k}.txt')>1000:continue
    h='https://raw.githubusercontent.com/OpenITI/'
    u=f'{h}{y}/master/data/{m}/{m}.{b}/{m}.{b}.{v}'
    for ek in ('','.mARkdown','.completed'):
        r=subprocess.run(['curl','-sS','-m','600','-o',f'{D}/{k}.txt','-w','%{http_code} %{size_download}',u+ek],capture_output=True,text=True).stdout
        if r.startswith('200'):break
    print(k,r)
