"""Celâleyn tercüme ve şerhinin PDF ciltleri: data/medreseler/serh/celaleyn/<n>.json → data/medreseler/pdf/celaleyn-<cilt>.pdf
Kullanım (depo kökünden): python3 tools/medreseler/celaleyn_pdf.py [cilt numaraları]   (Playwright; /tmp/amiri içinde npm @fontsource/amiri; CHROME=chromium yolu)
Her sûre yeni sayfadan başlar, sayfa başında sûre adı yazar (kısa sûrelerde birleşik). İçindekilerin sayfa numarası ilk baskıdan okunur, ikinci baskıda yazılır.
Ciltler medreseler-veri.js TEF.celaleyn ile aynı sıradadır."""
import json,re,sys,os,html,base64,io
from playwright.sync_api import sync_playwright
from pypdf import PdfReader
CILT=[('Mukaddime, Fâtiha – Âl-i İmrân',0,3),('Nisâ – En‘âm',4,6),('A‘râf – Yûsuf',7,12),('Ra‘d – Hac',13,22),('Mü’minûn – Fâtır',23,35),('Yâsîn – Vâkıa',36,56),('Hadîd – Nâs',57,114)]
e=lambda t:html.escape(t,False)
D=[json.load(open(f'data/medreseler/serh/celaleyn/{i}.json',encoding='utf8')) for i in range(len(json.load(open('data/medreseler/serh/celaleyn.json',encoding='utf8'))))]
js=open('medreseler.js',encoding='utf8').read();SURE=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',js)[1])
MUK=[x.replace('hareke, tercüme, şerh, tablo, temrin ve sorular','tercüme ve şerh') for x in json.loads(re.search(r'const MUKADDIME=(\[.*?\]);\n',js)[1])]
def yz(t):
    t=re.sub(r'\[\^(\d+)\]',r'<sup>\1</sup>',re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',e(t)))
    t=re.sub('[\u0621-\u064a\u066e-\u06d5][\u0600-\u06ff ]*[\u0621-\u06ff]|[\u0621-\u064a\u066e-\u06d5]',lambda m:f'<bdi class="ar">{m[0]}</bdi>',t)
    return t.replace('{','<b class="ay">').replace('}','</b>')
dk=lambda t:re.sub(' +(?=[\u06d6-\u06dc])','',t)  # durak işareti son harfin üstüne gelir, satır sonunda ayrılmaz
rk=lambda n:str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
F=lambda y:'data:font/woff2;base64,'+base64.b64encode(open(y,'rb').read()).decode();A='/tmp/amiri/package/files/amiri-'
FONT=''.join(f"@font-face{{font-family:Am;unicode-range:U+0-27,U+2A-10FFFF;font-weight:{w};src:url({F(A+'arabic-'+str(w)+'-normal.woff2')})}}" for w in(400,700))+f"@font-face{{font-family:Se;src:url({F('fonts/mx-serif.woff2')});font-weight:200 900}}@font-face{{font-family:Sa;src:url({F('fonts/mx-sans.woff2')});font-weight:200 900}}"
CSS=FONT+"""
@page{size:A5;margin:15mm 13mm 15mm;@bottom-center{content:counter(page);font:8pt Sa;color:#6b6350}}@page kp{@bottom-center{content:none}}
*{box-sizing:border-box}body{font:10.2pt/1.5 Se,Am,serif;color:#1d2a20;margin:0}.ar{font-family:Am;direction:rtl}bdi.ar{font-size:1.14em;line-height:1.3}p{margin:0 0 5pt;orphans:2;widows:2}h1,h2,h3{font-family:Se;color:#0f4a35;break-after:avoid}
.kp{page:kp;height:178mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:1.4pt solid #c39a4e;outline:.6pt solid #c39a4e;outline-offset:-5pt;padding:12mm}.kp .ar{font-size:36pt;line-height:1.5;color:#0f4a35}.kp h1{font-size:23pt;margin:4pt 0}.kp small{font:10pt Sa;color:#6b6350}.kp .ci{font:700 14pt Se;color:#8a6420;margin-top:14pt}
.on{page:on;break-before:page}.on h2{text-align:center;font-size:17pt;margin:0 0 10pt}.ic a{display:flex;justify-content:space-between;gap:10pt;text-decoration:none;color:inherit;border-bottom:.5pt dotted #bba;padding:2.6pt 0;break-inside:avoid}.ic a.s{font-weight:700;color:#0f4a35;padding-top:6pt}.ic a.u{padding-left:10pt;font-size:9.3pt}.ic p{break-inside:avoid}.ic i{font-style:normal;font-family:Sa}
.sbas{text-align:center;border-block:1.6pt solid #c39a4e;padding:7pt 6pt;margin:0 0 9pt;break-inside:avoid;break-after:avoid}.sbas h2{font-size:18pt;margin:0;line-height:1.25}.sbas .ar{font-size:16pt;line-height:1.5;color:#8a6420;margin:0}.sbas .ar.h{font-size:12pt;line-height:1.75;color:#4c5a4e}.kisa{margin-top:20pt}
h3.un{font-size:12.5pt;text-align:center;margin:14pt 0 8pt;line-height:1.3}.o{border-top:.7pt solid #d8c493;padding-top:6pt;margin-top:8pt}h3.un+.o,.g+.o{border-top:0}
.an{font:700 8.6pt Sa;color:#8a6420;margin:0 0 4pt;break-after:avoid}.aym{font-weight:700;font-size:15pt;line-height:1.95;text-align:center;color:#0f4a35;margin:0 0 3pt;break-after:avoid;orphans:2;widows:2}.aym:not(.uz){break-inside:avoid}.aym span{font-weight:400;color:#8a6420;white-space:nowrap}
.mea{font-size:9.7pt;color:#4c5a4e}.mea b.m{font:700 7.8pt Sa;color:#5d4a86;margin-right:4pt}.ns{font-size:13.6pt;line-height:1.85;text-align:justify;margin:0;orphans:2;widows:2}.kl{color:#9c2f1f}.kl::before{content:"﴿"}.kl::after{content:"﴾"}.kl::before,.kl::after{color:#b08a45}
.bm,.bt{padding:3pt 7pt;border-radius:4pt;margin-bottom:5pt;-webkit-box-decoration-break:clone;box-decoration-break:clone}.bm{background:#fbf3de;border-right:2pt solid #c39a4e}.bt{background:#eef4f9;border-left:2pt solid #1f5b8c}.bt p:last-child{margin:0}.ay{color:#9c2f1f;font-weight:650}
.sr{border-left:2pt solid #175a40;padding-left:8pt;font-size:9.8pt}.sr>p:first-child::before{content:"Şerh. ";font:700 8.4pt Sa;color:#175a40}sup{font:600 .66em Sa;line-height:0;vertical-align:baseline;position:relative;top:-.42em;color:#87611c}.dp{font:8pt/1.4 Sa;color:#5f5a4a;margin:2pt 0 4pt;padding-top:2pt;border-top:.5pt solid #d8c493;break-inside:avoid;break-before:avoid}.dp span{margin-right:8pt}
"""
def dip(L):return '<p class="dp">'+' '.join(f'<span><b>{a}.</b> {e(b)}</span>' for a,b in L)+'</p>' if L else ''
def birim(z,i):
    s=z['s'];h=[]
    if z.get('h') is not None:h.append(f'<div class="sbas" id="s{s}"><h2>{SURE[s]} sûresi</h2><p class="ar">سورة {z["ad"]}</p>'+(f'<p class="ar h">{z["h"]}</p>' if z['h'] else '')+'</div>'+''.join(f'<p class="g">{yz(x)}</p>' for x in z['g'])+dip(z['d']))
    t=z['t'] if not s else z['t'];h.append(f'<h3 class="un" id="u{i}">{e(t)}</h3>')
    if z.get('h') is None:h+= [f'<p class="g">{yz(x)}</p>' for x in z['g']]+[dip(z['d'])]
    for o in z['o']:
        n,m=o['n'],o['m'];h.append('<div class="o">')
        if s:h.append(f'<p class="an">{SURE[s]} {s}/{n}{"–"+str(m) if m>n else ""}</p><p class="ar aym{" uz" if sum(len(y[0]) for y in o["y"])>900 else ""}">'+' '.join(f'{dk(y[0])}\u00a0<span>﴿{rk(n+j)}﴾</span>' for j,y in enumerate(o['y']))+'</p><p class="mea"><b class="m">MEAL</b>'+' '.join((f'<b>{n+j}.</b> ' if m>n else '')+e(y[1]) for j,y in enumerate(o['y']))+'</p>')
        h.append('<div class="bm">'+''.join('<p class="ns ar">'+' '.join(f'<span class="kl">{dk(x[1])}</span>' if x[0]=='k' else e(x[1]) for x in c)+'</p>' for c in o['c'])+'</div><div class="bt">'+''.join(f'<p>{yz(x)}</p>' for x in o['t'])+'</div>')
        if o['k']:h.append('<div class="sr">'+''.join(f'<p>{yz(x)}</p>' for x in o['k'])+dip(o['d'])+'</div>')
        h.append('</div>')
    return ''.join(h)
def cilt(c,sy):
    ad,a,b=CILT[c-1];U=[(i,z) for i,z in enumerate(D) if (z['s'] if z['o'][0]['y'] else (0 if i==0 else 17))>=a and (z['s'] if z['o'][0]['y'] else (0 if i==0 else 17))<=b]
    G=[];ic=[];pg=[]
    for i,z in U:   # sayfa adı: uzun sûre kendi adıyla; kısa sûreler ikili üçlü birleşir
        s=z['s'];yeni=z.get('h') is not None or not G or not s
        if yeni and s and G and G[-1]['ks']<9000 and G[-1]['s1'] and s>77:g=G[-1];g['s2']=s
        elif yeni:g={'h':[],'ks':0,'s1':s,'s2':s};G.append(g)
        else:g=G[-1]
        x=birim(z,i)
        if g['h'] and z.get('h') is not None:x=x.replace('class="sbas"','class="sbas kisa"',1)
        g['h'].append(x);g['ks']+=len(re.sub('<[^>]+>','',x))
        if z.get('h') is not None:ic.append(('s',f's{s}',f'{SURE[s]} sûresi'))
        if not s or sum(1 for q in D if q['s']==s)>1:ic.append(('u' if s else 's',f'u{i}',z['t']))
    css=CSS+'@page on{}'
    for j,g in enumerate(G):
        t=f'{SURE[g["s1"]]}'+(f' – {SURE[g["s2"]]}' if g['s2']!=g['s1'] else '')+' sûre'+('leri' if g['s2']!=g['s1'] else 'si') if g['s1'] else ('Mukaddime' if j==0 and a==0 else 'Hâtime')
        css+=f'@page g{j}{{@top-center{{content:"Tefsîrü’l-Celâleyn · {t}";font:8pt Sa;color:#8a6420}}}}.g{j}{{page:g{j};break-before:page}}'
    h=f'<div class="kp"><div class="ar">تفسير الجلالين</div><h1>Tefsîrü’l-Celâleyn</h1><p>Celâleddin el-Mahallî · Celâleddin es-Süyûtî</p><p>Âyet, meal, Arapça metin, tam tercüme ve şerh</p><div class="ci">{c}. cilt<br>{ad}</div><br><small>el-Mihrâb · el-mihrab.com</small></div>'
    if c==1:h+='<div class="on"><h2>Mukaddime</h2>'+''.join(f'<p>{yz(x)}</p>' for x in MUK)+'<p style="text-align:right"><b>el-Mihrâb</b></p></div>'
    h+='<div class="on ic"><h2>İçindekiler</h2>'+''.join(f'<a class="{k}" href="#{d}"><span>{e(t)}</span><i>{sy.get(d,"000")}</i></a>' for k,d,t in ic)+'<p style="margin-top:10pt;font-size:8.6pt;color:#6b6350">Kırmızı yazılan yerler âyetin lafzı ve mânâsıdır, ötekiler müellifin sözüdür; köşeli parantez içindekiler tercümede zorunlu olarak eklenmiştir. Meal Elmalılı Muhammed Hamdi Yazır’ındır.</p></div>'+''.join(f'<div class="g{j}">{"".join(g["h"])}</div>' for j,g in enumerate(G))
    return f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>Tefsîrü’l-Celâleyn, {c}. cilt: {ad}</title><style>{css}</style>{h}',[d for _,d,_ in ic]
if __name__=='__main__':
    for c in map(int,sys.argv[1:] or range(1,len(CILT)+1)):
        y=f'data/medreseler/pdf/celaleyn-{c}.pdf';sy={}
        with sync_playwright() as p:
            for tur in(1,2):
                b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None);g=b.new_page();g.set_default_timeout(1500000)
                H,L=cilt(c,sy);f=f'/tmp/celaleyn-{c}.html';open(f,'w',encoding='utf8').write(H);g.goto('file://'+f);g.evaluate('document.fonts.ready')
                B=g.pdf(prefer_css_page_size=True,print_background=True,outline=tur==2,tagged=False);b.close()
                R=PdfReader(io.BytesIO(B));Nd=R.named_destinations;yeni={d:R.get_destination_page_number(Nd[k])+1 for d in L for k in(d,'/'+d) if k in Nd}
                if tur==2 and yeni!=sy:print('SAYFA KAYDI',[(d,sy.get(d),yeni.get(d)) for d in L if sy.get(d)!=yeni.get(d)][:5])
                sy=yeni
        open(y,'wb').write(B);print(c,CILT[c-1][0],len(R.pages),'sayfa',len(B)//1024,'KB',flush=True)
