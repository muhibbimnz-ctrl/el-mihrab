# u.py A B [not uzunluğu]  – ham3.txt kelimeleri A..B + o sayfaların hâşiye alıntıları (kaynak sayfasıyla)
import sys,re,json,pickle,csv
sys.path.insert(0,'/root/n/sk');csv.field_size_limit(10**9)
A,B=int(sys.argv[1]),int(sys.argv[2]);N=int(sys.argv[3]) if len(sys.argv)>3 else 330
t=open('/root/n/sk/ham3.txt',encoding='utf8').read();W=[m for m in re.finditer(r'\S+',t)]
print(t[W[A].start():W[min(B,len(W))-1].end()])
if N:
    T,_=pickle.load(open('/root/n/sk/t3.pkl','rb'))
    def nz(x):
        x=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u200c-\u200f]','',x);x=re.sub('[أإآٱ]','ا',x).replace('ى','ي').replace('ی','ي').replace('ک','ك').replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return ''.join(re.findall('[\u0621-\u064a]',x))
    # sayfa: kelime oranıyla
    import difflib
    a=nz(W[A].group());k=[(nz(x[0]),x[1]) for x in T];k=[x for x in k if x[0]];w=[nz(m.group()) for m in W];ix=[i for i,x in enumerate(w) if x];w=[x for x in w if x]
    pa=sum(1 for i in ix if i<A);pb=sum(1 for i in ix if i<B)
    def yer(p):
        for d in range(0,400):
            for q in(p+d,p-d):
                if 0<=q<len(k)-4 and [x[0] for x in k[q:q+5]]==w[p:p+5]:return k[q][1]
        return None
    p1=next((z for z in map(yer,range(pa,pa+60)) if z),None);p2=next((z for z in map(yer,range(min(pb,len(w)-6),pa,-1)) if z),None);print('\n## Dâbhel',p1,p2)
    S={}
    for f in('nib','mec'):
        S[f]={}
        for l in open(f'/home/claude/kay/{f}.jsonl',encoding='utf8'):
            l=json.loads(l);S[f][l['s']]=nz(l['h'])
    def ara(f,x):
        y=nz(x);c={}
        for i in range(0,min(len(y),200)-12,6):
            for s,h in S[f].items():
                if y[i:i+12] in h:c[s]=c.get(s,0)+1
        return max(c,key=c.get) if c and max(c.values())>2 else None
    buf=''
    for r in csv.DictReader(open('/root/n/dab/d_x/b.csv',encoding='utf-8-sig')):
        if p1<=int(r['page'])<=p2 and '__________' in r['nass']:buf+='\n'+r['nass'].split('__________',1)[1]
    for m in re.split(r'\n(?=\(\d+(?: - \d+)?\))',buf):
        m=' '.join(m.split());s=re.findall(r'\(([^()]{3,40})\)\.?$',m);s=s[-1] if s else ''
        m=re.sub(r'^\([^)]*\) قوله: ?','',m)
        if len(m)<(60 if N>=250 else 120):continue
        f='nib' if 'نبراس' in s else 'mec' if re.search('رمضان|خيال|كستل|قسطل',s) else ''
        if not f:
            if N<250 or re.search('شنار|عدنان|محقق|مرتب',s):continue
        pg=ara(f,re.sub(r'^\(?[^)]*\):?','',m) or m) if f else ''
        print(f'• [{f} {pg}] {m[:N]} ({s})')
