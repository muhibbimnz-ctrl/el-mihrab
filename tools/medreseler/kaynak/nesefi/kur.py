"""Nesefî tercümesini derler (depo kökünden): KAY=<klasör> python3 tools/medreseler/kaynak/nesefi/kur.py
metin/SSS.txt (Arapça; her satır bir parça) + unite/SSS-NNN.txt (tercüme) → data/medreseler/serh/nesefi/<n>.json + serh/nesefi.json
unite biçimi:  # 2:1-5 | konu    · b: sûre bilgisi    · @5 (veya @6-7; @0 sûre başlığı)
 Her düz satır, metindeki sıradaki parçanın tercümesidir; parça sayısı ile satır sayısı eşit değilse derlenmez. {…} âyetin mânâsı · ¦…¦ beyit
 kur.py 3 4 → yalnız o sûreleri denetler, hiçbir dosyaya yazmaz (003-001 gibi ünite adı da olur).
 k: bir önceki parçanın izahı … [[ksf 1/10|sayfadaki ibare]]. el-İklîl (ikl) sayfaları tarayıcıda okunur: iklil.js; onaylananlar dogrulanan.json'a işlenir."""
import json,re,sys,os,glob,importlib.util
D='tools/medreseler/kaynak/nesefi/';C='data/medreseler/serh/nesefi'
os.environ.setdefault('KAY','/home/claude/kay')
s=importlib.util.spec_from_file_location('A','tools/medreseler/kaynak/sasi-ara.py');A=importlib.util.module_from_spec(s);s.loader.exec_module(A)
s=importlib.util.spec_from_file_location('MK',D+'metin-kur.py');MK=importlib.util.module_from_spec(s);s.loader.exec_module(MK)
AD={'ikl':'İlâhâbâdî, el-İklîl','ksf':'Zemahşerî, el-Keşşâf','tib':'Tîbî, Fütûhu’l-gayb','byz':'Beyzâvî, Envârü’t-tenzîl','ebs':'Ebüssuûd, İrşâdü’l-akli’s-selîm','zky':'Zeylaî, Tahrîcü ehâdîsi’l-Keşşâf','nsb':'Zeylaî, Nasbü’r-râye','nsr':'İbnü’l-Cezerî, en-Neşr','hid':'Mergīnânî, el-Hidâye','mbs':'Serahsî, el-Mebsût','itk':'Süyûtî, el-İtkān','krt':'Kurtubî, el-Câmi‘','raz':'Râzî, Mefâtîhu’l-gayb','slb':'Sa‘lebî, el-Keşf ve’l-beyân','bhm':'Ebû Hayyân, el-Bahrü’l-muhît','lis':'İbn Manzûr, Lisânü’l-Arab','bed':'Kâsânî, Bedâi‘','red':'İbn Âbidîn, Reddü’l-muhtâr','fev':'Leknevî, el-Fevâidü’l-behiyye','kzn':'Kâtib Çelebi, Keşfü’z-zunûn','tys':'Ömer en-Nesefî, et-Teysîr','irk':'Irâkī, el-Muğnî','dur':'Süyûtî, ed-Dürrü’l-mensûr','cam':'Süyûtî, Cem‘u’l-cevâmi‘','isb':'İbn Hacer, el-İsâbe','csr':'Cessâs, Ahkâmü’l-Kur’ân','vst':'Vâhidî, el-Vasît','tab':'Taberî, Câmiu’l-beyân','haz':'Hâzin, Lübâbü’t-te’vîl','ruh':'Bursevî, Rûhu’l-beyân','fkd':'İbnü’l-Hümâm, Fethu’l-kadîr','lem':'Dihlevî, Lemaâtü’t-tenkīh'}
DOS={'nsb':'nasb'};TEK={'fev'}
SURE=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',open('medreseler.js',encoding='utf8').read())[1])
SAR=['']+re.search(r'(الفاتحة\|البقرة[^"\']*)',open('index.html',encoding='utf8').read())[1].split('|')
HATA=[];OB=D+'dogrulanan.json';OK=set(json.load(open(OB,encoding='utf8'))) if os.path.exists(OB) else set();IKL=[]
nz=lambda t:re.sub(' +',' ',A.nz(t).replace('ئ','ي').replace('ؤ','و').replace('ء','')).strip();SF={}
def dip(q,yer):
    r,_,ib=q.partition('|');k,p=r.strip().split(' ');a,b=map(int,p.split('/'))
    if k not in AD:HATA.append(f'{yer} KAYNAK? {q}');return '?'
    if q not in OK:
        z=nz(ib)
        if len(z)<8:HATA.append(f'{yer} İBARE KISA {q}')
        elif k=='ikl':IKL.append(q);HATA.append(f'{yer} EL-İKLÎL BEKLİYOR {q}')
        elif not os.path.exists(os.environ['KAY']+'/'+DOS.get(k,k)+'.txt'):HATA.append(f'{yer} KAYNAK DOSYASI YOK {q}')
        else:
            Y=SF.setdefault(k,None) or SF.__setitem__(k,A.yukle(DOS.get(k,k))) or SF[k]
            if (a,b) not in Y:HATA.append(f'{yer} SAYFA YOK {q}')
            elif z not in nz(Y[(a,b)]):HATA.append(f'{yer} İBARE YOK {q} → {[f"{x}/{y}" for x,y in Y if abs(x-a)<2 and abs(y-b)<4 and z in nz(Y[(x,y)])][:5]}')
            else:OK.add(q)
    return f'{AD[k]}, '+(f's. {b}' if k in TEK else f'{a}/{b}')
SY={}
def say(s):
    if s not in SY:
        x=json.load(open(f'data/q/quran-uthmani/{s}.json',encoding='utf-8-sig'))['a'];y={z['n']:z['t'] for z in json.load(open(f'data/q/tr.yazir/{s}.json',encoding='utf-8-sig'))['a']}
        SY[s]={z['n']:(z['t'].lstrip('\ufeff') if z['n']>1 or s in(1,9) else ' '.join(z['t'].lstrip('\ufeff').split(' ')[4:]) or z['t'],y[z['n']]) for z in x}
    return SY[s]
def metin(s):
    M={};c=None
    for l in (l for f in sorted(glob.glob(f'{D}metin/{s:03d}*.txt')) if 'fark' not in f for l in open(f,encoding='utf8')):
        l=l.strip()
        if not l:continue
        m=re.match(r'@(\d+):(\d+)(?:-(\d+))?$',l)
        if m:c=M.setdefault(int(m[2]),{'m':int(m[3] or m[2]),'p':[]});continue
        c['p'].append(l)
    return M
def lafiz(s,n,m,L,yer):
    """{…} içindeki âyet lafzını mushaf hattına çevirir; mushafta bulunmayan lafız haber verilir"""
    if not s or not n:return [[('m',l)] for l in L]
    W=MK.kelimeler(s,n,m);i=0;R=[]
    for l in L:
        P=[]
        for j,x in enumerate(re.split(r'\{(.*?)\}',l)):
            x=x.strip()
            if not x:continue
            if j%2==0:P.append(['m',x]);continue
            if x=='آمين':P.append(['k',x]);continue
            K0=[MK.isk(z) for z in x.replace('*',' ').split() if MK.isk(z) or re.search('[\u0621-\u064a]',z)];K1=[w for w in K0 if w];p=-1
            for K,b,n_ in((K0,i,200),(K1,i,200),(K0,0,999),(K1,0,999)):
                p=MK.bul(W,b,K,n_) if K else -1
                if p>=0:break
            if p<0:HATA.append(f'{yer} LAFIZ MUSHAFTA YOK {x}');P.append(['k',x]);continue
            i=p+len(K);P.append(['k',' '.join(w[1] for w in W[p:i])])
        R.append(P)
    return R
def tr_(t):
    t=re.sub(r'(?<=\w)\'(?=\w)','’',t);t=re.sub(r'(^|[\s(¦{—])\'',r'\1‘',t).replace("'",'’');return re.sub(r'(^|[\s(¦{—‘])"',r'\1“',t).replace('"','”')
def oku(f):
    U=None;c=None
    for no,l in enumerate(open(f,encoding='utf8'),1):
        l=l.strip()
        if not l:continue
        y=f'{os.path.basename(f)}:{no}'
        l=re.sub(r'\[\[.*?\]\]|[^\[]+|\[',lambda m:m[0] if m[0][:2]=='[[' else tr_(m[0]),l) if l[0] not in '#@' else (tr_(l) if l[0]=='#' else l)
        if l[0]=='#':
            m=re.match(r'# (\d+):(\d+)-(\d+) \| (.+)$',l);assert m,y;U={'s':int(m[1]),'a':int(m[2]),'b':int(m[3]),'t':m[4],'g':[],'o':[]};continue
        if l[:3]=='b: ':U['g'].append((l[3:],y));continue
        m=re.match(r'@(\d+)(?:-(\d+))?$',l)
        if m:c={'n':int(m[1]),'m':int(m[2] or m[1]),'f':[],'y':y};U['o'].append(c);continue
        if l[:3]=='k: ':
            if not c['f']:HATA.append(y+' izahtan önce tercüme yok');continue
            c['f'][-1][1].append((l[3:],y))
        else:c['f'].append(((l,y),[]))
    return U
SEC=[x if '-' in x else f'{int(x):03d}-' for x in sys.argv[1:]]
U=[oku(f) for f in sorted(glob.glob(D+'unite/*.txt')) if not SEC or any(os.path.basename(f).startswith(x) for x in SEC)];Z=[];kel=izk=ds=ark=0;kisa=[];son={}
for u in U:
    s=u['s'];M=metin(s);n=[0]
    def isle(t,y,L):
        def f(m):
            global ds
            ds+=1;n[0]+=1;L.append([n[0],dip(m[1],y)]);return f'[^{n[0]}]'
        t=re.sub(r' ?\[\[(.+?)\]\]',f,t)
        if '[[' in t or ']]' in t:HATA.append(y+' dipnot biçimi')
        return t
    z={'s':s,'a':max(u['a'],1),'b':u['b'],'t':u['t'],'g':[],'d':[],'o':[]};bek=u['a']
    if s and u['a']<=1:z['h']='';z['ad']=SAR[s]
    for t,y in u['g']:z['g'].append(isle(t,y,z['d']))
    for c in u['o']:
        if c['n']!=bek:HATA.append(f'{s}:{c["n"]} sıra bozuk, beklenen {bek}')
        bek=c['m']+1;m=M.get(c['n'])
        if not m or m['m']!=c['m']:HATA.append(f'{s}:{c["n"]} metin öbeği uyuşmuyor {m and m["m"]}');continue
        if len(m['p'])!=len(c['f']):HATA.append(f'{s}:{c["n"]} PARÇA SAYISI metin {len(m["p"])} tercüme {len(c["f"])}')
        o={'n':c['n'],'m':c['m'],'y':[list(say(s)[a]) for a in range(c['n'],c['m']+1)] if s and c['n'] else [],'c':lafiz(s,c['n'],c['m'],m['p'],c['y']),'f':[]}
        for i,((t,y),K) in enumerate(c['f']):
            if t.count('{')!=t.count('}') or t.count('¦')%2:HATA.append(y+' parantez')
            d=[];o['f'].append({'t':t,'k':[isle(x,yy,d) for x,yy in K],'d':d})
            for x,yy in K:
                if '[[' not in x:HATA.append(yy+' DİPNOTSUZ İZAH')
                izk+=len(x.split())
            tr=len(t.split());kel+=tr
            if i<len(m['p']):
                ar=len(m['p'][i].split());ark+=ar
                if tr<ar*.8 and ar>10:kisa.append(f'{y} {tr}/{ar}')
                if ('{' in m['p'][i])!=('{' in t):HATA.append(y+' lafız işareti bir yanda var')
        z['o'].append(o)
    if bek!=u['b']+1:HATA.append(f'{s}:{u["a"]} ünite {u["b"]}de bitmeli, {bek-1}de bitti')
    Z.append(z)
def rapor():
    print(len(Z),'ünite',sum(o['m']-o['n']+1 for z in Z for o in z['o'] if z['s'] and o['n']),'âyet',ark,'Arapça',kel,'tercüme',izk,'izah kelimesi',ds,'dipnot · hata',len(HATA))
    for h in HATA:print(' ',h)
    if kisa:print('KISA TERCÜME?',*kisa,sep='\n  ')
    sys.exit(1 if HATA else 0)
if SEC:rapor()
mk=D+'mukaddime.txt'
if Z and os.path.exists(mk):Z[0]['mk']=[tr_(l.strip()) for l in open(mk,encoding='utf8') if l.strip()]
os.makedirs(C,exist_ok=True);yz=lambda f,v:json.dump(v,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
for f in glob.glob(C+'/*.json'):os.remove(f)
for i,z in enumerate(Z):yz(f'{C}/{i}.json',z)
yz(C+'.json',[{'s':z['s'],'a':z['a'],'b':z['b'],'t':(f'{SURE[z["s"]]} {z["a"]}'+(f'-{z["b"]}' if z['b']>z['a'] else '')+': ' if z['s'] else '')+z['t']} for z in Z])
json.dump(sorted(OK),open(OB,'w',encoding='utf8'),ensure_ascii=False,indent=0)
json.dump([[q,nz(q.partition('|')[2])] for q in IKL],open('/tmp/iklil-bekleyen.json','w',encoding='utf8'),ensure_ascii=False)
rapor()
