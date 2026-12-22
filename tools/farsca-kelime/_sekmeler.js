/* ---------- Kelime serisi: sekmeler ---------- */
function toplamGorev(){return U.kelimeler.length*2+U.hikaye.sorular.length+U.bilgi.sorular.length+U.kur.length}
function yanlis(i){var L=S.zor[UID]||(S.zor[UID]=[]);if(L.indexOf(i)<0){L.push(i);kaydet()}}
var SV=[['A1',20,400,'Günlük temel kelimeler, kısa ve kolay cümleler'],['A2',30,600,'Geçmiş zamanlı, daha uzun hikâyeler'],['B1',50,1000,'Edebiyattan tarihe uzun hikâyeler, zengin cümleler'],['B2',50,1000,'Daha derin konular, daha akıcı cümleler'],['C1',30,600,'Edebî ve ilmî dil']];
function hBul(id){return H.filter(function(y){return y.id===id})[0]}
function sevAd(){var x=hBul(UID);return x?x.seviye:'A1'}
/* Ünite seçici: seviye düğmeleri üstte, altında yalnız seçili seviyenin üniteleri */
function haritaAc(sv){if(typeof sv!=='string')sv=sevAd();var h='',al='',L=H.filter(function(x){return x.seviye===sv}),top=SV.filter(function(s){return s[0]===sv})[0][1];
 var dg='<div class="sv">'+SV.map(function(s){var U1=H.filter(function(x){return x.seviye===s[0]}),ac=U1.filter(function(x){return x.hazir}).length,bt=U1.filter(function(x){return(S.d[x.id]||{})._bitti}).length;
  return U1.length?'<button type="button" class="svb'+(s[0]===sv?' on':'')+'" data-sv="'+s[0]+'" aria-pressed="'+(s[0]===sv)+'">'+(bt?'<span class="sy">✓ '+bt+'</span>':'')+'<b>'+s[0]+' • '+s[1]+' ünite, '+s[2]+' kelime</b><p>'+s[3]+(ac<s[1]?' · '+ac+' ünite açık':'')+'</p></button>':'<div><b>'+s[0]+' • '+s[1]+' ünite, '+s[2]+' kelime</b><p>'+s[3]+'</p></div>'}).join('')+'</div>';
 L.forEach(function(x){if(x.alan!==al){al=x.alan;h+='<div class="bslk2" style="color:var(--ind)">'+esc(al)+'</div>'}var bt=(S.d[x.id]||{})._bitti,ak=x.id===UID;
  h+='<button class="ul '+(ak?'ak':x.hazir?'ac':'hz')+'" data-u="'+x.id+'"><span><b>'+(bt?'<span class="tik">✓</span>':'')+'Ünite '+x.no+': '+esc(x.tr||x.ad)+'</b><p>'+fa(x.ad)+' · '+fa(x.kel)+'</p></span><span class="d2">'+(ak?'Aktif':bt?'Bitti ✓':x.hazir?'Açık':'Hazırlanıyor')+'</span></button>'});
 if(L.length<top)h+='<p class="ack" style="margin-top:10px">'+(L.length+1)+'–'+top+'. üniteler sonra eklenecek.</p>';
 pencere('<div class="bol">Kelime serisi haritası</div><h3 class="d" style="margin:2px 0 0">Farsça Kelime Hazinesi</h3>',dg+'<div class="bslk2">'+sv+' üniteleri</div>'+h);
 $$('#penI [data-sv]').forEach(function(b){b.onclick=function(){haritaAc(b.dataset.sv)}});
 $$('#penI [data-u]').forEach(function(b){b.onclick=function(){var x=hBul(b.dataset.u);if(!x.hazir){toast('Bu ünite hazırlanıyor');return}kapat();yukle(x.id,1)}})}
var G=DilDers.gezinti({ust:$('a.geri'),pencere:$('#pen'),an:function(){return[UID,SEK]},yukle:function(i,s){yukle(i,s)},sekme:function(n){sekme(n)},liste:function(){haritaAc()},kapat:function(){kapat()}});
function yukle(id,sek){dur();var x=H.filter(function(y){return y.id===id&&y.hazir})[0]||H[0];id=x.id;var g=G.git(id,sek||S.sek||1);m.innerHTML='<div class="yuk">Yükleniyor…</div>';
 fetch('data/farsca-kelime/'+id+'.json',{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(d){if(!G.gecer(g.no))return;U=d;UID=id;S.son=id;FIL='t';kaydet();ilerleme();sekme(g.s)}).catch(function(){if(G.gecer(g.no,1))m.innerHTML='<div class="yuk">Ünite açılamadı. Bağlantını kontrol edip sayfayı yenile.</div>'})}
function trAd(){var x=H.filter(function(y){return y.id===UID})[0];return x&&x.tr||U.ad}
function uBas(){var b=DilDers.bitti(S,UID);var sv=sevAd();$('#svR').textContent=sv;$('#unA').textContent=sv+' · Ünite '+U.no+': '+trAd();return '<div class="kart ub"><div><span class="etk">Seviye '+sv+' • Ünite '+U.no+'</span><br><span class="kon" style="margin:0">Hikâye: '+esc(U.hikaye.alan)+' · Metin: '+esc(U.bilgi.alan)+'</span><h2 class="d">Ünite '+U.no+': '+esc(trAd())+'</h2><div class="fa" dir="rtl" style="font-size:19px;font-weight:700;color:var(--ind);text-align:left">'+esc(U.ad)+'</div></div>'+
 '<div style="display:flex;gap:6px;flex-wrap:wrap"><button class="kucuk tr2" data-trtg>TR Çeviri Aç/Kapat</button><button class="kucuk" data-oktg>🔤 Okunuş Aç/Kapat</button><button class="kucuk bit'+(b?' on':'')+'" data-bitir>'+(b?'✓ Bitirildi':'Bu üniteyi bitirdim')+'</button><button class="kucuk" data-sifir>↻ Sıfırla</button></div></div>'}
/* 2 (kalıp, alıştırma) ve 3 (diyalog) 2026-12-22'de kullanıcının isteğiyle kaldırıldı; içerik veride duruyor, sekme gösterilmez */
var SAD=['','20 Kelime','','','Hikâye & Okuma','Test & Tekrar'],SIRA=[1,4,5];
function sonrakiBtn(){var i=H.map(function(x){return x.id}).indexOf(UID),s=H[i+1];return(s&&s.hazir?'<button class="sonra" data-un="'+s.id+'">Sonraki: '+(s.seviye!==sevAd()?s.seviye+' ':'')+'Ünite '+s.no+' →</button>':'')+'<button class="hb" data-har>Üniteler</button>'}
function navBtn(n){return '<div class="alt3"><div>'+(n>1?'<button class="once" data-sk="'+(n===5?4:1)+'">← Önceki</button>':'')+'</div><div class="sag">'+(n<5?'<button class="sonra" data-sk="'+(n===1?4:5)+'">Sonraki: '+esc(SAD[n===1?4:5])+' →</button>':sonrakiBtn())+'</div></div>'}
function sekme(n){dur();if(SIRA.indexOf(n)<0)n=4;SEK=n;G.yaz(UID,n);S.sek=n;kaydet();eslSec=kSec=null;$$('#sek button').forEach(function(b){var on=+b.dataset.s===n;b.classList.toggle('on',on);if(on)b.parentNode.parentNode.scrollTo({left:b.offsetLeft-40,behavior:'smooth'})});
 m.innerHTML=uBas()+[s1,s2,s3,s4,s5][n-1]();bagla();window.scrollTo(0,0)}
function cumle(c){return '<div class="cum"><div class="m"><div class="en">'+esc(c[0])+'</div><span class="tr">'+esc(c[1])+'</span></div>'+dBtn(c[0])+'</div>'}

/* 1. Kelimeler */
var FIL='t',TRO=true;
function kelKart(k,i){var og=(S.og[UID]||[]).indexOf(i)>=0;
 return '<div class="kel'+(og?' og':'')+'"><div class="b"><div><span class="w">'+(i+1)+'. '+fa(k.k)+'<small class="okn" dir="ltr">'+esc(k.ok)+'</small></span><span class="tur">'+esc(k.t)+'</span></div><button class="ogr'+(og?' on':'')+'" data-ogr="'+i+'">'+(og?'Öğrendim ✓':'Öğrendim')+'</button></div>'+
 '<div class="anl">'+esc(k.tr)+'</div>'+(k.not?'<div class="ipucu" style="margin:4px 0">⚠ '+esc(k.not)+'</div>':'')+'<div class="tan fa" dir="rtl">'+esc(k.tanim)+'</div><div class="ornk"><div class="e fa" dir="rtl">'+esc(k.ornek)+'</div>'+okn(k.ornekOk)+'<span class="tr ktr">'+esc(k.ornekTr)+'</span></div>'+
 '<div class="alt2">'+dBtn(k.k,'Kelime')+'<button class="dinle" style="background:var(--alt);color:var(--ink2);border-color:var(--cizgi)" data-ok="'+esc(k.ornek)+'">🔊 Örnek Cümle</button></div></div>'}
function s1(){var og=S.og[UID]||[],N=U.kelimeler.length,h='<section class="kart hero"><p class="bol">Bölüm 1 • Hedef kelimeler</p><h3 class="d">Bu ünitenin 20 kelimesi</h3><p>Kelimeyi dinle, anlamına ve örneğine bak. Bu 20 kelime hikâyede ve testte tekrar karşına çıkacak.</p><span class="say"><small>ÖĞRENİLEN</small><b>'+og.length+' / '+N+'</b></span>'+
 '<div class="fil"><div class="f"><button data-fil="t" class="'+(FIL==='t'?'on':'')+'">Tümü</button><button data-fil="o" class="'+(FIL==='o'?'on':'')+'">Öğrenilecek</button><button data-fil="b" class="'+(FIL==='b'?'on':'')+'">Öğrenildi ✓</button></div><button class="tg" data-tumkel>🔊 20 kelimeyi sırayla dinle</button></div></section><div class="grid2" style="margin-bottom:16px">';
 var s='';U.kelimeler.forEach(function(k,i){var o=og.indexOf(i)>=0;if(FIL==='o'&&o||FIL==='b'&&!o)return;s+=kelKart(k,i)});
 return h+(s||'<div class="yuk" style="padding:30px 0">Bu listede kelime yok.</div>')+'</div>'+navBtn(1)}

/* 2. Kalıplar & alıştırma */
function secmeli(q,i,on){var p=q.s.split('___'),v=D()[on+i],o=karis(q.c.map(function(_,j){return j}),hash(UID+on+i+q.s));
 return '<div class="soru" data-sm="'+on+'" data-i="'+i+'"><div class="k fa" dir="rtl"><span><span class="no">'+(i+1)+'.</span> '+esc(p[0])+'<span class="bos'+(v!=null?' ok':'')+'">'+(v!=null?esc(q.c[q.d]):'?')+'</span>'+esc(p[1])+'</span></div>'+(q.tr?'<span class="tr">'+esc(q.tr)+'</span>':'')+'<div class="sec fa'+(v!=null?' kil':'')+'" dir="rtl">'+o.map(function(j){return'<button data-j="'+j+'" class="'+(v!=null&&j===q.d?'dog':'')+'">'+esc(q.c[j])+'</button>'}).join('')+'</div>'+(q.n?'<div class="ipucu" data-not'+(v!=null?'':' hidden')+'>✓ '+fa(q.n)+'</div>':'')+'</div>'}

function s2(){var h='<section class="kart"><p class="bol">Bölüm 2.1 • Kelime kalıpları</p><h3 class="d">Kelimeyi Tek Başına Değil, Kalıbıyla Öğren</h3><p class="ack">Önce kelimenin en çok kullanıldığı kalıplar, altında günlük hayatta söylenen cümleler. Dokununca okunur.</p><div class="grid2">';
 U.kelimeler.forEach(function(k){h+='<div class="kalk"><b class="fa" dir="rtl">'+esc(k.k)+'</b>'+k.kalip.concat(k.gunluk||[]).map(function(p){return'<button data-ok2="'+esc(p[0])+'"><span class="en fa" dir="rtl">'+esc(p[0])+'</span>'+okn(p[2])+'<span class="tr">'+esc(p[1])+'</span></button>'}).join('')+'</div>'});
 h+='</div></section>';if(U.kullanim.length){h+='<section class="kart"><p class="bol y">Bölüm 2.2 • Hangisi kullanılır? ('+U.kullanim.length+' soru)</p><h3 class="d">Doğru Kullanımı Seç</h3><p class="ack">Hangi kelime hangi kelimeyle, hangi edatla kullanılır? Doğru cevapta kalıp altında yazar.</p>';
 U.kullanim.forEach(function(q,i){h+=secmeli(q,i,'u')});h+='</section>'}
 h+='<section class="kart"><p class="bol t">Bölüm 2.3 • Boşluk doldurma ('+U.bosluk.length+' soru)</p><h3 class="d">Dokunarak Boşluğu Tamamla</h3><p class="ack">Doğru kelimeye dokununca cümle tamamlanır ve okunur.</p>';
 U.bosluk.forEach(function(q,i){h+=secmeli(q,i,'b')});
 h+='</section>';
 if((U.durum||[]).length){h+='<section class="kart"><p class="bol m">Bölüm 2.4 • Günlük hayatta ('+U.durum.length+' durum)</p><h3 class="d">Bu Durumda Ne Dersin?</h3><p class="ack">Durumu oku, orada söyleyeceğin cümleye dokun.</p>';
  U.durum.forEach(function(q,i){h+=durumlu(q,i)});h+='</section>'}
 return h+navBtn(2)}
function durumlu(q,i){var v=D()['g'+i],o=karis(q.c.map(function(_,j){return j}),hash(UID+'g'+i+q.s));
 return '<div class="soru" data-sm="g" data-i="'+i+'"><div class="k"><span class="no">'+(i+1)+'.</span>'+esc(q.s)+'</div><div class="sec drm fa'+(v!=null?' kil':'')+'" dir="rtl">'+o.map(function(j){return'<button data-j="'+j+'" class="'+(v!=null&&j===q.d?'dog':'')+'">'+esc(q.c[j])+'</button>'}).join('')+'</div><div class="ipucu" data-not'+(v!=null?'':' hidden')+'>✓ '+esc(q.n)+'</div></div>'}

/* 3. Diyaloglar */
function diyalog(dy,no){var kis=Object.keys(dy.kisiler),h='<section class="kart"><p class="bol">Bölüm 3.'+no+' • '+esc(dy.alan)+' ('+dy.satirlar.length+' satır)</p><h3 class="d fa" dir="rtl" style="text-align:right">'+esc(dy.baslik)+'</h3><p class="tr" style="margin:0">'+esc(dy.baslikTr)+'</p><p class="ack">'+esc(dy.durum)+'</p><div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:6px"><button class="buyuk" data-dy="'+(no-1)+'">🔊 Tüm Diyaloğu Dinle</button><button class="kucuk tr2" data-trtg>TR Çeviri</button></div>';
 dy.satirlar.forEach(function(s){var c='abc'.charAt(kis.indexOf(s[0]));h+='<div class="sat"><div class="av '+c+'">'+esc(s[0].charAt(0))+'</div><div class="m"><div class="ad '+c+'">'+esc(s[0])+'</div><div class="en fa" dir="rtl">'+vurgula(s[1])+'</div>'+okn(s[3])+'<span class="tr">'+esc(s[2])+'</span></div><button class="dinle" aria-label="Dinle" data-ok2="'+esc(s[1])+'">🔊</button></div>'});
 return h+'</section>'}
function s3(){var h='';U.diyaloglar.forEach(function(d,i){h+=diyalog(d,i+1)});var sol=U.esle.map(function(x,i){return i}),sag=karis(sol,hash(UID+'e'));
 if(!sol.length)return h+navBtn(3);
 h+='<section class="kart"><p class="bol y">Bölüm 3.3 • Soru ve cevap ('+U.esle.length+' çift)</p><h3 class="d">Cümleyi Uygun Cevabıyla Eşleştir</h3><p class="ack">Önce soldan, sonra sağdan dokun.</p><div class="esl"><div class="kol">'+sol.map(function(i){return'<button dir="rtl" data-el="'+i+'" class="fa '+(D()['e'+i]!=null?'dog kil':'')+'">'+esc(U.esle[i][0])+'</button>'}).join('')+'</div><div class="kol">'+sag.map(function(i){return'<button dir="rtl" data-er="'+i+'" class="fa '+(D()['e'+i]!=null?'dog kil':'')+'">'+esc(U.esle[i][1])+'</button>'}).join('')+'</div></div></section>';
 return h+navBtn(3)}

/* 4. Hikâye & okuma */
var HARF='\\u0610-\\u061A\\u0620-\\u065F\\u0670-\\u06D3\\u06D5-\\u06FF\\u0750-\\u077F\\uFB50-\\uFDFF\\uFE70-\\uFEFF\\u200C\\u200D';
function kelRe(){if(U._re)return U._re;var L=[];U.kelimeler.forEach(function(k,i){(k.bicim||[k.k]).forEach(function(b){L.push([b,i])})});L.sort(function(a,b){return b[0].length-a[0].length});
 U._map={};L.forEach(function(x){U._map[x[0]]=x[1]});
 U._re=new RegExp('(^|[^'+HARF+'])('+L.map(function(x){return x[0].replace(/[.*+?^${}()|[\]\\]/g,'\\$&')}).join('|')+')(?=$|[^'+HARF+'])','g');return U._re}
function vurgula(t){var re=kelRe();re.lastIndex=0;return esc(t).replace(re,function(_,a,w){var i=U._map[w];return i==null?_:a+'<span class="hk" data-hk="'+i+'">'+w+'</span>'})}
function sorular(L,on){var h='';L.forEach(function(q,i){var v=D()[on+i],o=karis(q.c.map(function(_,j){return j}),hash(UID+on+i));
 h+='<div class="soru" data-sq="'+on+'" data-i="'+i+'"><div class="k fa" dir="rtl">'+(i+1)+'. '+esc(q.s)+'</div><span class="tr">'+esc(q.tr)+'</span><div class="grid3'+(v!=null?' kil':'')+'" style="margin-top:8px">'+o.map(function(j){return'<button dir="rtl" class="opt fa '+(v!=null&&j===q.d?'dog':'')+'" data-j="'+j+'">'+esc(q.c[j])+'</button>'}).join('')+'</div></div>'});return h}
function metin(x,ad,no,on){var kel=x.paragraflar.map(function(p){return p[0]}).join(' ').split(/\s+/).length;
 var h='<section class="kart"><p class="bol'+(on==='i'?' m':'')+'">Bölüm 2.'+no+' • '+esc(x.tur)+' • '+esc(x.alan)+' ('+kel+' kelime)</p><h3 class="d fa" dir="rtl" style="text-align:right">'+esc(x.baslik)+'</h3><p class="tr" style="margin:0">'+esc(x.baslikTr)+'</p><div style="display:flex;gap:6px;flex-wrap:wrap;margin:8px 0"><button class="buyuk" data-tum="'+ad+'">🔊 Tamamını Dinle</button><button class="kucuk tr2" data-trtg>TR Çeviri</button></div>';
 if(no===1)h+='<div class="bilgi"><div>Renkli kelimeye dokun; anlamı, okunuşu ve örneği açılır.</div></div>';
 x.paragraflar.forEach(function(p,i){h+='<div class="par"><div class="ust2"><span>PARAGRAF '+(i+1)+' / '+x.paragraflar.length+'</span>'+dBtn(p[0])+'</div><p class="fa" dir="rtl">'+vurgula(p[0])+'</p><div class="trp"><b>TR:</b> '+esc(p[1])+'</div></div>'});
 return h+'</section><section class="kart"><p class="bol y">Bölüm 2.'+(no+1)+' • Anlama ('+x.sorular.length+' soru)</p><h3 class="d">Metne Göre Doğru Cevaba Dokun</h3>'+sorular(x.sorular,on)+'</section>'}
function s4(){return metin(U.hikaye,'hikaye',1,'h')+metin(U.bilgi,'bilgi',3,'i')+navBtn(4)}

/* 5. Test & tekrar */
function zorH(){var L=S.zor[UID]||[];if(!L.length)return '<div class="gnot">Şu an zor kelimen yok. Alıştırmalarda yanlış yaptığın kelimeler burada toplanır.</div>';
 return L.map(function(i){var q=U.bosluk.filter(function(x){return x.k===i})[0];return secmeli(q,i,'z')}).join('')}
function s5(){var h='<section class="kart"><p class="bol y">Bölüm 3.1 • Bağlam testi ('+U.test.length+' soru)</p><h3 class="d">Okuduğun Cümleyi Tamamla</h3><p class="ack">Cümleye uyan kelimeye dokun.</p>';
 U.test.forEach(function(q,i){h+=secmeli(q,i,'t')});
 h+='</section><section class="kart"><p class="bol m">Bölüm 3.2 • Cümle kurma ('+U.kur.length+' cümle)</p><h3 class="d">Bloklara Dokunarak Cümleyi Kur</h3><p class="ack">Klavye yok. Fazladan bloklar var, dikkat et.</p>';
 U.kur.forEach(function(k,i){var v=D()['k'+i]!=null;
  h+='<div class="kur" data-kur="'+i+'"><div class="h">'+(i+1)+'. '+esc(k.tr)+'</div><div class="alan fa'+(v?' ok':'')+'" dir="rtl">'+(v?k.parca.map(function(p){return'<span class="blok">'+esc(p)+'</span>'}).join(''):'')+'</div>'+
  (v?'':'<div class="sec fa" dir="rtl">'+karis(k.parca.concat(k.sahte),hash(UID+'k'+i)).map(function(p){return'<button class="blok" data-p="'+esc(p)+'">'+esc(p)+'</button>'}).join('')+'</div><div class="kurA"><div class="sl"><button class="kucuk" data-ga>↩ Geri Al</button><button class="kucuk" data-tm>Temizle</button></div><button class="kontrol" data-kt>Kontrol Et ✓</button></div>')+'</div>'});
 return h+'</section><section class="kart"><p class="bol t">Bölüm 3.3 • Zor kelimelerim</p><h3 class="d">Yanlış Yaptıklarını Tekrar Et</h3><p class="ack">Doğru bildiğin kelime listeden çıkar.</p><div id="zor">'+zorH()+'</div></section>'+navBtn(5)}

/* ---------- Olaylar ---------- */
var eslSec=null,kSec=null;
function zorYenile(){var z=$('#zor');if(z){z.innerHTML=zorH();smBagla(z)}}
function smBagla(kok){$$('[data-sm]',kok).forEach(function(el){var on=el.dataset.sm,i=+el.dataset.i,q=on==='u'?U.kullanim[i]:on==='g'?U.durum[i]:on==='t'?U.test[i]:on==='z'?U.bosluk.filter(function(x){return x.k===i})[0]:U.bosluk[i];$$('.sec button',el).forEach(function(b){b.onclick=function(){
  if(+b.dataset.j===q.d){if(on==='z'){S.zor[UID]=S.zor[UID].filter(function(x){return x!==i});kaydet();toast('Doğru, listeden çıktı')}else isle(on+i,!el._y);
   b.classList.add('dog');$('.sec',el).classList.add('kil');var bs=$('.bos',el),nt=$('[data-not]',el);if(bs){bs.textContent=q.c[q.d];bs.classList.add('ok')}if(nt)nt.hidden=false;oku([on==='g'?q.c[q.d]:q.s.replace('___',q.c[q.d])])}
  else{el._y=1;b.classList.add('yan');setTimeout(function(){b.classList.remove('yan')},700);if(q.k!=null&&on!=='z'){yanlis(q.k);if(on==='t')zorYenile()}}}})})}
function ogrBagla(kok,son){$$('[data-ogr]',kok).forEach(function(b){b.onclick=function(){var i=+b.dataset.ogr,L=S.og[UID]||(S.og[UID]=[]),p=L.indexOf(i);if(p<0)L.push(i);else L.splice(p,1);kaydet();ilerleme();son(b,p<0)}})}
function cift(sol,sag,on,metS,metR,kel){var a=null;
 $$('['+sol+']').forEach(function(b){b.onclick=function(){$$('['+sol+']').forEach(function(x){x.classList.remove('sc')});b.classList.add('sc');a=b;oku([metS(+b.getAttribute(sol))])}});
 $$('['+sag+']').forEach(function(b){b.onclick=function(){if(!a){toast('Önce soldan seç');return}var l=+a.getAttribute(sol),r=+b.getAttribute(sag);
  if(l===r){isle(on+r,!a._y);a.classList.remove('sc');a.classList.add('dog','kil');b.classList.add('dog','kil');if(metR)oku([metR(r)]);a=null}
  else{a._y=1;if(kel)yanlis(l);b.classList.add('yan');setTimeout(function(){b.classList.remove('yan')},600)}}})}
function bagla(){
 $$('[data-trtg]').forEach(function(b){b.onclick=function(){S.tr=!S.tr;kaydet();trAyarla();toast(S.tr?'Türkçe çeviriler açık':'Türkçe çeviriler kapalı')}});
 $$('[data-oktg]').forEach(function(b){b.onclick=function(){S.ok=!S.ok;kaydet();okAyarla();toast(S.ok?'Okunuş açık':'Okunuş kapalı')}});
 $$('[data-sifir]').forEach(function(b){b.onclick=function(){if(!b._e){b._e=1;b.textContent='Silmek için tekrar dokun';setTimeout(function(){b._e=0;b.textContent='↻ Sıfırla'},3000);return}S.d[UID]={};delete S.og[UID];delete S.zor[UID];kaydet();ilerleme();sekme(SEK)}});
 $$('[data-sk]').forEach(function(b){b.onclick=function(){sekme(+b.dataset.sk)}});
 $$('[data-har]').forEach(function(b){b.onclick=haritaAc});
 $$('[data-fil]').forEach(function(b){b.onclick=function(){FIL=b.dataset.fil;var y=window.scrollY;sekme(1);window.scrollTo(0,y)}});
 $$('[data-tumkel]').forEach(function(b){b.onclick=function(){oku(U.kelimeler.map(function(k){return k.k}),b)}});
 $$('[data-ok2]').forEach(function(b){b.onclick=function(){oku([b.getAttribute('data-ok2')])}});
 ogrBagla(m,function(){var y=window.scrollY;sekme(1);window.scrollTo(0,y)});
 cift('data-el','data-er','e',function(i){return U.esle[i][0]},function(i){return U.esle[i][1]});
 smBagla(m);
 $$('[data-sq]').forEach(function(el){var on=el.dataset.sq,i=+el.dataset.i,q=(on==='i'?U.bilgi:U.hikaye).sorular[i];$$('.opt',el).forEach(function(b){b.onclick=function(){if(+b.dataset.j===q.d){isle(on+i,!el._y);b.classList.add('dog');$('.grid3',el).classList.add('kil')}else{el._y=1;b.classList.add('yan')}}})});
 $$('[data-un]').forEach(function(b){b.onclick=function(){yukle(b.dataset.un,1)}});
 $$('[data-bitir]').forEach(function(b){b.onclick=function(){var v=!DilDers.bitti(S,UID);DilDers.isaretle(S,UID,v);kaydet();b.classList.toggle('on',v);b.textContent=v?'✓ Bitirildi':'Bu üniteyi bitirdim'}});
 $$('[data-dy]').forEach(function(b){b.onclick=function(){var dy=U.diyaloglar[+b.dataset.dy];oku(dy.satirlar.map(function(s){return[s[1],dy.kisiler[s[0]]]}),b)}});
 $$('[data-tum]').forEach(function(b){b.onclick=function(){oku(U[b.dataset.tum].paragraflar.map(function(p){return p[0]}),b)}});
 $$('[data-kur]').forEach(function(el){var i=+el.dataset.kur,k=U.kur[i],alan=$('.alan',el),sec=[];if(!$('.sec',el))return;
  function ciz(){alan.innerHTML=sec.map(function(b){return'<span class="blok">'+esc(b.dataset.p)+'</span>'}).join('');alan.classList.remove('no')}
  $$('.sec .blok',el).forEach(function(b){b.onclick=function(){sec.push(b);b.classList.add('gz');ciz()}});
  $('[data-ga]',el).onclick=function(){var b=sec.pop();if(b)b.classList.remove('gz');ciz()};
  $('[data-tm]',el).onclick=function(){sec.forEach(function(b){b.classList.remove('gz')});sec=[];ciz()};
  $('[data-kt]',el).onclick=function(){if(sec.map(function(b){return b.dataset.p}).join('|')===k.parca.join('|')){isle('k'+i,!el._y);alan.classList.add('ok');$('.sec',el).remove();$('.kurA',el).remove();oku([k.parca.join(' ')])}
   else{el._y=1;alan.classList.add('no');toast(sec.length<k.parca.length?'Cümle eksik':'Sıra doğru değil, tekrar dene')}}});
 $$('[data-hk]').forEach(function(s){s.onclick=function(){var i=+s.dataset.hk;oku([U.kelimeler[i].k]);pencere('<div class="bol">Hedef kelime '+(i+1)+' / '+U.kelimeler.length+'</div>','<div class="wk">'+kelKart(U.kelimeler[i],i)+'</div>');ogrBagla($('#penI'),function(b,a){b.classList.toggle('on',a);b.textContent=a?'Öğrendim ✓':'Öğrendim'})}});
}
$('#penK').onclick=kapat;$('#pen').onclick=function(e){if(e.target.id==='pen')kapat()};
function kapat(){$('#pen').classList.remove('on');dur()}
function pencere(bas,ic){$('#penB').innerHTML=bas;$('#penI').innerHTML=ic;$('#pen').classList.add('on');$('#penI').scrollTop=0}
trAyarla();okAyarla();DilDers.ustCubuk($('#dug'),{toast:toast});
fetch('data/farsca-kelime/harita.json',{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(h){H=h.uniteler;var id=(location.hash||'').slice(1),sec=id==='uniteler';if(sec)id='';yukle(id||S.son||H[0].id,id?1:S.sek||1);if(sec)haritaAc()}).catch(function(){m.innerHTML='<div class="yuk">İçerik yüklenemedi. İnternet bağlantını kontrol et.</div>'});
})();
