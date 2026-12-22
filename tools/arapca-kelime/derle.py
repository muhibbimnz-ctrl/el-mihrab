"""kaynak/*.py -> data/arapca-kelime/*.json + harita.json. Eksik/yanlış varsa durur."""
import json,glob,os,re,sys,runpy,unicodedata
K=os.path.dirname(os.path.abspath(__file__));R=K+'/../../';sys.path.insert(0,K)
from okunus import okunus,ciplak
AR='\u0621-\u0652\u0670'
hata=[];DERS={}
for f in glob.glob(R+'data/arapca-ders/*-*.json'):
    for x in json.load(open(f)).get('kelimeler') or []: DERS[ciplak(x['k'])]=os.path.basename(f)[:-5]
def hareke(t,yer):
    for w in re.findall('['+AR+']+',t):
        if len(ciplak(w))>1 and ciplak(w)==w: hata.append(f'{yer}: harekesiz {w}')
    if re.search('[یکە]',t): hata.append(yer+': Farsça harf')
def govdeler(b):
    o=set()
    for g in b.split():
        g=re.sub('ة$','[ةت]',g);o.add(g)
    return o
def hk(U,metinler):
    """metindeki hedef kelimeler: harekesiz biçim -> kelime no"""
    m={}
    for t in metinler:
        for w in re.findall('['+AR+']+',t):
            c=ciplak(w)
            for i,k in enumerate(U['kelimeler']):
                for g in govdeler(k[7]):
                    if re.fullmatch('[وف]?(?:ب?ال|لل|[بلك])?'+g+'(?:ا|ه|ها|هم|هما|ي|ك|كم|نا|ني)?',c): m[c]=i
    return m
gor={};H=[]
_kur={}
def duz(t): return re.sub('ا\u064b','\u064bا',unicodedata.normalize('NFC',t))   # tenvin elifin önünde de sonunda da yazılabiliyor
def ayet(t,yer):
    """﴿…﴾ içindeki metin uygulamadaki Kur'an metninde (quran-simple) aynen geçmeli"""
    if '﴿' not in t: return
    if not _kur:
        for f in glob.glob(R+'data/q/quran-simple/*.json'): _kur[f]=duz(open(f,encoding='utf-8').read())
    for a in re.findall('﴿(.*?)﴾',t):
        if not any(duz(a) in x for x in _kur.values()): hata.append(f'{yer}: âyet Kur\'an metninde yok: {a}')
def say(ps): return sum(len(re.findall('['+AR+']+',p[0])) for p in ps)
def aralik(n,a,b,yer):
    if not a<=n<=b: hata.append(f'{yer}: {n} kelime, {a}-{b} olmalı')
def tahlil(T,b,P,Q):
    """C1: diyaloğun yerine Metin Tahlili. ham = Şâmile'deki metin; harekeli metin onunla harfi harfine aynı olmalı"""
    sade=lambda t:' '.join(re.findall('[\u0621-\u064a]+',ciplak(t).replace('ى','ي')))   # eski Mısır baskıları sondaki yâ’yı noktasız yazar
    if sade(T['ham'])!=sade(' '.join(p[0] for p in T['p'])): hata.append(b+' tahlil: harekeli metin Şâmile metninden farklı')
    aralik(say(T['p']),80,150,b+' tahlil')
    for a,n in(('irab',5),('belagat',3),('sorular',5)):
        if len(T[a])!=n: hata.append(f'{b} tahlil: {a} {len(T[a])}, {n} olmalı')
    if not re.search(r'\d',T['kaynak']) or not T['url'].startswith('https://shamela.ws/'): hata.append(b+' tahlil: kaynak eksik')
    hareke(' '.join([T['eser'],T['muellif']]+[x[0] for x in T['lugat']+T['irab']]+[x[1] for x in T['irab']+T['belagat']]),b+' tahlil')
    return dict(baslik=T['baslik'],baslikTr=T['baslikTr'],eser=T['eser'],muellif=T['muellif'],kaynak=T['kaynak'],url=T['url'],tanit=T['tanit'],paragraflar=[P(p) for p in T['p']],lugat=T['lugat'],irab=T['irab'],belagat=T['belagat'],sorular=[Q(q) for q in T['sorular']])
AYRI={'قبلة','أذن','جناح','لبس','أول','رسم'}   # yazılışı aynı, harekesi ve manası ayrı kelimeler
for f in sorted(glob.glob(K+'/kaynak/*.py')):
    U=runpy.run_path(f)['U'];b=U['id'];kl=U['kelimeler']
    if len(kl)!=30: hata.append(f'{b}: {len(kl)} kelime')
    for k in kl:
        c=ciplak(k[0])
        if c in gor and c not in AYRI: hata.append(f'{b}: {k[0]} daha önce {gor[c]}')
        if c in DERS: print('  not: ders kitabında da var:',k[0],DERS[c])
        gor[c]=b;hareke(k[0]+' '+k[5]+' '+k[2],b)
    def P(p): hareke(p[0],b);ayet(p[0],b);return [p[0],p[1],okunus(p[0])]
    def Q(q): hareke(' '.join([q[0]]+q[2]),b);assert len(set(q[2]))==3;return dict(s=q[0],tr=q[1],c=q[2],d=0)
    # test: her kelimeden bir soru; tekler "manası", çiftler "bu nedir"
    test=[]
    tur=lambda k:'f' if k[1]=='fiil' else 's' if k[1] in('sıfat','zarf') else 'i'
    for i,k in enumerate(kl):
        ay=[j for j,x in enumerate(kl) if j!=i and tur(x)==tur(k)]
        n=len(ay);a,c=ay[(i*7+3)%n],ay[(i*7+3+max(1,n//2))%n]
        test.append(dict(y='m',s=k[0],c=[kl[x][3] for x in(i,a,c)],d=0,k=i) if i%2==0 else dict(y='n',s=k[4],c=[kl[x][0] for x in(i,a,c)],d=0,k=i))
        assert len(set(test[-1]['c']))==3,(b,k)
    c1=U['seviye']=='C1';d=U.get('diyalog');T=U.get('tahlil');h=U['hikaye'];ps=U.get('pasaj') or []
    tum=[p[0] for p in h['p']]+[s[1] for s in (d['satirlar'] if d else T['p'] and [(0,p[0]) for p in T['p']])]+[x[0] for q in ps for x in q['p']]
    m=hk(U,tum);hh=set(hk(U,[p[0] for p in h['p']]).values())
    J=dict(id=b,no=U['no'],ad=U['ad'],tr=U['tr'],alan=U['alan'],hk=m,
     kelimeler=[dict(k=k[0],ok=okunus(k[0]).replace('İ','i').lower(),t=k[1],ek=k[2],ekOk=okunus(k[2]).replace('İ','i').lower() if k[2] else '',tr=k[3],ornek=k[5],ornekOk=okunus(k[5]),ornekTr=k[6]) for k in kl],
     test=test,
     pasaj=[dict(tur=q['tur'],baslik=q['baslik'],baslikTr=q['baslikTr'],paragraflar=[P(x) for x in q['p']]) for q in ps],pasajSoru=[Q(q['soru']) for q in ps],
     diyaloglar=[] if c1 else [dict(baslik=d['baslik'],baslikTr=d['baslikTr'],durum=d['durum'],kisiler=d['kisiler'],satirlar=[[s[0],*P(s[1:])] for s in d['satirlar']],sorular=[Q(q) for q in d['sorular']])],
     hikaye=dict(baslik=h['baslik'],baslikTr=h['baslikTr'],paragraflar=[P(p) for p in h['p']],sorular=[Q(q) for q in h['sorular']]))
    if c1:
        J['tahlil']=tahlil(T,b,P,Q)
        if len(ps)!=5: hata.append(f'{b}: {len(ps)} mini metin, 5 olmalı')
        for i,q in enumerate(ps): aralik(say(q['p']),65,130,f'{b} mini metin {i+1}')
        aralik(say(h['p']),420,900,b+' uzun metin')
        if len(h['sorular'])!=8: hata.append(f"{b}: uzun metinde {len(h['sorular'])} soru, 8 olmalı")
    json.dump(J,open(R+f'data/arapca-kelime/{b}.json','w'),ensure_ascii=False,separators=(',',':'))
    H.append(dict(id=b,no=U['no'],seviye=U['seviye'],alt=U['alt'],tr=U['tr'],ad=U['ad'],alan=U['alan'],hazir=True))
    print(b,'hikâye',sum(len(p[0].split()) for p in h['p']),'kelime; hedef',len(hh),'/30; hiçbir metinde yok:',[kl[i][0] for i in range(30) if i not in m.values()])
json.dump(dict(uniteler=H),open(R+'data/arapca-kelime/harita.json','w'),ensure_ascii=False,separators=(',',':'))
if hata: print('\n'.join(hata));sys.exit(1)
print('tamam',len(H),'ünite')
