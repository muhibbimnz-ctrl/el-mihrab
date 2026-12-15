"""ingilizce-kelime.html'i kurar: görünüm ve ortak kod ingilizce-unite.html'den, sekmeler _sekmeler.js'ten gelir."""
import os
K=os.path.dirname(os.path.abspath(__file__));R=K+'/../../'
h=open(R+'ingilizce-unite.html').read()
bas=h[:h.index('<header>')]
t='<title>İngilizce Ders Kitabı · el-Mihrâb</title>';assert t in bas
css="""
.kalk{border:1px solid var(--cizgi);background:var(--alt);border-radius:16px;padding:11px 13px}
.kalk>b{display:block;color:var(--ind);font-size:17px;font-weight:800}
.kalk button{display:block;width:100%;text-align:left;padding:7px 0;border-top:1px solid var(--cizgi);margin-top:6px}
.kalk .en{display:block;font-size:16px}.kalk .tr{margin-top:3px}
.sat .dinle{padding:9px 11px}.soru .k .bos{margin:0 4px}
.esl button{overflow-wrap:anywhere}.sec.drm button{width:100%;text-align:left}.gnot{margin:0}
"""
bas=bas.replace(t,'<title>İngilizce 4000 Kelime · el-Mihrâb</title>').replace('</style>',css+'</style>',1)
js=h[h.index("(function(){\n'use strict';"):];ust=js[:js.index('/* ---------- Harita')]
def d(a,b):
    global ust
    assert a in ust,a
    ust=ust.replace(a,b)
d("var KEY='ing.v1'","var KEY='ingk.v1'");d("S.og=S.og||{};","S.og=S.og||{};S.zor=S.zor||{};")
a=ust.index('function toplamGorev');b=ust.index('function ilerleme');ust=ust[:a]+ust[b:]
d("if(b)sekme(+b.dataset.s,true)","if(b)sekme(+b.dataset.s)")
govde="""<header><div class="ic"><div class="r1"><div class="mrk"><a class="geri" href="diller.html#ingilizce" aria-label="Geri">‹</a><div class="logo d">4K</div><div><h1 class="d">İngilizce 4000 Kelime <span class="rozet" id="svR">A1</span></h1><p>Hikâye ve diyaloglarla A1’den C1’e 4000 kelime</p></div></div><div class="dug" id="dug"></div></div>
<button type="button" class="unS" data-har><span id="unA">Üniteler</span><b>☰ Ünite seç</b></button>
<div class="r2"><span>Ünite ilerlemesi:</span><div class="bar"><i id="bar"></i></div><span id="yuz">0%</span></div></div></header>
<nav class="sek" id="sek"><div class="ib"><button data-s="1">1. 20 Kelime</button><button data-s="2">2. Kalıplar &amp; Alıştırma</button><button data-s="3">3. Diyaloglar</button><button data-s="4">4. Hikâye &amp; Okuma</button><button data-s="5">5. Test &amp; Tekrar</button></div></nav>
<main id="m"><div class="yuk">Yükleniyor…</div></main>
<div class="pen" id="pen"><div class="pk"><div class="pb"><div id="penB"></div><button class="kap" id="penK" aria-label="Kapat">✕</button></div><div class="pi" id="penI"></div></div></div><div class="toast" id="toast"></div>
"""
son=h[h.rindex('</script>',0,h.index('<script src="hesap-ayar.js')):]
open(R+'ingilizce-kelime.html','w').write(bas+govde+'<script>\n'+ust+open(K+'/_sekmeler.js').read()+son)
