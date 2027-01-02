"""Makāmât yazarken kaynak okuma. KAY=/home/claude/kay (OpenITI .txt).
makamat-oku.py m 7        → 7. makamenin harekeli cümleleri (numaralı), yanında Şerîşî'deki cilt/sayfa aralığı
makamat-oku.py srs 1/158-160 → sayfayı okur (şiir satırları atılır; "+" eklenirse şiirler de)
makamat-oku.py myd /ibare /ibare → harekesiz arar, yerini ve çevresini verir"""
import re,sys,os
KAY=os.environ.get('KAY','/home/claude/kay')+'/';B=os.path.dirname(os.path.abspath(__file__))+'/'
N=lambda t:re.sub('[أإآٱ]','ا',re.sub('[\u064b-\u0652\u0670]','',t))
def ac(k):
    t=open(KAY+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=re.sub(r'ms\d+ ?','',re.sub(r'\n~~',' ',t));q=re.split(r'PageV(\d+)P(\d+)',t);D={}
    for i in range(0,len(q)-1,3):a=(int(q[i+1]),int(q[i+2]));D[a]=D.get(a,'')+q[i]
    return D
k,*A=sys.argv[1:]
if k=='m':
    n=int(A[0]);M=[]
    for l in open(B+'makamat-metin.txt',encoding='utf8'):
        m=re.match(r'\[(\d+)\.(\d+)\] (.*)',l)
        if int(m[1])==n:M.append(m[2]+' '+m[3].rstrip('.'))
    o='';c=0;ks=len(M)
    for i,x in enumerate(M):   # ‖ = parça sınırı teklifi (30–45 kelime)
        w=len([z for z in x.split()[1:] if z not in '~|']);o+=x;c+=w;s=len([z for z in M[i+1].split()[1:] if z not in '~|']) if i+1<ks else 0
        if c+s>46 or c>=36:o+=' ‖\n';c=0
        else:o+=' | '
    print(o)
    S=[(a,x) for a,t in ac('srs').items() for x in re.findall(r'### \| AUTO [^\n]*المقامة[^\n]*',t)]
    print(len(' '.join(M).split())-2*len(M),'kelime ·',S[n-1:n+1])
elif k=='g':   # g 7 [alt] [üst] → Şerîşî'nin kelime izahları (hikâye ve şiir atılır), sayfa damgalı
    D=ac('srs');n=int(A[0]);S=[a for a,t in D.items() for x in re.findall(r'### \| AUTO [^\n]*المقامة[^\n]*',t)]+[(9,0)]
    u=''
    for a,v in D.items():
        if not S[n-1]<=a<=S[n]:continue
        o=[]
        for l in v.split('\n'):
            l=l.strip('# ');w=len(l.split())
            l=re.sub(r'(?:^|(?<=[.؛:\]]))[^.؛\]]{0,140}: ?\[[^\]]{3,14}\](?: ?\(¬\d+\))?','',l).strip();w=len(l.split())
            if ' ... ' in l or w<2 or re.match('(و?قال|وله|أخذه|ول?ابن|آخر|غيره)',l) or ('قال' in l and l.count(':')*6<w) or l.startswith('|'):continue
            if re.search(r'\[(الطويل|البسيط|الكامل|الوافر|الخفيف|السريع|الرمل|المنسرح|المتقارب)',l) and l.count(':')*9<w:continue
            if l.count(':')*13>=w or (w<16 and l.count(':')):o.append(l)
        if o:print(f'⟦{a[0]}/{a[1]}⟧',' '.join(o)[:int(A[1]) if len(A)>1 else 1500])
else:
    D=ac(k);si='+' in A
    for a in A:
        if a=='+':continue
        if a[0]=='/':
            c=0;h=N(a[1:])
            for s,v in D.items():
                v=re.sub(r'[#\s]+',' ',N(v));i=v.find(h)
                if i>=0 and c<6:c+=1;print(s,v[max(0,i-80):i+220])
            if not c:print('YOK',a)
            continue
        c,s=a.split('/');x,_,y=s.partition('-')
        for i in range(int(x),int(y or x)+1):
            if (int(c),i) in D:
                v=D[int(c),i];p=v.split('***');print(f'⟦{c}/{i}⟧',re.sub(r'[#\s]+',' ',' '.join(l for l in v.split('\n') if si or ' ... ' not in l)))
