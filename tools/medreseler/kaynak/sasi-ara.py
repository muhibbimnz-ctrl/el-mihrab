"""Usûlü'ş-Şâşî şerhinin kaynaklarında arama: sasi-ara.py "ser|ibare1.*ibare2|adet|önce|sonra" …   (harekesiz, hemzesiz; ه = ة, ي = ى)
Sayfa okuma: sasi-ara.py "ser|s 1/128" · Kaynak klasörü $KAY (yoksa /home/claude/kay), adları sasi-kur.py KAY sözlüğünde. İndirme: sasi-ara.py indir"""
import sys,re,os,pickle
D=os.environ.get('KAY','/home/claude/kay')+'/'
URI={'ser':'0483IbnAhmadSarakhsi.Usul.Shamela0006301-ara1','kef':'0730IbnAhmadCalaDinBukhari.KashfAsrar.Shamela0009062-ara1','fus':'0370IbnCaliJassas.FusulFiUsul.Shamela0000676-ara1','hid':'0593BurhanDinFarghaniMarghinani.HidayaFiSharhBidaya.Shamela0011820-ara1','bed':'0587IbnMascudCalaDinKasani.BadaicSanaic.Shamela0008183-ara1','nasb':'0762IbnYusufZaylaci.NasbRaya.Shamela0011428-ara1','red':'1252IbnCabidinDimashqi.RaddMukhtar.Shamela0021613-ara1','miz':'0540IbnAhmadCalaDinSamarqandi.MizanUsul.Sham19Y0019237-ara1','tlv':'0792IbnCumarTaftazani.SharhTalwih.ShamAY0034200-ara1'}
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ﷺ','');return ' '.join(re.findall('[\u0621-\u064a]+',t))
def yukle(k):
    p=D+k+'.sasi.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    t=open(D+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=re.sub(r'ms\d+','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t);S={}
    for i in range(0,len(q)-1,3):a=(int(q[i+1]),int(q[i+2]));S[a]=(S.get(a,'')+' '+nz(q[i])).strip()
    pickle.dump(S,open(p,'wb'));return S
if __name__=='__main__':
    if sys.argv[1]=='indir':
        import subprocess,csv
        os.makedirs(D,exist_ok=True);C=lambda u,f:subprocess.run(['curl','-sS','-o',f,u]);C('https://raw.githubusercontent.com/OpenITI/kitab-metadata-automation/master/output/OpenITI_Github_clone_metadata_light.csv',D+'meta.csv')
        R={r['versionUri']:r['url'] for r in csv.DictReader(open(D+'meta.csv',encoding='utf8'),delimiter='\t')}
        for k,u in URI.items():C(R[u],D+k+'.txt')
        sys.exit()
    for q in sys.argv[1:]:
        k,r,n,a,b=(q.split('|')+['2','60','420'][len(q.split('|'))-2:])[:5];S=yukle(k);print('##',k,r)
        if r[:2]=='s ':print(S.get(tuple(map(int,r[2:].split('/')))));continue
        n=int(n);g=re.sub('[أإآ]','ا',r).replace('ى','ي').replace('ة','ه')
        for (v,p),x in S.items():
            m=re.search(g,x)
            if m:
                print(f'[{v}/{p}]',x[max(0,m.start()-int(a)):m.end()+int(b)]);n-=1
                if n<=0:break
        else:
            if n==int(q.split('|')[2]) if q.count('|')>1 else n==2:print('  YOK')
