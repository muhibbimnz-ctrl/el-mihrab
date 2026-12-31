"""Bidâye kaynaklarında arama: bidaye-ara.py "vai|ibare|adet|önce|sonra" …   (harekesiz, hemzesiz; ه = ة, ي = ى)
Sayfa okuma: "vai|s 1/79-81". Kaynaklar $KAY/b<Şâmile no>.json (bidaye-indir.py, bidaye-cikar.py); numaralar kaynak.json'dadır. Baskı sayfası olmayan kitapta (sem) Şâmile sayfası kullanılır."""
import sys,re,os,json,functools
D=os.environ.get('KAY','/home/user/bidaye-kaynak')+'/';B=os.path.dirname(os.path.abspath(__file__))+'/'
NO=json.load(open(B+'bidaye-unite/kaynak.json',encoding='utf8'))['shamela']
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ﷺ','').replace('﵊','');return ' '.join(re.findall('[\u0621-\u064a]+',t))
@functools.lru_cache(None)
def ham(k):
    S={}
    if k=='fet':   # depodaki metin: @@cilt/sayfa
        for i in (1,2,3):
            for q in re.split(r'(?m)^@@',open(f'{B}fethbab/metin-{i}.txt',encoding='utf8').read())[1:]:
                a,_,t=q.partition('\n');S[tuple(map(int,a.split('/')))]=t.strip()
        return S
    if k=='iht':   # depodaki metin: # s cilt/sayfa
        for i in range(1,6):
            a=(i,1)
            for l in open(f'{B}ihtiyar-metin/{i}.txt',encoding='utf8'):
                if l[:4]=='# s ':a=tuple(map(int,l[4:].strip().split('/')))
                elif l[0]!='#':S[a]=(S.get(a,'')+'\n'+l).strip()
        return S
    for l in json.load(open(f'{D}b{NO[k]}.json',encoding='utf8')):
        a=(int(l['c'] or 1) if str(l['c'] or 1).isdigit() else 0,int(l['s'] or l['p']));S[a]=(S.get(a,'')+'\n'+'\n'.join(l['par'])+('\n‖ '+l['dn'] if l.get('dn') else '')).strip()
    return S
def yukle(k):return {a:nz(t) for a,t in ham(k).items()}
if __name__=='__main__':
    for q in sys.argv[1:]:
        k,r,n,a,b=(q.split('|')+['2','60','420'][len(q.split('|'))-2:])[:5];print('##',k,r)
        if r[:2]=='s ':
            c,s=r[2:].split('/') if '/' in r else ('1',r[2:]);x,y=(s.split('-')*2)[:2]
            for p in range(int(x),int(y)+1):print(f'[{c}/{p}]',ham(k).get((int(c),p),'SAYFA YOK'))
            continue
        n=int(n);g=re.sub('[أإآ]','ا',r).replace('ى','ي').replace('ة','ه');v=0
        for (c,p),x in yukle(k).items():
            m=re.search(g,x)
            if m:
                v=1;print(f'[{c}/{p}]',x[max(0,m.start()-int(a)):m.end()+int(b)]);n-=1
                if n<=0:break
        if not v:print('  YOK')
