# ar.py kaynak[,kaynak] "ibare" [uzunluk] [adet]: harekesiz arar, sayfasıyla yazar; "a..b" yakın geçiş
import sys,re,json,html,os
K='/home/claude/kay/';N=int(sys.argv[3]) if len(sys.argv)>3 else 500;C=int(sys.argv[4]) if len(sys.argv)>4 else 4
H={'ـ':''}
def nz(t):
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u200c-\u200f]','',t);return re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ی','ي').replace('ک','ك').replace('ة','ه').replace('ؤ','و').replace('ئ','ي')
for k in sys.argv[1].split(','):
    P=[]
    if os.path.exists(K+k+'.jsonl'):
        for l in open(K+k+'.jsonl',encoding='utf8'):l=json.loads(l);P.append((str(l['s']),html.unescape(l['h'])))
    else:
        t=open(K+k+'.txt',encoding='utf8').read().split('#META#Header#End#')[-1];t=re.sub(r'\n~~',' ',t);t=re.sub(r'ms\d+','',t);q=re.split(r'PageV(\d+)P(\d+)',t)
        P=[(f'{int(q[i+1])}/{int(q[i+2])}',q[i]) for i in range(0,len(q)-1,3)]
    n=0;T=''.join(re.sub(r'\s+',' ',nz(p[1]))+' ' for p in P);B=[];x=0
    for p in P:B.append(x);x+=len(re.sub(r'\s+',' ',nz(p[1])))+1
    import bisect
    son=-9999
    for m in re.finditer(re.sub(r'\.\.','.{0,120}?',nz(sys.argv[2])).replace(' ',r'[^\u0621-\u064a]+'),T):
        if m.start()<son:continue
        i=bisect.bisect_right(B,m.start())-1;son=m.start()+N*2//3
        print(f'[{k} {P[i][0]}] …{T[max(0,m.start()-N//4):m.start()+N]}…\n');n+=1
        if n>=C:break
    if not n:print(k,'yok')
