"""Celâleyn tercüme ve şerhini derler (depo kökünden): KAY=<kaynak klasörü> python3 tools/medreseler/kaynak/celaleyn/kur.py [--hizli]
unite/SSS-NNN.txt (sûre, ilk âyet) → data/medreseler/serh/celaleyn/<n>.json + serh/celaleyn.json (dizin)
Biçim:  # 2:1-20 | ünite konusu     · b: sûre bilgisi (yalnız ilk ünitede)
 @1  veya  @1-5   → altındaki satırlar tercümedir; {âyetin mânâsı} müellifin sözü. Boş satır yok sayılır.
 k: şerh paragrafı … [[byz 1/35|sayfadaki Arapça ibare]]   (Sâvî: [[sav 2:7|ibare]])
Arapça metin metin.json'dan, sûre başlıkları basliklar.json'dan (Cemel'deki asıl ibare), âyet mushaftan, meal data/q/tr.yazir'dan gelir; elle yazılmaz. Her dipnot ibaresi sayfada aranır."""
import json,re,sys,os,glob
D='tools/medreseler/kaynak/celaleyn/';KD=os.environ.get('KAY','');sys.path.insert(0,os.path.dirname(KD.rstrip('/')) if KD else '.')
AD={'sav':'Sâvî, Hâşiye','cml':'Cemel, el-Fütûhâtü’l-ilâhiyye','tbr':'Taberî, Câmiu’l-beyân','kes':'İbn Kesîr, Tefsîr','bgv':'Begavî, Meâlimü’t-tenzîl','dur':'Süyûtî, ed-Dürrü’l-mensûr','ksf':'Zemahşerî, el-Keşşâf','byz':'Beyzâvî, Envârü’t-tenzîl','nes':'Nesefî, Medârikü’t-tenzîl','ebs':'Ebüssuûd, İrşâdü’l-akli’s-selîm','raz':'Râzî, Mefâtîhu’l-gayb','als':'Âlûsî, Rûhu’l-meânî','ces':'Cessâs, Ahkâmü’l-Kur’ân','krt':'Kurtubî, el-Câmi‘','iar':'İbnü’l-Arabî, Ahkâmü’l-Kur’ân','bhm':'Ebû Hayyân, el-Bahrü’l-muhît','drm':'Semîn el-Halebî, ed-Dürrü’l-masûn','ati':'İbn Atıyye, el-Muharrerü’l-vecîz','vah':'Vâhidî, Esbâbü’n-nüzûl','lub':'Süyûtî, Lübâbü’n-nukûl','rag':'Râgıb, el-Müfredât','itk':'Süyûtî, el-İtkān','nsr':'İbnü’l-Cezerî, en-Neşr','hid':'Mergīnânî, el-Hidâye','zeb':'Zeylaî, Tahrîcü ehâdîsi’l-Keşşâf','elm':'Elmalılı, Hak Dini Kur’an Dili'}
TEK={'vah','lub','rag'}
SURE=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',open('medreseler.js',encoding='utf8').read())[1])
if KD:import ara
def nzl(t):return re.sub('[^a-zçğıöşü]','',t.lower().replace('â','a').replace('î','i').replace('û','u'))
HATA=[];OB=D+'dogrulanan.json';OK=set(json.load(open(OB,encoding='utf8'))) if os.path.exists(OB) else set()
def dip(q,yer):
    """'byz 1/35|ibare' → 'Beyzâvî, …, 1/35'  ; ibare sayfada aranır, bulunan dogrulanan.json'a yazılır"""
    r,_,ib=q.partition('|');k,p=r.strip().split(' ');a,b=map(int,re.split('[/:]',p))
    if k not in AD:HATA.append(f'{yer} KAYNAK? {q}');return '?'
    if q not in OK:
        if not KD:HATA.append(f'{yer} DOĞRULANMADI {q}')
        else:
            YR=globals().setdefault('_R',{})
            if k not in YR:YR[k]=ara.yukle(k)
            Y=YR[k]
            nr=(lambda x:nzl(x)) if k=='elm' else (lambda x:ara.dz(x));z=nr(ib)
            if (a,b) not in Y:HATA.append(f'{yer} SAYFA YOK {q}')
            elif len(z)<8:HATA.append(f'{yer} İBARE KISA {q}')
            elif z not in nr(Y[(a,b)]):HATA.append(f'{yer} İBARE YOK {q} → {[f"{x}/{y}" for x,y in Y if abs(x-a)<2 and abs(y-b)<4 and z in nr(Y[(x,y)])][:5]}')
            elif k=='elm' and Y[(a,b)][:1]=='~':HATA.append(f'{yer} ELMALILI SAYFASI TAHMİNÎ {q}')
            else:OK.add(q)
    if k=='sav':return f'{AD[k]}, {SURE[a]} {b}. âyetin tefsiri'
    return f'{AD[k]}, '+(f's. {b}' if k in TEK else f'{a}/{b}')
def oku(f):
    U=None;c=None
    for no,l in enumerate(open(f,encoding='utf8'),1):
        l=l.strip()
        if not l:continue
        y=f'{os.path.basename(f)}:{no}'
        if l[0]=='#':
            m=re.match(r'# (\d+):(\d+)-(\d+) \| (.+)$',l);assert m,y;U={'s':int(m[1]),'a':int(m[2]),'b':int(m[3]),'t':({'i':'İ','ı':'I'}.get(m[4][0]) or m[4][0].upper())+m[4][1:],'g':[],'o':[]};continue
        if l[:3]=='b: ':U['g'].append((l[3:],y));continue
        m=re.match(r'@(\d+)(?:-(\d+))?$',l)
        if m:c={'n':int(m[1]),'m':int(m[2] or m[1]),'t':[],'k':[]};U['o'].append(c);continue
        assert c is not None,y
        if l[:3]=='k: ':c['k'].append((l[3:],y))
        else:c['t'].append((l,y))
    return U
SAR=['']+re.search(r'(الفاتحة\|البقرة[^"\']*)',open('index.html',encoding='utf8').read())[1].split('|')
M=json.load(open(D+'metin.json',encoding='utf8'));BA=json.load(open(D+'basliklar.json',encoding='utf8'));SY={}
def say(s):
    if s not in SY:
        x=json.load(open(f'data/q/quran-uthmani/{s}.json',encoding='utf-8-sig'))['a'];y={z['n']:z['t'] for z in json.load(open(f'data/q/tr.yazir/{s}.json',encoding='utf-8-sig'))['a']}
        SY[s]=[(z['t'].lstrip('\ufeff') if z['n']>1 or s in(1,9) else ' '.join(z['t'].lstrip('\ufeff').split(' ')[4:]) or z['t'],y[z['n']]) for z in x]
    return SY[s]
U=[oku(f) for f in sorted(glob.glob(D+'unite/*.txt'))];Z=[];kel=sk=ds=0;ek={}
for u in U:
    s=u['s'];bek=u['a'];n=[0]
    def isle(t,y,L):
        global ds
        def f(m):
            global ds
            n[0]+=1;ds+=1;L.append([n[0],dip(m[1],y)]);return f'[^{n[0]}]'
        t=re.sub(r'\[\[(.+?)\]\]',f,t)
        if '[[' in t or ']]' in t:HATA.append(y+' dipnot biçimi')
        return t
    z={'s':s,'a':u['a'],'b':u['b'],'t':u['t'],'g':[],'d':[],'o':[]}
    if u['a']==1 and s:z['h']=BA[str(s)];z['ad']=SAR[s]
    for t,y in u['g']:z['g'].append(isle(t,y,z['d']))
    if u['a']==1 and s>0 and not u['g']:HATA.append(f'{s} sûre bilgisi yok')
    for c in u['o']:
        if c['n']!=bek:HATA.append(f'{s}:{c["n"]} sıra bozuk, beklenen {bek}')
        bek=c['m']+1;o={'n':c['n'],'m':c['m'],'y':[],'c':[],'t':[],'k':[],'d':[]}
        for a in range(c['n'],c['m']+1):
            if s:q,ml=say(s)[a-1];o['y'].append([q,ml]);o['c'].append(M[f'{s}:{a}'])
            else:o['y']=[];o['c'].append(M[f'0:{a}'])
        if not c['t']:HATA.append(f'{s}:{c["n"]} TERCÜME YOK')
        for t,y in c['t']:
            if t.count('{')!=t.count('}'):HATA.append(y+' süslü parantez')
            o['t'].append(t);kel+=len(t.split())
        ar=sum(len(p[1].split()) for a in o['c'] for p in a);tr=sum(len(t.split()) for t,_ in c['t'])
        if ar>12 and tr<ar*.68:ek[f'{s}:{c["n"]}']=f'{tr}/{ar}'
        for t,y in c['k']:
            if '[[' not in t:HATA.append(y+' DİPNOTSUZ ŞERH')
            o['k'].append(isle(t,y,o['d']));sk+=len(t.split())
        z['o'].append(o)
    if bek!=u['b']+1:HATA.append(f'{s}:{u["a"]} ünite {u["b"]}de bitmeli, {bek-1}de bitti')
    Z.append(z)
os.makedirs('data/medreseler/serh/celaleyn',exist_ok=True)
y=lambda f,v:json.dump(v,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
for i,z in enumerate(Z):y(f'data/medreseler/serh/celaleyn/{i}.json',z)
y('data/medreseler/serh/celaleyn.json',[{'s':z['s'],'a':z['a'],'b':z['b'],'t':(f'{SURE[z["s"]]} {z["a"]}-{z["b"]}: ' if z['s'] else '')+z['t']} for z in Z])
print(len(Z),'ünite',sum(o['m']-o['n']+1 for z in Z for o in z['o']),'âyet',kel,'tercüme kelimesi',sk,'şerh kelimesi',ds,'dipnot','hata',len(HATA))
json.dump(sorted(OK),open(OB,'w',encoding='utf8'),ensure_ascii=False,indent=0)
for h in HATA[:60]:print(' ',h)
if ek:print('KISA TERCÜME?',ek)
