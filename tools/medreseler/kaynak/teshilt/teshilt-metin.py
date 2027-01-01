"""Teshîl metnini kurar (depo kökünden). KAY=<klasör>  python3 tools/medreseler/kaynak/teshilt/teshilt-metin.py <adım>
 bol            Şâmile sayfaları + ikinci tahkikin şahitli düzeltmeleri → $KAY/teshil/bolum.json (bölüm bölüm paragraflar)
 hareke [n/m]   paragrafları harekeler (catt-tashkeel; nâşirin koyduğu hareke esastır) → $KAY/teshil/hareke-n.json (kaldığı yerden sürer)
 yaz <bölüm>    metin/<bölüm>.txt (varsa üstüne yazmaz)
Bölüm adları: 000 hutbe ve mukaddimeler; 001-114 sûreler. Satır: {…} âyet lafzı, ﴿…﴾ iktibas, ¦a … b¦ beyit; ~kelime~ harekesi iki kaynakta ayrı (bakılacak)."""
import re,os,json,sys,importlib.util
from difflib import SequenceMatcher
D=os.path.dirname(os.path.abspath(__file__))+'/';s=importlib.util.spec_from_file_location('N',D+'teshilt-nusha.py');N=importlib.util.module_from_spec(s);s.loader.exec_module(N);K=N.K
LIG={'ﷺ':'صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ','﵇':'عَلَيْهِ السَّلَامُ','﵁':'رَضِيَ اللَّهُ عَنْهُ','﵂':'رَضِيَ اللَّهُ عَنْهَا','﵃':'رَضِيَ اللَّهُ عَنْهُمْ','﵄':'رَضِيَ اللَّهُ عَنْهُمَا','﵀':'رَحِمَهُ اللَّهُ','﷿':'عَزَّ وَجَلَّ','﷽':'بِسْمِ اللَّهِ الرَّحْمَنِ الرَّحِيمِ','﵍':'عَلَيْهَا السَّلَامُ','﵈':'عَلَيْهِمُ السَّلَامُ','﵊':'عَلَيْهِ الصَّلَاةُ وَالسَّلَامُ','ﷻ':'جَلَّ جَلَالُهُ','﵌':'صَلَّى اللَّهُ عَلَيْهِ وَآلِهِ وَسَلَّمَ','﵅':'رَضِيَ اللَّهُ عَنْهُنَّ','﵆':'رَضِيَ اللَّهُ عَنْهُمْ','﵏':'رَحِمَهُمُ اللَّهُ','﵎':'تَبَارَكَ وَتَعَالَى','﵎':'تَبَارَكَ وَتَعَالَى'}
def lig(t):
    for a,b in LIG.items():t=t.replace(a,f' {b} ' if a!='﷽' else b)
    return re.sub(r' +([،.؛:»)؟])',r'\1',re.sub(' +',' ',t))
HR='[\u0610-\u061a\u064b-\u065f\u0670\u0640]'
def duzelt(a,F,gun):
    """ikinci tahkikin en az bir baskıyla şahitli farkları metne işlenir"""
    for r in F:
        on,x,y,sn,w,ham=r
        if not re.search('[mie]',w):continue
        T=[(m.start(),m.end(),N.nz(m[0])) for m in re.finditer(r'﴿[^﴾]*﴾|\[[^\]]*\]|[\u0621-\u0652\u0670]+|[\ufd40-\ufdff\ufbb2-\ufbc2]',a)]
        W=[('##' if a[p] in '﴿[' else (q[0] if q else None),p,e) for p,e,q in T];W=[z for z in W if z[0]]
        if x.replace('ا','')==y.replace('ا',''):continue
        if re.search('[MIE]',w) and x and SequenceMatcher(None,x,y).ratio()>.7:gun.append(('şüpheli',r));continue
        S=[z[0] for z in W];L=len(x.split());yer=None
        for ks in((3,3),(2,2),(3,1),(1,3),(2,0),(0,2)):
            oo=on.split()[-ks[0]:] if ks[0] else [];h=oo+x.split()+sn.split()[:ks[1]];Y=[z for z in range(len(S)-len(h)+1) if S[z:z+len(h)]==h]
            if len(Y)==1:yer=Y[0];o=len(oo);break
        if yer is None:gun.append(('YERİ BULUNAMADI',r));continue
        if not L:
            km=[a[W[z][1]:W[z][2]] for z in (yer+o-1,yer+o) if 0<=z<len(W) and W[z][0]=='##']
            if km:
                if N.nz(ham)[0] not in N.nz(' '.join(km).replace('ۡ','')) and not any(SequenceMatcher(None,q,N.nz(ham)[0]).ratio()>.6 for q in N.nz(' '.join(km))):gun.append(('şüpheli',r))
                continue
        if L:p,e=W[yer+o][1],W[yer+o+L-1][2];a=a[:p]+ham+a[e:]
        else:
            e=W[yer+o-1][2] if o else W[yer][1];z=re.match(r'[،.؛:»]*',a[e:]).end() if o else 0
            a=a[:e]+' '+ham+a[e:] if o else a[:e]+ham+' '+a[e:]
        gun.append(('işlendi',r))
    return a
def bol():
    F=json.load(open(K+'nusha.json',encoding='utf8'));P=[];gun={}
    for n in [n for n in N.sayfalar() if n>=42]:
        no,a,d=N.govde(n);a=re.sub(r'\s*\([\u0660-\u0669]+\)(?=[\s،.؛:؟!»﴾\])-]|$)','',a) if '﴿' not in a else re.sub(r'(﴿[^﴾]*﴾)|\s*\([\u0660-\u0669]+\)',lambda m:m[1] or '',a)
        a=re.sub(r'\[[\u0660-\u0669]+ ?-? ?\] ?','',a);g=[];a=duzelt(a,F.get(str(n),[]),g)
        if g:gun[n]=g
        for i,l in enumerate(a.split('\n')):
            l=l.strip()
            if not l or re.fullmatch(r'[* ]+',l):continue
            if i==0 and P and not re.search(r'[.:؟!؛»﴾\]]$',P[-1][1]) and not l.startswith('['):P[-1][1]+=' '+l;P[-1][2]=n
            else:P.append([n,l,n])
    B={};k='000';B[k]=[];s=0
    for n,l,m in P:
        h=re.fullmatch(r'(?:\(١\) )?[\[(]?(سورة [^\]﴿.:]{1,24}?)(?: ?\(١\))?[\])]*-?(?: ?\(١\))?',re.sub(HR,'',l))
        if h and n==1516:continue   # sayfa başlığı metne karışmış
        if h:l='['+h[1]+']'
        if h:s+=1;k=f'{s:03d}';B[k]=[]
        B[k].append([n,m,l])
    json.dump(B,open(K+'bolum.json','w',encoding='utf8'),ensure_ascii=False,indent=0);json.dump(gun,open(K+'islenen.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
    z=[x[0] for g in gun.values() for x in g];print(len(B),'bölüm',{x:z.count(x) for x in set(z)},[ (k,v[0][2]) for k,v in B.items()][-6:])
AR=re.compile('[\u0621-\u064a\u064b-\u0652\u0670]+')
def soy(w):return re.sub(HR,'',w)
def parcala(t,n=55):
    """satırı harekelenecek kelime öbeklerine ayırır (âyet lafzı da bağlam için içeride kalır)"""
    W=[soy(w) for w in AR.findall(lig(re.sub(r'\([\u0660-\u0669]+\)|\[[^\]]*\]','',t))) if soy(w)];return [' '.join(W[i:i+n]) for i in range(0,len(W),n)]
def hareke(ar):
    i,m=map(int,(ar or '0/1').split('/'));B=json.load(open(K+'bolum.json',encoding='utf8'));S=[]
    for k,v in B.items():
        for a,b,l in v:
            if re.match(r'\[﴿',l):continue
            S+=parcala(l)
    S=list(dict.fromkeys(S));V={}
    import glob
    for f in glob.glob(K+'hareke-*.json'):V.update(json.load(open(f,encoding='utf8')))
    S=sorted((x for x in S if x not in V),key=len);S=[x for j,x in enumerate(S) if j//16%m==i];print('kalan',len(S),flush=True)
    from catt_tashkeel import CATTEncoderOnly
    M=CATTEncoderOnly();Y={}
    f=f'{K}hareke-{i}-{os.getpid()}.json'
    for j in range(0,len(S),64):
        q=S[j:j+64]
        for x,y in zip(q,M.do_tashkeel_batch(q,batch_size=32,verbose=False)):Y[x]=y
        json.dump(Y,open(f+'~','w',encoding='utf8'),ensure_ascii=False);os.replace(f+'~',f);print(j+len(q),flush=True)
def birlestir(w,c):
    """w nâşirin (kısmen harekeli) kelimesi, c aracın harekelisi → tam harekeli; ayrılıkta nâşir esas, kelime ~…~"""
    A=re.findall('([\u0621-\u064a])('+HR+'*)',w);C=re.findall('([\u0621-\u064a])('+HR+'*)',c)
    if [x for x,_ in A]!=[re.sub('[إ]',lambda m:m[0],x) for x,_ in C]:
        if len(A)!=len(C):return '~'+w+'~'
    o='';z=False
    for (h,a),(_,b) in zip(A,C):
        a=a.replace('\u0640','');v=lambda t:re.sub('[\u0651\u0670]','',t)
        if not a:r=b
        elif v(a) and v(b) and v(a)!=v(b):r=a;z=True
        elif v(a) and not v(b):r=a+('\u0651' if '\u0651' in b and '\u0651' not in a else '');z=z or v(a)!='\u0652'
        else:r=('\u0651' if '\u0651' in a+b else '')+(v(a) or v(b))
        if '\u0651' in r:r='\u0651'+r.replace('\u0651','')
        o+=h+r
    o=ince(o);return '~'+o+'~' if z or re.search('[^اوىيةآ\u064b-\u0652\u0670]$',o) and len(A)>1 else o
def ince(o):return re.sub('^([\u0621-\u064a][\u064b-\u0650])?إ(?![\u064b-\u0652])',lambda m:(m[1] or '')+'إِ',re.sub('إ(?![\u064b-\u0652])','إِ',o))
def isle(l,V,s,YOK):
    """bir paragrafı harekeli satıra çevirir; âyet lafzı {…} yahut ﴿…﴾ olarak hareketine dokunulmadan kalır"""
    l=lig(l);T=re.sub(r'\([\u0660-\u0669]+\)','',l);Q=[]
    for p in parcala(T):
        c=V.get(p)
        if c is None:YOK.append(p);c=p
        c=c.split()
        if len(c)!=len(p.split()):c=p.split()
        Q+=c
    i=0;o='';son=0
    for m in re.finditer(r'\[[^\]]*\]|﴿[^﴾]*﴾|'+AR.pattern,T):
        o+=T[son:m.start()];son=m.end();x=m[0]
        if x[0]=='[':o+=x;continue
        if x[0]=='﴿':i+=len([w for w in AR.findall(x) if soy(w)]);o+=re.sub(r' +',' ',x);continue
        if not soy(x):continue
        if any(x in v.split() for v in LIG.values()) and re.search('[\u064b-\u0652]$',x):o+=x;i+=1;continue
        o+=birlestir(x,Q[i]) if i<len(Q) else x;i+=1
    o+=T[son:];o=o.replace('ٱ','ا');o=re.sub(r'(?<![\u0621-\u0652])([وف]َ)?مِنْ(?= ا(ل?))',lambda m:(m[1] or '')+('مِنَ' if m[2] else 'مِنِ'),o);o=re.sub(r'(?<![\u0621-\u0652])([وف]َ)?عَنْ(?= ا)',lambda m:(m[1] or '')+'عَنِ',o);return re.sub(r'\s+',' ',o).strip(' *-=').strip()
def vasl(t):
    """vasıl hemzesinden önceki sükûn harekeye çevrilir, fazla hemze harekeleri kalkar (âyet lafzı dışında)"""
    def f(x):
        x=x.replace('اَلل','الل').replace('اَلَّذ','الَّذ').replace('الِاِ','الِا').replace('وَاُ','وَا').replace('فَاُ','فَا').replace('اللهِ','اللَّهِ').replace('اللهُ','اللَّهُ').replace('اللهَ','اللَّهَ').replace('لِلهِ','لِلَّهِ')
        x=re.sub('(?<![\u0621-\u0652])اُ(?=[\u0621-\u064a]ْ)','ا',x);S=r'(?=~? ~?\(?[«]?ا[\u0621-\u064a])'
        x=re.sub('((?<![\u0621-\u0652])[وف]?َ?(?:مِن))ْ(?= ~?[«(]?~?ال)',r'\1َ',x);x=re.sub('((?<![\u0621-\u0652])[وف]?َ?هُم)ْ'+S,r'\1ُ',x);x=re.sub('([ُِ][هكت]ُ?م)ْ'+S,lambda m:m[1]+'ُ',x);x=re.sub('(?<=[\u064b-\u0652])([^اويهم])ْ'+S,r'\1ِ',x);x=re.sub('((?<![\u0621-\u0652])[وف]?َ?(?:أَ|لَ|كَ?يْ?))وْ'+S,r'\1وِ',x);return re.sub('((?<![\u0621-\u0652])[وف]?َ?(?:أَ|كَ|لَ))مْ'+S,r'\1مِ',x)
    return ''.join(p if p[:1] in '﴿{' else f(p) for p in re.split(r'(﴿[^﴾]*﴾|\{[^}]*\})',t) if p)
SIRA=re.compile(r'\(?ال[\u0621-\u0652]+( عَشْرَةَ| عَشَرَ| وَالْعِشْرُونَ)?[:)]|\(?الْ(بَابُ|فَائِدَةُ|فَصْلُ|مَسْأَلَةُ|مُقَدِّمَةُ) |خَاتِمَةٌ|فَإِنْ قِيلَ')
MU={}
def mushaf(s):
    if s not in MU:MU[s]=json.load(open(D+'vers.json',encoding='utf8'))[str(s)]
    return {int(k):v for k,v in MU[s].items()}
def isk(t):
    t=re.sub('[\u06e5\u06e6\u06e7\u06e8]','',t);t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u08d3-\u08ff]','',t).replace('ے','ي').replace('ڪ','ك').replace('الليل','اليل');t=re.sub('[أإآٱاءىيئؤوﻻ]','',t).replace('ة','ت');return re.sub('[^\u0621-\u064a]','',t)
def yaz(k,en=48):
    B=json.load(open(K+'bolum.json',encoding='utf8'))[k];V={};YOK=[];import glob
    for f in glob.glob(K+'hareke-*.json'):V.update(json.load(open(f,encoding='utf8')))
    f=f'{D}metin/{k}.txt'
    if os.path.exists(f):sys.exit('var olan metnin üstüne yazılmaz: '+f)
    s=int(k);O=[];G=[];son=0
    if s:
        W=[(n,isk(w)) for n in sorted(mushaf(s)) for w in mushaf(s)[n].split() if isk(w)];enson=max(mushaf(s));i=0;cur=None
        def ac(n):
            nonlocal son,cur
            O.append(f'@{s}:{son+1}'+(f'-{n}' if n>son+1 else ''));son=n;cur=n
        bek=[]
        for a,b,l in B[1:]:
            if re.match(r'\[ ?﴿',l):
                x=re.findall(r'\([\u0660-\u0669]+\)',l);continue
            t=isle(l,V,s,YOK);ilk=re.match(r'(?:و ?|ف ?)?﴿([^﴾]*)﴾(?! ?\[)',t)
            if ilk:
                L=[isk(w) for w in ilk[1].split() if isk(w)];p=next((j for j in range(i,min(len(W),i+260)) if [w for _,w in W[j:j+len(L)]]==L),None) if L else None
                if p is not None and (len(L)>1 or p<i+70):
                    n=W[p][0];i=p
                    if n>son:
                        if bek and son==0 and n>0:
                            pass
                        ac(n)
                    t=re.sub(r'﴿([^﴾]*)﴾',r'{\1}',t,count=1)
            if not son and not any(o[0]=='@' for o in O):O.append(f'@{s}:0')
            O.append(f'{t}\t{a}')
        if son<enson:O.append(f'@{s}:{son+1}'+(f'-{enson}' if enson>son+1 else ''))
    else:O=[f'{isle(l,V,0,YOK)}\t{a}' for a,b,l in B]
    # kısa paragraflar birleşir (aynı âyet öbeğinde, en çok `en` kelime)
    R=[];c='';p0=None
    def bos():
        nonlocal c,p0
        if c:R.append(c+'\t'+p0)
        c='';p0=None
    for o in O:
        if o[0]=='@':bos();R.append(o);continue
        t,_,p=o.partition('\t');t=vasl(t);n=len(t.split())
        if c and (SIRA.match(t) or len(c.split())+n>en or len(c.split())>=en*.6 and t[0]=='{'):bos()
        c=(c+' '+t).strip();p0=p0 or p
    bos();os.makedirs(D+'metin',exist_ok=True);open(f,'w',encoding='utf8').write('\n'.join(R)+'\n');print(k,len(R),'satır; harekesi bekleyen öbek',len(YOK))
if __name__=='__main__':
    a=sys.argv[1]
    if a=='bol':bol()
    elif a=='hareke':hareke(sys.argv[2] if len(sys.argv)>2 else '')
    else:
        for x in sys.argv[2:]:yaz(x)
