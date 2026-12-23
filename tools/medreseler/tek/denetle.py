"""Birleşmiş kitapların otomatik denetimi:  python3 tools/medreseler/tek/denetle.py <kitap>…|hepsi
 âyet: «Arapça» (Sûre 2/3), Kur’an örnekleri ve i‘râb cümleleri mushafla (data/kk) · hadis: i‘râb cümleleri data/hadis/ara ile
 okunuş: Latin harfli Arapça okunuş taraması · soru: tek doğru cevap, eşit şık · harekesiz metin
 --cekim : sîgalı bütün tablolar sarf.py, mutel.py ve cekim.py'nin ürettikleriyle hücre hücre karşılaştırılır"""
import json,re,sys,os
sys.path[:0]=['tools/medreseler','tools/calisma']
AN={'ajurrumiyye':'acur','kavaid':'kavirab'};HEP='emsile bina maksud izzi avamil birgivi izhar zuruf kavaid ajurrumiyye katr kafiye'.split()
SURE=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',open('medreseler.js',encoding='utf8').read())[1]);sd=lambda t:re.sub('[^a-zçğıöşü]','',t.replace('İ','i').lower().translate(str.maketrans('âîûā','aiua')));NO={sd(x):i for i,x in enumerate(SURE) if x}
def isk(s):
    s=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u0640]','',s);s=re.sub('[اأإآٱءؤئ\u0654\u0655]',lambda m:{'ؤ':'و','ئ':'ي'}.get(m[0],''),s);return re.sub('ل+','ل',re.sub('[^\u0621-\u064a]','',s.replace('ى','ي').replace('ی','ي').replace('ة','ه')).replace('ي','').replace('و',''))
KK={}
def ayetler(s,a,b=None):
    if s not in KK:KK[s]=[' '.join(w[0] for w in x['w']) for x in json.load(open(f'data/kk/{s}.json',encoding='utf8'))['a']]
    return isk(''.join(KK[s][a-1:(b or a)])) if 1<=a<=len(KK[s]) else None
def ay(ar,s,a,b=None):
    t=ayetler(s,a,b)
    if t is None:return False
    return all(isk(p) in t for p in re.split('…|\\.\\.\\.',ar))
def gez(v,yol=''):
    if isinstance(v,str):yield yol,v
    elif isinstance(v,list):
        for i,x in enumerate(v):yield from gez(x,f'{yol}.{i}')
    elif isinstance(v,dict):
        for q,x in v.items():yield from gez(x,f'{yol}.{q}')
KU=re.compile("«([^»]*[\u0621-\u064a][^»]*)»[^()«]{0,12}\\(([^()\\d]{2,14}) (\\d+)[/:](\\d+)(?:[-–](\\d+))?\\)")
OK_=re.compile(r"\b(?:[a-zâîû‘’]*[bcçdfghjklmnprsştvyz‘’][aeiuâîûü]){2,}(?:tu|tü|hu|hü|ün|un|en|an|in|nâ|te|ti|lu|ru|mu)?\b \b(?:ye|yu|ya|yü|te|tu)[a-zâîû‘’]+[uüea]\b|\b(?:darab|nasar|ketebt|merert|raeyt|zehebt|kāme|câe|zeyd[üu]n|zeyden|zeydin)\w*",re.I)
def denet(k):
    K=AN.get(k,k);Z=json.load(open(f'data/medreseler/serh/{K}.json',encoding='utf8'));E=[u for i in range(99) if os.path.exists(f'data/medreseler/serh/{K}-et-{i}.json') for u in json.load(open(f'data/medreseler/serh/{K}-et-{i}.json',encoding='utf8'))];H=[];n=dict(âyet=0,hadis=0,soru=0);gor=set()
    for u,z in enumerate(Z):
        for yol,t in gez({'z':{q:v for q,v in z.items() if q not in('pr',)},'e':E[u]}):
            for ar,ad,s,a,b in KU.findall(t):
                n['âyet']+=1;s=int(s);x=(ar,s,a)
                if x in gor:continue
                gor.add(x)
                if NO.get(sd(ad)) not in(s,None):H.append(f'{u} {yol}: sûre adı/no uyuşmuyor: {ad} {s}/{a}')
                if not ay(ar,s,int(a),int(b) if b else None):H.append(f'{u} {yol}: âyet bulunamadı: «{ar}» {ad} {s}/{a}')
            if '(' in t or '“' in t or ' ' in t:
                for m in OK_.finditer(re.sub('«[^»]*»','',t)):
                    if ('o',m[0]) not in gor:gor.add(('o',m[0]));H.append(f'{u} {yol}: okunuş mu? “{m[0]}” … {t[max(0,m.start()-25):m.end()+25]}')
        for o in z['o']:
            for c in o.get('ir',[]):
                if c.get('q'):
                    n['âyet']+=1;s,a=map(int,c['q'].split(':')[:2])
                    if not ay(c['c'],s,a):H.append(f'{u} i‘râb âyeti: {c["c"]} {c["q"]}')
                if c.get('h'):n['hadis']+=1
            for p in o['p']:
                if len(re.findall('[\u064b-\u0652]',p))<.6*len(re.findall('[\u0621-\u064a]',p)):H.append(f'{u} harekesiz: {p[:50]}')
        for x in z.get('om',[]):
            for f in x['fiiller']:
                m=re.search(r'([^—\d]+) (\d+)/(\d+)',f[1].split('—')[-1])
                if m:
                    n['âyet']+=1
                    if NO.get(sd(m[1]))!=int(m[2]) or not ay(f[0],int(m[2]),int(m[3])):H.append(f'{u} Kur’an örneği: {f}')
        def sr(q,L,d,yer):
            n['soru']+=1;y=[re.sub(r'\s+',' ',x).strip() for x in L]
            if len(set(y))!=len(y) or d not in L:H.append(f'{u} {yer} şık tekrarı: {q[:60]} {L}')
        for x in z['s']:sr(x[0],x[1:-1],x[1],'Sına')
        for e in E[u]:
            for m in e.get('maddeler',[]):
                if e['tip']=='sec':sr(m['s'],m['k'],m['k'][m['d']],'sec')
                if e['tip']=='tahlil':[sr(m['k']+' '+a[0],a[1],a[1][a[2]],'tahlil') for a in m['alan']]
    print(f'{k}: {n} · {len(H)} uyarı');return H
SIG=['Müfred müzekker gâib','Tesniye müzekker gâib','Cem‘-i müzekker gâib','Müfred müennes gâibe','Tesniye müennes gâibe','Cem‘-i müennes gâibe','Müfred müzekker muhâtab','Tesniye müzekker muhâtab','Cem‘-i müzekker muhâtab','Müfred müennes muhâtaba','Tesniye müennes muhâtaba','Cem‘-i müennes muhâtaba','Nefs-i mütekellim vahdehû','Nefs-i mütekellim ma‘a’l-gayr']
def motor(kokler):
    """bütün tipler × kökler → {(sîga, şekil)}"""
    import cekim,sarf,mutel
    TP=list(cekim.SAHIH)+list(mutel.TIP)+list(sarf.B)+list(sarf.NAKIS)+[f'{b}_{t}' for t,L in(('e','ifal istifal infial iftial'),('n','ifal tefil mufaale infial iftial istifal tefaul tefaaul'),('z','ifal istifal infial iftial mufaale tefaaul'),('m','ifal iftial istifal')) for b in L.split()]
    U=set();nr=cekim.sorted_h
    for r in kokler:
        for t in TP:
            try:c=cekim.cek(t,r)
            except Exception:continue
            for v in c.values():
                if isinstance(v,list) and v and isinstance(v[0],tuple):U.update((i,nr(x)) for i,x in v)
    return U,nr
def cekimler(k):
    K=AN.get(k,k);Z=json.load(open(f'data/medreseler/serh/{K}.json',encoding='utf8'));T=[];ham=json.dumps(Z,ensure_ascii=False)
    for u,z in enumerate(Z):
        for o in z['o']:T+=[(u,t['b'],t['t']) for t in o.get('tb',[])]
        for e in json.load(open(f'data/medreseler/serh/{K}-et-{u//10}.json',encoding='utf8'))[u%10]:
            ham+=json.dumps(e,ensure_ascii=False)
            if e['tip'] in('tablo','cekim'):T.append((u,e['baslik'],e['satirlar']))
    ko={tuple(x.split()) for x in re.findall('(?<![\u0621-\u0652])[\u0621-\u064a](?: [\u0621-\u064a]){2,3}(?![\u0621-\u0652])',ham)}|{tuple(r) for r in('نصر','ضرب','فتح','علم','حسب','كرم')};ko|={tuple('و' if c=='ا' else c for c in r) for r in ko}
    for _,b,t in T:   # başlıkta ve ilk hücrede geçen mâzîden kök: illetli ve muzaaf harfler açılır
        for w in re.findall('[\u0621-\u0652]+',b+' '+' '.join(map(str,t[1][1:]))):
            h=re.sub('[\u064b-\u0650\u0652]','',w).replace('آ','أا');h=re.sub('(.)\u0651',r'\1\1',h);h=re.sub('[أإؤئ]','ء',h)
            for q in ({h} if len(h)==3 else set())|({h[1:]} if len(h)==4 and h[0] in 'يتا' else set())|({'و'+h} if len(h)==2 else set()):
                for x in 'وي':
                    r=[c if c not in 'اى' or i==0 else x for i,c in enumerate(q)]
                    ko|={tuple(r),tuple('أ' if c=='ء' else c for c in r)}
    U,nr=motor(sorted(ko));top=0;kotu=[]
    for u,b,t in T:
        for r in t[1:]:
            i=next((i+1 for i,x in enumerate(SIG) if str(r[0]).startswith(x)),None)
            if not i:continue
            for c in r[1:]:
                c=str(c).lstrip('?').split('|')[0].strip()
                if not re.search('[\u064b-\u0652]',c) or re.search('[a-zA-Z]',c):continue
                top+=1
                if (i,nr(c)) not in U:kotu.append(f'{u} çekim motorda yok: {b[:40]} · {r[0][:28]} · {c}')
    print(f'{k}: {top} çekim hücresi, {len(ko)} kök, {len(kotu)} motor dışı');return kotu
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x[0]!='-']
    if '--cekim' in sys.argv:
        for k in a:[print('  ⚠',x) for x in cekimler(k)]
        raise SystemExit
    for k in(HEP if a==['hepsi'] else a):
        for h in denet(k):print('  ⚠',h)
