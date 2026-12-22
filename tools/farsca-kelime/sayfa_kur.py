"""farsca-kelime.html'i kurar: görünüm, yazı tipi ve ses farsca-unite.html'den, sekmeler _sekmeler.js'ten gelir."""
import os
K=os.path.dirname(os.path.abspath(__file__));R=K+'/../../'
h=open(R+'farsca-unite.html').read();e=open(R+'ingilizce-kelime.html').read()
bas=h[:h.index('<header>')]
css="\n/* ---- kelime serisi ---- */"+e[e.index("\n.kalk{"):e.index('</style>')]+"""
.r2{display:flex!important}.rozet{display:inline-block!important}
.kalk .en.fa,.kalk>b.fa{display:block;text-align:right}.kalk>b.fa{font-size:20px}.kalk button .okn{text-align:right}
.sat .okn,.ornk .okn{text-align:left}.kel .w .okn{display:inline-block;margin-left:8px}
.tan.fa{font-size:16px;line-height:1.8}.sec.drm.fa button{text-align:right}.ipucu .fa{font-size:16px}
.soru .k.fa .no{float:none}.sv .svb{display:block}.sv .svb.on,.sv .svb.on b,.sv .svb.on p,.sv .svb.on .sy{color:var(--uz)!important}
"""
def d(s,a,b):
    assert a in s,a
    return s.replace(a,b,1)
bas=d(bas,'<title>Farsça Ders Kitabı (Elifbâ–C2) · el-Mihrâb</title>','<title>Farsça Kelime Hazinesi · el-Mihrâb</title>')
i=bas.index('<meta name="description"');bas=bas[:i]+'<meta name="description" content="Hikâye ve diyaloglarla Farsça kelime: her ünitede 20 kelime, sesli hikâye, okuma metni ve test.">'+bas[bas.index('\n',i):]
bas=d(bas,'</style>',css+'</style>')
js=h[h.index("(function(){\n'use strict';"):];ust=js[:js.index('/* ---------- Harita')]
ust=d(ust,"var KEY='fa.ders.v1'","var KEY='fark.v1'");ust=d(ust,"S.og=S.og||{};","S.og=S.og||{};S.zor=S.zor||{};")
a=ust.index('function yds()');b=ust.index('function ilerleme');ust=ust[:a]+ust[b:]
a=ust.index('function okVar()');b=ust.index('\n',a);ust=ust[:a]+'function okVar(){return true}'+ust[b:]
ust=d(ust,"if(b)sekme(+b.dataset.s,true)","if(b)sekme(+b.dataset.s)")
ust=d(ust,"for(var k in d)if(k.charAt(0)!=='_')n++;",'for(var k in d)if(/^[thik]\\d/.test(k))n++;')
govde="""<header><div class="ic"><div class="r1"><div class="mrk"><a class="geri" href="diller.html#farsca" aria-label="Geri">‹</a><div class="logo fa" style="font-size:18px;direction:rtl">گنج</div><div><h1 class="d">Farsça Kelime Hazinesi <span class="rozet" id="svR">B1</span></h1><p>Hikâye ve diyaloglarla Farsça kelime</p></div></div><div class="dug" id="dug"></div></div>
"""+e[e.index('<button type="button" class="unS" data-har>'):e.index("<script>\n(function(){\n'use strict';")]
son=h[h.rindex('</script>',0,h.index('<script src="hesap-ayar.js')):]
govde=d(govde,'<button data-s="1">1. 20 Kelime</button><button data-s="2">2. Kalıplar &amp; Alıştırma</button><button data-s="3">3. Diyaloglar</button><button data-s="4">4. Hikâye &amp; Okuma</button><button data-s="5">5. Test &amp; Tekrar</button>','<button data-s="1">1. 20 Kelime</button><button data-s="4">2. Hikâye &amp; Okuma</button><button data-s="5">3. Test &amp; Tekrar</button>')
open(R+'farsca-kelime.html','w').write(bas+govde+'<script>\n'+ust+open(K+'/_sekmeler.js').read()+'\n'+son)
