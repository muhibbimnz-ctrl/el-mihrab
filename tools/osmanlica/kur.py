# osmanlica-unite.html = Selîka (arapca-unite.html) sayfasının Osmanlıca uyarlaması.
# Çalıştır: python3 tools/osmanlica/kur.py   (üniteleri denetler, JSON'ları ve sayfayı yazar)
# Bir ünitenin verisi değişince SURUM'deki sayısını artır; sw.js sürümünü de artır.
import json,re,os,subprocess,sys,glob
D=os.path.dirname(os.path.abspath(__file__));K=os.path.abspath(os.path.join(D,"..",".."))
sys.path.insert(0,D);import harita
SURUM={"u-13":4,"u-14":2,"u-15":2,"u-16":2,"u-48":3}
for f in sorted(glob.glob(os.path.join(D,"u_*.py"))): subprocess.check_call([sys.executable,f])
acik={"u-"+os.path.basename(f)[2:4]:SURUM.get("u-"+os.path.basename(f)[2:4],1) for f in glob.glob(os.path.join(D,"u_*.py"))}
HR=harita.harita(acik);NB=len(HR["seviyeler"]);NU=len(HR["uniteler"])
json.dump(HR,open(os.path.join(K,"data/osmanlica-ders/harita.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
HV=sum(acik.values())+len(acik)
h=open(os.path.join(K,"arapca-unite.html"),encoding="utf-8").read()
def R(a,b,n=0):
    global h
    assert a in h,("bulunamadı",a); h=h.replace(a,b) if not n else h.replace(a,b,n)
# ses: Osmanlıca metnin okunuşu tarayıcının Türkçe sesiyle okunur
i=h.index("var sy=window.speechSynthesis");j=h.index("/* ---------- Harekeler")
h=h[:i]+r"""var sy=window.speechSynthesis||null,calan=null,MAP={};
var OSM=/[؀-ۿ]/;
function haritala(d){MAP={};(function gez(x){if(Array.isArray(x)){
  var a=x.filter(function(v){return typeof v==='string'});for(var i=0;i+1<a.length;i++)if(OSM.test(a[i])&&a[i+1]&&!OSM.test(a[i+1]))esle(a[i],a[i+1]);x.forEach(gez)}
 else if(x&&typeof x==='object'){if(x.k)esle(x.k,x.ok);if(x.ornek)esle(x.ornek,x.ornekOk);if(x.tanim)esle(x.tanim,x.tanimTr);if(x.s&&x.tr)esle(x.s.replace('___',x.c?x.c[x.d]:''),x.tr);Object.keys(x).forEach(function(k){gez(x[k])})}})(d)}
function temiz(s){return s.replace(/[.,!?؟،:;«»"()]/g,'')}
function esle(o,l){if(!o||!l)return;MAP[o.trim()]=l;var a=o.trim().split(/\s+/),b=l.trim().split(/\s+/);if(a.length===b.length)a.forEach(function(w,i){if(!MAP[temiz(w)])MAP[temiz(w)]=temiz(b[i])})}
function latin(t){t=String(t).trim();if(!OSM.test(t))return t;return MAP[t]||t.split(/\s+/).map(function(w){return MAP[temiz(w)]||''}).join(' ')}
function dur(){if(sy)try{sy.cancel()}catch(e){}calan=null}
function oku(q){dur();if(!sy){toast('Bu cihazda ses yok');return}
 q.forEach(function(x){var t=latin(Array.isArray(x)?x[0]:x);if(!t.trim())return;var u=new SpeechSynthesisUtterance(t);u.lang='tr-TR';u.rate=DilDers.hz()*0.9;sy.speak(u)})}
"""+h[j:]
R("function hrSerbest(){","function hrSerbest(){return false;")
R("KEY='ar.ders.v1'","KEY='os.ders.v2'"); R("KOK='data/arapca-ders/'","KOK='data/osmanlica-ders/'")
R("getir(KOK+'harita.json')","getir(KOK+'harita.json?v=%d')"%HV)
R(".then(function(d){U=d;",".then(function(d){U=d;haritala(d);")
# hikâyede hedef kelime vurgusu: Osmanlıca harfler (پ چ ژ گ ڭ ی) ve ekli biçimler
i=h.index("function vurgula(t){");j=h.index("function s5(){")
h=h[:i]+r"""function vurgula(t){var M={};U.kelimeler.forEach(function(k,i){[k.k].concat(k.bicim||[]).forEach(function(b){M[b]=i})});
 return String(t).split(/([ء-يٱ-ۓڭ‌]+)/).map(function(p){return M[p]==null?esc(p):'<span class="hk" data-hk="'+M[p]+'">'+esc(p)+'</span>'}).join('')}
"""+h[j:]
# boşluk ve soru altındaki satır: okunuş
R("""<span class="tr">'+esc(q.tr)+'</span>'""","""<span class="okn">'+esc(q.tr)+'</span>'""")
# paragraf: Türkçe sadeleştirme boşsa kutuyu gösterme
R("""'<div class="trp"><b>TR Türkçe Çeviri'""","""(p[1]?'':'<!--')+'<div class="trp"><b>TR Bugünkü Türkçesi'""")
R("""+esc(p[1])+'</div></div>'""","""+esc(p[1])+'</div>'+(p[1]?'':'-->')+'</div>'""")
R("<title>Arapça Ders Kitabı (Elifbâ–C2) · el-Mihrâb</title>","<title>Osmanlıca Ders Kitabı · el-Mihrâb</title>")
h=re.sub(r'<meta name="description"[^>]*>','<meta name="description" content="Sıfırdan Osmanlı Türkçesi: harfler, imlâ, Türkçe ekler, Arapça ve Farsça unsurlar, metin okuma, rik\'a. %d ünite.">'%NU,h)
h=re.sub(r'<div><h1 class="d">Arapça Ders Kitabı.*?</p></div>','<div><h1 class="d">Osmanlıca Ders Kitabı</h1><p>Sıfırdan metin okumaya %d bölüm, %d ünite · kaide, diyalog, okuma, hikâye, her ünitede 20 kelime</p></div>'%(NB,NU),h,flags=re.S)
R('href="diller.html#arapca" aria-label="Geri"','href="diller.html" aria-label="Geri"')
R('direction:rtl">س</div>','direction:rtl">ع</div>')
R("Arapça sağdan sola okunur.","Osmanlıca sağdan sola okunur. Altındaki Latin harfli satır okunuşudur.")
h=re.sub(r' <span class="fa">[؀-ۿ]+</span>','',h)
h=re.sub(r' <span class="fa">[؀-ۿ ]+</span>','',h)
for a,b in [("Arapça tanımını","Osmanlıca tanımını"),("Arapça tanımı oku","Osmanlıca tanımı oku"),("Arapça kelimeler harekesiz","Kelimeler")]:
    if a in h: h=h.replace(a,b)
h=h.replace("TR Türkçe Çeviri","TR Bugünkü Türkçesi").replace("TR Çevirileri Aç/Kapat","Türkçesini Aç/Kapat")
h=re.sub(r'<button class="db" id="hrB".*?</button>','<button class="db" id="hrB" style="display:none"><span></span></button>',h,flags=re.S)
R("</style>",".tr:empty,.tr2{display:none!important}\n.tbl table{width:100%!important;min-width:0!important}.tbl th,.tbl td{padding:7px 4px!important;text-align:center!important;white-space:normal!important;min-width:0!important;width:auto!important}.tbl .fa{font-size:20px}\n</style>",1)
h=h.replace(">Seviyeler<",">Bölümler<")
R("</style>","""@font-face{font-family:"Aref Ruqaa";src:url(vendor/fonts/aref-ruqaa-400.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:"Aref Ruqaa";src:url(vendor/fonts/aref-ruqaa-700.woff2) format("woff2");font-weight:700;font-display:swap}
body.rika .fa:not(.nesih),body.rika .blok{font-family:"Aref Ruqaa","Noto Naskh Arabic",serif!important;font-weight:400!important}
#hatB{position:fixed;left:12px;bottom:86px;z-index:60;display:none;border:1px solid var(--cizgi);background:var(--kart);color:var(--ind);border-radius:999px;padding:8px 14px;font:700 13px/1 system-ui;box-shadow:0 4px 14px rgba(0,0,0,.12)}
body.hatli #hatB{display:block}
</style>""",1)
R("function hucre(x){return","function hucre(x){if(/^ن:/.test(x))return '<span class=\"fa nesih\" dir=\"rtl\">'+esc(x.slice(2))+'</span>';return")
R(".then(function(d){U=d;haritala(d);",".then(function(d){U=d;haritala(d);hatAyar();")
R("function unite(id){","""function hatAyar(){var b=document.getElementById('hatB'),r=U&&U.hat==='rika',n=false;try{n=localStorage.getItem('os.nesih')==='1'}catch(e){}
 if(!b){b=document.createElement('button');b.id='hatB';b.onclick=function(){var n=document.body.classList.contains('rika');try{localStorage.setItem('os.nesih',n?'1':'0')}catch(e){}hatAyar()};document.body.appendChild(b)}
 document.body.classList.toggle('hatli',r);document.body.classList.toggle('rika',r&&!n);b.textContent=r&&!n?'Nesih ile göster':"Rik'a ile göster"}
function unite(id){""")
open(os.path.join(K,"osmanlica-unite.html"),"w",encoding="utf-8").write(h)
print("sayfa yazıldı · açık ünite:",len(acik))
