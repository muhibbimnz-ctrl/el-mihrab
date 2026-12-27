"""el-İhtiyâr kaynaklarını indirir: ihtiyar-indir.py <KAY> [acik|1066|30086|985]. Metinler depoya konmaz.
acik: OpenITI (jk, say, sha: el-İhtiyâr'ın üç nüshası; hid, teb, bed, red, nas). Sayılar: Şâmile kitapları → KAY/sm/<kitap>/<n>.html"""
import os,subprocess,sys,time,re
from concurrent.futures import ThreadPoolExecutor
D=sys.argv[1];os.makedirs(D,exist_ok=True)
S='''jk 0700AH 0683IbnMahmudMajdDinMawsili IkhtiyarLiTaclil JK009404-ara1
say 0700AH 0683IbnMahmudMajdDinMawsili IkhtiyarLiTaclil ShamAY0034205-ara1
sha 0700AH 0683IbnMahmudMajdDinMawsili IkhtiyarLiTaclil Shamela0001066-ara1
hid 0600AH 0593BurhanDinFarghaniMarghinani HidayaFiSharhBidaya Shamela0011820-ara1
teb 0750AH 0743FakhrDinZaylaci TabyinHaqaiq Shamela0023023BK1-ara1
bed 0600AH 0587IbnMascudCalaDinKasani BadaicSanaic Shamela0008183-ara1
nas 0775AH 0762IbnYusufZaylaci NasbRaya Shamela0011428-ara1
red 1275AH 1252IbnCabidinDimashqi RaddMukhtar Shamela0021613-ara1'''
SON={'1066':834,'30086':0,'985':471}
def al(u,f):
    for d in (0,3,10,30):
        time.sleep(d);r=subprocess.run(['curl','-sS','-m','90','-o',f,'-w','%{http_code}',u],capture_output=True,text=True).stdout
        if r=='200':return r
    return r
W=sys.argv[2:] or ['acik','1066','30086','985']
if 'acik' in W:
    for l in S.split('\n'):
        k,y,m,b,v=l.split();print(k,al(f'https://raw.githubusercontent.com/OpenITI/{y}/master/data/{m}/{m}.{b}/{m}.{b}.{v}',f'{D}/{k}.txt'))
for k in W:
    if k=='acik':continue
    os.makedirs(f'{D}/sm/{k}',exist_ok=True)
    if not SON.get(k):
        al(f'https://shamela.ws/book/{k}/1',f'{D}/sm/{k}/1.html');SON[k]=max(map(int,re.findall(rf'/book/{k}/(\d+)',open(f'{D}/sm/{k}/1.html').read())))
    def bir(n):
        f=f'{D}/sm/{k}/{n}.html'
        if os.path.exists(f) and 'class="nass' in open(f,errors='ignore').read():return
        r=al(f'https://shamela.ws/book/{k}/{n}',f);time.sleep(.3)
        if r!='200':print('YOK',k,n,r)
    with ThreadPoolExecutor(3) as x:list(x.map(bir,range(1,SON[k]+1)))
    print(k,SON[k],'sayfa')
