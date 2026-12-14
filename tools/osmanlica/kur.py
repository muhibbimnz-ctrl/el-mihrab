# osmanlica-unite.html = Selîka (arapca-unite.html) sayfasının Osmanlıca uyarlaması. Çalıştır: python3 tools/osmanlica/kur.py
import json,re,os,subprocess,sys,glob
K=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
AD=["Elif: a sesi","Elif: e sesi","Bitişen ve bitişmeyen harfler","He: e ve a","He: kelime sonu","Vav: o, ö","Vav: u, ü","Ye: ı, i",
"Ye: diğer kullanımlar","Okutucular: tekrar","Kef çeşitleri","Kalın ve ince ünsüzler","Sad ve tı","Çokluk ve iyelik ekleri",
"Hâl ekleri","Zamirler","İşaret sözleri","Fiil: mastar","Geçmiş zaman","Şimdiki ve geniş zaman","Gelecek zaman ve emir",
"Rakamlar ve tarih","Arapça-Farsça asıllı kelimeler","A1 tekrar: ilk metinler"]
json.dump({"seviyeler":[{"id":"A1","ad":"Başlangıç"}],"uniteler":[dict(id="a1-%02d"%(i+1),seviye="A1",no=i+1,ad=a,konu=a,**({"dosya":"a1-%02d.json?v=3"%(i+1)} if os.path.exists(os.path.join(K,"tools/osmanlica/a1_%02d.py"%(i+1))) else {})) for i,a in enumerate(AD)]},
 open(os.path.join(K,"data/osmanlica-ders/harita.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
for f in sorted(glob.glob(os.path.join(K,"tools/osmanlica/a1_*.py"))): subprocess.check_call([sys.executable,f])
h=open(os.path.join(K,"arapca-unite.html"),encoding="utf-8").read()
def R(a,b,n=0):
    global h
    assert a in h,("bulunamadı",a); h=h.replace(a,b) if not n else h.replace(a,b,n)
# ses: tarayıcının Türkçe sesiyle okunuş okunur
i=h.index("var sy=window.speechSynthesis");j=h.index("/* ---------- Harekeler")
h=h[:i]+r"""var sy=window.speechSynthesis||null,calan=null,MAP={};
function haritala(d){MAP={};(function gez(x){if(Array.isArray(x)){
  var a=x.filter(function(v){return typeof v==='string'&&v});for(var i=0;i+1<a.length;i++)if(/[؀-ۿ]/.test(a[i])&&!/[؀-ۿ]/.test(a[i+1]))esle(a[i],a[i+1]);x.forEach(gez)}
 else if(x&&typeof x==='object'){if(x.k)esle(x.k,x.ok);if(x.ornek)esle(x.ornek,x.ornekOk);if(x.tanim)esle(x.tanim,x.tanimTr);if(x.s&&x.tr)esle(x.s,x.tr);Object.keys(x).forEach(function(k){gez(x[k])})}})(d)}
function temiz(s){return s.replace(/[.,!?؟،:«»]/g,'')}
function esle(o,l){MAP[o]=l;var a=o.split(/\s+/),b=l.split(/\s+/);if(a.length===b.length)a.forEach(function(w,i){MAP[temiz(w)]=temiz(b[i])})}
function latin(t){return MAP[t]||String(t).split(/\s+/).map(function(w){return MAP[temiz(w)]||''}).join(' ')}
function dur(){if(sy)try{sy.cancel()}catch(e){}calan=null}
function oku(q){dur();if(!sy){toast('Bu cihazda ses yok');return}
 q.forEach(function(x){var u=new SpeechSynthesisUtterance(latin(Array.isArray(x)?x[0]:x));u.lang='tr-TR';u.rate=DilDers.hz()*0.9;sy.speak(u)})}
"""+h[j:]
R("KEY='ar.ders.v1'","KEY='os.ders.v1'"); R("KOK='data/arapca-ders/'","KOK='data/osmanlica-ders/'")
R("if(S.ok==null)S.ok=true","if(S.ok==null)S.ok=false")
R("getir(KOK+'harita.json')","getir(KOK+'harita.json?v=3')")
R(".then(function(d){U=d;",".then(function(d){U=d;haritala(d);")
# Osmanlıca harfler (پ چ گ ی …) ve ekli kelimeler
i=h.index("function vurgula(t){");j=h.index("function s5(){")
h=h[:i]+r"""function vurgula(t){var M={};U.kelimeler.forEach(function(k,i){k.bicim.forEach(function(b){M[b]=i})});
 return String(t).split(/([ء-يٱ-ۓ‌]+)/).map(function(p){return M[p]==null?esc(p):'<span class="hk" data-hk="'+M[p]+'">'+esc(p)+'</span>'}).join('')}
"""+h[j:]
R("""<span class="tr">'+esc(q.tr)+'</span>'""","""<span class="okn">'+esc(q.tr)+'</span>'""")
R("""'<div class="trp"><b>TR Türkçe Çeviri'""","""(p[1]?'':'<!--')+'<div class="trp"><b>TR Türkçe Çeviri'""")
R("""+esc(p[1])+'</div></div>'""","""+esc(p[1])+'</div>'+(p[1]?'':'-->')+'</div>'""")
R("<title>Selîka · Arapça Dersler (Elifbâ–C2) · el-Mihrâb</title>","<title>Osmanlıca Dersleri · el-Mihrâb</title>")
h=re.sub(r'<meta name="description"[^>]*>','<meta name="description" content="Osmanlı Türkçesi: kaideler, diyalog, okuma, kelimeler ve hikâye.">',h)
h=re.sub(r'<div><h1 class="d">Selîka.*?</p></div>','<div><h1 class="d">Osmanlıca</h1></div>',h,flags=re.S)
R('direction:rtl">س</div>','direction:rtl">ع</div>')
R("Arapça sağdan sola okunur.","Osmanlıca sağdan sola okunur. Okunuşu görmek için «Okunuş» düğmesine dokun.")
h=re.sub(r' <span class="fa">[؀-ۿ]+</span>','',h)
R("Arapça tanımını","Osmanlıca tanımını"); R("Arapça tanımı oku","Osmanlıca tanımı oku")
R("Arapça kelimeler harekesiz","Kelimeler harekesiz")
h=re.sub(r'<button class="db" id="hrB".*?</button>','<button class="db" id="hrB" style="display:none"><span></span></button>',h,flags=re.S)
R("</style>",".tr:empty,.tr2{display:none!important}\n.tbl table{width:100%!important;min-width:0!important}.tbl th,.tbl td{padding:7px 4px!important;text-align:center!important;white-space:normal!important;min-width:0!important;width:auto!important}.tbl .fa{font-size:19px}\n</style>",1)
open(os.path.join(K,"osmanlica-unite.html"),"w",encoding="utf-8").write(h)
