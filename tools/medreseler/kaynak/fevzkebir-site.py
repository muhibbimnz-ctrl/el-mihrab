"""fevzkebir'i siteye tanıtır (SORUSUZ, rumuzlu düzen; 5. bâb lugat cetveli).
Deneme: python3 tools/medreseler/kaynak/fevzkebir-site.py <klasör>  → medreseler.js ve medreseler.html'in denemelik kopyasını o klasöre yazar.
Yayında: … --yaz  → depodaki dosyaları değiştirir (yalnız sahibinin onayıyla). Tekrar çalıştırılabilir."""
import sys,re
if len(sys.argv)<2:sys.exit(__doc__)
HE='' if sys.argv[1]=='--yaz' else sys.argv[1].rstrip('/')+'/'
def d(s,a,b,n=1):
    if b in s:return s
    assert s.count(a)==n,(s.count(a),a[:80]);return s.replace(a,b)
s=open('medreseler.js',encoding='utf8').read()
if "'fevzkebir'" not in s:s=re.sub(r"(\[[^\[\]]*'tuhfemurid'[^\[\]]*)\]",r"\1,'fevzkebir']",s)   # KELSIZ, SORUSUZ, IKR, RUMUZLU ve satır içi listeler
s=d(s,"${o.sh?`<h3>${yz(o.sh)}</h3>`:(o.t||!o.su?ciftler(o):[])","${(o.lg||o.sn)&&!o.t?'':o.sh?`<h3>${yz(o.sh)}</h3>`:(o.t||!o.su?ciftler(o):[])")
s=d(s,"</p></div>`).join('')}${o.ar?`<p c","</p></div>`).join('')}${o.lg||o.sn?lugat(o):''}${o.ar?`<p c")   # metni de olan öbekte önce metin ve tercüme, sonra cetvel
s=d(s,"(u==='t'?[o.t||'']:o[u]||[])","(u==='t'?[o.t||'',JSON.stringify([o.lg,o.sn])]:o[u]||[])")
s=d(s,"function serhCiz(","/* lugat cetveli (Fethu’l-habîr): kelime, mânâsı, âyeti; sebeb-i nüzûl ve rivayet ayrı satırdadır */const lugat=o=>{const r=n=>(o.sn||[]).filter(y=>+y[3]===n).map(y=>`<tr class=\"lgs\"><td colspan=\"3\"><span class=\"ar\" lang=\"ar\">${e(y[1])}</span><small>${yz(y[2])}</small></td></tr>`).join('');return`<div class=\"tbs\"><table class=\"lgt\">${o.lg?`<tr><th scope=\"col\">Kelime</th><th scope=\"col\">Mânâsı</th><th scope=\"col\">Âyeti</th></tr>`:''}${r(0)+(o.lg||[]).map((x,i)=>`<tr><td><span class=\"ar nb\" lang=\"ar\">${e(x[1])}</span><small>${yz(x[3])}</small></td><td><span class=\"ar\" lang=\"ar\">${e(x[2])}</span><small>${yz(x[4])}</small></td><td>${e(x[0].replace(':','/'))}</td></tr>`+r(i+1)).join('')}</table></div>`};\nfunction serhCiz(")
open(HE+'medreseler.js','w',encoding='utf8').write(s)
s=open('medreseler.html',encoding='utf8').read()
s=d(s,"/* üniteler ve alıştırma */","/* lugat cetveli (Fethu’l-habîr) */\n.sr .lgt td{padding:10px 6px}.sr .lgt .ar{display:block;direction:rtl;text-align:right;font-size:calc(var(--pt,25px)*.88);line-height:1.75;font-weight:400;color:var(--sar)}.sr .lgt .nb{color:var(--tel)}.sr .lgt small bdi.ar{display:inline;font-size:1.3em;line-height:1;color:inherit}.sr .lgt small{display:block;font-size:15.500px;line-height:1.5;font-weight:400;color:var(--ink)}.sr .lgt td:first-child{width:37%}.sr .lgt td:last-child{width:1%;white-space:nowrap;color:var(--ink2);padding-top:18px}.sr .lgt .lgs td{white-space:normal;width:auto;padding:10px 12px;background:var(--soluk)}\n/* üniteler ve alıştırma */")
open(HE+'medreseler.html','w',encoding='utf8').write(s)
# kitabın künyedeki sayıları: ünite, tahmini dakika (öbür geniş şerhli kitaplardaki ölçü: dosyadaki kelime / 45,5), metnin kelimesi
import json
def say(o):return len(o.split()) if isinstance(o,str) else sum(map(say,o.values() if isinstance(o,dict) else o)) if isinstance(o,(list,dict)) else 0
U=json.load(open('data/medreseler/serh/fevzkebir.json',encoding='utf8'));M=json.load(open('data/medreseler/metin/fevzkebir.json',encoding='utf8'))
s=open('medreseler-veri.js',encoding='utf8').read()
for ad,n in (('OKU',len(U)),('SERH',round(say(U)/45.5)),('KEL',say(M))):
    m=re.search(r'const '+ad+r'=(\{.*?\})',s);o=json.loads(m[1]);o['fevzkebir']=n
    s=s[:m.start(1)]+json.dumps(dict(sorted(o.items())) if list(json.loads(m[1]))==sorted(json.loads(m[1])) else o,separators=(',',':'))+s[m.end(1):]
open(HE+'medreseler-veri.js','w',encoding='utf8').write(s)
s=open('medrese-ana-veri.js',encoding='utf8').read()
s=d(s,'fevzkebir|el-Fevzü’l-kebîr|الفوز الكبير|10|0',f'fevzkebir|el-Fevzü’l-kebîr|الفوز الكبير|10|{len(U)}');open(HE+'medrese-ana-veri.js','w',encoding='utf8').write(s)
s=open('calismalar.js',encoding='utf8').read()
s=d(s,'  ["teshilt","et-Teshîl li-ulûmi’t-tenzîl","التسهيل لعلوم التنزيل",440]],',f'  ["teshilt","et-Teshîl li-ulûmi’t-tenzîl","التسهيل لعلوم التنزيل",440],\n  ["fevzkebir","el-Fevzü’l-kebîr","الفوز الكبير",{len(U)}]],');open(HE+'calismalar.js','w',encoding='utf8').write(s)
