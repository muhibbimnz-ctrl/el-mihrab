"""Muhtasarü'l-Ahdarî şerhinin kaynaklarında arama: ahdari-ara.py "semr|ibare1.*ibare2|adet|önce|sonra" …   (harekesiz, hemzesiz; ه = ة, ي = ى)
Sayfa okuma: ahdari-ara.py "semr|s 1/42" · Kaynak klasörü $KAY; kaynakların adları ahdari-kur.py KAY sözlüğünde, baskıları ahdari-notlar.txt'te.
umd (Umdetü'l-beyân) sayfa numarasız elektronik metindir: yer fasıl adıyladır."""
import sys,re,os,pickle
D=os.environ.get('KAY','/home/claude/kay')+'/'
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ﷺ','');return ' '.join(re.findall('[\u0621-\u064a]+',t))
UF=[('mukaddime',0),('tahâret',44781),('necâset',51500),('abdest',63160),('abdesti bozanlar',90085),('guslü gerektirenler',109837),('gusül',114619),('teyemmüm',124378),('hayız',142071),('nifas',152551),('vakitler',155076),('namaz',175049),('huşû',226172),('sehiv',246907)]
def yukle(k):
    p=D+k+'.ahd.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    S={}
    if k=='umd':
        t=open(D+'umd.txt',encoding='utf8').read().replace('\xa0',' ')
        for i,(a,b) in enumerate(UF):S[a]=nz(t[b:UF[i+1][1] if i+1<len(UF) else None])
    else:
        t=open(D+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=re.sub(r'ms\d+','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t)
        for i in range(0,len(q)-1,3):a=(int(q[i+1]),int(q[i+2]));S[a]=(S.get(a,'')+' '+nz(q[i])).strip()
    pickle.dump(S,open(p,'wb'));return S
def ad(a):return a if isinstance(a,str) else f'{a[0]}/{a[1]}'
if __name__=='__main__':
    for q in sys.argv[1:]:
        k,r,n,a,b=(q.split('|')+['2','60','420'][len(q.split('|'))-2:])[:5];S=yukle(k);print('##',k,r)
        if r[:2]=='s ':print(S.get(tuple(map(int,r[2:].split('/')))));continue
        n=int(n);z=n;g=re.sub('[أإآ]','ا',r).replace('ى','ي').replace('ة','ه')
        for y,x in S.items():
            for m in re.finditer(g,x):
                print(f'[{ad(y)}]',x[max(0,m.start()-int(a)):m.end()+int(b)]);n-=1
                if n<=0 or k!='umd':break
            if n<=0:break
        if n==z:print('  YOK')
