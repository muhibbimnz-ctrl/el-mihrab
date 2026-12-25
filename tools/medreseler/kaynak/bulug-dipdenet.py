"""Dipnot sayfası denetimi (depo kökünden): python3 tools/medreseler/kaynak/bulug-dipdenet.py serh/bulug1.txt …
Dipnotun bağlandığı cümlede veya notunda geçen imam, çoğunluk ve “birleşilmiştir” sözünün gösterilen sayfada karşılığı var mı bakar.
Çıktı: yer | aranan | durum (YOK / ±1 sayfada) | cümle. Yalnız şüphelileri gösterir; karar sayfayı açarak verilir."""
import importlib.util,re,sys
def al(n):
    s=importlib.util.spec_from_file_location(n,f'tools/medreseler/kaynak/bulug-{n}.py');m=importlib.util.module_from_spec(s);a=sys.argv;sys.argv=['x'];s.loader.exec_module(m);sys.argv=a;return m
O=al('oku');K=al('kur');TERS={v:k for k,v in K.KAY.items()};S={}
W=[('Ebû Hanîfe|Hanefî','حنيف|الحنفي|اصحاب الراي|الكوفي|العراق'),('Mâlik','مالك'),('Şâfiî','شافعي'),('Ahmed|Hanbelî','احمد|حنبل|الحنابله'),('Ebû Yûsuf','يوسف'),('İmam Muhammed|ile Muhammed','محمد|صاحبا|وقالا|عندهما'),
('[Çç]oğunlu','جمهور|جماهير|اكثر|عامه|الاربعه'),('birleş(il)?(miş|ir)|icmâ|ihtilaf(sız|ı? yok)|ittifak','اجماع|اجمع|مجمع|متفق|اتفق|اتفاق|لا خلاف|بلا خلاف|لم يختلف|خلافا|لا اعلم')]
KEND={'hid':0,'bin':0,'kad':0,'bed':0,'red':0,'mug':2,'zah':1,'hat':1,'kud':3,'kes':3,'ins':3,'mec':2,'nev':2}
def sayfa(k,c,p):
    if k not in S:
        S[k]={}
        for v,s,x in O.yukle(k):S[k][(v,s)]=S[k].get((v,s),'')+' '+O.norm(O.temiz(re.sub('[\u064b-\u0652\u0670\u0640]','',x)))
    return S[k].get((c,p))
for f in sys.argv[1:]:
    blok=[];hadis='';n=0;top=0
    def bak(L):
        global n,top
        ky=[l for l in L if l.startswith('ky: ')];met=[l for l in L if not l.startswith('ky: ')]
        for i,l in enumerate(ky,1):
            m=re.match(r'ky: (.*?), (?:s\. )?(?:(\d+)/)?(\d+) \| (.*)',l)
            if not m or m[1] not in TERS:continue
            k=TERS[m[1]];c,p=int(m[2] or 1),int(m[3]);top+=1
            cum=[]
            for x in met:
                for z in re.finditer(r'\[\^%d\]'%i,x):
                    y=re.sub(r'(\[\^\d+\])+$','',x[:z.start()]);a=max([y.rfind(t) for t in ('. ','! ','? ',': ','; ')]+[e.end() for e in re.finditer(r'\[\^\d+\] ',y)]);cum.append(re.sub(r'\[\^\d+\]','',y[max(a,0):]).strip(' .;:'))
            try:t=sayfa(k,c,p)
            except FileNotFoundError:continue
            if not t:print(f'{f} {hadis} | {k} {c}/{p} | SAYFA YOK');n+=1;continue
            for j,(tr,ar) in enumerate(W):
                if KEND.get(k)==j:continue
                if re.search(tr,m[4]) or any(re.search(tr,x) for x in cum):
                    if re.search(ar,t):continue
                    y='±1' if any(re.search(ar,sayfa(k,c,p+d) or '') for d in (-1,1)) else 'YOK'
                    if y=='±1' and re.search(r'devam|başı |s\. \d',m[4]):continue
                    n+=1;print(f'{f[-10:-4]} {hadis} | {k} {c}/{p} | {tr[:9]} {y} | {" // ".join(cum)[-170:]} | {m[4][:70]}')
    for l in open('tools/medreseler/'+f,encoding='utf8').read().split('\n'):
        m=re.match(r't: \*\*(\d+)',l) or re.match(r'p: ([٠-٩]+)',l)
        if m:hadis=m[1]
        if l.startswith(('sr: ','## ','t: ','p: ')) and any(x.startswith('ky: ') for x in blok):bak(blok);blok=[]
        elif l.startswith(('sr: ','## ')):blok=[]
        blok.append(l)
    bak(blok);print(f,'dipnot',top,'şüpheli',n)
