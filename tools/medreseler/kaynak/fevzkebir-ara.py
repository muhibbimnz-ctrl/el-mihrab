"""el-Fevzü’l-kebîr şerhinin kaynaklarında arama: fevzkebir-ara.py "kar|ibare1.*ibare2|adet|önce|sonra" …   (harekesiz, hemzesiz; ه = ة, ي = ى)
Sayfa okuma: "kar|s 1/128-130" (asıl yazısıyla, ‖ işaretinden sonrası neşredenin dipnotudur). Kaynaklar $KAY/<anahtar>.jsonl (fevzkebir-indir.py); `dip` (baskının dipnotları) ve tek sayfasına bakılan eserler fevzkebir-el-kaynak.txt'dedir."""
import sys,re,os,json,html,functools
D=os.environ.get('KAY','/home/claude/kay')+'/';B=os.path.dirname(os.path.abspath(__file__))+'/'
def nz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ﷺ','').replace('ی','ي').replace('ک','ك').replace('ۀ','ه').replace('\u200c',' ');return ' '.join(re.findall('[\u0621-\u064aپچژگ]+',t))   # Farsça harfler korunur
@functools.lru_cache(None)
def ham(k):
    S={}
    if not os.path.exists(D+k+'.jsonl'):   # elle alınan yerler: baskının görüntüsünden okunan dipnotlar (dip), tek sayfasına bakılan eserler
        for l in open(B+'fevzkebir-el-kaynak.txt',encoding='utf8'):
            m=re.match(r'(\w+) (?:(\d+)/)?(\d+)\| *(.*)',l)
            if m and m[1]==k:a=(int(m[2] or 1),int(m[3]));S[a]=S.get(a,'')+' '+m[4].strip()
        return S
    for l in sorted((json.loads(l) for l in open(D+k+'.jsonl',encoding='utf8')),key=lambda x:x['id']):
        x=re.sub(r'<a [^>]*btn_tag.*?</a>','',l['h'],flags=re.S);x=re.sub(r'<hr[^>]*>|<p class="hamesh"[^>]*>','\n‖ ',x);x=re.sub(r'</p>|<br ?/?>','\n',x)
        a=(l['c'],l['s']);S[a]=(S.get(a,'')+'\n'+re.sub(r'\s*\n\s*','\n',re.sub(r'[ \t]+',' ',html.unescape(re.sub('<[^>]+>','',x)))).strip()).strip()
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
