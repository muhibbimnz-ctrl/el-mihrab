/* el-Mihrâb açılış ekranı: Ezan Vakti (dosya adı eski "salavat" ekranından kaldı).
   Uygulama her açıldığında bir kez gösterilir (oturum başına; sayfa içi geçişlerde ve adresle doğrudan bir bölüm açılınca çıkmaz).
   Telefon ekranına tam sığar (kaydırma yok). Yukarıdan aşağı: kemerli el-Mihrâb başlığı (logo), yer + Miladî / Hicrî / Rûmî tarih,
   sıradaki vakte geri sayım + kerahat durumu + güneş yayı, günün altı vakti, büyük "El-Mihrâb'a gir" düğmesi (ana sayfayı açar).
   Vakitler ana sayfanın kaydettiği Diyanet tablosundan okunur (localStorage mihrab.loc + mihrab.pt2; bkz. vakit.js).
   Konum seçilmemişse "Konumunu seç" Ezan Vakti ekranını açar.
   Kerahat: güneş doğduktan sonra 45 dk, öğleden önce 45 dk, akşamdan önce 45 dk.
   window.gunNasihati(liste) → bugünkü nasihatin sırası (nasihat.html kullanır). */
(function(){
 function gunSira(n){var d=new Date();return Math.floor((Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()))/864e5)%n}
 window.gunNasihati=function(L){return L&&L.length?gunSira(L.length):0};
 if(!document.getElementById('home'))return;
 try{if(location.hash||location.search.indexOf('dirase=')>=0||sessionStorage.getItem('mihrab.salavat'))return;
  var r=document.referrer;if(r&&r.indexOf(location.origin)===0)return;
  sessionStorage.setItem('mihrab.salavat','1')}catch(e){return}
 window.__salavatAcik=1;

 var VK=[['Fajr','İmsak'],['Sunrise','Güneş'],['Dhuhr','Öğle'],['Asr','İkindi'],['Maghrib','Akşam'],['Isha','Yatsı']];
 var AY=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'],GN=['Pazar','Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi'];
 var RUMI=['Kânûn-ı Sânî','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Teşrîn-i Evvel','Teşrîn-i Sânî','Kânûn-ı Evvel'];
 var HAY=['Muharrem','Safer','Rebîülevvel','Rebîülâhir','Cemâziyelevvel','Cemâziyelâhir','Receb','Şâbân','Ramazan','Şevval','Zilkade','Zilhicce'];
 function J(k){try{var v=localStorage.getItem(k);return v?JSON.parse(v):null}catch(e){return null}}
 function dk(v){var a=String(v||'').slice(0,5).split(':');return a.length<2?NaN:+a[0]*60+(+a[1])}
 function p2(n){return(n<10?'0':'')+n}
 function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
 /* Rûmî takvim: Jülyen takvimi (bugün 13 gün geri), yıl 1 Mart'ta değişir, Hicrî 1256'dan beri yıl farkı 584 */
 function rumi(n){var j=new Date(n.getFullYear(),n.getMonth(),n.getDate()-13),m=j.getMonth();return j.getDate()+' '+RUMI[m]+' '+(j.getFullYear()-(m>=2?584:585))}
 function hicri(n,t){if(t&&t.hicri)return String(t.hicri);
  try{var P=new Intl.DateTimeFormat('en-u-ca-islamic-umalqura',{day:'numeric',month:'numeric',year:'numeric'}).formatToParts(n),o={};P.forEach(function(x){o[x.type]=x.value});
   return parseInt(o.day,10)+' '+HAY[parseInt(o.month,10)-1]+' '+parseInt(o.year,10)}catch(e){return''}}
 var loc=J('mihrab.loc'),st=J('mihrab.pt2');
 function gun(x){if(!loc||!st)return null;var A=st[loc.k+'|'+x.getFullYear()+'-'+(x.getMonth()+1)];return A&&A[x.getDate()-1]}
 /* Şu ana göre: bugünün vakitleri, sıradaki vaktin sırası (6 = yarının imsakı), önceki vaktin zamanı */
 function durum(){var n=new Date(),t=gun(n);if(!t)return null;
  var b=new Date(n.getFullYear(),n.getMonth(),n.getDate()),T=function(x,g){return new Date(b.getTime()+(g||0)*864e5+dk(x)*6e4)};
  var L=VK.map(function(v){return{k:v[0],ad:v[1],s:String(t[v[0]]).slice(0,5),z:T(t[v[0]])}});
  for(var i=0;i<L.length;i++)if(L[i].z>n){var dun=gun(new Date(b.getTime()-864e5));return{L:L,i:i,sira:L[i],on:i?L[i-1].z:T(dun?dun.Isha:t.Isha,-1),simdi:i?L[i-1].ad:'Yatsı',t:t,n:n}}
  var y=gun(new Date(b.getTime()+864e5))||t;return{L:L,i:6,sira:{k:'Fajr',ad:'İmsak',s:String(y.Fajr).slice(0,5),z:T(y.Fajr,1)},on:L[5].z,simdi:'Yatsı',t:t,n:n}}
 function kerahat(D){var n=D.n.getTime(),M=45*6e4,L=D.L;
  if(n>=L[1].z&&n<L[1].z.getTime()+M)return'Kerahat vakti · Güneş yükseliyor';
  if(n>=L[2].z.getTime()-M&&n<L[2].z)return'Kerahat vakti · İstivâ';
  if(n>=L[4].z.getTime()-M&&n<L[4].z)return'Kerahat vakti · Güneş batıyor';return''}

 var CSS='#slv{position:fixed;inset:0;z-index:2147483000;height:100vh;height:100dvh;overflow:hidden;color:#232018;background:#FBF8F1;'+
  'font-family:"MX Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;opacity:0;transition:opacity .28s;-webkit-tap-highlight-color:transparent}'+
  '#slv.ac{opacity:1}#slv.kapan{opacity:0;pointer-events:none}'+
  '#slv .kf{position:absolute;inset:0;pointer-events:none;opacity:.05;background:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'96\' height=\'96\' viewBox=\'0 0 96 96\'%3E%3Cg fill=\'none\' stroke=\'%239C7938\' stroke-width=\'1.1\'%3E%3Cpolygon points=\'48,4 60,36 92,48 60,60 48,92 36,60 4,48 36,36\'/%3E%3Cpolygon points=\'48,14 58,38 82,48 58,58 48,82 38,58 14,48 38,38\'/%3E%3Crect x=\'22\' y=\'22\' width=\'52\' height=\'52\'/%3E%3Crect x=\'22\' y=\'22\' width=\'52\' height=\'52\' transform=\'rotate(45 48 48)\'/%3E%3Ccircle cx=\'48\' cy=\'48\' r=\'8\'/%3E%3Cpath d=\'M0,0 L22,22 M96,0 L74,22 M0,96 L22,74 M96,96 L74,74\'/%3E%3C/g%3E%3C/svg%3E") 0 0/96px 96px}'+
  '#slv .ic{position:relative;height:100%;max-width:480px;margin:0 auto;display:flex;flex-direction:column;padding-bottom:calc(env(safe-area-inset-bottom,0px) + clamp(10px,2.2vh,22px))}'+
  /* kemerli başlık */
  '#slv .ust{position:relative;flex:none;padding-top:env(safe-area-inset-top,0px);background:#FDFBF7}'+
  '#slv .ub{position:relative;height:54px;border-bottom:1.5px solid #C8A461;display:flex;align-items:center;justify-content:space-between;padding:0 10px}'+
  '#slv .ub button{position:relative;z-index:3;-webkit-appearance:none;appearance:none;border:0!important;background:none!important;box-shadow:none!important;color:#154D3E;display:flex;align-items:center;gap:5px;padding:8px;border-radius:12px;font:700 12.5px system-ui,sans-serif;cursor:pointer;max-width:110px}'+
  '#slv .ub button span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#slv .ub button:active{background:#EFE4C8}'+
  '#slv .kem{position:absolute;left:50%;top:0;transform:translateX(-50%);height:64px;padding:4px 20px 6px 12px;background:#FDFBF7;border:1.5px solid #C8A461;border-top:0;border-radius:0 0 28px 28px;box-shadow:0 5px 16px rgba(181,142,70,.14);display:flex;align-items:center;gap:9px;z-index:2}'+
  '#slv .kem img{width:40px;height:40px;border-radius:11px;background:#F4ECD8;border:1px solid rgba(222,196,142,.8);padding:2px;box-sizing:border-box}'+
  '#slv .kem b{font:700 21px/1 "MX Serif","Cormorant Garamond",Georgia,serif;color:#154D3E;letter-spacing:-.01em;white-space:nowrap}'+
  '#slv .sus{display:flex;justify-content:space-between;padding:0 6px;height:22px;margin-top:-1px;pointer-events:none}#slv .sus svg{width:115px;height:24px}'+
  /* gövde */
  '#slv .gv{flex:1 1 auto;min-height:0;display:flex;flex-direction:column;gap:clamp(8px,1.6vh,14px);padding:clamp(4px,1vh,10px) 14px 0;position:relative;z-index:1}'+
  '#slv .yr{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:0 2px}'+
  '#slv .yr button{-webkit-appearance:none;appearance:none;border:0;background:none;padding:0;display:flex;align-items:center;gap:8px;text-align:left;cursor:pointer;color:inherit;min-width:0}'+
  '#slv .yr .pin{flex:none;width:32px;height:32px;border-radius:50%;background:#154D3E;color:#E6C47A;display:flex;align-items:center;justify-content:center;border:1px solid #C8A461}'+
  '#slv .yr b{display:block;font-size:14px;color:#154D3E;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#slv .yr small{display:block;font-size:11.5px;color:#6C624F;font-weight:500}'+
  '#slv .yr .tr{text-align:right;flex:none}#slv .yr .tr b{font-size:12.5px}#slv .yr .tr small{font-size:10.8px}'+
  '#slv .kart{position:relative;background:#FCF9F2;border:1.5px solid #C8A461;border-radius:18px;box-shadow:0 8px 24px rgba(21,77,62,.13);overflow:hidden;background-image:linear-gradient(135deg,#FCF9F2 0%,rgba(200,164,97,.09) 100%)}'+
  '#slv .kart::after{content:"";position:absolute;inset:4px;border:.75px solid rgba(200,164,97,.28);border-radius:14px;pointer-events:none}'+
  '#slv .hero{flex:1 1 auto;min-height:0;padding:clamp(10px,1.8vh,16px) 14px clamp(8px,1.4vh,12px);display:flex;flex-direction:column}#slv .hi{flex:1 1 auto;min-height:0;display:flex;flex-direction:column;justify-content:space-between}'+
  '#slv .hero .yld{position:absolute;top:-12px;right:-12px;width:110px;height:110px;opacity:.15;pointer-events:none}'+
  '#slv .ust2{display:flex;align-items:center;justify-content:space-between;gap:6px;flex-wrap:wrap}'+
  '#slv .pil{display:inline-flex;align-items:center;gap:6px;background:#EFE4C8;color:#5C4D2E;border-radius:999px;padding:4px 11px;font-size:10.8px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}'+
  '#slv .pil i{width:6px;height:6px;border-radius:50%;background:#154D3E;animation:slvNb 2.2s ease-in-out infinite}'+
  '@keyframes slvNb{50%{opacity:.5;transform:scale(1.15)}}'+
  '#slv .ker{padding:4px 10px;border-radius:999px;font-size:10.8px;font-weight:600;background:rgba(21,77,62,.08);color:#154D3E;border:1px solid rgba(21,77,62,.2)}'+
  '#slv .ker.var{background:rgba(168,70,46,.1);color:#8E3B24;border-color:rgba(168,70,46,.28)}'+
  '#slv .sy{text-align:center;margin-top:clamp(4px,1.2vh,12px)}'+
  '#slv .sy b{display:block;font:700 clamp(36px,7.6vh,66px)/1 "MX Serif","Cormorant Garamond",Georgia,serif;letter-spacing:.06em;color:#154D3E;font-variant-numeric:tabular-nums lining-nums}'+
  '#slv .sy small{display:block;margin-top:8px;font-size:13px;color:#6C624F}#slv .sy small strong{color:#232018}#slv .sy small em{font-style:normal;font-weight:700;color:#154D3E}'+
  '#slv .yay{flex:0 1 auto;min-height:44px;height:clamp(60px,22vh,190px);display:flex;align-items:center;justify-content:center}#slv .yay svg{width:100%;height:100%;overflow:visible}'+
  '#slv .vk{display:grid;grid-template-columns:repeat(3,1fr);gap:7px;flex:none}'+
  '#slv .vk div{position:relative;background:#FCF9F2;border:1px solid #DEC48E;border-radius:14px;padding:clamp(6px,1.1vh,10px) 6px;text-align:center}'+
  '#slv .vk div::after{content:"";position:absolute;inset:3px;border:.75px solid rgba(200,164,97,.28);border-radius:11px;pointer-events:none}'+
  '#slv .vk span{display:block;font-size:11.5px;font-weight:600;color:#6C624F}#slv .vk b{display:block;font:700 clamp(17px,2.6vh,21px)/1.15 "MX Serif",Georgia,serif;color:#232018;font-variant-numeric:tabular-nums lining-nums}'+
  '#slv .vk .gc{opacity:.6}#slv .vk .on{background:#154D3E;border-color:#154D3E;box-shadow:0 6px 16px -8px rgba(21,77,62,.6)}#slv .vk .on::after{border-color:rgba(230,196,122,.5)}#slv .vk .on span{color:#E6C47A}#slv .vk .on b{color:#FBF8F1}'+
  '#slv .git{-webkit-appearance:none;appearance:none;flex:none;margin:clamp(10px,2vh,18px) 14px 0;min-height:clamp(60px,8.6vh,74px);border:2px solid #C8A461;border-radius:20px;cursor:pointer;'+
  'background:linear-gradient(180deg,#1E6350 0%,#154D3E 60%,#0E362B 100%);color:#FBF8F1;display:flex;align-items:center;justify-content:center;gap:12px;'+
  'font:800 clamp(18px,2.6vh,22px)/1.1 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;box-shadow:inset 0 0 0 3px #154D3E,inset 0 0 0 4px rgba(230,196,122,.55),0 12px 24px -10px rgba(14,54,43,.7);touch-action:manipulation;transition:transform .1s}'+
  '#slv .git:active{transform:scale(.985)}#slv .git img{width:36px;height:36px;border-radius:10px;background:#FBF8F1;padding:2px;box-sizing:border-box}#slv .git i{font-style:normal;color:#E6C47A;font-size:1.3em;line-height:1}'+
  '#slv .kon{-webkit-appearance:none;appearance:none;margin:10px auto 0;display:block;border:1.5px solid #C8A461;background:#EFE4C8;color:#154D3E;border-radius:14px;padding:11px 20px;font:700 15px system-ui,sans-serif;cursor:pointer}'+
  '#slv *{font-family:"MX Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif!important}'+
  '#slv .kem b,#slv .sy b,#slv .vk b{font-family:"MX Serif","Cormorant Garamond",Georgia,serif!important}'+
  'html.slv-acik,html.slv-acik body{overflow:hidden!important}'+
  '@media(max-height:640px){#slv .yay{display:none}#slv .yr .tr small{display:none}}'+
  '@media(prefers-reduced-motion:reduce){#slv .pil i{animation:none}}';

 var SUS='<svg viewBox="0 0 115 24" fill="none"><path d="M2 2H106C109 2 111 4 109 6C107 8 103 6 105 4" stroke="#B58E46" stroke-width="1.1" stroke-linecap="round"/><path d="M12 2C12 11 16 18 24 21M14 9C9 9 6 12 8 15C10 17 14 15 13 12M18 15C22 14 25 16 24 19" stroke="#9C8444" stroke-width="1.05" stroke-linecap="round"/><path d="M36 2C38 6 43 7 46 4M64 2C66 5 70 6 73 3" stroke="#B58E46" stroke-width="1" stroke-linecap="round"/><ellipse cx="10" cy="7" rx="2.5" ry="1.2" transform="rotate(-30 10 7)" fill="#9C8444" fill-opacity=".55"/><ellipse cx="19" cy="19" rx="2.5" ry="1.2" transform="rotate(25 19 19)" fill="#9C8444" fill-opacity=".55"/></svg>';
 var PIN='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-6-5.33-6-10a6 6 0 1 1 12 0c0 4.67-6 10-6 10z"/><circle cx="12" cy="11" r="2.2"/></svg>';
 /* Güneş yayı: imsaktan yatsıya; x zamanla doğrusal (simetrik ikinci derece eğri) */
 function yayY(t){return 74*(1-t)*(1-t)-12*t*(1-t)+74*t*t}
 function yay(D){var a=D.L[0].z.getTime(),b=D.L[5].z.getTime(),f=function(z){return Math.min(1,Math.max(0,(z-a)/(b-a)))},n=D.n.getTime(),tn=f(n),gece=n<a||n>b;
  var x=24+292*tn,y=yayY(tn),h='<svg viewBox="0 0 340 92" aria-hidden="true"><defs><linearGradient id="slvG" x1="0" x2="1"><stop offset="0" stop-color="#154D3E" stop-opacity=".35"/><stop offset=".5" stop-color="#C8A461" stop-opacity=".95"/><stop offset="1" stop-color="#154D3E" stop-opacity=".35"/></linearGradient>'+
   '<radialGradient id="slvP"><stop offset="0" stop-color="#F6D365" stop-opacity=".9"/><stop offset="1" stop-color="#C8A461" stop-opacity="0"/></radialGradient></defs>'+
   '<line x1="16" y1="74" x2="324" y2="74" stroke="#DEC48E" stroke-dasharray="3 3"/>'+
   '<path d="M24 74Q170 -6 316 74" fill="none" stroke="#DEC48E" stroke-width="2.5" stroke-opacity=".45" stroke-linecap="round"/>'+
   '<path d="M24 74Q170 -6 316 74" fill="none" stroke="url(#slvG)" stroke-width="3.2" stroke-linecap="round" pathLength="100" stroke-dasharray="'+(tn*100).toFixed(1)+' 100"/>';
  D.L.forEach(function(v,i){var t=f(v.z.getTime()),X=24+292*t,Y=yayY(t),on=i===D.i%6;
   h+='<circle cx="'+X.toFixed(1)+'" cy="'+Y.toFixed(1)+'" r="'+(on?4:3)+'" fill="'+(on?'#154D3E':'#FCF9F2')+'" stroke="#B58E46" stroke-width="1.4"/>'+
    '<text x="'+X.toFixed(1)+'" y="90" text-anchor="middle" font-size="9" font-weight="600" fill="'+(on?'#154D3E':'#8A7F68')+'" font-family="system-ui,sans-serif">'+v.ad+'</text>'});
  h+='<g transform="translate('+x.toFixed(1)+','+y.toFixed(1)+')">'+(gece?'<circle r="12" fill="#154D3E" fill-opacity=".12"/><path d="M3 -6.5a7 7 0 1 0 0 13a5.4 5.4 0 1 1 0 -13z" fill="#E6C47A" stroke="#B58E46" stroke-width="1"/>':
   '<circle r="14" fill="url(#slvP)"/><circle r="6.5" fill="#FDFBF7" stroke="#B58E46" stroke-width="2"/><circle r="2.5" fill="#154D3E"/>')+'</g></svg>';return h}

 function kur(){
  var s=document.createElement('style');s.textContent=CSS;document.head.appendChild(s);
  var d=document.createElement('div');d.id='slv';d.setAttribute('role','dialog');d.setAttribute('aria-label','Ezan vakti');
  var n=new Date(),D0=durum();
  var yer=loc?(loc.ilce||loc.name||'')+(loc.sehir&&loc.sehir!==loc.ilce?', '+loc.sehir:''):'',kisa=loc?(loc.ilce||loc.sehir||loc.name||''):'';
  d.innerHTML='<div class="kf"></div><div class="ic">'+
   '<div class="ust"><div class="ub"><button type="button" class="sc" aria-label="Şehir seç">'+PIN+'<span>'+esc(kisa||'Konum')+'</span></button>'+
    '<div class="kem"><img src="icon-192.png" alt="" width="40" height="40"><b>el-Mihrâb</b></div>'+
    '<button type="button" class="tv" aria-label="Ezan Vakti ekranı"><svg width="21" height="21" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg></button></div>'+
    '<div class="sus">'+SUS+SUS.replace('<svg ','<svg style="transform:scaleX(-1)" ')+'</div></div>'+
   '<div class="gv">'+
    '<div class="yr"><button type="button" class="sc"><span class="pin">'+PIN+'</span><span style="min-width:0"><b>'+esc(yer||'Konumunu seç')+'</b><small>'+n.getDate()+' '+AY[n.getMonth()]+' '+n.getFullYear()+', '+GN[n.getDay()]+'</small></span></button>'+
     '<div class="tr"><b>'+esc(hicri(n,D0&&D0.t))+'</b><small>Rûmî: '+rumi(n)+'</small></div></div>'+
    '<div class="kart hero"><svg class="yld" viewBox="0 0 100 100" fill="none"><polygon points="50,5 62,38 95,50 62,62 50,95 38,62 5,50 38,38" stroke="#B58E46" stroke-width="1.5"/><rect x="24" y="24" width="52" height="52" stroke="#B58E46" stroke-width="1.2"/><rect x="24" y="24" width="52" height="52" transform="rotate(45 50 50)" stroke="#B58E46" stroke-width="1.2"/></svg><div class="hi"></div></div>'+
    '<div class="vk"></div></div>'+
   '<button class="git" type="button"><img src="icon-192.png" alt="" width="36" height="36">El-Mihrâb’a Gir<i aria-hidden="true">›</i></button></div>';
  document.documentElement.classList.add('slv-acik');document.body.appendChild(d);requestAnimationFrame(function(){d.classList.add('ac')});
  var hi=d.querySelector('.hi'),vk=d.querySelector('.vk'),tm=0,sonI=-1,sonDk=-1;
  function konum(){kapa();setTimeout(function(){try{openVakit()}catch(e){}},60)}
  function ciz(){var D=durum();
   if(!D){hi.innerHTML='<div class="sy"><b style="font-size:30px;letter-spacing:0">Ezan Vakti</b><small>Vakitlerin burada görünmesi için bir kez şehrini seç.</small></div><button class="kon" type="button">Konumunu seç</button>';
    hi.querySelector('.kon').onclick=konum;vk.style.display='none';clearInterval(tm);return}
   var kal=Math.max(0,Math.round((D.sira.z-D.n)/1000)),h=Math.floor(kal/3600),m=Math.floor(kal%3600/60),sn=kal%60;
   if(!hi.firstChild||D.i!==sonI){sonI=D.i;
    hi.innerHTML='<div class="ust2"><span class="pil"><i></i><span>'+D.sira.ad+' vaktine kalan</span></span><span class="ker"></span></div>'+
     '<div class="sy"><b></b><small>Şu anki vakit: <strong>'+D.simdi+'</strong> · Sonraki: <em>'+D.sira.s+'</em></small></div><div class="yay"></div>';
    var ai=D.i%6;vk.innerHTML=D.L.map(function(x,i){return'<div class="'+(i===ai?'on':i<D.i&&D.i<6?'gc':'')+'"><span>'+x.ad+'</span><b>'+x.s+'</b></div>'}).join('');vk.style.display=''}
   hi.querySelector('.sy b').textContent=p2(h)+':'+p2(m)+':'+p2(sn);
   var dkk=Math.floor(D.n/6e4);if(dkk!==sonDk){sonDk=dkk;hi.querySelector('.yay').innerHTML=yay(D);
    var k=kerahat(D),ke=hi.querySelector('.ker');ke.textContent=k||'Kerahat dışı · Vakit müsait';ke.className='ker'+(k?' var':'')}}
  ciz();tm=setInterval(function(){if(!document.hidden)ciz()},1000);
  function kapa(){if(d.classList.contains('kapan'))return;clearInterval(tm);d.classList.add('kapan');document.documentElement.classList.remove('slv-acik');window.__salavatAcik=0;
   try{if(window.showHome)showHome()}catch(e){}setTimeout(function(){d.remove();s.remove()},320)}
  d.querySelector('.git').onclick=kapa;[].forEach.call(d.querySelectorAll('.sc,.tv'),function(b){b.onclick=konum});
  addEventListener('keydown',function k(e){if(e.key==='Escape'){kapa();removeEventListener('keydown',k)}});
 }
 if(document.body)kur();else document.addEventListener('DOMContentLoaded',kur);
})();
