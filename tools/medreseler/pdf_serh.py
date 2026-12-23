"""Geniş şerhli kitabın indirilebilir PDF'i: data/medreseler/serh/<k>.json → data/medreseler/pdf/<k>.pdf
Kullanım: python3 tools/medreseler/pdf_serh.py <k> "<ad>" "<Arapça ad>" "<müellif>"   (Chromium/Playwright ve /tmp/amiri içinde Amiri woff2 gerekir: npm @fontsource/amiri)"""
import json,sys,re,html,os,base64
from playwright.sync_api import sync_playwright
k,ad,ar,mu=sys.argv[1:5];Z=json.load(open(f'data/medreseler/serh/{k}.json',encoding='utf8'));e=html.escape
js=open('medreseler.js',encoding='utf8').read()
SURE=re.findall(r"'([^']*)'",re.search(r'const SURE=\[(.*?)\]',js)[1]);HD=dict(re.findall(r"(\w+):'([^']*)'",re.search(r'const HDA=\{(.*?)\}',js)[1]))
MUK=json.loads(re.search(r'const MUKADDIME=(\[.*?\]);\n',js)[1])
def yz(t):
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',e(t,False));return re.sub('[\u0621-\u064a\u066e-\u06d5][\u0600-\u06ff ]*[\u0621-\u06ff]|[\u0621-\u064a\u066e-\u06d5]',lambda m:f'<bdi class="ar">{m[0]}</bdi>',t)
f=lambda y:'data:font/woff2;base64,'+base64.b64encode(open(y,'rb').read()).decode()
A='/tmp/amiri/package/files/amiri-'
css=''.join(f"@font-face{{font-family:Am;font-weight:{w};src:url({f(A+'arabic-'+str(w)+'-normal.woff2')})}}" for w in(400,700))+f"@font-face{{font-family:Se;src:url({f('fonts/mx-serif.woff2')});font-weight:200 900}}@font-face{{font-family:Sa;src:url({f('fonts/mx-sans.woff2')});font-weight:200 900}}"+"""
@page{size:A5;margin:16mm 14mm 17mm}*{box-sizing:border-box}body{font:10.6pt/1.55 Se,Am,serif;color:#1d2a20;margin:0}.ar{font-family:Am;direction:rtl}bdi.ar{font-size:1.14em;line-height:1.72}p{margin:0 0 7pt;orphans:2;widows:2}h2,h3,.h,.on{break-after:avoid}.sk{display:inline-block;margin-inline-end:9pt}.kw{break-inside:avoid}h1,h2,h3{font-family:Se;color:#0f4a35}
.kp{height:172mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:1.4pt solid #c39a4e;outline:.6pt solid #c39a4e;outline-offset:-5pt;page-break-after:always;padding:12mm}.kp .ar{font-size:34pt;line-height:1.5;color:#0f4a35}.kp h1{font-size:23pt;margin:4pt 0}.kp small{font:10pt Sa;color:#6b6350}
.ic a{display:flex;justify-content:space-between;text-decoration:none;color:inherit;border-bottom:.5pt dotted #bba;padding:4pt 0}section.b{page-break-before:always}h2{font-size:17pt;line-height:1.25;margin:0;text-align:center}h2+.ar{text-align:center;font-size:17pt;color:#8a6420;margin-bottom:9pt}
.o{border-top:.7pt solid #d8c493;padding-top:9pt;margin-top:11pt}.by{display:grid;grid-template-columns:1fr 1fr;gap:0 9pt;font-size:15.5pt;line-height:1.95;text-align:center;break-inside:avoid}.ns{font-size:16pt;line-height:2;text-align:justify}.tc{font-weight:650;margin-top:5pt;break-inside:avoid}.by{break-after:avoid}.kw{font-size:9.6pt;color:#4c5a4e}.kw span{margin-inline-end:11pt}
.q{background:#f3f6ee;border-radius:5pt;padding:7pt 10pt;margin:8pt 0}.q.dk{background:#fbf3de}.q b.h{display:block;color:#0f4a35}.q p:last-child{margin:0}.m{border-top:.5pt solid #d5dccb;padding:4pt 0;break-inside:avoid}.m>.ar{display:block;font-size:14.5pt;line-height:1.85}.m small{font-size:9.4pt}
table{width:100%;border-collapse:collapse;font-size:9.4pt;line-height:1.35}td,th{border-bottom:.5pt solid #cbb98d;padding:4pt 5pt;text-align:left;vertical-align:top}tr{break-inside:avoid}li{margin-bottom:3pt}ol,ul{margin:4pt 0;padding-left:17pt}h3{font-size:12.5pt;margin:12pt 0 4pt}.cv li{margin-bottom:5pt}.lt{font-style:italic;text-align:center;margin:3pt 0}.not{font:8.6pt Sa;color:#6b6350}"""
h=[f'<div class="kp"><div class="ar">{ar}</div><h1>{e(ad)}</h1><p>{e(mu)}</p><p>Harekeli metin, tercüme, geniş şerh, temrinler ve sorular</p><br><small>el-Mihrâb · el-mihrab.com</small></div><section style="page-break-after:always"><h2 style="margin-bottom:12pt">Mukaddime</h2>'+''.join(f'<p>{yz(x)}</p>' for x in MUK)+'<p style="text-align:right"><b>el-Mihrâb</b></p></section><h2>İçindekiler</h2><div class="ic">'+''.join(f'<a href="#b{i}"><span>{i+1}. {e(z["t"])}</span><span class="ar">{z["a"]}</span></a>' for i,z in enumerate(Z))+'</div><p class="not" style="margin-top:14pt">Hareke, tercüme ve şerh el-Mihrâb’da hazırlandı. Âyetler mushaftan, hadisler uygulamadaki hadis kitaplarından alındı. Okunması serbest, hakları mahfuzdur. Yanlış görürsen el-mihrab.com üzerinden bildir.</p>']
for i,z in enumerate(Z):
    h.append(f'<section class="b" id="b{i}"><h2>{i+1}. {e(z["t"])}</h2><div class="ar">{z["a"]}</div>'+''.join(f'<p>{yz(x)}</p>' for x in z['g']))
    for o in z['o']:
        h.append('<div class="o">'+''.join(f'<div class="by ar"><span>{a}</span><span>{b}</span></div>' for a,b in o.get('b',[]))+''.join(f'<p class="ns ar">{x}</p>' for x in o.get('p',[]))+''.join(f'<p class="lt" lang="ku">{e(a)}<br>{e(b)}</p>' for a,b in o.get('l',[]))+(f'<p class="ns ar">{o["ar"]}</p>' if o.get('ar') else '')+f'<p class="tc">{yz(o["t"])}</p>')
        if o.get('w'):h.append('<p class="kw">'+''.join(f'<span><bdi class="ar">{a}</bdi> {yz(b)}</span>' for a,b in o['w'])+'</p>')
        h+=[f'<p>{yz(x)}</p>' for x in o['k']]
        for t,b in(('kd','Kaide ve istisna'),('dk','Dikkat et')):
            if o.get(t):h.append(f'<div class="q {t}"><b class="h">{b}</b>'+''.join(f'<p>{yz(x)}</p>' for x in o[t])+'</div>')
        if o.get('or'):h.append('<div class="q"><b class="h">Kur’an’dan</b>'+''.join(f'<div class="m"><span class="ar">{x[1]}</span><small>{SURE[int(x[0].split(":")[0])]} {x[0].replace(":","/")}{" · "+yz(x[2]) if x[2] not in("","-") else ""}</small></div>' for x in o['or'])+'</div>')
        if o.get('hd'):h.append('<div class="q"><b class="h">Hadisten</b>'+''.join(f'<div class="m"><span class="ar">{x[2]}</span><small>{HD.get(x[0],x[0])} {x[1]} · {yz(x[3])}</small></div>' for x in o['hd'])+'</div>')
        for t in o.get('tb',[]):h.append(f'<div class="q"><b class="h">{e(t["b"])}</b><table>'+''.join('<tr>'+''.join(f'<{"td" if j else "th"}>{yz(c)}</{"td" if j else "th"}>' for c in r)+'</tr>' for j,r in enumerate(t['t']))+'</table></div>')
        h.append('</div>')
    if z['oz']:h.append('<h3>Bölümün özeti</h3><ul>'+''.join(f'<li>{yz(x)}</li>' for x in z['oz'])+'</ul>')
    if z['al']:h.append('<h3>Temrinler</h3><ol>'+''.join(f'<li>{yz(x[0])}</li>' for x in z['al'])+'</ol>')
    sr=[]
    for j,x in enumerate(z['s']):
        c=x[1:5];r=(i*3+j*5)%4;c=c[-r:]+c[:-r] if r else c;x.append('ABCD'[c.index(x[1])]);sr.append(f'<li style="break-inside:avoid">{yz(x[0])}<br>'+''.join(f'<span class="sk"><b>{"ABCD"[q]})</b> {yz(y)}</span>' for q,y in enumerate(c))+'</li>')
    h.append('<h3>Sorular</h3><ol>'+''.join(sr)+'</ol></section>')
h.append('<section class="b cv"><h2>Cevaplar</h2>'+''.join(f'<h3>{i+1}. {e(z["t"])}</h3>'+('<p class="on"><b>Temrinler</b></p><ol>'+''.join(f'<li>{yz(x[1])}</li>' for x in z['al'])+'</ol>' if z['al'] else '')+'<p><b>Sorular:</b> '+', '.join(f'{j+1}-{x[-1]}' for j,x in enumerate(z['s']))+'</p>' for i,z in enumerate(Z))+'</section>')
os.makedirs('data/medreseler/pdf',exist_ok=True);y=f'data/medreseler/pdf/{k}.pdf'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.set_content(f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>{e(ad)}</title><style>{css}</style>'+''.join(h));g.evaluate('document.fonts.ready');g.wait_for_timeout(500)
    g.pdf(path=y,prefer_css_page_size=True,print_background=True,display_header_footer=True,header_template='<span></span>',footer_template='<div style="width:100%;text-align:center;font-size:8px;color:#777"><span class="pageNumber"></span></div>',outline=True,tagged=True);b.close()
print(y,os.path.getsize(y)//1024,'KB')
