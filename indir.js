/* el-Mihrâb — "Uygulamayı indir" düğmesi (ana sayfa, tanıtım, /indir).
   - Chrome / Edge / Samsung İnternet "kurulabilir" sinyali verirse (beforeinstallprompt) tek dokunuşla kurar.
   - Sinyal yoksa (iPhone, Firefox, Instagram/Facebook/TikTok içi tarayıcı…) cihaza göre adım adım yol gösterir.
   - Yüklü uygulamada (standalone) hiçbir şey göstermez.
   Kullanım: <script src="indir.js?v=2" defer></script>; [data-indir] olan her öğe düğme olur.
   data-indir="android" / "ios": o telefonun yolunu gösterir; başka cihazda /indir adresini verir. <html> cih-android / cih-ios sınıfı alır.
   Ana sayfada (#home) üst alana kendiliğinden "İndir" düğmesi eklenir. Adımlar #indirAdim varsa oraya da yazılır. */
(function(){
 if(window.__indir)return;window.__indir=1;
 var ua=navigator.userAgent||'',D=document,KOK=(D.currentScript&&D.currentScript.src||location.href).replace(/[^\/]*$/,'');
 function kurulu(){try{return matchMedia('(display-mode: standalone)').matches||matchMedia('(display-mode: fullscreen)').matches||navigator.standalone===true||D.referrer.indexOf('android-app://')===0||sessionStorage.getItem('mihrab.uyg')==='1'}catch(e){return false}}
 var istem=null;
 addEventListener('beforeinstallprompt',function(e){e.preventDefault();istem=e;D.documentElement.classList.add('kurulabilir')});
 addEventListener('appinstalled',function(){istem=null;try{localStorage.setItem('mihrab.kuruldu','1')}catch(e){}gizle();bildir('el-Mihrâb ana ekranınıza eklendi ✓')});
 /* Kurulabilmek için sayfayı bir service worker yönetmeli */
 if('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register(KOK+'sw.js').catch(function(){});

 var CIOS,CAND,ios=/iphone|ipad|ipod/i.test(ua)||(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1),
     android=/android/i.test(ua),
     icTarayici=/FBAN|FBAV|FB_IAB|Instagram|Line\/|TikTok|musical_ly|Snapchat|Twitter|; wv\)|GSA\//i.test(ua),
     samsung=/SamsungBrowser/i.test(ua),firefox=/Firefox|FxiOS/i.test(ua),
     iosBaska=ios&&/CriOS|FxiOS|EdgiOS|OPiOS/i.test(ua);
 CIOS=ios;CAND=android;
 if(ios||android)D.documentElement.classList.add(ios?'cih-ios':'cih-android');
 var ADRES='https://el-mihrab.com/indir';

 function RS(p){return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'+p+'</svg>'}
 /* t: istenen telefon ('android' | 'ios'); boşsa bu cihaz */
 function adimlar(t){
  var h='',ios=t?t==='ios':CIOS,android=t?t==='android':CAND,bu=t?(t==='ios'?CIOS:CAND):true;
  if(!bu)h+='<p>Bu cihaz '+(ios?'iPhone':'Android')+' değil. '+(ios?'iPhone’unda Safari’yi':'Android telefonunda Chrome’u')+' aç, şu adrese gir: <b>el-mihrab.com/indir</b> <button type="button" class="ind-kp" data-kopyala>Bağlantıyı kopyala</button></p>';
  if(icTarayici&&bu){
   h+='<p><b>Şu an bir uygulamanın içindeki tarayıcıdasınız</b> (Instagram, Facebook, WhatsApp, TikTok…). Buradan kurulum yapılamaz.</p>'+
      '<ol><li>Sağ üst köşedeki <b>⋮</b> ya da <b>⋯</b> simgesine dokunun.</li><li><b>'+(ios?'Safari’de aç':'Tarayıcıda aç / Chrome’da aç')+'</b>’ı seçin.</li><li>Açılan sayfada <b>Uygulamayı indir</b>’e yeniden dokunun.</li></ol>';
   if(android)h+='<p><a class="ind-b" href="intent://el-mihrab.com/indir#Intent;scheme=https;package=com.android.chrome;end">Chrome’da aç</a></p>';
   h+='<p>Olmazsa bağlantıyı kopyalayıp '+(ios?'Safari':'Chrome')+'’ye yapıştırın: <button type="button" class="ind-kp" data-kopyala>Bağlantıyı kopyala</button></p>';
   return h}
  if(ios){
   if(iosBaska&&bu)h+='<p class="ind-n">En sorunsuz kurulum <b>Safari</b> iledir. Safari’de <b>el-mihrab.com/indir</b> adresini açın; ya da bu tarayıcının paylaş menüsünü deneyin.</p>';
   h+='<p><b>iPhone / iPad: üç adım</b></p><ol class="ind-a">'+
      '<li>'+RS('<path d="M12 15V3M8 7l4-4 4 4"/><path d="M8 10H6v11h12V10h-2"/>')+'<span>Safari’de <b>Paylaş</b> simgesine dokun <small>(görünmüyorsa önce ⋯ düğmesine dokun)</small></span></li>'+
      '<li>'+RS('<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8.500v7M8.500 12h7"/>')+'<span>Listeyi kaydır, <b>Ana Ekrana Ekle</b>’yi seç</span></li>'+
      '<li>'+RS('<path d="M5 12.500l4.500 4.500L19 7.500"/>')+'<span>Sağ üstte <b>Ekle</b>’ye dokun</span></li></ol>'+
      '<p class="ind-n">el-Mihrâb simgesi ana ekranına gelir; tam ekran uygulama gibi açılır.</p>';
   return h}
  if(android){
   if(samsung&&bu)h+='<p><b>Samsung İnternet</b></p><ol><li>Alttaki <b>☰</b> menüsüne dokunun.</li><li><b>Sayfayı ekle</b> → <b>Ana ekran</b>’ı seçin.</li></ol>';
   else if(firefox&&bu)h+='<p><b>Firefox</b></p><ol><li>Sağ üstteki/alttaki <b>⋮</b> menüsüne dokunun.</li><li><b>Yükle</b> ya da <b>Ana ekrana ekle</b>’yi seçin.</li></ol>';
   else h+='<p><b>Android (Chrome)</b></p><ol><li>Sağ üstteki <b>⋮</b> menüsüne dokunun.</li><li><b>Uygulamayı yükle</b> ya da <b>Ana ekrana ekle</b>’yi seçin.</li><li><b>Yükle</b>’ye dokunun.</li></ol>';
   h+='<p class="ind-n">Seçenek görünmüyorsa sayfayı bir kez yenileyip yeniden deneyin.</p>';
   return h}
  if(firefox)return '<p><b>Bilgisayar</b></p><p>Firefox masaüstünde uygulama kurmayı desteklemiyor. <b>Chrome</b> ya da <b>Edge</b> ile <b>el-mihrab.com</b>’u açıp adres çubuğunun sağındaki <b>Yükle ⊕</b> simgesine tıklayın.</p>';
  if(/Safari/.test(ua)&&!/Chrome|Chromium|Edg\//.test(ua))return '<p><b>Mac (Safari)</b></p><ol><li>Menü çubuğunda <b>Dosya</b>’ya tıklayın.</li><li><b>Dock’a Ekle</b>’yi seçin.</li></ol>';
  return '<p><b>Bilgisayar (Chrome / Edge)</b></p><ol><li>Adres çubuğunun sağındaki <b>Yükle ⊕</b> simgesine tıklayın.</li><li>Görünmüyorsa <b>⋮</b> menüsünden <b>Yayınla, kaydet ve paylaş → Sayfayı uygulama olarak yükle</b> (Edge’de <b>Uygulamalar → Bu siteyi uygulama olarak yükle</b>) seçin.</li></ol>';
 }

 var CSS='.ind-ov{position:fixed;inset:0;z-index:2147483000;background:rgba(14,22,19,.55);display:flex;align-items:flex-end;justify-content:center;font:15.5px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}'+
  '.ind-k{background:#fffaf0;color:#2b2418;width:min(520px,100%);max-height:92vh;overflow:auto;border-radius:24px 24px 0 0;padding:16px 20px calc(18px + env(safe-area-inset-bottom));box-shadow:0 -10px 40px rgba(0,0,0,.25)}'+
  '.ind-ust{display:flex;align-items:center;gap:12px;margin-bottom:6px}.ind-ust img{width:46px;height:46px;border-radius:12px}.ind-ust b{font:700 20px/1.2 Georgia,serif;flex:1}'+
  '.ind-x{border:0;background:none;font:600 14px system-ui;color:inherit;opacity:.6;cursor:pointer;padding:8px}'+
  '.ind-k ol{margin:6px 0 12px;padding-left:22px}.ind-k li{margin:4px 0}.ind-k p{margin:8px 0}.ind-n{opacity:.75;font-size:14px}.ind-s{opacity:.7;font-size:13.5px}'+
  '.ind-a{list-style:none;padding:0!important}.ind-a li{display:flex;align-items:center;gap:14px;margin:8px 0!important;padding:10px 12px;border:1px solid rgba(168,130,58,.4);border-radius:14px}.ind-a svg{flex:0 0 38px;width:38px;height:38px;padding:7px;border-radius:10px;background:#1f5f4f;color:#fff}.ind-a small{opacity:.75}'+
  '.ind-b{display:inline-block;background:#1f5f4f;color:#fff!important;text-decoration:none;border:0;border-radius:12px;padding:10px 16px;font:700 15px system-ui;cursor:pointer}'+
  'button.ind-kp{display:inline;background:none;border:1.5px solid #1f5f4f;color:#1f5f4f;border-radius:10px;padding:4px 10px;font:600 14px system-ui;cursor:pointer}'+
  '@media(min-width:700px){.ind-ov{align-items:center}.ind-k{border-radius:22px}}'+
  '@media(prefers-color-scheme:dark){.ind-k{background:#1b1915;color:#efe7d6}button.ind-kp{border-color:#55b394;color:#55b394}}'+
  '.ind-pill{display:inline-flex;align-items:center;gap:6px;border:0;border-radius:999px;padding:7px 13px;background:#F5C76B;color:#1d1a14;font:700 14px system-ui,-apple-system,sans-serif;cursor:pointer;box-shadow:0 2px 8px rgba(0,0,0,.2);white-space:nowrap;margin-left:auto}'+
  '.ind-pill svg{width:16px;height:16px}.ind-ks{display:none}@media(max-width:480px){.ind-uz{display:none}.ind-ks{display:inline}.ind-pill{padding:7px 11px}}'+
  '.ind-tst{position:fixed;left:50%;bottom:calc(22px + env(safe-area-inset-bottom));transform:translateX(-50%);background:#1f2a26;color:#fff;padding:10px 16px;border-radius:12px;font:600 14px system-ui;z-index:2147483001}';
 function stil(){if(D.getElementById('ind-css'))return;var s=D.createElement('style');s.id='ind-css';s.textContent=CSS;D.head.appendChild(s)}
 function bildir(m){stil();var t=D.createElement('div');t.className='ind-tst';t.textContent=m;D.body.appendChild(t);setTimeout(function(){t.remove()},3200)}
 function kopyala(){var ok=function(){bildir('Bağlantı kopyalandı')};try{navigator.clipboard.writeText(ADRES).then(ok,function(){prompt('Bağlantıyı kopyalayın:',ADRES)})}catch(e){prompt('Bağlantıyı kopyalayın:',ADRES)}}
 function pencere(t){
  stil();var o=D.createElement('div');o.className='ind-ov';
  o.innerHTML='<div class="ind-k" role="dialog" aria-label="Uygulamayı indir"><div class="ind-ust"><img src="'+KOK+'icon-192.png" alt=""><b>el-Mihrâb’ı telefonuna indir</b><button type="button" class="ind-x">Kapat</button></div>'+
   '<p class="ind-n">Ücretsizdir, mağaza gerekmez; birkaç saniyede ana ekranınıza eklenir.</p>'+adimlar(t)+'</div>';
  o.addEventListener('click',function(e){if(e.target===o||e.target.closest('.ind-x'))o.remove();if(e.target.closest('[data-kopyala]'))kopyala()});
  D.body.appendChild(o)}
 function indir(e){
  if(e&&e.preventDefault)e.preventDefault();
  if(kurulu()){bildir('el-Mihrâb zaten uygulama olarak açık ✓');return}
  var t=this&&this.getAttribute?this.getAttribute('data-indir'):'';if(t!=='android'&&t!=='ios')t='';
  if(istem&&t!=='ios'&&!(t&&!CAND)){var p=istem;istem=null;try{p.prompt()}catch(x){pencere(t);return}(p.userChoice||Promise.resolve({})).then(function(c){if(c&&c.outcome==='accepted')bildir('Yükleniyor… Birazdan ana ekranınızda olacak.');else pencere(t)}).catch(function(){});return}
  pencere(t)}
 window.mihrabIndir=indir;
 function gizle(){var l=D.querySelectorAll('[data-indir],.ind-pill');for(var i=0;i<l.length;i++)l[i].style.display='none'}
 var IKON='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 10l5 5 5-5M5 21h14"/></svg>';
 function bagla(){
  if(kurulu()){gizle();return}
  var l=D.querySelectorAll('[data-indir]');for(var i=0;i<l.length;i++)if(!l[i].__ind){l[i].__ind=1;l[i].addEventListener('click',indir)}
  var a=D.getElementById('indirAdim');if(a&&!a.__ind){a.__ind=1;stil();a.innerHTML=adimlar();a.addEventListener('click',function(e){if(e.target.closest('[data-kopyala]'))kopyala()})}
  /* Ana sayfa: üst alandaki başlık satırına küçük "İndir" düğmesi */
  var h=D.getElementById('home');
  if(h){var sat=h.querySelector('.mh-sat');if(sat&&!sat.querySelector('.ind-pill')){stil();var b=D.createElement('button');b.type='button';b.className='ind-pill';b.innerHTML=IKON+'<span class="ind-uz">Uygulamayı indir</span><span class="ind-ks">İndir</span>';b.title='el-Mihrâb’ı telefonuna uygulama olarak indir';b.addEventListener('click',indir);var ay=sat.querySelector('.mh-ay');sat.insertBefore(b,ay||null);if(ay)ay.style.marginLeft='8px'}}
 }
 function basla(){bagla();var h=D.getElementById('home');if(h&&window.MutationObserver&&!kurulu())new MutationObserver(function(){bagla()}).observe(h,{childList:true,subtree:true})}
 if(D.readyState==='loading')D.addEventListener('DOMContentLoaded',basla);else basla();
 if(/[?&]indir\b/.test(location.search))addEventListener('load',function(){setTimeout(indir,400)});
})();
