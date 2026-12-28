/* el-Mihrâb ortak tasarım katmanı (mihrab-ui.css ile birlikte). <head> içinde, sayfanın kendi stillerinden SONRA yüklenir.
   - Ana ekran teması (localStorage "mihrab.anaTema": yesilcami/yesil/mavi/mor/krem) her sayfada aynı renklerle uygulanır:
     <html class="mx" data-mx="yesil|mavi|mor|krem">.
   - Ortak parçalar: kemerli üst başlık (logo + el-Mihrâb), süslü sayfa başlığı, mihrap kemeri rozetler, alt menü.
   - Sayfaya özel bağlama: MX.sayfa (index/namaz/medrese/ihtisas/kadem/diller) — aşağıdaki "bagla" fonksiyonları. */
(function(){
'use strict';
var d=document.documentElement;
function T(){var t='';try{t=localStorage.getItem('mihrab.anaTema')||''}catch(e){}
 if(t==='mavi'||t==='mor'||t==='krem')return t;return 'yesil'}
var RENK={yesil:'#F6F0E3',mavi:'#F2EFEA',mor:'#F4EFF0',krem:'#F3E7CB'};
function uygula(){var t=T();d.classList.add('mx');d.setAttribute('data-mx',t);
 var m=document.querySelector('meta[name=theme-color]');if(m)m.content=RENK[t]}
uygula();
addEventListener('storage',function(e){if(e.key==='mihrab.anaTema')uygula()});
/* index.html tema düğmesine basınca (aynı sayfa: storage olayı gelmez) */
var _set=null;try{_set=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){_set.apply(this,arguments);if(k==='mihrab.anaTema')try{uygula()}catch(e){}}}catch(e){}

var yol=(location.pathname.split('/').pop()||'index.html').replace(/\.html$/,'')||'index';
d.setAttribute('data-mxs',yol);

/* ——— SVG parçaları ——— */
var SV='http://www.w3.org/2000/svg';
var IK={
 ev:'<path d="M4 11.5L12 5l8 6.5"/><path d="M6.5 10v9h11v-9"/><path d="M10 19v-5h4v5"/>',
 kitap:'<path d="M12 6.5C10 5 7 4.6 4 5v13c3-.4 6 0 8 1.5 2-1.5 5-1.9 8-1.5V5c-3-.4-6 0-8 1.5z"/><path d="M12 6.5v13"/>',
 medrese:'<path d="M4 20h16M5.5 20v-8h13v8M3.5 12L12 6l8.5 6"/><path d="M10 20v-3.5a2 2 0 0 1 4 0V20"/><path d="M12 3v3"/><path d="M7.5 14.5v2M16.5 14.5v2"/>',
 ay:'<path d="M17.5 15.5A7 7 0 0 1 9 5a7 7 0 1 0 8.5 10.5z"/><path d="M18 4.5l.6 1.4 1.4.6-1.4.6-.6 1.4-.6-1.4-1.4-.6 1.4-.6z"/>',
 kure:'<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c-2.6 2.4-3.8 5-3.8 8s1.2 5.6 3.8 8c2.6-2.4 3.8-5 3.8-8S14.6 6.4 12 4z"/>',
 isaret:'<path d="M7 4h10v16l-5-3.5L7 20z"/>',
 kalp:'<path d="M12 19.5s-7-4.3-7-9.4A3.9 3.9 0 0 1 12 8a3.9 3.9 0 0 1 7 2.1c0 5.1-7 9.4-7 9.4z"/>',
 soru:'<path d="M9.3 9.2a2.8 2.8 0 0 1 5.4 1c0 1.9-2.7 2.4-2.7 4.3"/><circle cx="12" cy="18" r=".6" fill="currentColor"/>',
 geri:'<path d="M14.5 5.5L8 12l6.5 6.5"/>',
 ayar:'<circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/>',
 ara:'<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>'
};
function ik(n,c){return '<svg class="mx-i'+(c?' '+c:'')+'" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+(IK[n]||'')+'</svg>'}

/* Rozet içi süslü simgeler (altın çizgi) — 100×120 kemer içinde, 60×60 alana çizilir */
var RZ={
 rahle:'<path d="M14 40l16 12 16-12"/><path d="M18 46l-6 8M42 46l6 8"/><path d="M30 34c-6-5-13-6-19-5v9c6-1 13 0 19 5 6-5 13-6 19-5v-9c-6-1-13 0-19 5z" fill="currentColor" fill-opacity=".18"/><path d="M30 34v9"/>',
 kemer:'<path d="M16 54V30c0-9 7-15 14-19 7 4 14 10 14 19v24z" fill="currentColor" fill-opacity=".14"/><path d="M22 54V32c0-5 4-9 8-11 4 2 8 6 8 11v22"/><path d="M26 40h8M26 46h8"/><path d="M12 54h36"/>',
 medrese:'<path d="M10 54h40M13 54V30h34v24"/><path d="M8 30l22-14 22 14" fill="currentColor" fill-opacity=".14"/><path d="M25 54v-10a5 5 0 0 1 10 0v10"/><path d="M18 36v8M42 36v8M30 10v6"/><circle cx="30" cy="9" r="1.6" fill="currentColor"/>',
 kubbe:'<path d="M12 54h36M15 54V38h30v16"/><path d="M18 38c0-8 5-14 12-14s12 6 12 14" fill="currentColor" fill-opacity=".14"/><path d="M30 24v-7M28 16a3 3 0 1 0 4 0"/><path d="M10 54V30M50 54V30M9 30h2M49 30h2"/><path d="M26 54v-8a4 4 0 0 1 8 0v8"/>',
 kademe:'<path d="M12 50h8v-8h8v-8h8v-8h8v-8"/><circle cx="30" cy="16" r="5" fill="currentColor" fill-opacity=".18"/><path d="M28 20l-5 8M32 20l5 8"/><path d="M10 54h40"/>',
 kitapacik:'<path d="M30 26c-6-4-13-5-19-4v26c6-1 13 0 19 4 6-4 13-5 19-4V22c-6-1-13 0-19 4z" fill="currentColor" fill-opacity=".14"/><path d="M30 26v26"/><circle cx="21" cy="33" r="5"/><path d="M16 33h10M21 28c-2 2-2 8 0 10M21 28c2 2 2 8 0 10"/><path d="M35 31h9M35 36h9M35 41h7"/>',
 kulaklik:'<path d="M14 40v-6a16 16 0 0 1 32 0v6"/><rect x="10" y="38" width="8" height="14" rx="3" fill="currentColor" fill-opacity=".18"/><rect x="42" y="38" width="8" height="14" rx="3" fill="currentColor" fill-opacity=".18"/><path d="M24 50V34c2-2 4-2 6 0 2-2 4-2 6 0v16c-2-2-4-2-6 0-2-2-4-2-6 0z" fill="currentColor" fill-opacity=".14"/>',
 rulo:'<path d="M18 16h22c3 0 4 3 4 5v29c0 3-2 5-5 5H20" fill="currentColor" fill-opacity=".12"/><path d="M18 16c-3 0-5 2-5 5s2 4 5 4"/><path d="M20 55c-3 0-5-2-5-5s2-4 5-4h17"/><path d="M23 26h14M23 32h14M23 38h10"/><path d="M44 18l6-6M43 23l4-1"/>',
 nisan:'<circle cx="30" cy="22" r="8" fill="currentColor" fill-opacity=".18"/><circle cx="30" cy="22" r="4"/><path d="M25 29l-3 9 5-2 3 4M35 29l3 9-5-2-3 4"/><path d="M30 44c-5-3-11-4-17-3v12c6-1 12 0 17 3 5-3 11-4 17-3V41c-6-1-12 0-17 3z"/>',
 kure:'<circle cx="24" cy="32" r="11" fill="currentColor" fill-opacity=".14"/><path d="M13 32h22M24 21c-3 3-4 7-4 11s1 8 4 11c3-3 4-7 4-11s-1-8-4-11z"/><path d="M33 22h15v26H34"/><path d="M38 28h7M38 33h7M38 38h5"/>',
 yildiz:'<path d="M30 12l5 8.8 9.8-2.6-2.6 9.8L51 33l-8.8 5 2.6 9.8-9.8-2.6L30 54l-5-8.8-9.8 2.6 2.6-9.8L9 33l8.8-5-2.6-9.8 9.8 2.6z" fill="currentColor" fill-opacity=".16"/><circle cx="30" cy="33" r="6"/>'
};
/* Kemer rozeti: renk (koyu ton), iç: RZ anahtarı ya da Arapça yazı */
function rozet(renk,ic,ar,cls){
 var icH=RZ[ic]?'<svg class="mx-rz-i" viewBox="0 0 60 60" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">'+RZ[ic]+'</svg>':(ar?'<span class="mx-rz-ar" lang="ar">'+ar+'</span>':ic||'');
 return '<span class="mx-rozet'+(cls?' '+cls:'')+'" style="--r:'+renk+'"><span class="mx-rz-k">'+icH+'</span></span>'}

function el(h){var t=document.createElement('template');t.innerHTML=h.trim();return t.content.firstChild}
function $(s,k){return (k||document).querySelector(s)}
function $$(s,k){return [].slice.call((k||document).querySelectorAll(s))}

/* Kemer kırpma tanımı (objectBoundingBox: her boya uyar) */
function defs(){if(document.getElementById('mxDefs'))return;
 var s=el('<svg id="mxDefs" width="0" height="0" style="position:absolute;width:0;height:0" aria-hidden="true"><defs>'+
  '<clipPath id="mxKemer" clipPathUnits="objectBoundingBox"><path d="M0,1V.4C0,.25 .2,.12 .5,0C.8,.12 1,.25 1,.4V1Z"/></clipPath>'+
  '<clipPath id="mxKemerK" clipPathUnits="objectBoundingBox"><path d="M0,1V.34C0,.2 .22,.09 .5,0C.78,.09 1,.2 1,.34V1Z"/></clipPath>'+
  '</defs></svg>');document.body.appendChild(s)}

/* Ortak üst başlık: geri · kemerli el-Mihrâb sekmesi · sağ düğmeler */
function ust(o){o=o||{};
 var h=el('<header class="mx-ust"><div class="mx-ust-in">'+
  '<button type="button" class="gyv mx-ib mx-geri" aria-label="Geri">'+ik('geri')+'</button>'+
  '<a class="mx-sekme" href="index.html" aria-label="el-Mihrâb ana sayfa"><img src="icon-192.png" alt="" width="34" height="34"><b>el-Mihrâb</b></a>'+
  '<span class="mx-sag"></span></div><i class="mx-sus mx-sus-l"></i><i class="mx-sus mx-sus-r"></i></header>');
 h.querySelector('.mx-geri').onclick=o.geri||function(){if(history.length>1&&document.referrer&&document.referrer.indexOf(location.host)>=0)history.back();else location.href='index.html'};
 return h}

/* Süslü sayfa başlığı */
function baslik(t,alt,ek){return el('<div class="mx-bas">'+(ek||'')+'<h1><i class="mx-dal"></i><span>'+t+'</span><i class="mx-dal mx-dal-r"></i></h1>'+(alt?'<p>'+alt+'</p>':'')+'</div>')}

/* Alt menü */
var ALT={ana:['index.html','Ana Sayfa','ev'],diraset:['diraset.html','Dirâset','kitap'],medrese:['medrese.html','Medrese','medrese'],
 diller:['diller.html','Diller','kure'],namaz:['index.html#namaz','Namaz','ay'],kadem:['kadem.html','Kadem','isaret'],ihtisas:['ihtisas.html','İhtisas','ay']};
function altListe(dort){var L=['ana','diraset','medrese'];if(dort&&L.indexOf(dort)<0&&dort!=='kadem'&&dort!=='diller')L.push(dort);L.push('kadem','diller');return L}
function altCiz(n,dort,aktif){n.innerHTML=altListe(dort).map(function(k){var x=ALT[k];
   return '<a href="'+x[0]+'" data-k="'+k+'"'+(k===aktif?' class="on" aria-current="page"':'')+'>'+ik(x[2])+'<span>'+x[1]+'</span></a>'}).join('');
 n.classList.toggle('mx-alt6',n.children.length>5);
 /* Aynı sayfadaki ekranlar (index): sayfayı yenilemeden aç */
 if(yol==='index')$$('a',n).forEach(function(a){a.addEventListener('click',function(e){var k=a.getAttribute('data-k');
  if(k==='ana'){e.preventDefault();try{showHome()}catch(x){location.href='index.html'}}
  else if(k==='namaz'&&window.openNamaz){e.preventDefault();try{openNamaz()}catch(x){location.href='index.html#namaz'}}
})})
 else{var a0=n.querySelector('a[data-k=ana]');if(a0)a0.addEventListener('click',eveDon)}
 /* Dokununca hemen tepki: seçilen düğme parlar, üstte ince yükleme çizgisi; yeni sayfa gelene kadar ekran "donmuş" görünmez */
 $$('a',n).forEach(function(a){a.addEventListener('pointerdown',function(){$$('a',n).forEach(function(x){x.classList.toggle('mx-bas',x===a)})},{passive:true});
  a.addEventListener('click',function(e){if(e.ctrlKey||e.metaKey)return;
   var git=!e.defaultPrevented;$$('a',n).forEach(function(x){if(git)x.classList.toggle('on',x===a);x.classList.toggle('mx-bas',false)});
   if(git)d.classList.add('mx-gecis')})});
 onYukle(n)}
/* Alt menüdeki sayfaları önceden hazırla (Chrome / uygulama: Speculation Rules). Parmak düğmeye değince sayfa arkada
   çizilmeye başlar, bırakınca hazır açılır. Desteklemeyen tarayıcıda yalnız önceden indirilir. */
function onYukle(n){try{if(onYukle.ok)return;onYukle.ok=1;
 var bu=location.pathname.split('/').pop()||'index.html';
 var L=$$('a',n).map(function(a){return a.getAttribute('href').split('#')[0]}).filter(function(h,i,A){return h&&A.indexOf(h)===i&&h!==bu});
 if(!L.length)return;
 if(window.HTMLScriptElement&&HTMLScriptElement.supports&&HTMLScriptElement.supports('speculationrules')){var sc=document.createElement('script');sc.type='speculationrules';
  sc.textContent=JSON.stringify({prerender:[{source:'list',urls:L,eagerness:'moderate'}],prefetch:[{source:'list',urls:L,eagerness:'eager'}]});document.head.appendChild(sc)}
 else{var f=function(){L.forEach(function(h){var l=document.createElement('link');l.rel='prefetch';l.href=h;document.head.appendChild(l)})};
  window.requestIdleCallback?requestIdleCallback(f,{timeout:4000}):setTimeout(f,2500)}}catch(x){}}
/* Geri tuşuyla (önbellekten) dönülünce yükleme çizgisi ve geçici seçim kalmasın */
addEventListener('pageshow',function(e){d.classList.toggle('mx-gecis',false);var n=$('.mx-alt');if(n&&e.persisted)$$('a',n).forEach(function(x){x.classList.toggle('mx-bas',false);x.classList.toggle('on',x.getAttribute('aria-current')==='page')})});
/* İç sayfalardaki "Ana Sayfa": bir önceki sayfa ana ekransa yeni yükleme yapılmaz, geçmişte ona dönülür
   (tarayıcı önbellekteki hâlini olduğu gibi gösterir: yeniden çizim, kayma yok). Olmazsa normal bağlantı. */
function eveGit(){try{var N=window.navigation;if(!N||!N.entries||!N.currentEntry||!N.traverseTo)return false;
 if(sessionStorage.getItem('mihrab.ayrilis')!=='home')return false;
 var L=N.entries(),i=N.currentEntry.index,p=location.pathname;
 for(var j=i-1;j>=0;j--){var u=new URL(L[j].url);if(u.origin!==location.origin)return false;if(u.pathname===p)continue;
  if(/(^|\/)(index(\.html)?)?$/.test(u.pathname)&&!u.hash){sessionStorage.setItem('mihrab.eveDon','1');N.traverseTo(L[j].key);return true}return false}}catch(x){}return false}
function eveDon(e){if(eveGit())e.preventDefault()}
function altMenu(dort,aktif){var n=$('.mx-alt');if(n)return n;
 n=el('<nav class="mx-alt" aria-label="Ana menü"></nav>');altCiz(n,dort,aktif);
 document.body.appendChild(n);d.classList.add('mx-altli');return n}

/* Sıradaki vakit (ana sayfanın kaydettiği Diyanet vakitlerinden) */
var PN=[['Fajr','İmsak'],['Sunrise','Güneş'],['Dhuhr','Öğle'],['Asr','İkindi'],['Maghrib','Akşam'],['Isha','Yatsı']];
function J(k){try{var v=localStorage.getItem(k);return v?JSON.parse(v):null}catch(e){return null}}
function dk(v){var a=String(v||'').slice(0,5).split(':');return a.length<2?NaN:+a[0]*60+(+a[1])}
function vakit(){var loc=J('mihrab.loc'),st=J('mihrab.pt2');if(!loc||!st)return null;
 var t0=window.MV&&MV.simdi?MV.simdi():new Date(),gun=function(x){var A=st[loc.k+'|'+x.getFullYear()+'-'+(x.getMonth()+1)];return A&&A[x.getDate()-1]},t=gun(t0);if(!t)return null;
 var s=t0.getHours()*60+t0.getMinutes();
 for(var i=0;i<PN.length;i++){var m=dk(t[PN[i][0]]);if(m>s)return{ad:PN[i][1],s:String(t[PN[i][0]]).slice(0,5),kal:m-s}}
 var y=new Date(t0.getTime()+864e5),ty=gun(y)||t;return{ad:'İmsak',s:String(ty.Fajr).slice(0,5),kal:1440-s+dk(ty.Fajr)}}
function sure(n){var s=Math.floor(n/60),k=n%60;return(s?s+' sa ':'')+k+' dk'}

/* ——— Sayfalara bağlama ——— */
var B={};

/* Ana ekran (index #home). index.html bunu ana betiğinden ÖNCE çağırır (MX.evHazirla): kutucuklar ve alt menü hemen görünür. */
function kurulu(){try{return matchMedia('(display-mode: standalone)').matches||matchMedia('(display-mode: fullscreen)').matches||navigator.standalone===true||document.referrer.indexOf('android-app://')===0||sessionStorage.getItem('mihrab.uyg')==='1'}catch(e){return false}}
function vbYaz(vb){var v=vakit(),h=(v?'<b>'+v.ad+'<em>'+v.s+'</em></b><span>'+sure(v.kal)+' kaldı</span>':'<b>Ezan vakti</b><span>'+((J('mihrab.loc')||{}).ilce?'Yükleniyor…':'Konumunu seç')+'</span>');
 if(vb.__h!==h){vb.innerHTML=h;vb.__h=h}}
/* Üst alan yerinde güncellenir (yeniden kurulmaz): selam yazısı ve sıradaki vakit */
function ustTazele(){var u=$('#home .mh-ust');if(!u)return;var vb=u.querySelector('.mx-vb');if(vb)vbYaz(vb);
 var sel=u.querySelector('.mh-sel'),sm=u.querySelector('.mx-ad-t small');if(sel&&sm&&sm.textContent!==sel.textContent)sm.textContent=sel.textContent}
function evHazirla(){
 var home=$('#home');if(!home||home.dataset.mx)return;home.dataset.mx=1;defs();
 /* Betikler yüklenmeden dokunulan kutucuk kaybolmasın: hazır olunca index.html açar */
 home.addEventListener('click',function(e){if(window.MHhazir)return;var b=e.target.closest('.tile');if(b){window.__dok=b.id;e.stopPropagation()}},true);
 /* Üst alan: index.html her 30 sn'de yeniden çizer → gözle, sonra kendi parçalarımızı ekle */
 function ustDuzen(){var u=$('#home .mh-ust');if(!u||u.querySelector('.mx-vb'))return;
  var dua=u.querySelector('.mh-dua');if(dua&&!dua.querySelector('.mx-dal')){dua.innerHTML='<i class="mx-dal"></i><span>'+dua.textContent+'</span><i class="mx-dal mx-dal-r"></i>'}
  var sat=u.querySelector('.mh-sat');
  var ad=u.querySelector('.mh-ad');if(ad&&!ad.querySelector('.mx-ad-t')){var img=ad.querySelector('img');var sel=u.querySelector('.mh-sel');
   ad.innerHTML='';if(img)ad.appendChild(img);ad.appendChild(el('<span class="mx-ad-t"><small>'+(sel?sel.textContent:'')+'</small><b>El-Mihrâb</b></span>'))}
  if(sat&&!sat.querySelector('.ind-pill')&&!kurulu()){var ip=el('<button type="button" class="ind-pill" title="el-Mihrâb’ı telefonuna uygulama olarak indir"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg><span class="ind-uz">Uygulamayı indir</span><span class="ind-ks">İndir</span></button>');
   ip.onclick=function(e){if(window.mihrabIndir)window.mihrabIndir(e)};sat.insertBefore(ip,sat.querySelector('.mh-ay')||null);d.classList.add('mx-web')}
  if(dua&&!u.querySelector('.mx-ayrac'))dua.before(el('<div class="mx-ayrac" aria-hidden="true"></div>'));
  var oz=u.querySelector('.mh-oz');
  /* Yalnız gösterge: dokununca bir yere gitmez (yer hiç seçilmemişse yer seçme penceresi açılır) */
  var vb=el('<div class="mx-vb"></div>');vbYaz(vb);
  vb.onclick=function(){if(!J('mihrab.loc')&&typeof vkKonumSec==='function')vkKonumSec()};
  if(oz)oz.before(vb);else u.querySelector('.mh-in').appendChild(vb)}
 ustDuzen();var u0=$('#home .hm');if(u0)new MutationObserver(function(){ustDuzen()}).observe(u0,{childList:true,subtree:true});
 /* Kutucuklar: kemer rozet + alt yazı rozetleri */
 var TL={hNamaz:['#1E5A44','rahle','Namaz ve Kur’an','Vakitler, ezber, kıble, tilavet'],hStudy:['#55602E','kemer','Dirâset','Tefsir · Fıkıh · Hadis · Ahlak · Akaid','İlmî Çalışmalar'],
  hMedrese:['#1D5560','medrese','Medrese','Sarf · Nahiv · Kelime Kur’an','Klasik Müfredat'],hIhtisas:['#4B2E6B','kubbe','İhtisas','Belâgat · Tefsir · Hadis · Fıkıh','İlmî İhtisas'],
  hKadem:['#8A6A2A','kademe','Kadem','Diyanet sınavları · MBSTS · DHBT','Sınav Hazırlık'],hDiller:['#1D6A66','kure','Diller','Arapça · Farsça · İngilizce · Çocuk','Dil Akademisi'],
  hDinle:['#7A3B2E','rahle','Kur’an Dinle','72 okuyuş · Ezber · Âyet âyet çalış','Tilâvet'],hSesli:['#3E5A2E','kulaklik','Sesli Kitaplık','Kitaplar · Mütûn · Metinle dinle','Dinlemeye Başla']};
 Object.keys(TL).forEach(function(id){var b=document.getElementById(id);if(!b||b.querySelector('.mx-rozet'))return;var x=TL[id];
  var sv=b.querySelector('svg');if(sv)sv.remove();
  b.insertBefore(el(rozet(x[0],x[1])),b.firstChild);
  var bb=b.querySelector('b');if(bb&&!b.querySelector('.mx-ok'))bb.insertAdjacentHTML('afterend','<i class="mx-ok" aria-hidden="true"></i>');
  var sub=b.querySelector('.hm-sub');if(sub&&id!=='hStudy')sub.textContent=x[3];
  if(!b.querySelector('.mx-cip'))b.appendChild(el('<span class="mx-cip'+(id==='hNamaz'?' mx-cip-v':'')+'">'+(x[4]||'')+'</span>'));
  b.classList.add('mx-tile')});
 /* Namaz kutucuğundaki çip: sıradaki vakit */
 function cip(){var c=$('#hNamaz .mx-cip');if(!c)return;var v=vakit();c.textContent=v?v.ad+' '+v.s+' · '+sure(v.kal):'Ezan vakti';c.style.display=''}
 cip();setInterval(function(){cip();ustTazele()},30000);addEventListener('mhust',ustTazele);['mihrab-vakit','mihrab-konum'].forEach(function(o){addEventListener(o,function(){cip();ustTazele()})});document.addEventListener('visibilitychange',function(){if(!document.hidden){cip();ustTazele()}});addEventListener('pageshow',function(){cip();ustTazele()});
 /* Dirâset kutucuğu: altta "İlmî Çalışmalar" çipi, alt yazı sabit */
 var st=$('#hStudyT');if(st){var ss=st.cloneNode(false);ss.removeAttribute('id');ss.textContent='Tefsir · Fıkıh · Hadis · Ahlak · Akaid';var sb=document.querySelector('#hStudy>b');if(sb&&sb.firstChild&&sb.firstChild.nodeType===3)sb.firstChild.textContent='Dirâset';st.style.display='none';st.after(ss)}
 /* Alt menü (yalnız ana sayfa ve Namaz ekranı görünürken) */
 altMenu('','ana');var ev0=!home.classList.contains('hide');d.classList.toggle('mx-evde',ev0);
 /* alt oynatıcı yalnız ses çalarken görünür (html.mx-cal, index.html > upd); payı o zaman ayrılır */
 /* mx-hazir burada değil: index.html ana betiği bitince (oynatıcı ve yazılar yerindeyken) ekler → ana ekran tek seferde görünür */}

/* Ana sayfa + Namaz ve Kur'an ekranı */
B.index=function(){
 var home=$('#home');if(!home)return;evHazirla();
 var altDurum='';
 function alt(){var n=$('.mx-alt');if(!n)return;var ev=!home.classList.contains('hide'),nm=$('#namaz'),nmA=!!(nm&&!nm.classList.contains('hide'));
  d.classList.toggle('mx-evde',ev);d.classList.toggle('mx-nmde',nmA);
  n.style.display=(ev||nmA)?'':'none';d.classList.toggle('mx-altli',ev||nmA);
  var dr=nmA?'namaz':'ev';if(dr!==altDurum){altDurum=dr;altCiz(n,nmA?'namaz':'',nmA?'namaz':'ana')}}
 function oyn(){var p=$('footer.player');d.classList.toggle('mx-oyn',!!p&&d.classList.contains('mx-evde')&&d.classList.contains('mx-cal'))}
 addEventListener('mihrab-cal',oyn);
 addEventListener('pagehide',function(){try{sessionStorage.setItem('mihrab.ayrilis',home.classList.contains('hide')?'x':'home')}catch(e){}});
 addEventListener('pageshow',function(e){try{if(sessionStorage.getItem('mihrab.eveDon')){sessionStorage.removeItem('mihrab.eveDon');if(home.classList.contains('hide')&&window.showHome)showHome()}}catch(x){}});
 alt();oyn();new MutationObserver(function(){alt();oyn()}).observe(home,{attributes:true,attributeFilter:['class']});
 var pl=$('footer.player');if(pl)new MutationObserver(oyn).observe(pl,{attributes:true,attributeFilter:['class','style']});
 var nm=$('#namaz');if(nm)new MutationObserver(alt).observe(nm,{attributes:true,attributeFilter:['class']});
 /* Namaz ve Kur'an başlığı: kemerli üst + süslü başlık */
 if(nm&&!nm.querySelector('.mx-ust')){var nh=nm.querySelector('.nmm-h');
  if(nh){var h=ust({geri:function(){var x=$('#nmX');if(x)x.click();else location.href='index.html'}});
   var sag=h.querySelector('.mx-sag');sag.innerHTML='<button type="button" class="mx-ib" aria-label="Ayarlar">'+ik('ayar')+'</button>';
   sag.firstChild.onclick=function(){if(window.anaAyar)anaAyar()};
   nh.before(h);nh.classList.add('mx-nm-bas')}}
};

/* Medrese */
B.medrese=function(){
 function bagla(){var v=$('#v');if(!v)return;var mh=v.querySelector('.mh');
  if(mh&&!mh.classList.contains('mx-eski')&&v.querySelector('.md-ana')){mh.classList.add('mx-eski');
   var h=ust({geri:function(){if(!eveGit())location.href='index.html'}});
   var sag=h.querySelector('.mx-sag'),chip=mh.querySelector('.chip');
   sag.innerHTML='<button type="button" class="mx-ib" aria-label="Nasıl çalışılır">'+ik('soru')+'</button>';
   sag.lastChild.onclick=function(){if(window.Nasil)Nasil.ac('medrese')};
   mh.before(h);
   var bas=v.querySelector('.md-bas');if(bas&&!bas.querySelector('.mx-bas')){
    var ar=bas.querySelector('.hero-ar');var b=baslik('Medrese','',chip?'':'');
    bas.insertBefore(b,bas.firstChild);if(chip){chip.classList.add('mx-tekrar');b.appendChild(chip)}
    if(ar)ar.classList.add('mx-kartus')}}
  /* Kart rozetleri */
  $$('.md-ana .md-k .rk').forEach(function(r){if(!r.classList.contains('mx-kemerli')){r.classList.add('mx-kemerli');r.insertAdjacentHTML('beforeend','<i class="mx-rim"></i>')}})}
 bagla();var v=$('#v');if(v)new MutationObserver(bagla).observe(v,{childList:true});
 addEventListener('hashchange',function(){setTimeout(bagla,0)});
 altMenu('','medrese');
 function gor(){var n=$('.mx-alt');if(!n)return;var ana=!!$('#v .md-ana');n.style.display=ana?'':'none';d.classList.toggle('mx-altli',ana)}
 gor();if(v)new MutationObserver(gor).observe(v,{childList:true});
};

/* İhtisas */
B.ihtisas=function(){
 function bagla(){var m=$('#m'),top=$('#top');if(!m||!top)return;var ana=!!m.querySelector('.alanlar');
  d.classList.toggle('mx-ana',ana);
  if(ana&&!$('#mxUst')){var h=ust({geri:function(){if(eveGit())return;var g=$('#geri');if(g)g.click();else location.href='index.html'}});h.id='mxUst';
   var sag=h.querySelector('.mx-sag');sag.innerHTML='<button type="button" class="mx-ib" aria-label="Nasıl çalışılır">'+ik('soru')+'</button>';
   sag.lastChild.onclick=function(){if(window.Nasil)Nasil.ac('ihtisas')};
   sag.insertAdjacentHTML('afterbegin','<button type="button" class="mx-ib" aria-label="Bütün ilimlerde ara">'+ik('ara')+'</button>');
   sag.firstChild.onclick=function(){var a=$('.ih-ara');if(!a)return;a.hidden=!a.hidden;if(!a.hidden)a.querySelector('input').focus()};top.before(h)}
  var hh=$('#mxUst');if(hh)hh.style.display=ana?'':'none';
  if(ana){var h1=m.querySelector(':scope>h1');if(h1&&!h1.classList.contains('mx-h1')){h1.classList.add('mx-h1');h1.innerHTML='<i class="mx-dal"></i><span>'+h1.textContent+'</span><i class="mx-dal mx-dal-r"></i>'}
   $$('.alan .rk',m).forEach(function(r){if(!r.classList.contains('mx-kemerli')){r.classList.add('mx-kemerli');r.insertAdjacentHTML('beforeend','<i class="mx-rim"></i>')}});
   $$('.alan',m).forEach(function(a){if(!a.querySelector('.mx-ok'))a.insertAdjacentHTML('beforeend','<i class="mx-ok" aria-hidden="true"></i>')})}}
 bagla();var m=$('#m');if(m)new MutationObserver(bagla).observe(m,{childList:true});addEventListener('hashchange',function(){setTimeout(bagla,0)});
 altMenu('ihtisas','ihtisas');
 function gor(){var n=$('.mx-alt');if(!n)return;var a=d.classList.contains('mx-ana');n.style.display=a?'':'none';d.classList.toggle('mx-altli',a)}
 gor();if(m)new MutationObserver(gor).observe(m,{childList:true});
};

/* Dirâset (diraset.html): İhtisas gibi kemerli üst başlık + alt menü */
B.diraset=function(){var m=$('#m');if(m&&!$('#mxUst')){var h=ust({geri:function(){if(!eveGit())location.href='index.html'}});h.id='mxUst';
  h.querySelector('.mx-sag').innerHTML='<button type="button" class="mx-ib" aria-label="Nasıl çalışılır">'+ik('soru')+'</button>';h.querySelector('.mx-sag').firstChild.onclick=function(){if(window.Nasil)Nasil.ac('diraset')};m.before(h)}
 altMenu('','diraset')};

/* Kur'an Dinle */
B.dinle=function(){var m=$('#m');if(!m||$('#mxUst'))return;var h=ust({geri:function(){if(!eveGit())location.href='index.html'}});h.id='mxUst';m.before(h)};

/* Kadem */
B.kadem=function(){
 var RZR=['#1E5A44','#8A6A2A','#24406A','#5B3F86','#1D6A6A','#A8462E','#A8852E','#55602E','#A3283C','#2C5CA0','#7A4E2A','#2E7A52'];
 function bagla(){var m=$('#m'),top=$('#top');if(!m||!top)return;var ana=!!m.querySelector('.km-grup');d.classList.toggle('mx-ana',ana);
  if(ana&&!$('#mxUst')){var h=ust({geri:function(){if(!eveGit())location.href='index.html'}});h.id='mxUst';
   var sag=h.querySelector('.mx-sag'),eski=top.querySelector('.sag');
   sag.innerHTML='<button type="button" class="mx-ib" aria-label="Nasıl çalışılır">'+ik('soru')+'</button>';
   sag.firstChild.onclick=function(){if(window.Nasil)Nasil.ac('kadem')};
   var hs=top.querySelector('.hs-b');if(hs){sag.insertBefore(hs.parentNode||hs,sag.firstChild)}
   top.before(h)}
  var hh=$('#mxUst');if(hh)hh.style.display=ana?'':'none';
  if(ana){var h1=m.querySelector(':scope>h1');if(h1&&!h1.classList.contains('mx-h1')){h1.classList.add('mx-h1');h1.innerHTML='<i class="mx-dal"></i><span>'+h1.textContent+'</span><i class="mx-dal mx-dal-r"></i>'}
   $$('.km-dn .l>a',m).forEach(function(a,i){if(a.querySelector('.mx-yz'))return;a.style.setProperty('--r',RZR[i%RZR.length]);
    a.insertAdjacentHTML('beforeend','<i class="mx-yz" aria-hidden="true"><svg viewBox="0 0 40 40"><path d="M20 2l4.6 6.8 8-1.8-1.8 8L38 20l-6.8 4.6 1.8 8-8-1.8L20 38l-4.6-6.8-8 1.8 1.8-8L2 20l6.8-4.6-1.8-8 8 1.8z"/><path class="k" d="M20 11c-3 3-4 6-4 9 0 3 2 5 4 6 2-1 4-3 4-6 0-3-1-6-4-9zM20 26v4"/></svg></i>')});
   $$('.km-s .rz',m).forEach(function(r,i){if(!r.classList.contains('mx-kemerli')){r.classList.add('mx-kemerli');r.insertAdjacentHTML('beforeend','<i class="mx-rim"></i>')}})}}
 bagla();var m=$('#m');if(m)new MutationObserver(bagla).observe(m,{childList:true});addEventListener('hashchange',function(){setTimeout(bagla,0)});
 altMenu('kadem','kadem');
 function gor(){var n=$('.mx-alt');if(!n)return;var a=d.classList.contains('mx-ana');n.style.display=a?'':'none';d.classList.toggle('mx-altli',a)}
 gor();if(m)new MutationObserver(gor).observe(m,{childList:true});
};

/* Diller */
B.diller=function(){
 var DR={'Arapça':['#1E5A44','rahle'],'Farsça':['#1D6A6A','fars'],'İngilizce':['#24406A','kure'],'Osmanlıca':['#9A3E26','rulo'],'ALES':['#9C7A2E','nisan'],'Çocuk':['#2E7A52','yildiz']};
 RZ.fars='<rect x="16" y="12" width="28" height="38" rx="2" fill="currentColor" fill-opacity=".14"/><path d="M16 12h28v38H16z"/><path d="M30 20c5 0 8 4 8 11s-3 11-8 11-8-4-8-11 3-11 8-11z"/><path d="M19 50v3M41 50v3"/>';
 function bagla(){var ust0=$('#ust');if(ust0&&!$('#mxUst')){var h=ust({geri:function(){var g=$('#geriB');if(g)g.click();else if(!eveGit())location.href='index.html'}});h.id='mxUst';
   var sag=h.querySelector('.mx-sag');sag.innerHTML='<button type="button" class="mx-ib" aria-label="Nasıl çalışılır">'+ik('soru')+'</button>';
   sag.lastChild.onclick=function(){if(window.Nasil)Nasil.ac('diller')};ust0.before(h)}
  $$('h1,h2').forEach(function(h1){if(h1.closest('#ust,.mx-ust,.mx-bas'))return;if(/^\s*Diller\s*$/.test(h1.textContent)&&!h1.classList.contains('mx-h1')){h1.classList.add('mx-h1');h1.innerHTML='<i class="mx-dal"></i><span>Diller</span><i class="mx-dal mx-dal-r"></i>'}});
  var CP={'Arapça':['Sesli Metinler','YDS','Sözlük'],'Farsça':['Klasik & Modern','YDS','Sözlük'],'İngilizce':['4000 Kelime','Hikâyeler','Sözlük'],'Osmanlıca':['6 Bölüm','50 Ünite'],'ALES':['Konu Kartları','Soru Bankası','Denemeler']};
  $$('.ysec>a').forEach(function(k){if(k.dataset.mxd)return;var a=k.querySelector('.ad');if(!a)return;var ad=a.textContent.trim(),x=DR[ad];if(!x)return;
   k.dataset.mxd=1;k.classList.add('mx-dil');k.insertAdjacentHTML('afterbegin',rozet(x[0],x[1]));k.insertAdjacentHTML('beforeend','<i class="mx-ok" aria-hidden="true"></i>');
   var sm=k.querySelector('.ust2 small');if(sm&&CP[ad])sm.insertAdjacentHTML('afterend','<span class="mx-ciplar">'+CP[ad].map(function(c){return '<span class="mx-cip">'+c+'</span>'}).join('')+'</span>')})}
 bagla();new MutationObserver(function(){clearTimeout(bagla.t);bagla.t=setTimeout(bagla,30)}).observe(document.body,{childList:true,subtree:true});
};

/* "Kaldığın yerden devam et" penceresi: bölüme girince günde bir kez çıkar, sayfada yer tutmaz */
function devam(bolum,ad,alt,href){
 var g=new Date().toDateString(),K='mihrab.devam.'+bolum;
 function ac(){try{if(localStorage.getItem(K)===g)return}catch(e){return}
  if($('.mx-dev,.nsl-k,[role=dialog]'))return;
  var yer=location.href,p=el('<div class="mx-dev"><div class="mx-dev-k" tabindex="-1" role="dialog" aria-modal="true" aria-label="Kaldığın yerden devam et"><small>Kaldığın yer</small><b></b><p></p><a class="mx-dev-a" href="#">Devam et</a><button type="button" class="mx-dev-b">Şimdi değil</button></div></div>');
  p.querySelector('b').textContent=ad;p.querySelector('p').textContent=alt||'';p.querySelector('a').href=href;
  try{localStorage.setItem(K,g)}catch(e){}
  function kapat(){p.remove();document.removeEventListener('keydown',tus);removeEventListener('hashchange',kapat);removeEventListener('pagehide',kapat)}
  function tus(e){if(e.key==='Escape')kapat()}
  p.onclick=function(e){if(e.target===p||e.target.closest('.mx-dev-b'))kapat();else if(e.target.closest('a'))setTimeout(kapat,0)};
  document.addEventListener('keydown',tus);addEventListener('hashchange',kapat);addEventListener('pagehide',kapat);
  setTimeout(function(){if(location.href!==yer)return kapat();document.body.appendChild(p);p.firstChild.focus({preventScroll:true})},350)}
 if(document.prerendering)document.addEventListener('prerenderingchange',ac,{once:true});else ac()}

function basla(){defs();var f=B[yol];if(f)try{f()}catch(e){if(window.console)console.warn('mx',e)}d.classList.add('mx-hazir')}
setTimeout(function(){d.classList.add('mx-hazir')},2500);
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',basla);else basla();

window.MX={devam:devam,evHazirla:evHazirla,eveGit:eveGit,tema:T,uygula:uygula,rozet:rozet,ik:ik,ust:ust,baslik:baslik,altMenu:altMenu,vakit:vakit};
})();
