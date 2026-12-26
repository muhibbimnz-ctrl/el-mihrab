"""Fethu bâbi'l-inâye PDF ciltleri: data/medreseler/serh/fethbab/<n>.json → data/medreseler/pdf/fethbab-<cilt>.pdf
Kullanım (depo kökünden): CHROME=<chromium> python3 tools/medreseler/fethbab_pdf.py [cilt…]   (/tmp/amiri içinde: npm pack @fontsource/amiri && tar xzf)
Arapça parça tercümesinin başından ayrılmaz; sığıyorsa ikisi aynı sayfadadır. İçindekilerin sayfa numarası ilk baskıdan okunur, ikincide yazılır."""
import json,re,sys,os,html,base64,io,glob
from playwright.sync_api import sync_playwright
from pypdf import PdfReader
e=lambda t:html.escape(t,False);DZ=json.load(open('data/medreseler/serh/fethbab.json',encoding='utf8'));D=[json.load(open(f'data/medreseler/serh/fethbab/{i}.json',encoding='utf8')) for i in range(len(DZ))]
CILT=re.findall(r"'([^']*)'",re.search(r"fethbab:\[('.*?')\]",open('medreseler-veri.js',encoding='utf8').read().split('const TEF=')[1])[1])
F=lambda y:'data:font/woff2;base64,'+base64.b64encode(open(y,'rb').read()).decode();A='/tmp/amiri/package/files/amiri-'
def yz(t):
    t=re.sub(r'(?<=</sup>)\s*<sup>','<sup>,',re.sub(r'\[\^(\d+)\]',r'<sup>\1</sup>',re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',e(t))))
    t=re.sub('[\u0621-\u064a][\u0600-\u06ff ]*[\u0621-\u06ff]|[\u0621-\u064a]',lambda m:f'<bdi class="ar">{m[0]}</bdi>',t);return t.replace('{','<b class="mk">').replace('}','</b>')
FONT=''.join(f"@font-face{{font-family:Am;unicode-range:U+0-27,U+2A-10FFFF;font-weight:{w};src:url({F(A+'arabic-'+str(w)+'-normal.woff2')})}}" for w in(400,700))+f"@font-face{{font-family:Se;src:url({F('fonts/mx-serif.woff2')});font-weight:200 900}}@font-face{{font-family:Sa;src:url({F('fonts/mx-sans.woff2')});font-weight:200 900}}"
CSS=FONT+"""
@page{size:A5;margin:16mm 14mm 16mm;@bottom-center{content:counter(page);font:8pt Sa;color:#6b6350}}@page kp{@top-center{content:none}@bottom-center{content:none}}
*{box-sizing:border-box}body{font:10.4pt/1.55 Se,Am,serif;color:#23261f;margin:0}.ar{font-family:Am;direction:rtl}bdi.ar{font-size:1.14em;line-height:1.3}p{margin:0 0 6pt;orphans:3;widows:3}h1,h2,h3,h4{font-family:Se;color:#1d4f73;break-after:avoid;break-inside:avoid}
.kp{page:kp;height:176mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:1.2pt solid #9a2f22;outline:.6pt solid #1d4f73;outline-offset:-5pt;padding:12mm}.kp .ar{font-size:29pt;line-height:1.6;color:#9a2f22}.kp h1{font-size:21pt;margin:6pt 0}.kp small{font:10pt Sa;color:#6b6350}.kp .ci{font:700 14pt Se;margin-top:14pt;color:#1d4f73}
.on{break-before:page}.on h2{text-align:center;font-size:17pt;margin:0 0 10pt}.on h4{font-size:11.5pt;margin:10pt 0 3pt}.ic a{display:flex;justify-content:space-between;gap:10pt;text-decoration:none;color:inherit;border-bottom:.5pt dotted #bba;padding:3pt 0;break-inside:avoid}.ic i{font-style:normal;font-family:Sa}
.un{break-before:page}h3{font-size:16pt;text-align:center;margin:0 0 3pt;line-height:1.3}.yr{text-align:center;font:8.4pt Sa;color:#6b6350;margin:0 0 14pt;break-after:avoid}h4.b{font-size:12.5pt;margin:14pt 0 2pt}.mbs{font-size:13pt;color:#6b6350;margin:0 0 8pt;break-after:avoid}
.mtn{border:.7pt solid #dcc3bb;border-left:3pt solid #9a2f22;border-radius:4pt;padding:7pt 10pt 6pt;margin:14pt 0 10pt;break-inside:avoid;break-after:avoid}.mtn .ar{font-size:15.5pt;line-height:1.95;font-weight:700;color:#9a2f22;margin:0 0 4pt}.mtn .t{color:#9a2f22;font-weight:600;margin:0}
.et{font:700 7.8pt Sa;letter-spacing:.02em;color:#6b6350;margin:0 0 2pt;break-after:avoid}.cft{margin:0 0 8pt;padding-top:5pt}.cft.k{break-inside:avoid}.cft .ar{font-size:13.4pt;line-height:1.85;color:#1d4f73;margin:0 0 4pt;break-after:avoid;orphans:4;widows:4}.cft:not(.uz) .ar{break-inside:avoid}.cft .ar{padding-top:5pt;-webkit-box-decoration-break:clone;box-decoration-break:clone}.cft{padding-top:0!important}.kl{color:#9a2f22;font-weight:700}.kl::before{content:"("}.kl::after{content:")"}.mk{color:#9a2f22;font-weight:650}.cft .t{margin:0}
.iz{break-inside:avoid;border-left:2pt solid #b9c7cf;padding-left:9pt;font-size:9.7pt;margin:0 0 14pt}.iz p{margin:0 0 4pt}sup{font:600 .64em Sa;line-height:0;vertical-align:baseline;position:relative;top:-.42em;color:#6b6350}.dp{font:7.8pt/1.45 Sa;color:#5f5a4a;margin:3pt 0 0!important;padding-top:3pt;border-top:.5pt solid #d5d8d6;break-inside:avoid;break-before:avoid}.dp span{margin-right:8pt}
.oz li{margin:3pt 0;break-inside:avoid}.oz ul{padding-left:14pt;margin:0 0 8pt}.ms{break-inside:avoid;margin:0 0 8pt}.ms b{font-weight:650}
"""
dip=lambda L:'<p class="dp">'+' '.join(f'<span><b>{a}.</b> {e(b)}</span>' for a,b in L)+'</p>' if L else ''
def birim(i,z):
    h=[f'<div class="un" id="u{i}"><h3>{e(z["t"])}</h3><p class="yr">Basılı nüsha: {z["c"]}. cilt, s. {z["sf"].split("/")[1]}</p>']
    for o in z['o']:
        if o.get('h'):h.append(f'<h4 class="b">{e(o["h"][1])}</h4><p class="ar mbs">{e(o["h"][0])}</p>')
        if o.get('m'):h.append(f'<div class="mtn"><p class="et">EN-NUKĀYE</p><p class="ar">{e(o["m"])}</p><p class="t">{yz(o["mt"])}</p></div>')
        for j,c in enumerate(o['c']):
            n=sum(len(x[1]) for x in c);h.append(f'<div class="cft{" k" if n<260 else ""}{" uz" if n>1300 else ""}"><p class="ar">'+re.sub('</span> (?=[.،؛:؟!])','</span>',' '.join(f'<span class="kl">{e(x[1])}</span>' if x[0]=='k' else e(x[1]) for x in c))+f'</p><p class="t">{yz(o["t"][j])}</p></div>')
        if o['k']:h.append('<div class="iz"><p class="et">İZAH</p>'+''.join(f'<p>{yz(x)}</p>' for x in o['k'])+dip(o['d'])+'</div>')
    h.append('<div class="oz"><h4 class="b">Özet</h4><ul>'+''.join(f'<li>{yz(x)}</li>' for x in z['oz'])+'</ul><h4 class="b">Meseleler</h4>'+''.join(f'<div class="ms"><b>{j+1}. {yz(a)}</b><br>{yz(b)}</div>' for j,(a,b) in enumerate(z['al']))+'</div></div>');return ''.join(h)
def cilt(c,sy):
    U=[(i,z) for i,z in enumerate(D) if z['p']==c];css=CSS+f'@page{{@top-center{{content:"Fethu bâbi’l-inâye · {c}. cilt";font:8pt Sa;color:#6b6350}}}}'
    h=f'<div class="kp"><div class="ar">فتح باب العناية<br>بشرح النقاية</div><h1>Fethu bâbi’l-inâye<br>bi-şerhi’n-Nukāye</h1><p>Metin: Sadrüşşerîa<br>Şerh: Ali el-Kārî</p><p>Arapça metin, tam tercüme ve izah</p><div class="ci">{c}. cilt<br>{e(CILT[c-1])}</div><br><small>el-Mihrâb · el-mihrab.com</small></div>'
    mk=next((z for _,z in U if z.get('mk')),None)
    if mk:h+='<div class="on"><h2>Mukaddime</h2>'+''.join(f'<h4>{e(b)}</h4>' if a=='mb' and b!='Mukaddime' else '' if a=='mb' else f'<p>{yz(b)}</p>' for a,b in mk['mk'])+dip(mk.get('md',{}).get('d',[]))+'</div>'
    h+='<div class="on ic"><h2>İçindekiler</h2>'+''.join(f'<a href="#u{i}"><span>{e(z["t"])}</span><i>{sy.get(f"u{i}","000")}</i></a>' for i,z in U)+'</div>'+''.join(birim(i,z) for i,z in U)
    return f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>Fethu bâbi’l-inâye, {c}. cilt</title><style>{css}</style>{h}',[f'u{i}' for i,_ in U]
if __name__=='__main__':
    for c in map(int,sys.argv[1:] or sorted({z['p'] for z in D})):
        sy={}
        with sync_playwright() as p:
            for tur in(1,2):
                b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None);g=b.new_page();g.set_default_timeout(1500000);H,L=cilt(c,sy);f=f'/tmp/fethbab-{c}.html';open(f,'w',encoding='utf8').write(H);g.goto('file://'+f);g.evaluate('document.fonts.ready')
                B=g.pdf(prefer_css_page_size=True,print_background=True,outline=tur==2,tagged=False);b.close();R=PdfReader(io.BytesIO(B));Nd=R.named_destinations
                yeni={d:R.get_destination_page_number(Nd[k])+1 for d in L for k in(d,'/'+d) if k in Nd}
                if tur==2 and yeni!=sy:print('SAYFA KAYDI')
                sy=yeni
        y=f'data/medreseler/pdf/fethbab-{c}.pdf';open(y,'wb').write(B);print(c,CILT[c-1],len(R.pages),'sayfa',len(B)//1024,'KB')
