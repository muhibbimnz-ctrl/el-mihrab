"""Safvet Dirâsesi Türkçe tefsirinin PDF ciltleri: data/safvet-tr/*.json → data/medreseler/pdf/<cilt>.pdf (depo kökünden)
Kullanım: CHROME=<chromium> python3 tools/medreseler/kaynak/safvet/pdf.py <cilt adı> "<cilt başlığı>" <sûreler, ör. 1 78-114> [--cikti yol]
/tmp/amiri ve /tmp/amiriq içinde npm @fontsource/amiri ve amiri-quran. Âyet ve meal bir kutudadır, bölünmez; sûre başlığı sayfa sonunda kalmaz."""
import json,re,sys,os,html,base64,io
from playwright.sync_api import sync_playwright
from pypdf import PdfReader
a=sys.argv[1:];C=None
if '--cikti' in a:i=a.index('--cikti');C=a[i+1];del a[i:i+2]
AD,BAS=a[:2];SU=[n for x in a[2:] for n in (range(int(x.split('-')[0]),int(x.split('-')[-1])+1))]
SURE=re.search(r'const S_TR="([^"]+)"',open('safvet.html',encoding='utf8').read())[1].split('|');SAR=re.search(r'const S_AR="([^"]+)"',open('safvet.html',encoding='utf8').read())[1].split('|')
e=lambda t:html.escape(t,False);rk=lambda n:str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))
F=lambda y:'data:font/woff2;base64,'+base64.b64encode(open(y,'rb').read()).decode();A='/tmp/amiri/package/files/amiri-arabic-'
AR='unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF;'
CSS=''.join(f"@font-face{{font-family:Am;font-weight:{w};{AR}src:url({F(A+str(w)+'-normal.woff2')})}}" for w in(400,700))+f"@font-face{{font-family:Aq;{AR}src:url({F('/tmp/amiriq/package/files/amiri-quran-arabic-400-normal.woff2')})}}@font-face{{font-family:Se;src:url({F('fonts/mx-serif.woff2')});font-weight:200 900}}@font-face{{font-family:Sa;src:url({F('fonts/mx-sans.woff2')});font-weight:200 900}}"+"""
@page{size:A5;margin:16mm 14mm 16mm;@bottom-center{content:counter(page);font:8pt Sa;color:#6b6350}}@page kp{@bottom-center{content:none}}
*{box-sizing:border-box}body{font:10.4pt/1.55 Se,Am,serif;color:#1d2a20;margin:0}p{margin:0 0 5.5pt;orphans:2;widows:2}bdi{font-family:Am;font-size:1.14em;line-height:1.2}b{font-weight:650;color:#0f4a35}
.kp{page:kp;height:176mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:1pt solid #b0852f;padding:12mm}.kp .ar{font:34pt/1.5 Am;direction:rtl;color:#0f4a35}.kp h1{font-size:21pt;margin:4pt 0;color:#0f4a35}.kp small{font:9.5pt/1.5 Sa;color:#6b6350}
.on{break-before:page}.on h2{text-align:center;font-size:16pt;color:#0f4a35;margin:0 0 10pt}.ic a{display:flex;justify-content:space-between;text-decoration:none;color:inherit;border-bottom:.5pt dotted #bba;padding:3pt 0;break-inside:avoid}.ic i{font-style:normal;font-family:Sa}
.sbas{text-align:center;border-block:1pt solid #b0852f;padding:7pt 0;margin:0 0 10pt;break-inside:avoid;break-after:avoid}.sbas h2{font-size:17pt;margin:0;color:#0f4a35}.sbas p{font:15pt/1.5 Am;direction:rtl;color:#b0852f;margin:0}.kisa{margin-top:26pt}
.ob{margin-top:18pt}.ust{break-inside:avoid;break-after:avoid;border-top:.7pt solid #d6c391;padding-top:8pt;margin-bottom:6pt}.ust h3{font-size:12.5pt;text-align:center;color:#0f4a35;margin:0 0 2pt;line-height:1.3}.ust small{display:block;text-align:center;font:8.4pt Sa;color:#6b6350;margin-bottom:5pt}
.aym{font-family:Aq;font-size:15.5pt;line-height:2.05;text-align:center;direction:rtl;margin:0 0 4pt}.aym span{font:.7em Am;color:#b0852f;white-space:nowrap}.mea{font-size:9.8pt;color:#4a3f2c;text-align:center;margin:0}
.ust.cok{break-after:auto}.ayk{break-inside:avoid;margin-bottom:6pt}.ic .k{padding-left:10pt;font-size:9.4pt}
h4{font:700 9.4pt Sa;color:#8a6420;margin:9pt 0 3pt;break-after:avoid}.lu{break-inside:avoid;margin-bottom:-2pt;padding-top:8pt}.lu bdi{font-weight:700;color:#0f4a35;font-size:1.22em}
sup{font:600 .64em Sa;line-height:0;vertical-align:baseline;position:relative;top:-.42em;color:#857455}.tk{white-space:nowrap}
.dp{orphans:3;widows:3;font:7.8pt/1.45 Sa;color:#6b6350;border-top:.5pt solid #d6c391;margin-top:7pt;padding-top:3pt}.dp span{margin-right:7pt}
"""
def yz(t):
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',e(t));t=re.sub('[\u0621-\u064a\u0671][\u0600-\u06ff ]*[\u0621-\u06ff]|[\u0621-\u064a]',lambda m:f'<bdi dir="rtl" lang="ar">{m[0]}</bdi>',t)
    return re.sub(r'\[\^(\d+)\]',r'<sup>\1</sup>',re.sub(r'([^\s<>]{1,14})\[\^(\d+)\]',r'<span class="tk">\1[^\2]</span>',t))
dip=lambda L:'<p class="dp">'+' '.join(f'<span><b>{n}.</b> {e(x)}</span>' for n,x in L)+'</p>' if L else ''
def sureH(s,kisa):
    d=json.load(open(f'data/safvet-tr/{s}.json',encoding='utf8'));K=json.load(open(f'data/kk/{s}.json',encoding='utf-8-sig'))['a'];M=json.load(open(f'data/q/tr.yazir/{s}.json',encoding='utf-8-sig'))['a']
    h=f'<div class="sbas{" kisa" if kisa else ""}" id="s{s}"><h2>{e(SURE[s-1])} sûresi</h2><p>سورة {SAR[s-1]}</p></div>'+''.join(f'<p>{yz(x)}</p>' for x in d['g'])+dip(d['d'])
    for o in d['o']:
        n,m=o['n'],o['m'];R=range(n,m+1)
        aye=lambda r:'<p class="aym">'+' '.join(' '.join(e(w[0]) for w in K[i-1]['w'])+f'\u00a0<span>﴿{rk(i)}﴾</span>' for i in r)+'</p><p class="mea">'+' '.join((f'<b>{i}.</b> ' if m>n else '')+e(M[i-1]['t']) for i in r)+'</p>'
        G=[];u=0   # uzun öbek: âyetler, kendi mealleriyle bölünmeyen küçük kutulara ayrılır
        for i in R:
            z=sum(len(w[0]) for w in K[i-1]['w'])
            if not G or u+z>300:G.append([]);u=0
            G[-1].append(i);u+=z
        h+=f'<div class="ob"><div class="ust{" cok" if len(G)>1 else ""}" id="s{s}-{n}"><h3>{e(o["t"])}</h3><small>{e(SURE[s-1])} {s}/{n}{f"–{m}" if m>n else ""}</small>'+aye(G[0])+'</div>'+''.join(f'<div class="ayk">{aye(r)}</div>' for r in G[1:])
        for k,ad in(('nu','Nüzûl'),('lu','Lügat'),('te','Tefsir'),('be','Belâgat'),('fa','Fâide')):
            if k in o:h+=f'<h4>{ad}</h4>'+(''.join(f'<p class="lu"><bdi dir="rtl">{e(x[0])}</bdi>: {yz(x[1])}</p>' for x in o[k]) if k=='lu' else ''.join(f'<p>{yz(x)}</p>' for x in o[k]))
        h+=dip(o['d'])+'</div>'
    return h
OB=lambda s:json.load(open(f'data/safvet-tr/{s}.json',encoding='utf8'))['o']
def belge(sy):
    h=f'<div class="kp"><div class="ar">تفسير المحراب</div><h1>el-Mihrâb Tefsiri</h1><p>{e(BAS)}</p><br><small>Klasik tefsirlerden hazırlanmıştır. Meal: Elmalılı Muhammed Hamdi Yazır.<br>Bir hoca tarafından görülmemiştir.<br><br>el-Mihrâb · el-mihrab.com</small></div><div class="on ic"><h2>İçindekiler</h2>'+''.join(f'<a href="#s{s}"><span>{e(SURE[s-1])} sûresi</span><i>{sy.get(s,"000")}</i></a>'+(''.join(f'<a class="k" href="#s{s}-{o["n"]}"><span>{e(o["t"])} ({o["n"]}{"–"+str(o["m"]) if o["m"]>o["n"] else ""})</span><i>{sy.get((s,o["n"]),"000")}</i></a>' for o in OB(s)) if len(SU)<12 else '') for s in SU)+'</div>'
    for i,s in enumerate(SU):
        k=i>0 and s>77 and SU[i-1]==s-1;h+=('' if k else '<div class="on"></div>')+sureH(s,k)
    return f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>el-Mihrâb Tefsiri: {e(BAS)}</title><style>{CSS}</style>{h}'
sy={};y=C or f'data/medreseler/pdf/{AD}.pdf'
with sync_playwright() as p:
    for tur in(1,2):
        b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None);g=b.new_page();g.set_default_timeout(900000);f=f'/tmp/{AD}.html';open(f,'w',encoding='utf8').write(belge(sy));g.goto('file://'+f);g.evaluate('document.fonts.ready')
        B=g.pdf(prefer_css_page_size=True,print_background=True,outline=tur==2,tagged=False);b.close();R=PdfReader(io.BytesIO(B));N=R.named_destinations
        yeni={s:R.get_destination_page_number(N[k])+1 for s in SU for k in(f's{s}',f'/s{s}') if k in N}
        yeni.update({(s,o['n']):R.get_destination_page_number(N[k])+1 for s in SU for o in OB(s) for k in(f"s{s}-{o['n']}",f"/s{s}-{o['n']}") if k in N})
        if tur==2 and yeni!=sy:print('SAYFA KAYDI')
        sy=yeni
open(y,'wb').write(B);print(AD,len(R.pages),'sayfa',len(B)//1024,'KB')
