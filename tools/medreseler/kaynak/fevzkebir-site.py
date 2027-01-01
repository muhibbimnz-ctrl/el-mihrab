"""fevzkebir'i siteye tanıtır (yalnız “Oku”, rumuzlu düzen; 5. bâb lugat cetveli).
Deneme: python3 tools/medreseler/kaynak/fevzkebir-site.py <klasör>  → medreseler.js ve medreseler.html'in denemelik kopyasını o klasöre yazar.
Yayında: … --yaz  → depodaki dosyaları değiştirir (yalnız sahibinin onayıyla). Tekrar çalıştırılabilir."""
import sys,re
if len(sys.argv)<2:sys.exit(__doc__)
HE='' if sys.argv[1]=='--yaz' else sys.argv[1].rstrip('/')+'/'
def d(s,a,b,n=1):
    if b in s:return s
    assert s.count(a)==n,(s.count(a),a[:80]);return s.replace(a,b)
s=open('medreseler.js',encoding='utf8').read()
if "'fevzkebir'" not in s:s=s.replace("'tuhfemurid']","'tuhfemurid','fevzkebir']")   # KELSIZ, SORUSUZ, YALNIZOKU, IKR, RUMUZLU ve satır içi listeler
s=d(s,"${o.sh?`<h3>${yz(o.sh)}</h3>`:ciftler(o)","${o.lg?lugat(o):o.sh?`<h3>${yz(o.sh)}</h3>`:ciftler(o)")
s=d(s,"(u==='t'?[o.t||'']:o[u]||[])","(u==='t'?[o.t||'',JSON.stringify([o.lg,o.sn])]:o[u]||[])")
s=d(s,"function serhCiz(","/* lugat cetveli (Fethu’l-habîr): kelime, mânâsı, âyeti; sebeb-i nüzûl ve rivayet ayrı satırdadır */const lugat=o=>`<div class=\"tbs\"><table class=\"lgt\"><tr><th scope=\"col\">Kelime</th><th scope=\"col\">Mânâsı</th><th scope=\"col\">Âyeti</th></tr>${o.lg.map(x=>`<tr><td><span class=\"ar nb\" lang=\"ar\">${e(x[1])}</span><small>${yz(x[3])}</small></td><td><span class=\"ar\" lang=\"ar\">${e(x[2])}</span><small>${yz(x[4])}</small></td><td>${e(x[0].replace(':','/'))}</td></tr>`+(o.sn||[]).filter(y=>y[0]===x[0]&&o.lg.findLast(z=>z[0]===x[0])===x).map(y=>`<tr class=\"lgs\"><td colspan=\"3\"><span class=\"ar\" lang=\"ar\">${e(y[1])}</span><small>${yz(y[2])}</small></td></tr>`).join('')).join('')}</table></div>`;\nfunction serhCiz(")
open(HE+'medreseler.js','w',encoding='utf8').write(s)
s=open('medreseler.html',encoding='utf8').read()
s=d(s,"/* üniteler ve alıştırma */","/* lugat cetveli (Fethu’l-habîr) */\n.sr .lgt td{padding:10px 6px}.sr .lgt .ar{display:block;direction:rtl;text-align:right;font-size:calc(var(--pt,25px)*.88);line-height:1.75;font-weight:400;color:var(--sar)}.sr .lgt .nb{color:var(--tel)}.sr .lgt small{display:block;font-size:15.500px;line-height:1.5;font-weight:400;color:var(--ink)}.sr .lgt td:first-child{width:37%}.sr .lgt td:last-child{width:1%;white-space:nowrap;color:var(--ink2);padding-top:18px}.sr .lgt .lgs td{white-space:normal;width:auto;padding:10px 12px;background:var(--soluk)}\n/* üniteler ve alıştırma */")
open(HE+'medreseler.html','w',encoding='utf8').write(s)
