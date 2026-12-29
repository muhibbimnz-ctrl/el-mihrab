"""Mukaddimetü İbni's-Salâh şerhinin kaynaklarında arama: ibnsalah-ara.py "ser|ibare1.*ibare2|adet|önce|sonra" …   (harekesiz, hemzesiz; ه = ة, ي = ى)
Sayfa okuma: ibnsalah-ara.py "ser|s 1/128" · Kaynak klasörü $KAY (yoksa /home/claude/kay), adları ibnsalah-kur.py KAY sözlüğünde. İndirme: ibnsalah-ara.py indir"""
import sys,re,os,pickle
D=os.environ.get('KAY','/home/claude/kay')+'/'
URI={'itr':'0643IbnSalahShahrazuri.MuqaddimatCulumHadith.Shamela0022870-ara1','fah':'0643IbnSalahShahrazuri.MuqaddimatCulumHadith.Shamela0023799-ara1','bin':'0643IbnSalahShahrazuri.MuqaddimatCulumHadith.Shamela0029878BK1-ara1','jk':'0643IbnSalahShahrazuri.MuqaddimatCulumHadith.JK000537-ara1','ira':'0806IbnHusaynZaynDinCiraqi.Taqyid.Shamela0007581-ara1','nuk':'0852IbnHajarCasqalani.NukatCalaIbnSalah.Shamela0008316-ara1','zer':'0794BadrDinZarkashi.NukatCalaMuqaddimatIbnSalah.Shamela0005978-ara1','ebn':'0802IbnMusaAbnasi.ShadhaFayyah.Shamela0007349-ara1','mah':'0805SirajDinBulqini.MahasinIstilah.Shamela0029878BK2-ara1','tak':'0676Nawawi.Taqrib.Shamela0005586-ara1','ted':'0911Suyuti.TadribRawi.Shamela0009329-ara1','feth':'0902Sakhawi.FathMughith.Shamela0005963-ara1','nuz':'0852IbnHajarCasqalani.NuzhatNazar.Shamela0012115-ara1'}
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
def yukle(k):
    p=D+k+'.ibnsalah.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    t=open(D+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=numara(t);t=re.sub(r'ms\d+','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t);S={}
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
