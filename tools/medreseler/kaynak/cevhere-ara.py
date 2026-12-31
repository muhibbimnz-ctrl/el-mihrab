"""Cevhere, İthâf ve Tuhfe kaynaklarında arama: cevhere-ara.py "ser|ibare|adet|önce|sonra" … · sayfa okuma: "ser|s 1/79-81" (tek ciltte "emt|s 139")
Kaynaklar $KAY/pk (cevhere-pk.py kurar). Harekesiz ve hemzesiz aranır; ه = ة, ي = ى"""
import sys,re,os,pickle,functools
D=os.environ.get('KAY','/home/user/cevhere-kaynak')+'/pk/'
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ﷺ','').replace('﵊','');return ' '.join(re.findall('[\u0621-\u064a]+',t))
@functools.lru_cache(None)
def yukle(k):return pickle.load(open(D+k+'.pkl','rb'))
@functools.lru_cache(None)
def ham(k):return pickle.load(open(D+k+'.ham.pkl','rb'))
if __name__=='__main__':
    for q in sys.argv[1:]:
        k,r,n,a,b=(q.split('|')+['2','60','420'][len(q.split('|'))-2:])[:5];print('##',k,r)
        if r[:2]=='s ':
            c,s=r[2:].split('/') if '/' in r else ('1',r[2:]);x,y=(s.split('-')*2)[:2]
            for p in range(int(x),int(y)+1):print(f'[{c}/{p}]',re.sub(r'\s+',' ',ham(k).get((int(c),p),'SAYFA YOK')))
            continue
        n=int(n);g=re.sub('[أإآ]','ا',r).replace('ى','ي').replace('ة','ه');v=0
        for (c,p),x in yukle(k).items():
            m=re.search(g,x)
            if m:
                v=1;print(f'[{c}/{p}]',x[max(0,m.start()-int(a)):m.end()+int(b)]);n-=1
                if n<=0:break
        if not v:print('  YOK')
