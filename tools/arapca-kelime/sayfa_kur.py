"""arapca-kelime.html'i farsca-kelime.html'den kurar. 4 bölüm: 30 kelime + test, mini metinler, diyalog, hikâye.
C1'de (U.tahlil varsa) 3. bölüm Metin Tahlili, 4. bölüm Uzun Metin olur."""
import os,re
R=os.path.dirname(os.path.abspath(__file__))+'/../../'
h=open(R+'farsca-kelime.html').read();a=open(R+'arapca-unite.html').read()
def d(x,y,n=1):
    global h
    assert x in h,x[:90]
    h=h.replace(x,y) if n==0 else h.replace(x,y,n)
def blok(bas,son,y):
    global h
    i=h.index(bas);j=h.index(son,i);h=h[:i]+y+h[j:]
d('Farsça Kelime Hazinesi','Arapça Kelime Hazinesi',0)
i=h.index('<meta name="description"');h=h[:i]+'<meta name="description" content="Arapça kelime: her ünitede 30 kelime ve testi, mini metinler, diyalog ve hikâye.">'+h[h.index('\n',i):]
blok('<link rel="preconnect" href="https://fonts.googleapis.com">','\n',re.search(r'<link rel="preconnect" href="https://fonts.googleapis.com">.*',a).group(0))
h=re.sub(r'font-family:Vazirmatn,[^;}]*','font-family:"Noto Naskh Arabic",Amiri,"Traditional Arabic","Segoe UI",Tahoma,serif',h)
d('</style>','''.par p.fa{font-size:21px;line-height:2.2;text-align:right}.en.fa{font-size:20px;line-height:1.95}.kel .w .fa{font-size:24px;line-height:1.7}.ornk .e.fa{font-size:19px}
.ekb{font-size:13px;color:var(--sil);margin:2px 0}.ekb .fa{font-size:17px;color:var(--ink2)}.par .okn{display:block;text-align:left;margin:4px 0 6px;line-height:1.6}
.soru.ne .k{font-size:15.5px;line-height:1.5}.soru .k.buy{font-size:24px}#sek button[hidden]{display:none}
.tkn{font-size:13.5px;line-height:1.55;color:var(--ink2);margin:8px 0}.tkn a{color:var(--ind)}.lug{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:0 18px}
.lug div{display:flex;gap:10px;align-items:baseline;justify-content:space-between;border-bottom:1px solid var(--cizgi);padding:6px 0;font-size:14px;line-height:1.45}.lug .fa{font-size:19px;color:var(--ind);flex:none;max-width:55%}
.nt{border-top:1px solid var(--cizgi);padding:10px 0}.nt:first-of-type{border-top:0}.nt .fa{display:block;text-align:right;font-size:20px;line-height:1.9}.nt .fa.h{color:var(--ink2);font-size:17px}.nt p{margin:4px 0 0;font-size:14.5px;line-height:1.6}
</style>''')
d('diller.html#farsca','diller.html#arapca');d('>گنج<','>كَنْز<')
d('<p>Hikâye ve diyaloglarla Farsça kelime</p>','<p>Kelime, mini metin, diyalog ve hikâye</p>')
d('<button data-s="1">1. 20 Kelime</button><button data-s="4">2. Hikâye &amp; Okuma</button><button data-s="5">3. Test &amp; Tekrar</button>','<button data-s="1">1. 30 Kelime</button><button data-s="2">2. Mini Metinler</button><button data-s="3">3. Diyalog</button><button data-s="4">4. Hikâye</button>')
d("var KEY='fark.v1'","var KEY='arak.v1'");d('data/farsca-kelime/','data/arapca-kelime/',0)
# ses
d("cihazda Farsça (fa-IR) ses varsa o; yoksa internet sesi (api/ses: Dilara kadın, Farid erkek)","cihazda Arapça (ar-*) ses varsa o; yoksa internet sesi (api/ses?d=ar)")
d("return/^fa([-_]|$)/i.test(x.lang)||/persian|farsi|dilara|farid/i.test(x.name)","return/^ar([-_]|$)/i.test(x.lang)")
d("u.lang='fa-IR'","u.lang='ar-SA'");d("'api/ses?v='","'api/ses?d=ar&v='")
d('iPhone\'da ve çoğu telefonda Farsça cihaz','Çoğu telefonda Arapça cihaz');d('Farsça ses','Arapça ses',0)
d('/^[thik]\\d/','/^[tpdh]\\d/')
blok('function toplamGorev()','\n','''function toplamGorev(){return U.kelimeler.length+U.test.length+U.pasajSoru.length+ucuncu().sorular.length+U.hikaye.sorular.length}
function ucuncu(){return U.tahlil||U.diyaloglar[0]} /* 3. bölüm: A1-B1 diyalog, C1 metin tahlili */''')
blok('var SV=[','\n',"var SV=[['A1',40,1200,'1–20: başlangıç, 21–40: temel (A2)'],['B1',40,1200,'1–20: orta, 21–40: orta üstü (B2)'],['C1',40,1200,'İleri: klasik ve çağdaş metinler']];")
d("Ünite '+x.no+': '+esc(x.tr||x.ad)+'</b><p>'+fa(x.ad)+' · '+fa(x.kel)+'</p>","Ünite '+x.no+': '+esc(x.tr||x.ad)+'</b><p>'+fa(x.ad)+'</p>")
d("Hikâye: '+esc(U.hikaye.alan)+' · Metin: '+esc(U.bilgi.alan)+'","Konu: '+esc(U.alan)+'")
blok("/* 2 (kalıp, alıştırma)","\nfunction sonrakiBtn",'''var SAD0=['','30 Kelime','Mini Metinler','Diyalog','Hikâye'],SAD=SAD0;
function adlar(){SAD=U.tahlil?['','30 Kelime','Mini Metinler','Metin Tahlili','Uzun Metin']:SAD0;$$('#sek button').forEach(function(b){var n=+b.dataset.s;b.textContent=n+'. '+SAD[n]})}
function sira(){return U.pasaj.length?[1,2,3,4]:[1,3,4]}''')
blok('function navBtn(n)','\nfunction cumle','''function navBtn(n){var L=sira(),i=L.indexOf(n);return '<div class="alt3"><div>'+(i>0?'<button class="once" data-sk="'+L[i-1]+'">← Önceki</button>':'')+'</div><div class="sag">'+(i<L.length-1?'<button class="sonra" data-sk="'+L[i+1]+'">Sonraki: '+esc(SAD[L[i+1]])+' →</button>':sonrakiBtn())+'</div></div>'}
function sekme(n){dur();if(sira().indexOf(n)<0)n=n===2?3:1;SEK=n;adlar();G.yaz(UID,n);S.sek=n;kaydet();$$('#sek button').forEach(function(b){b.hidden=sira().indexOf(+b.dataset.s)<0;var on=+b.dataset.s===n;b.classList.toggle('on',on);if(on)b.parentNode.parentNode.scrollTo({left:b.offsetLeft-40,behavior:'smooth'})});
 m.innerHTML=uBas()+[s1,s2,s3,s4][n-1]();bagla();window.scrollTo(0,0)}''')
blok("(k.not?'<div class=\"ipucu\"","<div class=\"ornk\">","(k.ek?'<div class=\"ekb\">'+(k.t==='fiil'?'Muzâri: ':k.t==='sıfat'?'Müennes: ':k.t==='isim'?'Çoğul: ':'Tekil: ')+fa(k.ek)+' '+okn(k.ekOk)+'</div>':'')+'")
blok('function s1()','/* 4. Hikâye','''function s1(){var og=S.og[UID]||[],N=U.kelimeler.length,h='<section class="kart hero"><p class="bol">Bölüm 1 • Hedef kelimeler</p><h3 class="d">Bu ünitenin '+N+' kelimesi</h3><p>Kelimeyi dinle, anlamına ve örneğine bak. Test, kelimelerin hemen altında.</p><span class="say"><small>ÖĞRENİLEN</small><b>'+og.length+' / '+N+'</b></span>'+
 '<div class="fil"><div class="f"><button data-fil="t" class="'+(FIL==='t'?'on':'')+'">Tümü</button><button data-fil="o" class="'+(FIL==='o'?'on':'')+'">Öğrenilecek</button><button data-fil="b" class="'+(FIL==='b'?'on':'')+'">Öğrenildi ✓</button></div><button class="tg" data-tumkel>🔊 '+N+' kelimeyi sırayla dinle</button></div></section><div class="grid2" style="margin-bottom:16px">';
 var s='';U.kelimeler.forEach(function(k,i){var o=og.indexOf(i)>=0;if(FIL==='o'&&o||FIL==='b'&&!o)return;s+=kelKart(k,i)});
 h+=(s||'<div class="yuk" style="padding:30px 0">Bu listede kelime yok.</div>')+'</div><section class="kart"><p class="bol y">Kelime testi • '+U.test.length+' soru</p><h3 class="d">Manası ne? Bu nedir?</h3><p class="ack">Kelimenin manasını ya da tarif edilen kelimeyi seç.</p>';
 U.test.forEach(function(q,i){h+=testSoru(q,i)});return h+'</section>'+navBtn(1)}
function testSoru(q,i){var v=D()['t'+i],n=q.y==='n',o=karis([0,1,2],hash(UID+'t'+i)),c=function(j){return n?'<button dir="rtl" class="opt fa '+(v!=null&&j===0?'dog':'')+'" data-j="'+j+'">'+esc(q.c[j])+'</button>':'<button class="opt '+(v!=null&&j===0?'dog':'')+'" data-j="'+j+'">'+esc(q.c[j])+'</button>'};
 return '<div class="soru'+(n?' ne':'')+'" data-ts="'+i+'">'+(n?'<div class="k">'+(i+1)+'. '+esc(q.s)+' <b>Bu nedir?</b></div>':'<div style="display:flex;align-items:center;gap:8px"><span>'+(i+1)+'.</span>'+fa(q.s,'k buy')+'<b style="margin-left:auto;font-size:13px;color:var(--sil)">Manası ne?</b></div>')+'<div class="grid3'+(v!=null?' kil':'')+'" style="margin-top:8px">'+o.map(c).join('')+'</div></div>'}

/* 2. Mini metinler */
function par(p,i,n){return '<div class="par"><div class="ust2"><span>'+(n>1?'PARAGRAF '+(i+1)+' / '+n:'METİN')+'</span>'+dBtn(p[0])+'</div><p class="fa" dir="rtl">'+vurgula(p[0])+'</p>'+okn(p[2])+'<div class="trp"><b>TR:</b> '+esc(p[1])+'</div></div>'}
function s2(){var h='';U.pasaj.forEach(function(x,i){h+='<section class="kart"><p class="bol t">Mini metin '+(i+1)+' • '+esc(x.tur)+'</p><h3 class="d fa" dir="rtl" style="text-align:right">'+esc(x.baslik)+'</h3><p class="tr" style="margin:0 0 6px">'+esc(x.baslikTr)+'</p>'+x.paragraflar.map(function(p,j){return par(p,j,x.paragraflar.length)}).join('')+sorular([U.pasajSoru[i]],'p',i)+'</section>'});return h+navBtn(2)}

/* 3. Metin Tahlili (C1) */
function s3t(){var x=U.tahlil,n=x.paragraflar.length,h='<section class="kart"><p class="bol">Bölüm 3 • Metin Tahlili</p><h3 class="d fa" dir="rtl" style="text-align:right">'+esc(x.baslik)+'</h3><p class="tr" style="margin:0">'+esc(x.baslikTr)+'</p><p class="fa" dir="rtl" style="font-size:18px;text-align:right;margin:8px 0 0">'+esc(x.eser)+' — '+esc(x.muellif)+'</p><p class="tkn">'+esc(x.tanit)+'</p><div style="display:flex;gap:6px;flex-wrap:wrap;margin:8px 0"><button class="buyuk" data-tum="tahlil">🔊 Tamamını Dinle</button><button class="kucuk tr2" data-trtg>TR Çeviri</button></div>'+
 x.paragraflar.map(function(p,i){return par(p,i,n)}).join('')+'<p class="tkn"><b>Kaynak:</b> '+esc(x.kaynak)+' · <a href="'+esc(x.url)+'" target="_blank" rel="noopener">Şâmile’de aç</a><br>Metin Şâmile’den aynen alındı; harekeler ve tercüme tarafımızdan eklendi.</p></section>';
 h+='<section class="kart"><p class="bol t">Lügat • '+x.lugat.length+' kelime</p><h3 class="d">Zor Kelimeler</h3><div class="lug">'+x.lugat.map(function(k){return '<div>'+fa(k[0])+'<span>'+esc(k[1])+'</span></div>'}).join('')+'</div></section>';
 h+='<section class="kart"><p class="bol">İʿrâb • '+x.irab.length+' not</p><h3 class="d">Cümle Nasıl Kurulmuş?</h3>'+x.irab.map(function(k){return '<div class="nt">'+fa(k[0])+fa(k[1],'h')+'<p>'+esc(k[2])+'</p></div>'}).join('')+'</section>';
 h+='<section class="kart"><p class="bol t">Belâgat • '+x.belagat.length+' not</p><h3 class="d">Güzelliği Nereden Geliyor?</h3>'+x.belagat.map(function(k){return '<div class="nt"><b>'+esc(k[0])+'</b>'+fa(k[1])+'<p>'+esc(k[2])+'</p></div>'}).join('')+'</section>';
 return h+'<section class="kart"><p class="bol y">Anlama • '+x.sorular.length+' soru</p><h3 class="d">Müellif Ne Demek İstiyor?</h3>'+sorular(x.sorular,'d')+'</section>'+navBtn(3)}

/* 3. Diyalog */
function s3(){if(U.tahlil)return s3t();var dy=U.diyaloglar[0],kis=Object.keys(dy.kisiler),h='<section class="kart"><p class="bol">Bölüm 3 • Diyalog</p><h3 class="d fa" dir="rtl" style="text-align:right">'+esc(dy.baslik)+'</h3><p class="tr" style="margin:0">'+esc(dy.baslikTr)+'</p><p class="ack">'+esc(dy.durum)+'</p><div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:6px"><button class="buyuk" data-dy="0">🔊 Tüm Diyaloğu Dinle</button><button class="kucuk tr2" data-trtg>TR Çeviri</button></div>';
 dy.satirlar.forEach(function(s){var c='abc'.charAt(kis.indexOf(s[0]));h+='<div class="sat"><div class="av '+c+'">'+esc(s[0].charAt(0))+'</div><div class="m"><div class="ad '+c+'">'+esc(s[0])+'</div><div class="en fa" dir="rtl">'+vurgula(s[1])+'</div>'+okn(s[3])+'<span class="tr">'+esc(s[2])+'</span></div><button class="dinle" aria-label="Dinle" data-ok2="'+esc(s[1])+'">🔊</button></div>'});
 return h+'</section><section class="kart"><p class="bol y">Anlama • '+dy.sorular.length+' soru</p>'+sorular(dy.sorular,'d')+'</section>'+navBtn(3)}

''')
blok('/* 4. Hikâye','/* ---------- Olaylar','''/* 4. Hikâye */
function ciplak(t){return t.replace(/[\\u064b-\\u0652\\u0670\\u0640]/g,'')}
function vurgula(t){return esc(t).replace(/[\\u0621-\\u0652\\u0670]+/g,function(w){var i=U.hk[ciplak(w)];return i==null?w:'<span class="hk" data-hk="'+i+'">'+w+'</span>'})}
function sorular(L,on,bas){var h='';L.forEach(function(q,x){var i=x+(bas||0),v=D()[on+i],o=karis(q.c.map(function(_,j){return j}),hash(UID+on+i));
 h+='<div class="soru" data-sq="'+on+'" data-i="'+i+'"><div class="k fa" dir="rtl">'+(L.length>1?(x+1)+'. ':'')+esc(q.s)+'</div><span class="tr">'+esc(q.tr)+'</span><div class="grid3'+(v!=null?' kil':'')+'" style="margin-top:8px">'+o.map(function(j){return'<button dir="rtl" class="opt fa '+(v!=null&&j===q.d?'dog':'')+'" data-j="'+j+'">'+esc(q.c[j])+'</button>'}).join('')+'</div></div>'});return h}
function s4(){var x=U.hikaye,n=x.paragraflar.length;return '<section class="kart"><p class="bol">Bölüm 4 • '+SAD[4]+' ('+x.paragraflar.map(function(p){return p[0]}).join(' ').split(/\\s+/).length+' kelime)</p><h3 class="d fa" dir="rtl" style="text-align:right">'+esc(x.baslik)+'</h3><p class="tr" style="margin:0">'+esc(x.baslikTr)+'</p><div style="display:flex;gap:6px;flex-wrap:wrap;margin:8px 0"><button class="buyuk" data-tum="hikaye">🔊 Tamamını Dinle</button><button class="kucuk tr2" data-trtg>TR Çeviri</button></div><div class="bilgi"><div>Renkli kelimeye dokun; anlamı, okunuşu ve örneği açılır.</div></div>'+x.paragraflar.map(function(p,i){return par(p,i,n)}).join('')+'</section><section class="kart"><p class="bol y">Anlama • '+x.sorular.length+' soru</p><h3 class="d">'+(U.tahlil?'Yazarın Maksadını Bul':'Hikâyeye Göre Doğru Cevaba Dokun')+'</h3>'+sorular(x.sorular,'h')+'</section>'+navBtn(4)}

''')
blok('/* ---------- Olaylar','function ogrBagla','/* ---------- Olaylar ---------- */\n')
blok('function cift(','function bagla()','')
blok(" cift('data-el'"," $$('[data-sq]')",''' $$('[data-ts]').forEach(function(el){var i=+el.dataset.ts,q=U.test[i];$$('.opt',el).forEach(function(b){b.onclick=function(){if(+b.dataset.j===0){isle('t'+i,!el._y);b.classList.add('dog');$('.grid3',el).classList.add('kil');oku([U.kelimeler[q.k].k])}else{el._y=1;b.classList.add('yan')}}})});
''')
d("(on==='i'?U.bilgi:U.hikaye).sorular[i]","(on==='p'?U.pasajSoru:on==='d'?ucuncu().sorular:U.hikaye.sorular)[i]")
blok(" $$('[data-kur]')"," $$('[data-hk]')",'')
d("{t:x[0],s:x[1]||0}:{t:x,s:sesNo||0}}","{t:x[0],s:x[1]||0}:{t:x,s:sesNo||0}}).map(function(x){x.t=String(x.t).replace(/\\([^)]*\\)/g,'');return x}")  # (gülüyor) gibi notlar okunmaz
# okunuş (Latin harfli) yok: kullanıcı kararı 2026-12-22
import re as _re
h=h.replace("function okn(t){return t?'<span class=\"okn\" dir=\"ltr\">'+esc(t)+'</span>':''}","function okn(){return ''}")
h=h.replace("'<small class=\"okn\" dir=\"ltr\">'+esc(k.ok)+'</small></span>","'</span>")
h=_re.sub('<button class="kucuk" data-oktg>.*?</button>','',h)
h=_re.sub(r"\n \$\$\('\[data-oktg\]'\).*",'',h)
assert 'data-oktg' not in h and 'k.ok)' not in h and "function okn(){return ''}" in h
open(R+'arapca-kelime.html','w').write(h)
