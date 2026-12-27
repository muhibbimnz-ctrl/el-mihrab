"""Nesefî tercümesinin PDF ciltleri: data/medreseler/serh/nesefi/<n>.json → data/medreseler/pdf/nesefi-<cilt>.pdf
Kullanım (depo kökünden): CHROME=/opt/pw-browsers/chromium python3 tools/medreseler/nesefi_pdf.py [cilt…]   (/tmp/amiri içinde npm pack @fontsource/amiri)
Düzen Celâleyn'dekidir; metin parçalıdır ve iki renk vardır (kırmızı âyet, yeşil izah). Âyet mealinden, Arapça parça tercümesinin ilk satırlarından ayrılmaz."""
import json,re,sys,os,io
from playwright.sync_api import sync_playwright
from pypdf import PdfReader
sys.path.insert(0,'tools/medreseler');import celaleyn_pdf as C
CILT=[('Mukaddime, Fâtiha – Bakara 39',(0,0),(2,39)),('Bakara 40 – 141',(2,40),(2,141)),('Bakara 142 – 286',(2,142),(2,286)),('Âl-i İmrân',(3,1),(3,200)),('Nisâ – Mâide',(4,1),(5,120)),('En‘âm – A‘râf',(6,1),(7,999)),('Enfâl – Yûnus',(8,1),(10,999)),('Hûd – İbrâhim',(11,1),(14,999)),('Hicr – Kehf',(15,1),(18,999)),('Meryem – Hac',(19,1),(22,999)),('Mü’minûn – Şuarâ',(23,1),(26,999)),('Neml – Secde',(27,1),(32,999)),('Ahzâb – Sâffât',(33,1),(37,999)),('Sâd – Şûrâ',(38,1),(42,999)),('Zuhruf – Zâriyât',(43,1),(51,999)),('Tûr – Tahrîm',(52,1),(66,999)),('Mülk – Nâs',(67,1),(114,999))]
e,rk,dk,SURE=C.e,C.rk,C.dk,C.SURE
D=[json.load(open(f'data/medreseler/serh/nesefi/{i}.json',encoding='utf8')) for i in range(len(json.load(open('data/medreseler/serh/nesefi.json',encoding='utf8'))))]
R_,Y_,G_='#9c2f1f','#0f4a35','#5c6259'
CSS=C.FONT+f"""
@page{{size:A5;margin:16mm 14mm 16mm;@bottom-center{{content:counter(page);font:8pt Sa;color:{G_}}}}}@page kp{{@bottom-center{{content:none}}}}@page on{{}}
*{{box-sizing:border-box}}body{{font:10.6pt/1.6 Se,Am,serif;color:#1d2420;margin:0}}.ar{{font-family:Am;direction:rtl}}bdi.ar{{font-size:1.14em;line-height:1.3}}p{{margin:0 0 5pt;orphans:2;widows:2}}h1,h2,h3{{font-family:Se;color:{Y_};break-after:avoid}}
.kp{{page:kp;height:176mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;border:.8pt solid {Y_};padding:12mm}}.kp .ar{{font-size:34pt;line-height:1.6;color:{Y_}}}.kp h1{{font-size:21pt;margin:4pt 0}}.kp small{{font:10pt Sa;color:{G_}}}.kp .ci{{font:700 13pt Se;color:{Y_};margin-top:16pt}}
.on{{page:on;break-before:page}}.on h2{{text-align:center;font-size:16pt;margin:0 0 12pt}}.on h4{{font:700 11pt Se;color:{Y_};margin:12pt 0 4pt;break-after:avoid}}.imz{{text-align:right;font-weight:700}}
.ic a{{display:flex;justify-content:space-between;gap:10pt;text-decoration:none;color:inherit;border-bottom:.4pt dotted #bbb;padding:3pt 0;break-inside:avoid}}.ic a.s{{font-weight:700;color:{Y_};padding-top:7pt}}.ic a.u{{padding-left:10pt;font-size:9.6pt}}.ic i{{font-style:normal;font-family:Sa}}
.sbas{{text-align:center;border-block:.7pt solid {Y_};padding:8pt 6pt;margin:0 0 12pt;break-inside:avoid;break-after:avoid}}.sbas h2{{font-size:17pt;margin:0;line-height:1.3}}.sbas .ar{{font-size:16pt;line-height:1.5;color:{G_};margin:0}}
h3.un{{font-size:12.5pt;text-align:center;margin:16pt 0 9pt;line-height:1.3}}.o{{margin-top:22pt}}h3.un+.o,.g+.o,.dp+.o{{margin-top:6pt}}
.ay0{{break-inside:avoid;break-after:avoid}}.ay0.uz{{break-inside:auto}}.an{{font:600 8.4pt Sa;color:{G_};text-align:center;margin:0 0 9pt;break-after:avoid}}.aym{{font-weight:700;font-size:15.5pt;line-height:2;text-align:center;color:{R_};margin:0 0 4pt;break-after:avoid}}.aym span{{font-weight:400;color:{G_};white-space:nowrap}}
.mea{{font-size:9.8pt;color:{G_};text-align:center;margin:0 0 12pt;break-after:avoid}}.mea small{{display:block;font:7.6pt Sa}}
.prc{{margin:0 0 13pt}}.ns{{font-size:13.6pt;line-height:1.85;text-align:right;margin:-5pt 0 4pt;padding-top:5pt;break-inside:avoid;break-after:avoid}}.kl{{color:{R_}}}.kl::before{{content:"﴿"}}.kl::after{{content:"﴾"}}.tc{{margin:0;orphans:3;widows:2}}.tc.ks{{break-inside:avoid}}.ay{{color:{R_};font-weight:650}}.byt{{display:block;text-align:center;margin:3pt 0}}
.izh{{border-left:1.6pt solid {Y_};padding-left:8pt;margin-top:7pt;font-size:9.4pt;line-height:1.5;color:#3d463f}}.izh>b:first-child{{display:block;font:700 8pt Sa;color:{Y_};break-after:avoid}}.izh p{{margin:0 0 3pt}}sup{{font:600 .66em Sa;line-height:0;vertical-align:baseline;position:relative;top:-.42em;color:{Y_}}}.dp{{font:7.8pt/1.4 Sa;color:{G_};margin:2pt 0 0!important;break-inside:avoid;break-before:avoid}}.dp span{{margin-right:8pt}}
"""
byt=lambda t:re.sub(r'¦([^¦]*)¦',r'<span class="byt">\1</span>',t)
yz=lambda t:byt(C.yz(t))
def birim(z,i):
    s=z['s'];h=[]
    if z.get('h') is not None:h.append(f'<div class="sbas" id="s{s}"><h2>{SURE[s]} sûresi</h2><p class="ar">سورة {z["ad"]}</p></div>')
    h.append(f'<h3 class="un" id="u{i}">{e(z["t"])}</h3>'+''.join(f'<p class="g">{yz(x)}</p>' for x in z['g'])+C.dip(z['d']))
    for o in z['o']:
        n,m=o['n'],o['m'];h.append('<div class="o">')
        if o['y']:h.append(f'<div class="ay0{" uz" if sum(len(y[0]) for y in o["y"])>1100 else ""}"><p class="an">{SURE[s]} {s}/{n}{"–"+str(m) if m>n else ""}</p><p class="ar aym">'+' '.join(f'{dk(y[0])}\u00a0<span>﴿{rk(n+j)}﴾</span>' for j,y in enumerate(o['y']))+'</p><p class="mea">'+' '.join((f'<b>{n+j}.</b> ' if m>n else '')+e(y[1]) for j,y in enumerate(o['y']))+'<small>Elmalılı meali</small></p></div>')
        for c,f in zip(o['c'],o['f']):
            a=re.sub(r'</span> (?=[،.؛:])','</span>',' '.join(f'<span class="kl">{dk(x[1])}</span>' if x[0]=='k' else e(x[1]) for x in c))
            h.append(f'<div class="prc"><p class="ns ar">{byt(a)}</p><p class="tc{" ks" if len(f["t"])<260 else ""}">{yz(f["t"])}</p>'+('<div class="izh"><b>İzah</b>'+''.join(f'<p>{yz(x)}</p>' for x in f['k'])+C.dip(f['d'])+'</div>' if f['k'] else '')+'</div>')
        h.append('</div>')
    return ''.join(h)
def muk(M):return ''.join(f'<h4>{e(x[2:])}</h4>' if x[:2]=='# ' else f'<p class="imz">{e(x[2:])}</p>' if x[:2]=='— ' else f'<p>{yz(x)}</p>' for x in M)
def cilt(c,sy):
    ad,a,b=CILT[c-1];U=[(i,z) for i,z in enumerate(D) if a<=(z['s'],z['a'] if z['s'] else 0)<=b];G=[];ic=[]
    for i,z in U:
        s=z['s']
        if not G or G[-1]['s']!=s:G.append({'s':s,'h':[]});ic+=[('s',f's{s}' if z.get('h') is not None else f'u{i}',f'{SURE[s]} sûresi')] if s else []
        G[-1]['h'].append(birim(z,i));ic.append(('u' if s else 's',f'u{i}',(f'{z["a"]}–{z["b"]}. ' if z['b']>z['a'] else f'{z["a"]}. ' if s else '')+z['t']))
    css=CSS
    for j,g in enumerate(G):css+=f'@page g{j}{{@top-center{{content:"Tefsîrü’n-Nesefî · {SURE[g["s"]]+" sûresi" if g["s"] else "Müellifin mukaddimesi"}";font:8pt Sa;color:{G_}}}}}.g{j}{{page:g{j};break-before:page}}'
    h=f'<div class="kp"><div class="ar">تفسير النسفي</div><h1>Tefsîrü’n-Nesefî</h1><p>Medârikü’t-tenzîl ve hakāiku’t-te’vîl</p><p>Ebü’l-Berekât en-Nesefî</p><p>Âyet, meal, Arapça metin, tam tercüme ve izah</p><div class="ci">{c}. cilt<br>{ad}</div><br><small>el-Mihrâb · el-mihrab.com</small></div>'
    if D[0].get('mk') and c==1:h+='<div class="on"><h2>Mukaddime</h2>'+muk(D[0]['mk'])+'</div>'
    h+='<div class="on ic"><h2>İçindekiler</h2>'+''.join(f'<a class="{k}" href="#{d}"><span>{e(t)}</span><i>{sy.get(d,"000")}</i></a>' for k,d,t in ic)+'</div>'+''.join(f'<div class="g{j}">{"".join(g["h"])}</div>' for j,g in enumerate(G))
    return f'<!doctype html><html lang="tr"><meta charset="utf-8"><title>Tefsîrü’n-Nesefî, {c}. cilt: {ad}</title><style>{css}</style>{h}',[d for _,d,_ in ic]
if __name__=='__main__':
    cik=os.environ.get('CIKTI','data/medreseler/pdf')
    for c in map(int,sys.argv[1:] or range(1,len(CILT)+1)):
        sy={}
        with sync_playwright() as p:
            for tur in(1,2):
                b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None);g=b.new_page();g.set_default_timeout(1500000)
                H,L=cilt(c,sy);f=f'/tmp/nesefi-{c}.html';open(f,'w',encoding='utf8').write(H);g.goto('file://'+f);g.evaluate('document.fonts.ready')
                B=g.pdf(prefer_css_page_size=True,print_background=True,outline=tur==2,tagged=False);b.close()
                R=PdfReader(io.BytesIO(B));Nd=R.named_destinations;sy={d:R.get_destination_page_number(Nd[k])+1 for d in L for k in(d,'/'+d) if k in Nd}
        open(f'{cik}/nesefi-{c}.pdf','wb').write(B);print(c,CILT[c-1][0],len(R.pages),'sayfa',len(B)//1024,'KB',flush=True)
