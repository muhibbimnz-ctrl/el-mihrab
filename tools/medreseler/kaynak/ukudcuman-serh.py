"""Ukūdü’l-cümân için serh.py'nin kopyası: python3 tools/medreseler/kaynak/ukudcuman-serh.py [--fark]
Geniş şerhli metin: serh/<kitap>N.txt → data/medreseler/serh/<kitap>.json ve (harekeli) data/medreseler/metin/<kitap>.json
Kullanım (depo kökünden):  python3 tools/medreseler/serh.py tuhfe
Biçim: ## Arapça | Türkçe · g: bölüm girişi · b: صدر | عجز (yeni öbek; art arda b: aynı öbek) · t: tercüme · w: kelime = mânâ; …
 k: şerh paragrafı · kd: kaide/istisna · dk: dikkat · or: sûre:âyet | kelimeler | izah (Kur'an'dan doğrulanır, mushaf yazısı alınır)
 p: harekeli nesir paragrafı (b: yerine) · hd: kitap | hadis parçası (Arapça) | tercüme ve izah (data/hadis/ara/<kitap>.json'da aranır)
 bs: öbek başlığı (Türkçe; ardından p: t: k: …)
 sr: alt başlık → metinsiz şerh öbeği (konu ünitesi: önce bütün p:/t: çiftleri, sonra sr: öbekleri; w: k: hd: ky: … sr: altındadır)
 oz: bölüm özeti maddesi · al: açık uçlu temrin | cevap
 ky: eser, sayfa | ondan ne alındı (isteğe bağlı; “Kaynak” kutusunda gösterilir). k/kd/dk içinde [^1] yazılırsa kutu “Dipnotlar” olur, ky: satırları sırayla numaralanır (öbekteki en küçük [^n]’den başlar; sayı ünite boyunca sürebilir)
 mh: el-Mihrâb'ın kendi kısa izahı (dipnotsuz; hüküm vermez, yalnız anlatır) · ms: misal (fıkıhta vak‘a, nahivde misal cümle) · mk:/mt: kitabın mukaddimesi (## satırından önce; “mk: # başlık”, mt: tablo adı + | satırlar)
 ar: Arapça karşılığı (isteğe bağlı, tek satır)
 ck: tip | kök | mazi,muz,lam… | tablo başlığı → çekim tablosunu tools/medreseler/cekim.py üretir (elle çekim yazılmaz)
 tb: başlık + "| a | b |" satırları · s: soru | doğru | yanlış… || izah"""
import re,json,sys,glob,os
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
k='ukudcuman';MK=[];B=[];c=o=tb=None;H=0
KK={};X=0
def isk(s):
    s=re.sub('[\u0610-\u061a\u064b-\u0655\u0657-\u066f\u0670\u06d6-\u06ed\u0640\u0656]','',s);return re.sub('[اأإآٱءى\u06cc\u0649]',lambda m:'ي' if m[0] in 'ى\u06cc' else '',s).replace('ؤ','و').replace('ئ','ي').replace(' ','')
def ayet(r,q):
    s,a=map(int,r.split(':'));KK.setdefault(s,json.load(open(f'data/kk/{s}.json',encoding='utf8'))['a']);W=[w[0] for w in KK[s][a-1]['w']];h=isk(q)
    for i in range(len(W)):
        for j in range(i+1,min(len(W),i+16)+1):
            if isk(''.join(W[i:j]))==h and j-i==len(q.split()):return ' '.join(W[i:j])
    g=lambda x:re.sub('[وي]','',isk(x))   # mushaf imlâsı (ٱلصَّلَوٰة, ٱلرِّبَوٰا۟, خَٰسِـِٔين): uzatma harfleri de atılarak
    for i in range(len(W)):
        for j in range(i+1,min(len(W),i+16)+1):
            if len(g(q))>1 and g(''.join(W[i:j]))==g(q) and j-i==len(q.split()):return ' '.join(W[i:j])
    for i in range(len(W)):
        for j in range(i+1,min(len(W),i+16)+1):
            if isk(''.join(W[i:j]))==h:return ' '.join(W[i:j])
    print('BULUNAMADI',r,q,'|',' '.join(W)[:300]);global X;X+=1;return q
HA={};HD=0
def hduz(t):t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ة','ه').replace('ؤ','و').replace('ئ','ي');return ' '.join(re.findall('[\u0621-\u064a]+',t))
def hadis(kt,q,yer):
    global X
    if kt not in HA:HA[kt]=[(x[0][-1] if isinstance(x[0],list) else x[0],' '+hduz(x[1])+' ') for x in json.load(open(f'data/hadis/ara/{kt}.json',encoding='utf8'))]
    n=next((a for a,t in HA[kt] if ' '+hduz(q)+' ' in t),None)
    if n is None:print('HADİS YOK',yer,kt,q);X+=1
    return n
for f in sorted(glob.glob(f'tools/medreseler/serh/{k}[{os.environ.get("SERH_N","0-9")}].txt')):
    for no,l in enumerate(open(f,encoding='utf8'),1):
        l=l.strip()
        if not l or (l[0]=='#' and l[:2]!='##'):continue
        if l[:4]=='mk: ':MK.append(l[4:].strip());continue   # kitabın kendi mukaddimesi (ilk ünitede ve PDF'te); 'mk: # başlık'
        if l[:4]=='mt: ':tb={'b':l[4:].strip(),'t':[]};MK.append(tb);continue   # mukaddimede tablo
        if l[:2]=='##':a,t=[x.strip() for x in l[2:].split('|')];c={'a':a,'t':t,'g':[],'o':[],'s':[],'oz':[],'al':[]};B.append(c);o=None;continue
        if l[0]=='|':tb['t'].append([x.strip() for x in l.strip('|').split('|')]);continue
        if l[:4]=='sr: ':o={'sh':l[4:].strip()};c['o'].append(o);continue
        m=re.match(r'(g|lg|sn|sm|st|bs|b|p|t|w|kd|k|dk|ms|mh|or|hd|oz|al|tb|s|l|ar|ck|ky): *(.*)',l);assert m,f'{f}:{no}';t,v=m[1],m[2]
        if t=='g':c['g'].append(v)
        elif t=='bs':o={'h':['',v],'p':[]};c['o'].append(o)   # öbek başlığı (metnin üstünde), ardından p:
        elif t=='b':
            if o is None or 't' in o:o={'b':[]};c['o'].append(o)
            p=[x.strip() for x in v.split('|')];assert len(p)==3,f'{f}:{no}';o.setdefault('b',[]).append(p)   # üçüncü alan: beyit numarası
        elif t=='p':
            if o is None or 't' in o or 'sh' in o:o={'p':[]};c['o'].append(o)
            o['p'].append(v)
        elif t=='l':
            p=[x.strip() for x in v.split('|')];assert len(p)==2,f'{f}:{no}';o.setdefault('l',[]).append(p)
        elif t in('lg','sn'):   # 5. bâb: lugat cetveli; âyet mushaf yazısıyla alınır
            p=[x.strip() for x in v.split('|')];assert len(p)==(5 if t=='lg' else 3),f'{f}:{no}'
            if t=='lg':p[1]=ayet(p[0],p[1]);H+=1
            if o is None:o={};c['o'].append(o)
            if t=='sn':p.append(str(len(o.get('lg',[]))))   # cetveldeki yeri: kaçıncı kelimeden sonra
            o.setdefault(t,[]).append(p)
        elif t in('sm','st'):o.setdefault('su',[]).append(v)   # nâzımın şerhi: Arapça, tercüme, Arapça, tercüme …
        elif t=='ar':o['ar']=v
        elif t=='ck':
            import cekim;p=[x.strip() for x in v.split('|')];assert len(p)==4,f'{f}:{no}';tb={'b':p[3],'t':cekim.tablo(*p[:3]),'ck':1};o.setdefault('tb',[]).append(tb)
        elif t=='oz':c['oz'].append(v)
        elif t=='al':p=[x.strip() for x in v.split('|')];assert len(p)==2,f'{f}:{no}';c['al'].append(p)
        elif t=='ky':p=[x.strip() for x in v.split('|')];assert len(p)==2,f'{f}:{no}';o.setdefault('ky',[]).append(p)
        elif t=='hd':
            p=[x.strip() for x in v.split('|')];assert len(p)==3,f'{f}:{no}';o.setdefault('hd',[]).append([p[0],hadis(p[0],p[1],f'{f}:{no}'),p[1],p[2]]);HD+=1
        elif t=='w':o['w']=[[y.strip() for y in x.split(' = ')] for x in re.split(r'; (?=[\u0621-\u064a\u066e-\u06d5])',v)];assert all(len(x)==2 for x in o['w']),f'{f}:{no}'
        elif t=='t':o['t']=o['t']+'\n'+v if 't' in o else v   # art arda t: aynı tercümenin yeni satırı
        elif t=='or':
            p=[x.strip() for x in v.split('|')];assert len(p)==3,f'{f}:{no}';o.setdefault('or',[]).append([p[0],ayet(p[0],p[1]),p[2]]);H+=1
        elif t=='tb':tb={'b':v,'t':[]};o.setdefault('tb',[]).append(tb)
        elif t=='s':q,_,z=v.partition('||');q=[x.strip() for x in q.split('|')];assert len(q)==5,f'{f}:{no}';c['s'].append(q+[z.strip()])
        else:o.setdefault(t,[]).append(v)
if MK:B[0]['mk']=MK
if X:raise SystemExit(f'{X} misal bulunamadı')
for b in B:
    for x in b['o']:
        assert x.get('su') or ((x.get('k') or x.get('kd') or x.get('w')) if 'sh' in x else (x.get('t') or x.get('lg') or x.get('sn')) and (x.get('k') or any('sh' in q for q in b['o']))),x
        x.setdefault('k',[]) if 'sh' in x and 'w' not in x else 0
        dn={int(q) for u in('t','lg','sn','su','k','mh','ms','kd','dk') for y in ([x.get('t','')] if u=='t' else [z for r in x.get(u,[]) for z in r] if u in('lg','sn') else x.get(u,[])) for q in re.findall(r'\[\^(\d+)\]',y)}|{int(q) for z in x.get('tb',[]) for r in z['t'] for y in r for q in re.findall(r'\[\^(\d+)\]',y)}
        assert not dn or dn==set(range(min(dn),min(dn)+len(x.get('ky',[])))),('dipnot numarası ky: sayısıyla uyuşmuyor',sorted(dn),len(x.get('ky',[])),str(x.get('sh') or x.get('t') or x.get('h'))[:60])
        assert '¶' not in x.get('t','') or len(x['p'])==x['t'].count('¶')+1,('p: sayısı ¶ ile uyuşmuyor',x.get('t','')[:60])
        assert not x.get('l') or len(x['l'])==len(x.get('b',[])),('l: sayısı b: ile eşit değil',x.get('t','')[:60])
        for t in x.get('tb',[]):assert len({len(r) for r in t['t']})==1,t['b']
def dengele(x):   # Telhîs parantezi iki öbeğe bölünmüşse her parçada tamamlanır; yoksa kenardaki söz renksiz kalır
    x=re.sub(r'(\([^()]*:) \{\(',r'\1) {(',x);d=e=0
    for c in x:
        d+=(c=='(')-(c==')')
        if d<0:e+=1;d=0
    assert e<2 and d<2,x[:60]
    return '('*e+x+')'*d
if k in('meani','ihtiyar'):
    for b in B:
        for x in b['o']:
            if x.get('p'):x['p']=[dengele(q) for q in x['p']]
y=lambda f,v:json.dump(v,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
TEK='SERH_N' in os.environ   # tek dosya denetimi: çıktı yazılmaz
if TEK:y=lambda f,v:None
CK=os.environ.get('CIKTI','data/medreseler')   # deneme çıktısı depoya yazılmaz
for q in('serh','metin'):os.makedirs(f'{CK}/{q}',exist_ok=True)
def lugat(q):   # cetvel, metindeki sırasıyla
    R=[z[1] for z in q.get('sn',[]) if z[3]=='0']
    for i,z in enumerate(q.get('lg',[]),1):R+=[z[1]+' '+z[2]]+[y[1] for y in q.get('sn',[]) if y[3]==str(i)]
    return R
y(f'{CK}/serh/{k}.json',B);y(f'{CK}/metin/{k}.json',[[b['a'],['~'+'~'.join(x[:2]) for q in b['o'] for x in q.get('b',[])]+[x for q in b['o'] for x in q.get('p',[])+lugat(q)]] for b in B])
print(len(B),'bölüm',sum(len(q.get('b',[])+q.get('p',[])) for b in B for q in b['o']),'beyit/paragraf',sum(len(b['o']) for b in B),'şerh öbeği',H,'âyet,',HD,'hadis doğrulandı',sum(len(b['s']) for b in B),'soru')
print(sum(len(b['al']) for b in B),'temrin',sum(len(b['oz']) for b in B),'özet maddesi',sum(len(' '.join(sum((q.get(t,[]) for q in b['o'] for t in('su','k','mh','ms','kd','dk')),[])+b['g']).split()) for b in B),'şerh kelimesi')
import subprocess,difflib
# karşılaştırma kaynağı: önce tools/medreseler/kaynak/<kitap>.txt (# ile başlayan satır açıklama, ~a~b beyit), yoksa ilk eklenen harekesiz metin
KY=f'tools/medreseler/kaynak/{k}.txt';E=None
if os.path.exists(KY):   # yalnız yazılmış üniteler karşılaştırılır
    VAR={int(os.path.basename(f)[:-4]) for f in glob.glob(f'tools/medreseler/kaynak/{k}-unite/[0-9]*.txt')};E=[['',[re.sub(r'(?m)^\d+ \|','',q.split('\n',1)[1]).replace('|',' ').replace('\n',' ') for q in re.split(r'(?m)^# (?=\d+\. )',open(KY,encoding='utf8').read())[1:] if int(re.match(r'\d+',q)[0]) in VAR]]]
else:
    try:E=json.loads(subprocess.run(['git','show',f'c9a436d:data/medreseler/metin/{k}.json'],capture_output=True,check=True).stdout)
    except Exception:pass
def fduz(t):   # Kürtçe harfleri de koruyan sadeleştirme
    t=re.sub('[\u064b-\u065f]','',t);t=re.sub('[\u06e6\u06e7](?=[\u0621-\u064a])','ي',t);t=re.sub('\u06e5(?=[\u0621-\u064a])','و',t).replace('داوود','داود');t=re.sub('ى\u0670(?=[\u0621-\u064a])','',t);t=re.sub('[\u06d6-\u06ed]','',t)   # mushaf imlâsı: تُقَىٰةً, رَبَّٰنِيِّـۧنَ, تَلْوُۥٓا۟, بِٱلْجَنۢبِ
    t=re.sub('[\u0610-\u061a\u064b-\u065f\u0670\u0640\u200c\u200d]','',t);t=re.sub('[أإآٱ]','ا',t).replace('ى','ي').replace('ی','ي').replace('ک','ك').replace('ة','ه');return ' '.join(re.findall('[\u0621-\u064a\u066e-\u06d3\u06d5]+',re.sub('ا','',t)))   # elif sayılmaz: âyet mushaf yazısıyladır (kaynakla harf harf denetim ukudcuman-kur.py'dedir)
if '--fark' in sys.argv:
    if not E:print('KAYNAK YOK:',KY)
    else:
        u=lambda L:[re.sub('[ءئؤ]','',re.sub('(?<=[لزكج])وه$','ه',re.sub('^لربو$','لرب',w))) for w in fduz(' '.join(x.replace('~',' ') for x in L)).split()]   # mushaf imlâsı: ٱلصَّلَوٰة, ٱلرِّبَوٰا۟, hemze kürsüsü
        P,Q=u([x for b in E for x in b[1]]),u([x for b in B for q in b['o'] for x in ['  '.join(z[:2]) for z in q.get('b',[])]+q.get('p',[])+lugat(q)]);n=0
        for o_,i,j,a,c_ in difflib.SequenceMatcher(None,P,Q,autojunk=False).get_opcodes():
            if o_!='equal':n+=1;print('  kaynak:',' '.join(P[i:j]),'→ sende:',' '.join(Q[a:c_]),'|',' '.join(Q[max(0,a-3):c_+3]))
        print('fark:',n,'· kaynak',len(P),'kelime, sende',len(Q))
