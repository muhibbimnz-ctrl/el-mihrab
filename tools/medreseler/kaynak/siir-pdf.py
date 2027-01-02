"""siir ve makamat için telhis-pdf.py kopyası; o da siraci-pdf.py kopyası: izah, misal ve mesele cetvelleri yazıldığı sırayla (o.dz) basılır, temrinler ve cevapları da vardır. CIKTI=<klasör> ile deneme çıktısı depoya yazılmaz.
Geniş şerhli kitabın indirilebilir PDF'i: data/medreseler/serh/<k>.json → data/medreseler/pdf/<k>.pdf
Kullanım: python3 tools/medreseler/hallaf-pdf.py <k> "<ad>" "<Arapça ad>" "<müellif>"   (Chromium/Playwright ve /tmp/amiri içinde Amiri woff2 gerekir: npm @fontsource/amiri)
Tek kitap (birlestir.py çıktısı) ise şerhin bütün parçaları, çalışma etkinlikleri ve cevapları da basılır."""
import json,sys,re,html,os,base64,glob
from playwright.sync_api import sync_playwright
k,ad,ar,mu=sys.argv[1:5];CK=os.environ.get('CIKTI','data/medreseler');Z=json.load(open(f'{CK}/serh/{k}.json',encoding='utf8'));e=html.escape
NO=list(range(1,len(Z)+1))   # son ünite (genel deneme) kaynak dosyası olmayan ünitedir
CILT=int(sys.argv[5]) if len(sys.argv)>5 else 0;U0=0   # cilt cilt PDF (ihtiyar): beşinci değişken cilt no; ünite numarası kitap boyunca sürer
if CILT:
    cs=f'tools/medreseler/kaynak/{k}-unite/ciltler.txt'   # tek klasörlü kitap (minhactalib): her cildin ünite sayısı burada
    SY=[int(x) for x in open(cs).read().split()][:CILT] if os.path.exists(cs) else [len(glob.glob(f'tools/medreseler/kaynak/{k}-unite/{c}/[0-9]*.txt')) for c in range(1,CILT+1)];U0=sum(SY[:-1]);MK0=Z[0].get('mk');Z=Z[U0:U0+SY[-1]];Z[0]['mk']=MK0
ET=[[x for x in u if x] for i in range(99) if os.path.exists(f'{CK}/serh/{k}-et-{i}.json') for u in json.load(open(f'{CK}/serh/{k}-et-{i}.json',encoding='utf8'))]
js=open('medreseler.js',encoding='utf8').read()
SURE=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',js)[1]);HD=dict(re.findall(r"(\w+):'([^']*)'",re.search(r'const HDA=\{(.*?)\}',js)[1]))
MUK=json.loads(re.search(r'const MUKADDIME=(\[.*?\]);\n',js)[1])
RZ=True;RM=dict((a,(b,c)) for a,b,c in re.findall(r"(\w+):\['([^']*)','([^']*)'\]",re.search(r'RMZ=\{(.*?)\}',js)[1]))
ad_=lambda c,b:f'<bdi class="ar rz">{RM[c][0]}</bdi>' if RZ else b
KT=('siraci','telhis','sakaid','siir','makamat');SIK=k in KT   # sıkı dizgi: metin ile tercümesi aynı sayfada
IKR=True   # iki renk: ( ) Cüveynî, dışı Mahallî; tercümede {…} Cüveynî
byt=lambda h:re.sub(r'\{([^{}~]+) ~ ([^{}~]+)\}',r'<span class="byt"><span>\1</span><span>\2</span></span>',h)
def mis(m):   # “… / …”: beytin tercümesi, iki mısra hâlinde ortalanır
    L=m[1].split('\n');return ''.join('<span class="byt trc"><span>'+('' if i else '“')+x.replace(' / ','</span><span>')+('' if i<len(L)-1 else '”'+m[2])+'</span></span>' for i,x in enumerate(L))
def tnb(h):
    if not IKR:return h
    h=re.sub(r'\s*“([^“”]* / [^“”]*)”((?:<sup>.*?</sup>|[.,;:!?])*)\s*',mis,h);return re.sub(r'\{([^{}]*)\}',r'<b class="nb">\1</b>',h)
    if k in('cem','siraci'):return re.sub(r'\{([^{}]*)\}',r'<b class="nb">\1</b>',h)
    h='<br>'.join('<span class="byt"><span>'+x.replace(' / ','</span><span>')+'</span></span>' if ' / ' in x else x for x in h.split('\n'));return re.sub(r'\{([^{}]*)\}',r'<b class="nb">\1</b>',h).replace('<br><span class="byt">','<span class="byt">').replace('</span></span><br>','</span></span>')
def yz(t):
    t=re.sub(r'\[\^(\d+)\]',r'<sup>\1</sup>',re.sub(r'(\[\^\d+\]) ?(?=\[\^)',r'\1<sup>,</sup>',re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',e(t,False))));return re.sub('﴿[^﴾<]*﴾|[\u0621-\u064a\u066e-\u06d5][\u0600-\u06ff ]*[\u0621-\u06ff]|[\u0621-\u064a\u066e-\u06d5]',lambda m:f'<bdi class="ar{" ayt"*(m[0][0]=="﴿")}">{m[0]}</bdi>',t) if '{' not in t else byt(re.sub('﴿[^﴾<]*﴾|[\u0621-\u064a\u066e-\u06d5][\u0600-\u06ff ]*[\u0621-\u06ff]|[\u0621-\u064a\u066e-\u06d5]',lambda m:f'<bdi class="ar{" ayt"*(m[0][0]=="﴿")}">{m[0]}</bdi>',t))
AR=re.compile('[ء-ي]');LT=re.compile('[A-Za-zçğıöşüâîûÇĞİÖŞÜ]')
def hc(c):
    c=str(c);return f'<span class="ar ha">{e(c,False)}</span>' if AR.search(c) and not LT.search(c) else yz(c)
def tab(T,c=''):return f'<table class="{c}">'+''.join('<tr>'+''.join(f'<{"td" if j else "th"}>{hc(x)}</{"td" if j else "th"}>' for x in r)+'</tr>' for j,r in enumerate(T))+'</table>'
kut=lambda b,L:f'<div class="q"><b class="h">{b}</b>'+''.join(f'<p>{yz(x)}</p>' for x in L)+'</div>' if L else ''
ilk=lambda c:str(c).split('|')[0]
BO='<span class="bo"></span>'
SRH=(('kd','Kaide'),('sb','Sebebi'),('mi','Adım adım misal'),('is','İstisna ve ihtilaf'),('ht','Sık yapılan hata'),('ns','İ‘râb yaparken nasıl söylenir?'))
def tekek(o):
    h=[kut(b,o.get(t,[])) for t,b in SRH]
    for C in o.get('ir',[]):
        n=any(len(x)>5 and x[5] for x in C['k']);h.append(f'<div class="q"><b class="h">Tam i‘râb</b><p class="ar irc">{e(C["c"],False)}</p>'+(f'<p class="irm">{yz(" · ".join(x for x in (C.get("qa"),C.get("m")) if x))}</p>' if C.get('qa') or C.get('m') else '')+tab([['Kelime','Görevi','İ‘râbı','Alâmeti','Âmili']+(['Not'] if n else [])]+[[(x[j] if j<len(x) and x[j] else '—') for j in range(6 if n else 5)] for x in C['k']])+'</div>')
    if o.get('th'):h.append('<div class="q"><b class="h">Kelime tahlilleri</b>'+tab([['Kelime','Aslî harfler','Zâid harfler','Bâb','Kısım','Not']]+[[x[0],x[1] or '—',x[2] or 'yok',x[3] or '—',x[4] or '—',(x[5] if len(x)>5 else '') or ''] for x in o['th']])+'</div>')
    return ''.join(h)
def irb(C):   # cümle, yeri ve mânâsı, kelime kelime i‘râbı; not kendi satırında
    return f'<div class="irb"><div class="irb0"><p class="ar irc">{e(C["c"],False)}</p>'+(f'<p class="irm">{yz(" · ".join(x for x in (C.get("qa"),C.get("m")) if x))}</p>' if C.get('qa') or C.get('m') else '')+'</div><table><tr><th>Kelime</th><th>Görevi</th><th>İ‘râbı</th><th>Alâmeti</th><th>Âmili</th></tr>'+''.join('<tr>'+f'<td class="ar">{e(x[0],False)}</td>'+''.join(f'<td>{yz(x[j]) if len(x)>j and x[j] else "—"}</td>' for j in range(1,5))+'</tr>'+(f'<tr class="irn"><td colspan="5">{yz(x[5])}</td></tr>' if len(x)>5 and x[5] else '') for x in C['k'])+'</table></div>'
def bilgi(x):return ''.join(f'<p>{yz(y)}</p>' for y in x.get('p',[]))+(tab(x['tablo']) if x.get('tablo') else '')+kut('Kaide',x.get('kaide',[]))+kut('İstisna',x.get('istisna',[]))
def orn(x):return f'<div class="q"><b class="h">{yz(x["baslik"])}</b>'+''.join(f'<div class="m"><span class="ar">{y[0]}</span><small>{yz(y[1])}{" · "+yz(y[2]) if len(y)>2 and y[2] else ""}</small></div>' for y in x['fiiller'])+'</div>'
def etk(E,no):
    """etkinlik → (basılacak hâli, cevabı)"""
    t=E['tip'];M=E.get('maddeler',[]);b=f'<h4>{no}. {yz(E.get("baslik",""))}</h4>'+(f'<p class="not">{yz(E["yon"])}</p>' if E.get('yon') else '')+(f'<p class="not">{yz(E["alt"])}</p>' if E.get('alt') else '');bs=lambda T:tab([[BOS if str(c)[:1]=='?' else c for c in r] for r in T]).replace(e(BOS),BO)
    liste=lambda L,c='':f'<ol class="{c}">'+''.join(f'<li>{x}</li>' for x in L)+'</ol>'
    if t in('tablo','cekim','ilal'):
        T=E['satirlar'] if t!='ilal' else [['Önceki hâl','Ne oldu?','Sonraki hâl']]+E['adimlar'];return b+bs(T),' · '.join(hc(ilk(c[1:])) for r in T for c in map(str,r) if c[:1]=='?')
    if t=='bosluk':return b+liste([(e(m['s'],False) if E.get('ar') else yz(m['s'])).replace('___',BO) for m in M],'arl ar' if E.get('ar') else ''),' · '.join(f'{i+1}) {hc(ilk(m["c"]))}' for i,m in enumerate(M))
    if t=='sec':return b+liste([yz(m['s'])+'<br>'+''.join(f'<span class="sk"><b>{"ABCDEFGH"[q]})</b> {yz(y)}</span>' for q,y in enumerate(m['k'])) for m in M]),', '.join(f'{i+1}-{"ABCDEFGH"[m["d"]]}' for i,m in enumerate(M))
    if t=='eslestir':
        R=sorted({c[1] for c in E['ciftler']});return b+'<p><b>Karşılıklar:</b> '+' · '.join(hc(x) for x in R)+'</p>'+tab([['','Karşılığı']]+[[c[0],BOS] for c in E['ciftler']]).replace(e(BOS),BO),' · '.join(f'{hc(c[0])} = {hc(c[1])}' for c in E['ciftler'])
    if t=='tahlil':
        A=[re.sub(r' *\(.*?\)','',a[0]) for a in M[0]['alan']];tek=all([re.sub(r' *\(.*?\)','',a[0]) for a in m['alan']]==A for m in M)
        if not tek:A=['Tahlili']
        return b+tab([['Kelime']+A]+[[m['k']]+[BOS]*len(A) for m in M]).replace(e(BOS),BO),' · '.join(f'{hc(m["k"])}: '+', '.join(yz(a[1][a[2]]) for a in m['alan']) for m in M)
    if t=='acik':return b+liste([yz(m['s'])+'<br>'+BO*3 for m in M]),'<br>'.join(f'{i+1}) {yz(m["c"])}' for i,m in enumerate(M))
    raise SystemExit('basılamayan etkinlik: '+t)
def par(m):   # parantez içindeki beytin iki yanında tek kalan parantez basılmaz
    return '<b class="nb">'+' '.join(p if p[0]=='{' else f'({p.strip()})' for p in re.split(r'(\{[^{}]* ~ [^{}]*\})',m[1]) if p.strip())+'</b>'
nb=lambda x:re.sub(r'\(([^()]*)\)',par,x) if k in('nuhbe','cem','sakaid') else x   # Nüzhe: parantez içi Nuhbe metnidir
def metin(L):   # uzun metin cümle öbeklerine ayrılır, öbek sayfa sonunda bölünmez; kısa metnin kutusu bütün kalır
    T=[]
    for x in L:
        if len(x)<700 or k in('nuhbe','sasi','cem')+KT:T.append(byt(nb(x)));continue
        c=''
        for y in re.split(r'(?<=[.؟!:؛،»]) ',x):
            if c and len(c)>220 and c[-1] in '.؟!:؛»' or len(c)>430:T.append(c);c=''
            c+=(' ' if c else '')+y
        if len(c)<130 and T:T[-1]+=' '+c
        else:T.append(c)
    return ''.join(f'<p class="ns ar">{x}</p>' for x in T)
kisa=lambda o:sum(map(len,o.get('p',[])))<(520 if RZ else 900) and not o.get('b')
UN=lambda i:'' if k=='erbain' else f'{NO[i]}. '   # Kırk Hadis: numara ünite adında (1. hadis …)
BOS='@@BOS@@'
KS=lambda L,n:(' kisa' if sum(map(len,L))<n else ' uz') if k=='sasi' else ''
ETI=lambda c,b:f'<b class="etik e-{c}">{ad_(c,b)}</b>'   # her parçanın adı yazılır; renk bundan sonra basılan PDF'lerdedir
SV={t for z in Z for o in z['o'] for q in o.values() if isinstance(q,list) for t in q if isinstance(t,str)};ST=[t['t'] for z in Z for o in z['o'] for t in o.get('tb',[])]
EK="""sup{font-size:.62em;line-height:0;vertical-align:baseline;position:relative;top:-.42em;color:#87611c;font-family:Sa}.bm,.bt2{box-decoration-break:clone;-webkit-box-decoration-break:clone}.kisa{break-inside:avoid}.bm .etik,.bt2 .etik{break-after:avoid}.ns{break-inside:auto;orphans:3;widows:3;margin:0 0 4pt}.uz .tc{break-inside:auto;orphans:3;widows:3}h3.bas{color:#0f4a35;text-align:left;font-size:13pt;margin:0 0 6pt}.o:has(>h3.bas){border-top:1pt solid #c39a4e}.q{break-inside:auto}.q.kisa{break-inside:avoid}""" if k=='sasi' else ''   # yeni düzen; eski PDF'lere dokunmaz
if RZ:EK+='''.ns{break-inside:auto;orphans:3;widows:3}h2:has(bdi.ar){padding-top:9pt}h2 bdi.ar{line-height:1.5!important;top:0!important}/* satır yüksekliği: hareke sayfa sınırında kesilmesin */bdi.ar:not(.rz){font-size:1.1em;line-height:1.86;position:relative;top:.17em}.by{grid-template-columns:minmax(max-content,1fr) minmax(max-content,1fr)!important} .rk{position:relative;padding-left:31pt;margin:0 0 7pt}.rk>.etik,.rk>b.h,.bm>.etik,.bt2>.etik{position:absolute;left:0;top:1.5pt;width:22pt;height:22pt;margin:0;padding:0;border:.9pt solid #c39a4e;border-radius:50%;background:#fffdf6;display:flex;align-items:center;justify-content:center;color:#0f4a35;break-inside:avoid}.rk>.etik .rz,.rk>b.h .rz,.bm>.etik .rz,.bt2>.etik .rz{font:400 13.5pt/1 Am;display:block;position:relative;top:-1.5pt}
.o{border-top:0;margin-top:15pt;padding-top:0}.o>h3.bas,.o h3.bas{display:flex;align-items:center;gap:9pt;color:#0f4a35;font-size:13pt;margin:0 0 7pt}h3.bas:before,h3.bas:after{content:"";flex:1;height:0;border-top:.7pt solid #d8c493}
.bm,.bt2{position:relative;border:0;border-radius:4pt;margin-bottom:7pt}.bm{background:#fbf3df;padding:6pt 36pt 3pt 11pt;box-shadow:inset 0 0 0 .6pt #e3cf9f}.bm>.etik{left:auto;right:7pt;top:10pt;background:#87611c;border-color:#87611c;color:#fff}.bt2{background:none;padding:0 0 0 31pt}.bt2>.etik{color:#1f5b8c}.bt2 .tc{font-weight:600;margin:0}
.rk{padding-top:2pt}.rk .kw,.rk>.kw{margin:0;padding-top:2pt}.rk>p{orphans:3;widows:2}.rk p:last-child{margin-bottom:0}.q.rk{background:none;padding:2pt 0 0 31pt;margin:0 0 7pt;border-radius:0}.q.rk.dk{background:#fbf3e2;padding:6pt 9pt 6pt 31pt;border-radius:4pt}.q.rk.dk>b.h{left:4pt;top:4pt;color:#9c2f1f;border-color:#9c2f1f}.q.rk.mh p{font-style:normal;color:#3b4a3e}.q.rk .m:first-of-type{border-top:0;padding-top:3pt}.q.rk .m .ar{line-height:1.7}
.q.rk.ky{border-top:.5pt solid #cfd6c6;padding-top:5pt;margin-top:9pt}.q.rk.ky>b.h{top:3pt;width:19pt;height:19pt;border-color:#b9c3b0;color:#6b6350}.q.rk.ky>b.h .rz{font-size:11pt}.q.rk.ky p.not{margin:0 0 1pt;font-size:8pt;line-height:1.38}.q.rk.ky bdi.ar{font-size:10pt;line-height:1}
.tk{break-inside:avoid}.tk bdi.ar,.tk .ha{font-size:14pt;line-height:1.15}.tk .on{margin:7pt 0 3pt}.tk td,.tk th{padding:2.4pt 5pt;vertical-align:middle}.tk td:last-child{white-space:nowrap}.tk:not(:has(td:nth-child(3))) td:last-child{white-space:normal}.ic a{padding:2.6pt 0}.ic .ar{line-height:1.5}'''
if k=='kuduri':EK+='.q:has(table){break-inside:avoid}.q table{break-inside:avoid}.bm{break-after:avoid}.bm,.bt2,.tc{break-inside:avoid!important}.ns{font-size:14.8pt;line-height:1.88;break-inside:avoid!important}.o.dv{border-top:0;margin-top:0;padding-top:0}.rk,.bt2{min-height:27pt;box-sizing:border-box}.q.rk.ky:not(:has(p.not+p.not)),.q.rk.kd:not(:has(p+p)),.q.rk.ms:not(:has(p+p)),.q.rk.mh:not(:has(p+p)),.q.rk.dk:not(:has(p+p)){display:inline-block;width:100%;box-sizing:border-box;vertical-align:top}'   # tablo bölünmez, metin tercümesinden ayrılmaz
if IKR:EK+='''.cift{break-inside:avoid}.byt{display:block;text-align:center;margin:3pt 0}.byt>span{display:block}.bm .ns,.bt2 .tc{color:#1d4a57}.nb{color:#8f3b1c}.bm .ns{font-size:14.5pt;line-height:1.9;text-align:start}.bt2 .tc{font-weight:500}.tc .nb{font-weight:700}.q:has(>table),.q.rk.dk,.q.rk.kd,.q.rk.ms{break-inside:avoid}.q.rk.ky{break-before:avoid;break-inside:avoid;min-height:26pt}.q.rk:has(>.m){break-inside:avoid}'''
if k in KT:EK+='.ic a{gap:12pt}.cift{break-inside:avoid}.bm .ns{text-align:start}.q.rk.dk,.q.rk.kd:not(:has(p+p+p)),.q.rk:has(>.m){break-inside:avoid}.q.rk.ky{break-before:avoid;break-inside:avoid;min-height:26pt}.q>table{margin-top:3pt}.ist{break-inside:avoid;columns:2;column-gap:14pt;font-size:9.3pt;line-height:1.4}.ist p{break-inside:avoid;margin:0 0 2pt;padding-bottom:2pt;border-bottom:.5pt solid #e3dcc6}.ist bdi.ar{color:#8a6420;margin-inline-end:4pt}.q:has(>table){break-inside:avoid}.tk{break-inside:auto}.tk.gn td:last-child{white-space:normal}.tk.gn th,.tk.gn td{hyphens:none;vertical-align:top}.rk .sra{line-height:1.9!important}.q.rk.ky bdi.ar:not(.rz){line-height:1.9!important}'   # harekeler sayfa sınırında kesilmesin
if k=='minhactalib':EK+='.cift{break-inside:avoid}.bm .ns{text-align:start}.q:has(>table),.q.rk.dk,.q.rk.kd,.q.rk:has(>.m){break-inside:avoid}.q.rk.ky{break-before:avoid;break-inside:avoid;min-height:26pt}.q>table{margin-top:3pt}'
if SIK:EK+='''@page{margin:13mm 13mm 14mm}.bm .ns{font-size:13.7pt;line-height:1.76}.bm{padding:4pt 34pt 2pt 10pt;margin-bottom:5pt}.bt2 .tc{font-size:10.1pt;line-height:1.46}.o{margin-top:11pt}.rk{margin-bottom:5pt}.rk>p{margin-bottom:5pt}.q.rk.dk{margin-bottom:6pt}.tc bdi.ar,.rk>p bdi.ar{line-height:1}h2+.ar{margin-top:4pt}.bt2.kisa{min-height:27pt;break-inside:avoid}.rk>.tek{min-height:23pt;break-inside:avoid}.ic .ar{line-height:1.62}.ic a{padding:1.6pt 0;break-inside:avoid}body{font-size:10.3pt;line-height:1.5}.q.rk.dk:has(p+p),.q.rk.kd:has(p+p),.q.rk.ms:has(p+p){break-inside:auto}.q.rk.dk{box-decoration-break:clone;-webkit-box-decoration-break:clone}.q.rk.ky:has(p+p+p+p+p){break-inside:auto}'''   # metin ile tercümesi aynı sayfada: iki öbek bir sayfaya sığsın diye sıkı dizgi
f=lambda y:'data:font/woff2;base64,'+base64.b64encode(open(y,'rb').read()).decode()
A='/tmp/amiri/package/files/amiri-'
EK+='.q.rk.ky p.not{font-size:8.6pt;line-height:1.75}.q.rk.ky bdi.ar{font-size:11pt;line-height:1.5}.q:has(>table.lgt){break-inside:auto}.lgt tr{break-inside:avoid}.sr .lgs small,.lgt .lgs small{font-size:9.6pt;color:#222}.lgt{margin-bottom:9pt}'
EK+='.lgt .ar{display:block;text-align:right;font-size:14pt;line-height:1.7;color:#1d4a57}.lgt .nb{color:#8f3b1c}.lgt small bdi.ar{display:inline;font-size:1.25em;line-height:1;color:inherit}.lgt small{display:block;font-size:9.6pt;line-height:1.42}.lgt td:first-child{width:34%}.lgt td:last-child{width:1%;white-space:nowrap;padding-top:8pt;color:#6b6350}.lgt .lgs td{width:auto;white-space:normal;background:#eef3ea;padding:5pt 8pt}'
EK+='.irb{margin:0 0 9pt}.irb0{break-inside:avoid;break-after:avoid}.irb .irc{margin:0;font-size:13.5pt;line-height:1.75;color:#1d4a57;direction:rtl}.irb .irm{margin:0 0 2pt}.irb table{table-layout:fixed;font-size:8.7pt;line-height:1.3}.irb td,.irb th{padding:2pt 4pt;vertical-align:middle;border-bottom:.4pt solid #ddd3b8}.irb th{color:#6b6350;font-size:8pt}.irb tr{break-inside:avoid}.irb td.ar{text-align:center;font-size:12.5pt;line-height:1.5}.irb td bdi.ar{font-size:11.5pt;line-height:1.2}.irb tr:has(+.irn)>td{border-bottom:0}.irb tr:has(+.irn){break-after:avoid}.irb .irn td{color:#5c5646;padding-top:0}'
RMZ_AD={'mh':'el-Mihrâb’ın izahı','ms':'Misal','kd':'Kaide ve ihtilaf','dk':'Tenbih'}
if k in KT:EK+='.q.cet{break-inside:avoid}.q.cet td,.q.cet th{text-align:start}.q.rk.ky{break-inside:auto}.q.rk.ky p.not{orphans:2;widows:2}'
EK+='.irb th:nth-child(1){width:18%;text-align:center}.irb th:nth-child(2){width:23%}.irb th:nth-child(3){width:26%}.irb th:nth-child(4){width:19%}.irb th:nth-child(5){width:14%}.irb{margin-bottom:7pt}.irb td,.irb th{padding:1pt 4pt}.irb td.ar{line-height:1.45;padding-top:2pt}.irb td bdi.ar{line-height:1.3}.tk{margin-bottom:9pt}'
css=''.join(f"@font-face{{font-family:Am;unicode-range:U+0-27,U+2A-10FFFF;font-weight:{w};src:url({f(A+'arabic-'+str(w)+'-normal.woff2')})}}" for w in(400,700))+f"@font-face{{font-family:Se;src:url({f('fonts/mx-serif.woff2')});font-weight:200 900}}@font-face{{font-family:Sa;src:url({f('fonts/mx-sans.woff2')});font-weight:200 900}}"+"""
.nb{color:#9c2f1f;font-weight:400}@page{size:A5;margin:16mm 14mm 17mm}*{box-sizing:border-box}body{font:10.6pt/1.55 Se,Am,serif;color:#1d2a20;margin:0}.ar{font-family:Am;direction:rtl}bdi.ar{font-size:1.14em;line-height:1.72}p{margin:0 0 7pt;orphans:2;widows:2}h2,h3,.h,.on{break-after:avoid}.sk{display:inline-block;margin-inline-end:9pt}.kw{break-inside:avoid}h1,h2,h3{font-family:Se;color:#0f4a35}
.kp{height:172mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:1.4pt solid #c39a4e;outline:.6pt solid #c39a4e;outline-offset:-5pt;page-break-after:always;padding:12mm}.kp .ar{font-size:34pt;line-height:1.5;color:#0f4a35}.kp h1{font-size:23pt;margin:4pt 0}.kp small{font:10pt Sa;color:#6b6350}
.ic a{display:flex;justify-content:space-between;text-decoration:none;color:inherit;border-bottom:.5pt dotted #bba;padding:4pt 0}section.b{page-break-before:always}h2{font-size:17pt;line-height:1.25;margin:0;text-align:center}h2+.ar{text-align:center;font-size:17pt;color:#8a6420;margin-bottom:9pt}
.etik{display:table;margin:0 0 4pt;padding:.5pt 7pt;border-radius:5pt;border:.8pt solid;font:700 8.6pt/1.5 Sa;break-after:avoid}.e-m{color:#87611c}.e-t{color:#1f5b8c}.e-k{color:#5d4a86;margin-top:6pt}.e-s{color:#175a40;margin-top:7pt}.bm,.bt2{padding:5pt 8pt 2pt;border-radius:6pt;margin-bottom:6pt}.bm{background:#fbf0d6;border-left:2.5pt solid #87611c}.bt2{background:#e9f1f8;border-left:2.5pt solid #1f5b8c}.o{border-top:.7pt solid #d8c493;padding-top:9pt;margin-top:11pt}.by{display:grid;grid-template-columns:1fr 1fr;gap:0 9pt;font-size:15.5pt;line-height:1.95;text-align:center;break-inside:avoid}.ns{font-size:16pt;line-height:2;text-align:justify}.ns{break-inside:avoid}.kisa{break-inside:avoid}.bm:not(.kisa){-webkit-box-decoration-break:clone;box-decoration-break:clone}sup{font-size:.64em;line-height:0;vertical-align:super;font-weight:600}.tc{font-weight:650;margin-top:5pt;orphans:3;widows:3}.by{break-after:avoid}.kw{font-size:9.6pt;color:#4c5a4e}.kw span{margin-inline-end:11pt}
.q{background:#f3f6ee;border-radius:5pt;padding:7pt 10pt;margin:8pt 0}.q.dk{background:#fbf3de}.q b.h{display:block;color:#0f4a35}.q p:last-child{margin:0}.m{border-top:.5pt solid #d5dccb;padding:4pt 0;break-inside:avoid}.m>.ar{display:block;font-size:14.5pt;line-height:1.85}.m small{font-size:9.4pt}
table{width:100%;border-collapse:collapse;font-size:9.4pt;line-height:1.35}td,th{border-bottom:.5pt solid #cbb98d;padding:4pt 5pt;text-align:left;vertical-align:top}tr{break-inside:avoid}tr:first-child{break-after:avoid}li{margin-bottom:3pt;break-inside:avoid}ol,ul{margin:4pt 0;padding-left:17pt}h3{font-size:12.5pt;margin:12pt 0 4pt}.cv li{margin-bottom:5pt}.lt{font-style:italic;text-align:center;margin:3pt 0}.not{font:8.6pt/1.4 Sa;color:#6b6350}.ha{font-size:12pt;line-height:1.6;unicode-bidi:isolate}.irc{font-size:14.5pt;line-height:1.9}.irm{font-size:9.2pt;color:#6b6350}h4{font-size:11pt;margin:10pt 0 3pt;color:#0f4a35;break-after:avoid}.bo{display:inline-block;min-width:44pt;border-bottom:.7pt solid #8a8570;height:9pt;margin:0 3pt}.arl{direction:rtl;font-size:13.5pt;line-height:1.9;padding:0 17pt 0 0}.bas{text-align:center;color:#8a6420;font-size:12.5pt}.cv .kc{font-size:8.8pt;line-height:1.5;margin:0 0 4pt}.cv .kc .ha,.cv .kc bdi.ar{font-size:10.5pt;line-height:1.5}.etik .rz{font-size:13pt;line-height:1.35}.q b.h .rz{font-size:14pt;line-height:1.4}"""+EK
mukd=''.join(f'<h3>{yz(x[2:])}</h3>' if isinstance(x,str) and x[:2]=='# ' else f'<p>{yz(x)}</p>' if isinstance(x,str) else ('<div class="tk'+' gn'*any(len(r[-1])>24 for r in x['t'])+' but'*(k in('sakaid','siir','makamat') and len(x['t'])<20)+'">' if RZ else '')+f'<p class="on"><b>{yz(x["b"])}</b></p>'+tab(x['t'])+('</div>' if RZ else '') for x in Z[0].get('mk') or MUK)
KN='<p class="not" style="margin-top:14pt">'+('Tercüme ve şerh' if k in('minhactalib',) else 'Hareke, tercüme ve şerh')+' el-Mihrâb’da hazırlandı. Okunması serbest, hakları mahfuzdur. '+('Görülen yanlış el-mihrab.com üzerinden bildirilebilir.' if IKR or SIK else 'Yanlış görürsen el-mihrab.com üzerinden bildir.')+'</p>'
h=[f'<div class="kp"><div class="ar">{ar}</div><h1>{e(ad)}</h1><p>{e(mu)}</p><p>'+{'telhis':'Harekeli metin, tercüme ve kısa izah','sakaid':'Harekeli metin, tercüme ve geniş izah','siir':'Harekeli beyitler ve Zevzenî’nin şerhi, tercüme, kelime, i‘râb ve belâgat izahı','makamat':'Harekeli metin, tercüme ve izah'}.get(k,'Harekeli metin, tercüme, izah ve mesele cetvelleri')+'</p><br><small>el-Mihrâb · el-mihrab.com</small></div><section style="page-break-after:always"><h2 style="margin-bottom:12pt">Mukaddime</h2>'+mukd+('' if RZ else '<p style="text-align:right"><b>el-Mihrâb</b></p>')+KN*(k in KT)+'</section><h2>İçindekiler</h2><div class="ic">'+''.join(f'<a href="#b{i}"><span>{UN(i)}{yz(z["t"]) if RZ else e(z["t"])}</span><span class="ar">{z["a"]}</span></a>' for i,z in enumerate(Z))+'</div>'+KN*(k!='hallaf' and not IKR)]
def lugat(o,ilki):   # Fethu'l-habîr: kelime, mânâsı, âyeti; sebeb-i nüzûl ve rivayet ayrı satırda, metindeki yerinde
    R=lambda n:''.join(f'<tr class="lgs"><td colspan="3"><span class="ar">{y[1]}</span><small>{yz(y[2])}</small></td></tr>' for y in o.get('sn',[]) if y[3]==str(n))
    h=('<div class="o">'+(f'<h3 class="bas">{yz(o["h"][1])}</h3>' if o.get('h') else '') if ilki else '')+'<table class="lgt">'+('<tr><th>Kelime</th><th>Mânâsı</th><th>Âyeti</th></tr>' if o.get('lg') else '')+R(0)
    for i,x in enumerate(o.get('lg',[]),1):h+=f'<tr><td><span class="ar nb">{x[1]}</span><small>{yz(x[3])}</small></td><td><span class="ar">{x[2]}</span><small>{yz(x[4])}</small></td><td>{x[0].replace(":","/")}</td></tr>'+R(i)
    return h+'</table>'
def cif(o,ilki):return ('<div class="o">' if ilki else '')+'<div class="cift">'*(IKR or SIK)+('<h3 class="bas">'+(f'<bdi class="ar">{o["h"][0]}</bdi><br>' if o["h"][0] else '')+('<span>'+yz(o["h"][1])+'</span>' if IKR else yz(o["h"][1]))+'</h3>' if o.get('h') else '')+''.join(f'<p>{yz(x)}</p>' for x in o.get('n',[]))+(f'<h3>{yz(o["sh"])}</h3>' if o.get('sh') else (f'<div class="bm{KS(o.get("p",[]),480) if k=="sasi" else " kisa" if kisa(o) else ""}">{ETI("m","Metin")}' if o.get('b') or o.get('p') else '<div>')+''.join(f'<div class="by ar"><i class="bno">{n}</i><span>{a}</span><span>{b}</span></div>' for a,b,n in o.get('b',[]))+metin(o.get('p',[]))+''.join(f'<p class="lt" lang="ku">{e(a)}<br>{e(b)}</p>' for a,b in o.get('l',[]))+(f'<p class="ns ar">{o["ar"]}</p>' if o.get('ar') else '')+f'</div><div class="bt2{KS([o["t"]],420) if k=="sasi" else " kisa" if len(o["t"])<450 else ""}">{ETI("t","Tercüme")}<p class="tc">{tnb(yz(o["t"]))}</p></div>')+'</div>'*(IKR or SIK)
css+='.byt.trc{font-style:italic;line-height:1.5;break-inside:avoid;margin:2pt 0 3pt}.q.rk:not(.dv){min-height:23pt}.by{position:relative;grid-template-columns:1fr 1fr}.bno{position:absolute;left:-5pt;top:50%;transform:translateY(-50%);font:600 7.6pt/1 Sa;color:#6b6350;direction:ltr}.ayt{color:#8f3b1c}.rk .byt{display:grid;grid-template-columns:1fr 1fr;gap:0 9pt;direction:rtl;text-align:center;margin:5pt 0;break-inside:avoid;color:#1d4a57}.rk .byt bdi.ar{font-size:12.4pt;line-height:1.7}.rk .sra{direction:rtl;text-align:justify;font-size:13.6pt;line-height:1.75;margin:9pt 0 3pt;break-after:avoid}.rk .sra bdi.ar{font-size:1em;line-height:inherit}.rk .etik+.sra{margin-top:0}.rk .srt{margin:0 0 3pt}'
if k in('sakaid','siir','makamat'):css+='.tk.but{break-inside:avoid}'   # mukaddimenin kısa cetveli iki sayfaya bölünmez
if k in KT:css+='.s1>ul,.s1>ol{font-size:.96em;line-height:1.42}.s1>h3{margin:8pt 0 2pt}.s1>ul li,.s1>ol li{margin-bottom:1.5pt}.s2>ul,.s2>ol{font-size:.93em;line-height:1.34}.s2>h3{margin:6pt 0 1pt}.s2>ul li,.s2>ol li{margin-bottom:1pt}.s2 .rk{margin-bottom:4pt}.s2 .o{margin-top:10pt}.s3 .bm .ns{font-size:13.8pt;line-height:1.8}.s3 .tc,.s3 .rk>p{font-size:10.2pt;line-height:1.46}.s4 .bm .ns{font-size:13.3pt;line-height:1.72}.s4 .tc,.s4 .rk>p{font-size:10pt;line-height:1.4}.s4>h3{margin:4pt 0 0;font-size:11.8pt}.s4>ul,.s4>ol{line-height:1.28;margin:2pt 0}.s4 .q.rk.ky{margin-top:5pt;margin-bottom:3pt}.s5>h3:last-of-type{break-before:page}'
for i,z in enumerate(Z):
    h.append(f'<section class="b" id="b{i}"><h2>{UN(i)}{yz(z["t"]) if RZ else e(z["t"])}</h2><div class="ar">{z["a"]}</div>'+''.join(f'<p>{yz(x)}</p>' for x in z['g'])+(f'<div class="q"><b class="h">Bu ünitede</b><ul>'+''.join(f'<li>{yz(x)}</li>' for x in z['he'])+'</ul></div>' if z.get('he') else '')+''.join(bilgi(x) for x in z.get('bl',[])))
    if k=='kuduri':   # iki parçalı öbek: her metin kendi tercümesinin üstünde durur
        yo=[]
        for o in z['o']:
            T_=o.get('t','').split('\n');P_=o.get('p',[])
            if not 1<len(T_)==len(P_):yo.append(o);continue
            for n,(x,y) in enumerate(zip(P_,T_)):yo.append({**({'h':o['h']} if n==0 and o.get('h') else {}),**({} if n==0 else {'dv':1}),**({a:b for a,b in o.items() if a!='h'} if n==len(P_)-1 else {}),'p':[x],'t':y})
        z['o']=yo
    IST=[o for o in z['o'] if o.get('sh') and o.get('w')];z['o']=[o for o in z['o'] if o not in IST]   # ıstılahlar ünitenin en sonunda basılır
    for o in z['o']:
        if k=='kuduri':
            h.append('<div class="o'+' dv'*('dv' in o)+'">'+('<h3 class="bas">'+(f'<bdi class="ar">{o["h"][0]}</bdi><br>' if o["h"][0] else '')+yz(o["h"][1])+'</h3>' if o.get('h') else '')+''.join(f'<p>{yz(x)}</p>' for x in o.get('n',[]))+(f'<h3>{yz(o["sh"])}</h3>' if o.get('sh') else (f'<div class="bm{KS(o.get("p",[]),480) if k=="sasi" else " kisa" if kisa(o) else ""}">{ETI("m","Metin")}' if o.get('b') or o.get('p') else '<div>')+''.join(f'<div class="by ar"><i class="bno">{n}</i><span>{a}</span><span>{b}</span></div>' for a,b,n in o.get('b',[]))+metin(o.get('p',[]))+''.join(f'<p class="lt" lang="ku">{e(a)}<br>{e(b)}</p>' for a,b in o.get('l',[]))+(f'<p class="ns ar">{o["ar"]}</p>' if o.get('ar') else '')+f'</div><div class="bt2{KS([o["t"]],420) if k=="sasi" else " kisa" if len(o["t"])<450 else ""}">{ETI("t","Tercüme")}<p class="tc">{yz(o["t"])}</p></div>'))
        else:
            L_=o.get('lg') or o.get('sn')
            C=[] if L_ and not o.get('t') else [{**o,'t':t,'p':[q]} for t,q in zip(o['t'].split('\n¶'),o['p'])] if '\n¶' in o.get('t','') else [o]   # uzun öbek: her Arapça parça kendi tercümesiyle
            for ci,o_ in enumerate(C):
                if ci:o_={**o_,'h':None,'n':[]}
                h.append(cif(o_,not ci) if o_.get('t') else '<div class="o">'+f'<h3 class="bas"><span>{yz(o_["h"][1])}</span></h3>')   # yalnız şerhten ibaret öbekte metin yoktur
            if L_:h.append(lugat(o,not C))   # metni de olan öbekte metin ve tercümesi tablodan önce basılır
        if o.get('w'):h.append('<div class="rk">'*RZ+ETI('k','Kelimeler')+'<p class="kw">'+''.join(f'<span><bdi class="ar">{a}</bdi> {yz(b)}</span>' for a,b in o['w'])+'</p>'+'</div>'*RZ)
        if o.get('su'):h+=['<div class="rk">',ETI('s','Şerh')]+[f'<p class="{"srt" if j%2 else "sra ar"}">{yz(x)}</p>' for j,x in enumerate(o['su'])]+['</div>']
        if 'k' in o:h+=['<div class="rk">'*RZ]+([] if k=='erbain' and o.get('sh') else [ETI('s','Şerh')])+[f'<p>{yz(x)}</p>' for x in o['k'] if not(o.get('kd') and x.startswith('**İzah:**') and k in('bulug','erbain'))]+['</div>'*RZ]
        ix=dict.fromkeys('hsqdc',0);son=None   # izah sırası: h izah, s misal, q kaide, d tenbih, c cetvel
        for c in o.get('dz',''):
            x=o[{'h':'mh','s':'ms','q':'kd','d':'dk','c':'tb'}[c]][ix[c]];ix[c]+=1;t={'h':'mh','s':'ms','q':'kd','d':'dk'}.get(c)
            if c=='c':h.append(f'<div class="q cet"><b class="h">{yz(x["b"])}</b>'+tab(x['t'])+'</div>');continue
            if c!=son:h.append(f'<div class="q {t} rk"><b class="h">{ad_(t,RMZ_AD[t])}</b><p>{yz(x)}</p></div>')
            elif h[-1].startswith('<div class="q cet"'):h.append(f'<div class="q rk dv"><p>{yz(x)}</p></div>')
            else:h[-1]=h[-1][:-6]+f'<p>{yz(x)}</p></div>'
            son=c
        if k in('bulug','erbain') and o.get('kd') and any(x.startswith('**İzah:**') for x in o.get('k',[])):h.append('<div class="q"><b class="h">İzah</b>'+''.join(f'<p>{yz(x[10:].strip())}</p>' for x in o['k'] if x.startswith('**İzah:**'))+'</div>')
        if o.get('or'):h.append(f'<div class="q{" rk"*RZ}"><b class="h">{ad_("or","Kur’ân’dan")}</b>'+''.join(f'<div class="m"><span class="ar">{x[1]}</span><small>{SURE[int(x[0].split(":")[0])]} {x[0].replace(":","/")}{" · "+yz(x[2]) if x[2] not in("","-") else ""}</small></div>' for x in o['or'])+'</div>')
        if o.get('hd'):h.append(f'<div class="q{" rk"*RZ}"><b class="h">{ad_("hd","Hadisten")}</b>'+''.join(f'<div class="m"><span class="ar">{x[2]}</span><small>{HD.get(x[0],x[0])} {x[1]} · {yz(x[3])}</small></div>' for x in o['hd'])+'</div>')
        for t in []:h.append(f'<div class="q"><b class="h">{yz(t["b"])}</b>'+tab(t['t'])+'</div>')
        if o.get('ky'):dn=min([int(q) for u in('t','lg','sn','su','k','mh','ms','kd','dk') for x in ([o.get('t','')] if u=='t' else [z for r in o.get(u,[]) for z in r] if u in('lg','sn') else o.get(u,[])) for q in re.findall(r'\[\^(\d+)\]',x)]+[int(q) for q in re.findall(r'\[\^(\d+)\]',json.dumps(o.get('tb',[]),ensure_ascii=False))] or [0]);h.append(f'<div class="q{" kisa" if len(o["ky"])<9 else ""}{" rk ky"*RZ}"><b class="h">{ad_("ky","Dipnotlar" if dn else "Kaynak")}</b>'+''.join(f'<p class="not">{str(j+dn)+". " if dn else ""}<b>{yz(x[0])}</b>{": "+yz(x[1]) if x[1] else ""}</p>' for j,x in enumerate(o['ky']))+'</div>')
        h.append(kut('Hocaya sor',o.get('kt',[]))+'</div>')
    h+=[orn(x) for x in z.get('om',[])]
    if z['oz']:h.append('<h3>Bölümün özeti</h3><ul>'+''.join(f'<li>{yz(x)}</li>' for x in z['oz'])+'</ul>')
    if z.get('ib'):h.append('<h3>Tam i‘râb</h3>'+''.join(irb(C) for C in z['ib']))
    if z['al']:h.append('<h3>Temrinler</h3><ol>'+''.join(f'<li>{yz(x[0])}</li>' for x in z['al'])+'</ol>')
    CV=[];ec=0;h.append('<h3>Çalışma</h3>' if ET and ET[i] else '')
    for x in (ET[i] if ET else []):
        if x['tip']=='bilgi':   # şerhten hatırlatma: yalnız Oku kısmında aynen basılmamış olanı
            y={**x,**{q:[t for t in x.get(q,[]) if t not in SV] for q in('p','kaide','istisna')}};y['tablo']=None if x.get('tablo') in ST or not z['o'] else x.get('tablo')
            if z['o'] and (y['tablo'] or y['p'] or y['kaide'] or y['istisna']):h.append(f'<h4>{yz(x["baslik"])}</h4>'+bilgi(y))
            continue
        if x['tip']=='ara':h.append(f'<h3>{yz(x["baslik"])}</h3>'+''.join(f'<p class="not">{yz(y)}</p>' for y in x.get('p',[])));continue
        ec+=1;a_,b_=etk(x,ec);h.append(a_);CV.append(f'<p class="kc"><b>{ec}.</b> {b_}</p>')
    z['cv']=CV;sr=[]
    for j,x in enumerate(z['s']):
        c=x[1:-1];r=(i+j*2+j//2+(i//3)*j)%len(c);c=c[-r:]+c[:-r] if r else c;c=['Doğru','Yanlış'] if set(c)=={'Doğru','Yanlış'} else c;x.append('ABCDEFGH'[c.index(x[1])]);sr.append(f'<li style="break-inside:avoid">{yz(x[0])}<br>'+''.join(f'<span class="sk"><b>{"ABCDEFGH"[q]})</b> {yz(y)}</span>' for q,y in enumerate(c))+'</li>')
    h.append(('<h3>Sorular</h3><ol>'+''.join(sr)+'</ol>' if sr else '')+''.join(f'<h3>{yz(o["sh"])}</h3>'+'<div class="ist">'+''.join(f'<p><bdi class="ar">{a}</bdi> {yz(re.sub("^([^:]+):",lambda m:"**"+m[1]+":**",b))}</p>' for a,b in o['w'])+'</div>' for o in IST)+'</section>')
if any(z['s'] for z in Z):h.append('<section class="b cv"><h2>Cevaplar</h2>'+''.join(f'<h3>{UN(i)}{yz(z["t"]) if RZ else e(z["t"])}</h3>'+(''.join(z.get('cv',[])))+('<p class="on"><b>Temrinler</b></p><ol>'+''.join(f'<li>{yz(x[1])}</li>' for x in z['al'])+'</ol>' if z['al'] else '')+'<p><b>Sorular:</b> '+', '.join(f'{j+1}-{x[-1]}' for j,x in enumerate(z['s']))+'</p>' for i,z in enumerate(Z) if z['s'])+'</section>')
os.makedirs(CK+'/pdf',exist_ok=True);y=f'{CK}/pdf/{k}{f"-{CILT}" if CILT else ""}.pdf'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None);g=b.new_page();g.set_default_timeout(900000);g.set_content(f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>{e(ad)}</title><style>{css}</style>'+''.join(h));g.evaluate('document.fonts.ready');g.wait_for_timeout(500)
    # rumuzlu düzende uzun mısra alta kaymasın: o kutunun yazısı sığıncaya kadar küçülür
    if RZ:g.evaluate('''()=>{document.body.style.width='120mm';document.querySelectorAll('.bm').forEach(m=>{const B=[...m.querySelectorAll('.by')];for(let s=15.5;s>11.5&&B.some(b=>b.scrollWidth>b.clientWidth+1);){s-=.4;B.forEach(b=>b.style.fontSize=s+'pt')}});document.body.style.width=''}''')
    if k in KT:g.evaluate('''()=>{document.body.style.width='122mm';document.querySelectorAll('.q.rk:not(.dv)').forEach(r=>{if(r.offsetHeight<64)r.style.breakInside='avoid';else{const p=r.querySelector('p');if(p&&p.offsetHeight<32)p.style.breakAfter='avoid'}});document.body.style.width=''}''')   # kısa izahın rumuz dairesi sayfa dibinde ikiye bölünmesin
    if SIK:g.evaluate('''()=>{document.body.style.width='122mm';document.querySelectorAll('.rk>.etik+p').forEach(p=>{if(p.offsetHeight<30)p.classList.add('tek')});document.body.style.width=''}''')   # tek satırlık şerhin yuvarlağı sayfa dibinde kesilmesin
    if k in KT:print('mısra',g.evaluate('''()=>{document.body.style.width='122mm';let n=0;document.querySelectorAll('.rk .byt').forEach(b=>{let o=b.previousSibling;while(o&&o.nodeType==3&&!o.data.trim())o=o.previousSibling;if(!o||!o.classList?.contains('byt'))b.style.breakBefore='avoid';const I=[...b.querySelectorAll('bdi.ar')],T=x=>x.getClientRects().length>1;if(!I.some(T))return;n++;b.style.gap='0 4pt';for(let s=12.4;s>8.5&&I.some(T);){s-=.3;I.forEach(x=>x.style.fontSize=s+'pt')}if(I.some(T))n+=1000});document.body.style.width='';return n}'''))   # şahit beytinin son kelimesi alt satıra düşmesin
    # Chromium bazı satırlarda yaslama payını boşluğa değil harfe bindiriyor ("المرفو ع"); kelime eni yaslanınca değişen paragraf düzeltilir
    if k in KT:print('açılan satır',g.evaluate("""()=>{document.body.style.width='120mm';
const P=[...document.querySelectorAll('.ar')].filter(x=>getComputedStyle(x).textAlign=='justify'&&x.offsetHeight>40);
const W=p=>{const o=[],w=document.createTreeWalker(p,4);let n;while(n=w.nextNode())for(const m of n.data.matchAll(/[\u0621-\u0652\u0670]+/g)){const r=document.createRange();r.setStart(n,m.index);r.setEnd(n,m.index+m[0].length);o.push([m[0],r.getBoundingClientRect().width,r.getClientRects().length])}return o};
const fark=(x,y)=>x.filter((a,i)=>a[2]==1&&y[i][2]==1&&Math.abs(a[1]-y[i][1])>1).map(a=>a[0]);
const J=P.map(W);P.forEach(p=>p.style.textAlign='start');const S=P.map(W);P.forEach(p=>p.style.textAlign='');
const out=[];P.forEach((p,i)=>{let f=fark(J[i],S[i]);if(!f.length||p.querySelector('.ar'))return;const ilk=f.join(' ');const w=document.createTreeWalker(p,4),N=[];let n;while(n=w.nextNode())N.push(n);for(const n of N){const T=n.data.split(/( +)/);if(T.length<2)continue;const F=document.createDocumentFragment();T.forEach((x,q)=>{if(q%2||!x||q==0||q==T.length-1)F.append(x);else{const b=document.createElement('span');b.style.cssText='display:inline-block;text-indent:0';b.textContent=x;F.append(b)}});n.replaceWith(F)}const d=fark(W(p),(p.style.textAlign='start',W(p))).length;p.style.textAlign='';out.push([d,ilk.slice(0,70)])});
document.body.style.width='';return [P.length,out.length,out]}"""))
    bas=lambda:g.pdf(path=y,prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<span></span>',footer_template='<div style="width:100%;text-align:center;font-size:8px;color:#777"><span class="pageNumber"></span></div>',outline=True,tagged=not ET)
    bas()
    if k in KT:   # son sayfasında yalnız bir iki satır kalan ünitenin özeti ve soruları biraz sıkılır
        import fitz
        for tur in ('s1','s2','s3','s4')+(('s5',) if k in('siir','makamat') else ()):   # s5: yine sığmazsa Sorular topluca son sayfaya alınır
            d=fitz.open(y);B={}
            for no,pg in enumerate(d):
                for l in pg.get_links():
                    if l.get('page',-1)>=0 and no<12:B.setdefault(l['page'],1)
            P=sorted(B)+[len(d)];T=[]
            for n_,(a_,b_) in enumerate(zip(P,P[1:])):
                if b_==len(d) and n_>=len(Z):break
                q=d[b_-1] if n_<len(P)-2 else None
                if q is None:continue
                yk=[x[3] for x in q.get_text('blocks') if x[4].strip() and not x[4].strip().isdigit()]
                if yk and max(yk)<q.rect.height*.27:T.append(n_)
            print(tur,len(d),'sayfa; seyrek son sayfa:',[x+1 for x in T])
            if not T:break
            g.evaluate('([T,s])=>T.forEach(i=>document.getElementById("b"+i).classList.add(s))',[T,tur]);bas()
    b.close()
if k in('meani','kuduri') or SIK:   # nesneler sıkıştırılır (pip: pikepdf); yoksa dosya barındırma sınırını aşar
    import pikepdf;q=pikepdf.open(y,allow_overwriting_input=True);
    # bölünmeyen kutu sonraki sayfaya geçerken bu sayfanın dibinde kıl kadar iz bırakabiliyor; iz, yazı alanının sınırında örtülür
    for s in q.pages:
        W,H=float(s.mediabox[2]),(14 if SIK else 17)*72/25.4
        s.contents_coalesce();s.Contents=q.make_stream(b'q '+s.Contents.read_bytes()+f' Q q 1 g 0 {H-1:.2f} {W:.2f} 1.6 re f Q'.encode())
    if k=='kuduri' or SIK:   # önceki sayfanın dipnot rozetinden sayfa başına düşen kıl kadar iz (yazısı üst sınırın dışında başlar) örtülür
        import fitz;fz=fitz.open(y);us=8.5 if SIK else 0
        for i,s in enumerate(fz):
            if min([w[1] for w in s.get_text('words')] or [99])<38-us:q.pages[i].Contents=q.make_stream(q.pages[i].Contents.read_bytes()+f' q 1 g 72 {float(q.pages[i].mediabox[3])-47+us:.2f} 18 4.5 re f Q'.encode());print('iz',i+1,end=' ')
        if SIK:   # sonraki satırın harekesinden sayfa dibine, rozetten sayfa başına düşen nokta kadar iz: öbür yazıdan ayrıksa örtülür
            import numpy as np
            def obek(r):
                q=[r[0]]
                for t in r[1:]:
                    if abs(t-q[-1])>3:break
                    q.append(t)
                return min(q),max(q)
            for i,s in enumerate(fz):
                W,Y=s.rect.width,s.rect.height;g=s.get_pixmap(dpi=144,colorspace=fitz.csGRAY,clip=fitz.Rect(0,0,W,Y-40.2));a=np.frombuffer(g.samples,np.uint8).reshape(g.h,g.stride)[:,:g.w]<215;r=np.where(a.any(1))[0]
                if not len(r):continue
                for (u,v),dip in ((obek(r[::-1]),1),(obek(r),0)):
                    x=np.where(a[u:v+1].any(0))[0]
                    if a[u:v+1].sum()<40 and (u/2>549 if dip else v/2<41 and x[-1]/2<92):q.pages[i].Contents=q.make_stream(q.pages[i].Contents.read_bytes()+f' q 1 g {x[0]/2-1:.1f} {Y-v/2-1.5:.1f} {(x[-1]-x[0])/2+3:.1f} {(v-u)/2+2.5:.1f} re f Q'.encode())
        fz.close()
    pikepdf.settings.set_flate_compression_level(9);q.save(y,recompress_flate=k!='meani',object_stream_mode=pikepdf.ObjectStreamMode.generate);q.close()
print(y,os.path.getsize(y)//1024,'KB')
