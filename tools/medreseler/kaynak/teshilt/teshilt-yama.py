"""metin yaması: teshilt-yama.py SSS < satırlar   (n = oku.py çıktısındaki satır no; boşsa son yerden ileriye doğru aranır; harekeye bakılmadan eşlenir)
n§kelimeler        aynı harfli yeri bu harekeyle yazar ({…} yazılırsa ﴿…﴾ da {…} olur)   · n§eski§yeni   · n§^kelimeler   önüne satır sonu koyar
n§^@2:5§kelimeler  önüne @2:5 satırı koyar · n§=§yeni satır · n§- siler · n§< ya da §<kelimeler: satırı öncekine ekler · a-b§~ okunan satırların ~ işaretleri kalkar (en sonda)"""
import sys,re
s,_,ek=sys.argv[1].partition('-');f=f'tools/medreseler/kaynak/teshilt/metin/{int(s):03d}'+(f'-{int(ek):03d}' if ek else '')+'.txt'
sd=lambda t:re.sub('([\u064b-\u0650\u0652])\u0651','\u0651\\1',t)
L=sd(open(f,encoding='utf8').read()).split('\n');H=0;HR='[\u064b-\u0652\u0670~]*'
def kal(t):
    t=re.sub('[\u064b-\u0652\u0670~]','',t);o=''
    for c in t:
        o+='~?' if 0 else ''
        if c in '{﴿':o+='~?[﴿{] ?'
        elif c in '}﴾':o+=' ?[﴾}]'
        elif c==' ':o+=' +~?'
        elif re.match('[\u0621-\u064a]',c):o+=c+HR
        else:o+=re.escape(c)+'~?'
    return o
def yer(l,t,yeni):
    B='(?<![\u0621-\u0652])';p=kal(t)
    if t[0]=='{':p0=p;
    M=[m for m in re.finditer('~?'+(B if re.match('[\u0621-\u064a]',t) else '')+p+('(?![\u0621-\u0652])' if re.search('[\u0621-\u0652]$',t) else ''),l)]
    return next((m for m in M if m[0]!=yeni),None) or (M[0] if M else None)
def kor(eski,yeni):
    """harekesiz yazılan kelimede metindeki hareke kalır"""
    sy=lambda w:re.sub('[\u064b-\u0652\u0670~]','',w);A=re.findall('[\u0621-\u0652\u0670~]+',eski)
    def f(m):
        w=m[0]
        if re.search('[\u064b-\u0652\u0670]',w):return w
        return next((a.replace('~','') for a in A if sy(a)==w),w)
    return re.sub('[\u0621-\u0652\u0670]+',f,yeni)
ptr=0
for r in sys.stdin.read().split('\n'):
    if not r.strip():continue
    p=[sd(x) for x in r.split('§')]
    if len(p)>1 and not any(p[1:]):continue
    if p[1]=='~':
        a,_,b=p[0].partition('-')
        for i in range(int(a)-1,int(b or a)):
            if i<len(L) and L[i]:L[i]=L[i].replace('~','')
        continue
    if p[0]:
        n=ptr=int(p[0])-1
        if p[1] not in('-','=','<'):   # satırda yoksa en yakın satır (±12)
            k=p[-1].lstrip('^<') if p[1][:1] in '^<' else p[1]
            for d in sorted(range(-12,13),key=abs):
                if 0<=n+d<len(L) and L[n+d] is not None and yer(L[n+d],k,None):n=ptr=n+d;break
    else:
        k=p[-1].lstrip('^<') if p[1][:1] in '^<' else p[1];y0=None if p[1][:1] in '^<' else p[-1];n=None
        for tur in(1,2):   # önce yazılışı ayrı olan yer, yoksa aynısı
            for i in range(ptr,min(ptr+14,len(L))):
                if L[i] is None:continue
                m=yer(L[i],k,y0)
                if m and (tur==2 or m[0]!=y0):n=ptr=i;break
            if n is not None:break
        if n is None:print('YOK',r);H=1;continue
    if L[n] is None and p[1][:1]!='<':print('YOK',r);H=1;continue
    if p[1]=='-':L[n]=None
    elif p[1]=='=':L[n]=p[2].replace('\\n','\n')+('' if '\t' in p[2] else '\t'+L[n].partition('\t')[2])
    elif p[1][:1]=='<':
        q=n-1
        while L[q] is None:q-=1
        L[q]=L[q].partition('\t')[0]+' '+L[n];L[n]=None;ptr=q
    elif p[1][:1]=='^':
        k=p[-1].lstrip('^');ek='\n'+(p[1][1:]+'\n' if len(p)>2 else '');m=yer(L[n],k,None)
        if not m:print('YOK',r);H=1;continue
        L[n]=(L[n][:m.start()].rstrip()+ek+L[n][m.start():]).lstrip('\n')
    else:
        e,y=(p[1],p[1]) if len(p)==2 else (p[1],p[2]);m=yer(L[n],e,y)
        if not m:print('YOK',r);H=1;continue
        L[n]=L[n][:m.start()]+kor(m[0],y).replace('\\n','\n')+L[n][m.end():]
# sayfa numarası her satırda olsun
T='\n'.join(x for x in L if x is not None).split('\n');q=''
for i in range(len(T)-1,-1,-1):
    if T[i] and T[i][0]!='@':
        if '\t' in T[i]:q=T[i].partition('\t')[2]
        else:T[i]+='\t'+q
if H:print('— bulunamayanlar dışındakiler yazıldı')
open(f,'w',encoding='utf8').write('\n'.join(T))
