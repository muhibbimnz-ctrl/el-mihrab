"""Bir kitabın kaynaklarında arama: KAY=<klasör> python3 tools/medreseler/kaynak/serh-ara.py "anahtar|ibare1.*ibare2|adet|önce|sonra" …   (harekesiz, hemzesiz; ه = ة, ي = ى)
Sayfa okuma: "anahtar|s 1/42". Kaynaklar $KAY/<anahtar>.txt: OpenITI metni veya aynı biçimde kaydedilmiş Şâmile sayfaları (her sayfanın SONUNDA PageV01P042)."""
import sys,re,os,pickle,functools
D=os.environ.get('KAY','/home/claude/kay')+'/'
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ﷺ','');return ' '.join(re.findall('[\u0621-\u064a]+',t))
@functools.lru_cache(None)
def yukle(k):
    p=D+k+'.ara.pkl'
    if os.path.exists(p):return pickle.load(open(p,'rb'))
    S={}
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
                break
            if n<=0:break
        if n==z:print('  YOK')
