"""Bidâyetü'l-müctehid metni (Şâmile 21739, harekeli): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/bidaye-metin.py <ünite> …
b21739.json paragraflarını ünitelere ayırır (bidaye-aralik.json; 0 = mukaddime, 1. ünite Kitâbü't-tahâre), bidaye-duzelt.txt'deki düzeltmeleri işler, neşredenin [ ] başlıklarını ve âyet künyelerini atar.
Verilen üniteleri kaynak/bidaye.txt'ye (harekesiz karşılaştırma metni) yazar. unite(n) harekeli paragrafları verir; bidaye-bol.py onu öbeklere böler."""
import json,re,sys,os
B=os.path.dirname(os.path.abspath(__file__))+'/';KAY=os.environ.get('KAY','/home/user/bidaye-kaynak')+'/'
H=re.compile('[\u064b-\u065f\u0670\u0640\u06d6-\u06ed]')
def n(t):return re.sub('[أإآٱ]','ا',H.sub('',t)).replace('ى','ي').replace('ة','ه')
def paragraflar():   # plan.py ile aynı bölme: sayfa kesmesinde yarım kalan paragraf birleştirilir
    P=[]
    for d in json.load(open(KAY+'b21739.json',encoding='utf8')):
        for i,p in enumerate(d['par']):
            if i==0 and P and not re.search(r'[.:؟!»"\]]\s*$',P[-1][1]) and not p.startswith('[') and not re.match(r'\s*(ال)?(مساله|باب|كتاب|فصل|قسم)',n(p)):P[-1][1]+=' '+p
            else:P.append([d['p'],p])
    return P
def yon(l,u):   # ters düşmüş tırnaklar (:» … «): sayısı denk satırda sırayla açılır kapanır
    if l.count('«')!=l.count('»'):return l
    d=0;ters=0
    for c in l:
        d+=(c=='«')-(c=='»');ters|=d<0
    if not ters and ':»' not in l and '«وَفِيهِ»' not in l:return l
    if u in(5,62,81):i,j=l.index('«'),l.rindex('»');return l[:i+1]+re.sub(' *[«»] *',' ',l[i+1:j])+l[j:]   # iç içe söz: dıştaki kalır
    o='';a=0
    for q in re.split('([«»])',l):
        if q not in ('«','»'):o+=q;continue
        if not a and q=='»':o=o.rstrip()+' «\0'
        elif a and q=='«':
            o=o.rstrip();o=(o[:-1]+'»:' if o[-1]==':' else o+'»')+' '
        else:o+=q
        a^=1
    return re.sub(r'» +(?=[.،؛:؟])','»',re.sub('\0 *','',o)).replace(' «»','»' if 'أَصْحَابَ الصَّوَامِعِ' in o else '').replace('» كَانَ إِذَا بَعَثَ',' كَانَ إِذَا بَعَثَ')
def cift(l):   # dengesiz tırnak ve parantez: iç içe açılan ikinci « ile açılmadan kapanan » ve ) düşer, açık kalan ( cümle sonunda kapanır
    if l.count('«')!=l.count('»'):
        l=re.sub(r'» (أَنَّ (?:رَسُولَ اللَّهِ|النَّبِيَّ)[^«»]{0,60}?) «',r' «\1 ',l);o=[];a=0
        for c in l:
            if c=='«':
                if a:continue
                a=1
            elif c=='»':
                if not a:continue
                a=0
            o.append(c)
        l=''.join(o)
        if a:l=re.sub(r'([.،؛:؟]*)$',r'»\1',l,count=1)
    if l.count('(')!=l.count(')'):
        o=[];a=0
        for c in l:
            if c=='(':
                if a:continue
                a=1
            elif c==')':
                if not a:continue
                a=0
            o.append(c)
        l=''.join(o)
        if a:l=re.sub(r'([.،؛:؟]*)$',r')\1',l,count=1)
    return re.sub(r' +([:،.])',r'\1',re.sub(' +',' ',l))
def unite(u):
    a,b=json.load(open(B+'bidaye-aralik.json'))[u];T='\n'.join(p[1] for p in paragraflar()[a:b])
    for l in open(B+'bidaye-duzelt.txt',encoding='utf8'):
        if l[0]=='#' or '=>' not in l:continue
        q,r=l.split('|',1)
        if int(q)!=u:continue
        r=r.split(' # ')[0];e,y=[x.strip() for x in r.split('=>')]
        if T.count(e)!=1:sys.exit(f'DÜZELTME YERİ {T.count(e)}: {l}')
        T=T.replace(e,y)
    T=re.sub(r'(?m)^\s*(\[[^\]]*\]\s*)+$','',T)                      # neşredenin başlıkları
    T=re.sub(r'\s*\[[\u0600-\u06ff\s]+: [\d٠-٩ ,،-]+\]\s*','  ',T)    # âyet künyesi (dipnota geçer)
    T=re.sub(r' - (صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ|عَلَيْهِ الصَّلَاةُ وَالسَّلَامُ|عَلَيْهِ السَّلَامُ|رَضِيَ اللَّهُ عَنْ\S+) -',r' \1',T)
    T=re.sub(r'"\s*([^"]+?)\s*"',r'«\1»',T).replace(' ;','؛').replace(';','؛');T=re.sub(r'\s+([.،؛:؟»])',r'\1',T);T=re.sub(r'«\s+','«',T)
    T=re.sub(r'صَّلاة','صَّلَاة',T);T=re.sub(r'(?<![\u0621-\u0652])إِلا(?![\u0621-\u0652])','إِلَّا',T)   # neşirde âyetlerin eksik harekesi
    T=re.sub(r'(?<![\u0621-\u0652])((?:[وفبك][\u064e\u0650])?ا)ل(?=[أإآبجحخعغفقكمهوي][\u064b-\u0652])',r'\1لْ',T)   # neşirde düşen lâm sükûnu (kamerî harfler)
    T=re.sub(r'(?<![\u0621-\u0652])((?:فِي|مِثْلَ|مِنْ|مَعَ|عَلَى|إِلَى|عِنْدَ|بَعْدَ|مَعْنَى|ظَاهِرِ|عُمُومِ) قَوْل)ه (?=تَعَالَى)',r'\1ِهِ ',T)
    T=re.sub(r'(?<![\u0621-\u0652])((?:[وف]\u064e)?ل)ا(?= [\u0621-\u064a{])',lambda m:m[1]+'\u064eا' if not m[1].endswith('\u064e') else m[0],T)   # وَلا → وَلَا
    T=re.sub(r'(?<![\u0621-\u0652])هاهنَا','هَاهُنَا',T)
    T=re.sub(r'(?<![\u0621-\u0652])((?:[وف]َ)?(?:أَعْنِي|لِأَنَّ|فَإِنَّ|إِنَّ|أَنَّ|فَلِأَنَّ|وَأَنَّ|تَأَوَّلَ|حَمَلَ|فَهِمَ)) قَوْله (?=تَعَالَى)',r'\1 قَوْلَهُ ',T)
    T=re.sub(r'(?<![\u0621-\u0652])((?:[وفبلك][\u064e\u0650])?(?:دَلِيل|تَقْدِير|تَرَدُّد|مَفْهُوم|عُمُوم|ظَاهِر|تَأْوِيل|تَفْسِير|بَيْن|نَحْو|قَبْل|قِبَل|سَبَب|قِرَاءَة|حَمْل|تَحْت)[\u064e-\u0650]) قَوْله (?=تَعَالَى)',r'\1 قَوْلِهِ ',T)
    T=re.sub(r'(?<=[\u0621-\u064a])([:،.]) ([\u064b-\u0652])(?= )',r'\2\1',T);T=re.sub(r'(?m)(^| )[\u064b-\u0652]+(?=[ :،.])',r'\1',T)   # yerinden kopmuş harekeler
    T='\n'.join(re.sub(r'(?<=\})»|«(?=\{)|(?<=\} )«','',l) if l.count('«')!=l.count('»') else l for l in T.split('\n'))   # âyete bitişik artık tırnak
    T=re.sub(r' +([:،.])',r'\1',T)
    T=re.sub(r'[:.،؛](?: ?[:.،؛])+',lambda m:m[0] if set(m[0])<={'.',' '} else next(x for x in ':.؛،' if x in m[0]),T)   # üst üste binmiş noktalama
    if int(u)>34:T=re.sub(r'(?m)^[\s.:،]*(?:[\d٠-٩]+)?\s*-\s+|^[\s:،]+|^[.؟]\s+','',T)   # neşredenin madde çizgileri
    if int(u)>16:T='\n'.join(cift(l) for l in T.split('\n'))
    T='\n'.join(yon(l,int(u)) for l in T.split('\n'))
    T=re.sub(r'(?<=اللَّهِ)\.\.(?= )','،',T);T=re.sub(r'(?<!\.)\.\.(?!\.)','.',T);T=T.replace('.؟','.').replace('الثَّمَرَةَ.»','الثَّمَرَةَ»');T=re.sub(r'\.(?: \.)+(?!\.)','.',T)   # artık noktalar
    if int(u)==83:T=re.sub(r'(?<=[:.]) [١-٩] -(?= )','',T)   # madde rakamları
    L=[re.sub(' +',' ',l).strip() for l in T.split('\n') if l.strip()];hs=lambda x:re.findall('[\u0621-\u064a]+',H.sub('',x))   # harekesiz çıkan paragraflar: bidaye-hareke.txt
    for l in open(B+'bidaye-hareke.txt',encoding='utf8'):
        if l[0]=='#' or '|' not in l:continue
        q,r=l.split('|',1)
        if int(q)!=u:continue
        y=[i for i,x in enumerate(L) if hs(x)==hs(r)]
        if len(y)!=1:sys.exit(f'HAREKE YERİ {len(y)}: {l[:90]}')
        L[y[0]]=r.strip()
    return L
if __name__=='__main__':
    F=B+'bidaye.txt';K={}
    if os.path.exists(F):K={int(re.match(r'(\d+)\.',q)[1]):q.split('\n',1)[1].strip() for q in re.split(r'(?m)^# (?=\d+\. )',open(F,encoding='utf8').read())[1:]}
    for u in map(int,sys.argv[1:]):K[u]='\n'.join(H.sub('',l) for l in unite(u));print(u,len(re.findall('[\u0621-\u064a]+',K[u])),'kelime')
    open(F,'w',encoding='utf8').write('# Bidâyetü\'l-müctehid, Şâmile 21739 (Dârü\'l-Hadîs, Kahire 1425/2004); bidaye-metin.py yazar\n'+''.join(f'# {u}. ünite\n{K[u]}\n' for u in sorted(K)))
