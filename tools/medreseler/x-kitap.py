"""26 Aralık 2026'da eklenen on kitabın X görselleri: play/x-2026-12-26/*.jpg
Kullanım (depo kökünden): python3 tools/medreseler/x-kitap.py <klasör>   klasörde <kitap>.png (kapak) ve <kitap>-t.png (telefon ekranı) bulunur; Amiri sistemde kurulu olmalı."""
import sys,base64
from playwright.sync_api import sync_playwright
G=sys.argv[1].rstrip('/')+'/';C='play/x-2026-12-26/'
d=lambda f,t:f'data:{t};base64,'+base64.b64encode(open(f,'rb').read()).decode()
im=lambda n:d(G+n+'.png','image/png')
ZEMIN={'n':('#1f6b50','#0d3a2b','#072219'),'s':('#7a2a35','#451520','#260a11'),'f':('#27557a','#12304a','#08192a')}  # nahiv yeşil, sarf bordo, fıkıh lacivert
CSS=f"@font-face{{font-family:Se;src:url({d('fonts/mx-serif.woff2','font/woff2')});font-weight:200 900}}@font-face{{font-family:Sa;src:url({d('fonts/mx-sans.woff2','font/woff2')});font-weight:200 900}}"+"""
*{box-sizing:border-box;margin:0}body{width:1600px;height:900px;overflow:hidden;font-family:Sa;color:#f7f0dc;position:relative}
.ds{position:absolute;inset:0;opacity:.07}.cv{position:absolute;inset:26px;border:2px solid #d9b45f;border-radius:10px}.cv::after{content:"";position:absolute;inset:7px;border:1px solid #d9b45f88;border-radius:5px}
.al{color:#e9c97a}.yz{position:absolute;left:92px;top:84px;width:800px}
.ar{font:700 60px/1.45 Amiri;color:#e9c97a;direction:rtl;text-align:left}h1{font:700 74px/1.06 Se;letter-spacing:-.5px;margin-top:2px}.my{font:500 31px/1.3 Sa;color:#cfd6c6;margin-top:12px}
.kn{font:700 47px/1.2 Se;color:#e9c97a;margin-top:38px}.ac{font:500 34px/1.42 Sa;color:#efe8d3;margin-top:14px}
.sy{position:absolute;left:92px;bottom:176px;display:flex;gap:46px}.sy b{display:block;font:700 54px/1 Se;color:#fff}.sy span{font:500 27px/1.2 Sa;color:#cfd6c6;display:block;margin-top:7px}
.im{position:absolute;left:92px;bottom:78px;font:700 42px/1 Sa;color:#e9c97a}.im span{font:600 31px/1 Sa;color:#f7f0dc;margin-left:26px}
.kp{border-radius:9px;box-shadow:0 26px 48px #000b,0 0 0 1px #0006}.tl{position:absolute;border-radius:44px;border:9px solid #0a0f0c;outline:2px solid #d9b45f88;overflow:hidden;box-shadow:0 36px 70px #000b;background:#fff}.tl img{display:block;width:100%}
"""
def zemin(r):
    a,b,c=ZEMIN[r];return f'<style>body{{background:radial-gradient(1100px 800px at 74% 45%,{a} 0,{b} 55%,{c} 100%)}}</style><svg class="ds" width="1600" height="900"><defs><pattern id="a" width="120" height="120" patternUnits="userSpaceOnUse"><g fill="none" stroke="#f2d48a" stroke-width="1.6"><rect x="30" y="30" width="60" height="60"/><rect x="30" y="30" width="60" height="60" transform="rotate(45 60 60)"/><path d="M60 0v18M60 102v18M0 60h18M102 60h18"/></g></pattern></defs><rect width="1600" height="900" fill="url(#a)"/></svg><div class="cv"></div>'
# anahtar, zemin, ad, Arapça ad, müellif, kanca, açıklama, sayılar
K=[('nacur','n','Nazmü’l-Âcurrûmiyye','نظم الآجرومية','Muhammed b. Übbe et-Tevâtî · ö. 1160/1747','Nahvin temeli ezberde kalsın','Âcurrûmiyye’nin kaideleri beyit beyit:<br>kelâm, i‘râb, merfû‘, mansûb ve mecrûrlar.',[('154','beyit'),('33','ünite'),('208','sayfa PDF')]),
('mutem','n','Mütemmimetü’l-Âcurrûmiyye','متممة الآجرومية','Hattâb er-Ruaynî · ö. 954/1547','Âcurrûmiyye bitti, sırada bu var','Küçük metinle büyük nahiv kitapları<br>arasındaki köprü; kaideler âyetlerle.',[('72','ünite'),('601','sayfa PDF')]),
('ezheriyye','n','Şerhu’l-Ezheriyye','شرح الأزهرية','Hâlid el-Ezherî · ö. 905/1499','Nahvi oku, sûrelerde uygula','Kelâmın tarifinden cümlelere kadar nahiv;<br>sonunda Fâtiha ve kısa sûrelerin i‘râbı.',[('72','ünite'),('660','sayfa PDF')]),
('samediyye','n','es-Samediyye','الفوائد الصمدية','Bahâeddîn el-Âmilî · ö. 1031/1622','Özlü bir metinde bütün nahiv','İsimler, fiiller, cümleler ve edatlar:<br>beş bölümde derli toplu nahiv.',[('55','ünite'),('487','sayfa PDF')]),
('lamiye','s','Lâmiyyetü’l-ef‘âl','لامية الأفعال','İbn Mâlik · ö. 672/1274','Fiilleri beyitlerle ezberle','Elfiyye müellifinden sarf manzumesi:<br>bâblar, masdarlar, ism-i fâil, âlet ismi.',[('114','beyit'),('35','ünite'),('201','sayfa PDF')]),
('fusulekb','s','Fusûl-i Ekberî','فصول اکبری','Ali el-Ekber el-İlâhâbâdî · ö. 1090/1679','Bâb değişince mânâ nasıl değişir?','Hint medreselerinin Farsça sarf kitabı:<br>bâbların hususiyetleri, i‘lâl ve idgam.',[('51','ünite'),('372','sayfa PDF')]),
('ahdari','f','Muhtasarü’l-Ahdarî','مختصر الأخضري','Abdurrahmân el-Ahdarî · ö. 983/1575','Namazda yanılınca ne yapılır?','Mâlikî fıkhının ilk metni: tahâret, namaz<br>ve bütün hâlleriyle sehiv secdesi.',[('36','ünite'),('258','sayfa PDF')]),
('asmavi','f','el-Aşmâviyye','العشماوية','Abdülbârî el-Aşmâvî · X/XVI. yüzyıl','Abdestten oruca, sırayla','Kısa bir Mâlikî ilmihali: abdest, gusül,<br>namaz, cuma, cenaze ve oruç.',[('28','ünite'),('212','sayfa PDF')]),
('mursid','f','el-Mürşidü’l-muîn','المرشد المعين','İbn Âşir · ö. 1040/1631','Akaid, fıkıh ve tasavvuf bir arada','Eş‘arî akaidi, Mâlikî fıkhı ve Cüneyd-i<br>Bağdâdî’nin yolu, tek manzumede.',[('317','beyit'),('46','ünite'),('296','sayfa PDF')]),
('safsalat','f','Sefînetü’s-salât','سفينة الصلاة','Abdullah b. Ömer el-Hadramî · ö. 1265/1849','Namazın sağlam olsun','Küçük bir Şâfiî metni: namazın şartları,<br>rükünleri, bozanları ve sünnetleri.',[('24','ünite'),('167','sayfa PDF')])]
UZ=' style="font-size:55px;white-space:nowrap;margin-top:12px"'
def bir(k,z,ad,ar,my,kn,ac,sy):
    return zemin(z)+f'<div class="yz"><p class="ar">{ar}</p><h1{UZ if len(ad)>21 else ""}>{ad}</h1><p class="my">{my}</p><p class="kn">{kn}</p><p class="ac">{ac}</p></div><div class="sy">'+''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in sy)+f'</div><p class="im">el-mihrab.com<span>Ücretsiz</span></p><img class="kp" src="{im(k)}" style="position:absolute;left:842px;top:196px;height:478px"><div class="tl" style="left:1190px;top:88px;width:334px;height:724px;transform:rotate(2deg)"><img src="{im(k+"-t")}"></div>'
top=zemin('n')+'<h2 style="position:absolute;left:0;right:0;top:58px;text-align:center;font:700 58px/1.1 Se">Medrese’ye <span class="al">10 yeni kitap</span> eklendi</h2><div style="position:absolute;left:84px;right:84px;top:150px;display:grid;grid-template-columns:repeat(5,1fr);gap:20px 10px">'+''.join(f'<div style="text-align:center"><img class="kp" src="{im(x[0])}" style="height:254px"><p style="font:650 {24 if len(x[2])>21 else 27}px/1.2 Sa;margin-top:9px;white-space:nowrap">{x[2]}</p></div>' for x in K)+'</div><p style="position:absolute;left:0;right:0;bottom:60px;text-align:center;font:700 31px Sa;color:#e9c97a">Nahiv, sarf ve fıkıh · Metin, tercüme ve şerh · Ücretsiz · el-mihrab.com</p>'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1600,'height':900},device_scale_factor=2)
    for i,(n,h) in enumerate([('toplu',top)]+[(x[0],bir(*x)) for x in K]):
        g.set_content(f'<!doctype html><meta charset=utf-8><style>{CSS}</style>{h}');g.evaluate('document.fonts.ready');g.wait_for_timeout(250)
        y=g.evaluate("()=>{const a=document.querySelector('.yz'),s=document.querySelector('.sy'),w=[...document.querySelectorAll('.yz>*')].map(e=>{const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().right});return a?[Math.round(s.getBoundingClientRect().top-a.getBoundingClientRect().bottom),Math.round(Math.max(...w))]:0}")
        print(n,y);g.screenshot(path=f'{C}{i:02d}-{n}.jpg',type='jpeg',quality=90)
