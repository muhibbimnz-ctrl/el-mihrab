"""Okunuş üretici. Sözlüğü data/farsca-ders içindeki (farsça, okunuş) cümlelerinden kurar; izafe metinde esre (ِ) ile yazılır,
görünen metinden silinir. Bilinmeyen kelime ünitenin #O satırında verilir: kelime=okunuş;… Tek yerlik istisna: kelime{okunuş}"""
import json,glob,re,collections,os
K=os.path.dirname(os.path.abspath(__file__));R=K+'/../../'
Z='‌';AR=re.compile('[؀-ۿ]')
CON={'ب':'b','پ':'p','ت':'t','ث':'s','ج':'c','چ':'ç','ح':'h','خ':'ḫ','د':'d','ذ':'z','ر':'r','ز':'z','ژ':'j','س':'s','ش':'ş','ص':'s','ض':'z','ط':'t','ظ':'z','غ':'q','ف':'f','ق':'q','ک':'k','گ':'g','ل':'l','م':'m','ن':'n'}
def isk(w): return ''.join(CON.get(c,'') for c in w)
def iskT(t): return re.sub(r"[^bptscçhḫdzrjşqfkglmn]",'',t)
def tek(s): return re.sub(r'(.)\1',r'\1',s)
def uyar(w,t):
    a,b=tek(isk(w)),tek(iskT(t.split('-')[0] if t.count('-')==1 and t.endswith(('-e','-ye')) else t))
    if 'خوا' in w or 'خوی' in w: pass
    b=b.replace('h','');return a.replace('h','')==b
def kirp(s): return re.sub(r'[«»؟،؛.!:?"()…\-–—]',' ',s)
def _gez(x):
    if isinstance(x,list):
        for i,y in enumerate(x[:-1]):
            if isinstance(y,str) and AR.search(y) and isinstance(x[i+1],str) and not AR.search(x[i+1]): yield y,x[i+1]
        for y in x: yield from _gez(y)
    elif isinstance(x,dict):
        if 'ornekOk' in x: yield x['ornek'],x['ornekOk']
        if 'ok' in x and 'k' in x: yield x['k'],x['ok']
        for y in x.values(): yield from _gez(y)
def sozluk():
    C=collections.defaultdict(collections.Counter)
    for f in sorted(glob.glob(R+'data/farsca-ders/*.json')):
        for a,b in _gez(json.load(open(f))):
            A=kirp(a).split();B=re.sub('[?,;.!:"()…«»“”]',' ',b).split()
            if len(A)!=len(B): continue
            for u,v in zip(A,B):
                v=v.lower().replace(Z,'').replace('’',"'").replace('i̇','i')
                v=re.sub(r'^(ne)?mi-',lambda m:(m.group(1) or '')+'mi',v)
                h=u.endswith(('هٔ','های'))
                if not h: v=re.sub(r'-(e|ye)$','',v)
                if uyar(u,v): C[u][v]+=1
    return {w:c.most_common(1)[0][0] for w,c in C.items()}
def fiiller():
    F={};Y=[('م','am'),('ی','i'),('یم','im'),('ید','id'),('ند','and')]
    for l in open(K+'/fiil.txt'):
        p=l.split()
        if len(p)!=4: continue
        a,x,b,y=p;on=[('',''),('ن','na'),('می'+Z,'mi'),('نمی'+Z,'nemi')]
        def ekle(w,t): F.setdefault(w,t)
        on2=on+[('ب','be')]
        a1=a;pre=lambda o,u:o+('یا'+u[1:] if u[0]=='آ' and o in('ن','ب') else 'ی'+u[1:] if u.startswith('ا') and u[1:2] not in 'ی' and o in('ن','ب') else u)
        def okp(q,t): return ('ni' if q=='na' else 'bi' if q=='be' else q)+t if t[0]=='i' and q in('na','be') else ((q[:-1]+'a' if q=='na' else 'bi')+'y'+t if t[0] in 'âao' and q in('na','be') else q+t)
        if a==b+'د':   # می‌خورد، می‌آورد: geçmiş ile geniş aynı yazılır; geniş zaman çok daha sık
            for o,q in on[2:]: ekle(o+a,q+y+'ad')
        for o,q in on:
            for k,r in [('','')]+Y: ekle(pre(o,a)+k,okp(q,x)+r)
            ekle(pre(o,a)+'ه',okp(q,x)+'e')
            for k,r in [('ام','-am'),('ای','-i'),('ایم','-im'),('اید','-id'),('اند','-and')]: ekle(pre(o,a)+'ه'+Z+k,okp(q,x)+'e'+r)
        ekle(a+'ن',x+'an')
        son=b[-1]=='ی' and len(b)>2
        for o,q in on2[1:]:
            q2='bo' if q=='be' and (y.startswith(('ko','ḫo','go')) ) and False else q
            for k,r in Y+[('د','ad')]: ekle(pre(o,b)+k,okp(q2,y)+r)
            if o in('ن','ب'):
                if son: ekle(pre(o,b[:-1]),okp(q2,y[:-1]))
                else: ekle(pre(o,b),okp(q2,y))
        if y.endswith('v') and y in('rav','şav'):
            for o,q in(('ن','na'),('ب','be')): F[o+b]=('bo' if q=='be' else q)+y[:-2]+'ow' if y=='rav' else q+'şow'
        for k,r in Y+[('د','ad'),('نده','ande')]: ekle(b+k,y+r)
    F.update({'برو':'borow','نرو':'narow','بشو':'beşow','نشو':'naşow','بده':'bede','نده':'nade','بیا':'biyâ','نیا':'nayâ'})
    return F
EK=[('هاست','hâst'),('هایشان','hâyeşân'),('هایتان','hâyetân'),('هایمان','hâyemân'),('هایی','hâyi'),('هایم','hâyam'),('هایت','hâyat'),('هایش','hâyaş'),('های','hâ-ye'),('ها','hâ'),('ترین','tarin'),('تر','tar')]
KIS=[('ست','st'),('مان','emân'),('تان','etân'),('شان','eşân'),('اند','and'),('ایم','im'),('اید','id'),('ام','am'),('ات','at'),('اش','aş'),('ای','i'),('م','am'),('ت','at'),('ش','aş'),('ی','i'),('ند','and'),('یم','im'),('ید','id'),('د','ad'),('ان','ân')]
KIS.sort(key=lambda x:-len(x[0]))
VOK='âeiou'
class Ok:
    def __init__(s,ek=None): s.L=fiiller();s.L.update(sozluk());s.L.update(json.load(open(K+'/sozluk_ek.json')));s.yok=set();s.gor={};s.L.update(ek or {})
    def ara(s,w):
        L=s.L
        if w in L: return L[w]
        if 'ٔ' in w:
            b=w.replace('هٔ','ه')
            if b!=w:
                t=s.ara(b);return t and t+'-ye'
        for p,q in (('نمی'+Z,'nemi'),('می'+Z,'mi')):
            if w.startswith(p):
                t=s.ara(w[len(p):]) ;return t and q+t
        for e,q in EK:
            for b in (w[:-len(e)-1] if w.endswith(Z+e) else None, w[:-len(e)] if w.endswith(e) and len(w)>len(e)+1 else None):
                if b:
                    t=s.ara(b)
                    if t:return t+q
        for e,q in KIS:
            if w.endswith(Z+e):
                t=s.ara(w[:-len(e)-1])
                if t:return t+('-' if t[-1] in VOK else '')+q
        for e,q in KIS:
            if w.endswith(e) and len(w)-len(e)>1:
                b=w[:-len(e)]
                t=s.L.get(b)
                if not t and b.endswith('ی') and e!='ی': t=s.L.get(b[:-1]);t=t and t[-1] in VOK and t+'y'
                if t:
                    if t[-1] in 'âu' and e in('یم','ید','ند') and b not in('ما','شما'): return t+{'یم':'yam','ید':'yad','ند':'yand'}[e]
                    if t[-1]=='i' : return t+'-y'+q if q[0]=='i' else t+q
                    if t[-1] in VOK and not t.endswith('y'): return t+(q if q[0]=='y' else ('y'+q))if q=='i' or t[-1] in 'âu' else t+q
                    return t+q
        if Z in w:
            P=[s.ara(x) for x in w.split(Z)]
            if all(P): return ''.join(P)
        return None
    def kel(s,w):
        iz=w.endswith('ِ');b=w.rstrip('ِ').replace('ِ','')
        t=s.ara(b)
        if iz:
            if b.endswith('ی') and len(b)>2 and b[-2] in 'اوآ':
                u=s.ara(b[:-1])
                if u and u[-1] in VOK+'w': return u+'-ye'
            if not t: s.yok.add(b);return '?'+b
            return t+('-ye' if t[-1] in VOK else '-e')
        if not t:
            # باباهای / جایِ gibi yalın ی: izafe say
            s.yok.add(b);return '?'+b
        return t
    def iz(s,w):
        t=s.kel(w);s.gor[w.replace('ِ','')]=re.sub('-y?e$','',t) if w.endswith('ِ') else t
        return t
    def cevir(s,m,buyuk=True):
        """m: ham metin (esre ve {…} içerir) → okunuş"""
        o=re.sub(r'([؀-ۿ‌]*[ؠ-ٰٟ-ۓ][؀-ۿ‌]*)(\{[^}]*\})?',lambda x:x.group(2)[1:-1] if x.group(2) else (s.iz(x.group(1)) if not re.fullmatch('[؟،؛۰-۹]+',x.group(1)) else x.group(1)),m.replace('؟','?').replace('،',',').replace('؛',';'))
        o=o.translate(str.maketrans('۰۱۲۳۴۵۶۷۸۹','0123456789')).replace('«','"').replace('»','"').replace(Z,'').strip()
        if buyuk: o=re.sub(r'(^|[.?!:] ?"?|^")([a-zâçşḫ])',lambda x:x.group(1)+('İ' if False else x.group(2).upper()),o)
        return o
def temiz(m): return re.sub(r'\{[^}]*\}','',m).replace('ِ','')
