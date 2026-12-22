/* el-Mihrâb açılış ekranı: Ezan Vakti (dosya adı eski "salavat" ekranından kaldı; salavat ekranı yok).
   Uygulama her açıldığında bir kez gösterilir (oturum başına; sayfa içi geçişlerde ve adresle doğrudan bir bölüm açılınca çıkmaz).
   Telefon ekranına sığar; küçük ekranda aşağı kaydırılabilir. Yukarıdan aşağı:
     kemerli el-Mihrâb başlığı (logo) · solda vakit Ayarları, sağda Menü (Hızlı Erişim)
     yer + Miladî / Hicrî / Rûmî tarih
     koyu yeşil vakit kartı: sıradaki vakit (Arapça adıyla), geri sayım, kerahat durumu, imsaktan yatsıya güneş yayı
     nafile ve kerahat şeridi (İşrak, İstivâ, İkindi kerahati, Teheccüd)
     altı vakit satırı (şu anki vakit işaretli) · "El-Mihrâb'a Gir" (ana sayfayı açar)
   Vakitler ana sayfanın kaydettiği Diyanet tablosundan okunur (localStorage mihrab.loc + mihrab.pt2; bkz. vakit.js).
   Kerahat: güneş doğduktan sonra 45 dk, öğleden önce 45 dk, akşamdan önce 45 dk. Teheccüd: gecenin son üçte biri.
   Bütün sınıflar "e-" önekli (index.html'in sınıflarıyla çakışmasın).
   window.gunNasihati(liste) → bugünkü nasihatin sırası (nasihat.html kullanır). */
(function(){
 function gunSira(n){var d=new Date();return Math.floor((Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()))/864e5)%n}
 window.gunNasihati=function(L){return L&&L.length?gunSira(L.length):0};
 if(!document.getElementById('home'))return;
 /* Ezan vakti ekranından bir bölüm açıldıysa (DON işareti) geri dönülünce bu ekran yeniden açılır:
    uygulama içi bölümlerde ana sayfa görününce, ayrı sayfalarda (kıble, kaza…) index.html yeniden yüklenince */
 /* Bilgisayarda (fare ile kullanılan, dokunmatik olmayan cihaz) bu ekran hiç açılmaz; doğrudan ana sayfa (eski hâli) gelir.
    Telefon ve tablette (iPad dâhil) her açılışta görünmeye devam eder. */
 var MAS=(function(){try{var u=navigator.userAgent||'';if(/Android|iPhone|iPad|iPod|Mobi|Tablet|Silk|Kindle|PlayBook|BlackBerry|Opera Mini|IEMobile/i.test(u))return false;
  if(/Macintosh/.test(u)&&navigator.maxTouchPoints>1)return false;return matchMedia('(pointer:fine)').matches&&matchMedia('(hover:hover)').matches}catch(e){return false}})();
 window.mihrabMasaustu=MAS;
 if(MAS){try{sessionStorage.removeItem('mihrab.slvDon')}catch(e){}return}
 var DON='mihrab.slvDon',ilk=false;
 try{if(sessionStorage.getItem(DON)==='1'){if(!location.hash){sessionStorage.removeItem(DON);ilk=true}}
  else if(!(location.hash||location.search.indexOf('dirase=')>=0||sessionStorage.getItem('mihrab.salavat'))){var r=document.referrer;if(!(r&&r.indexOf(location.origin)===0))ilk=true}
  if(ilk)sessionStorage.setItem('mihrab.salavat','1')}catch(e){}
 function donIsaret(){try{sessionStorage.setItem(DON,'1')}catch(e){}}

 var VK=[['Fajr','İmsak','الفجر','Sahur sonu · sabah vakti'],['Sunrise','Güneş','الشروق','Sabah namazının son vakti'],['Dhuhr','Öğle','الظهر','Zevâlden sonra'],
  ['Asr','İkindi','العصر','Asr-ı evvel'],['Maghrib','Akşam','المغرب','İftar · akşam vakti'],['Isha','Yatsı','العشاء','Yatsı ve vitir']];
 var AY=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık'],GN=['Pazar','Pazartesi','Salı','Çarşamba','Perşembe','Cuma','Cumartesi'];
 var RUMI=['Kânûn-ı Sânî','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Teşrîn-i Evvel','Teşrîn-i Sânî','Kânûn-ı Evvel'];
 var HAY=['Muharrem','Safer','Rebîülevvel','Rebîülâhir','Cemâziyelevvel','Cemâziyelâhir','Receb','Şâbân','Ramazan','Şevval','Zilkade','Zilhicce'];
 function J(k){try{var v=localStorage.getItem(k);return v?JSON.parse(v):null}catch(e){return null}}
 function dk(v){var a=String(v||'').slice(0,5).split(':');return a.length<2?NaN:+a[0]*60+(+a[1])}
 function p2(n){return(n<10?'0':'')+n}
 function hm(z){return p2(z.getHours())+':'+p2(z.getMinutes())}
 function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
 /* Rûmî takvim: Jülyen takvimi (bugün 13 gün geri), yıl 1 Mart'ta değişir, yıl farkı 584 */
 function rumi(n){var j=new Date(n.getFullYear(),n.getMonth(),n.getDate()-13),m=j.getMonth();return j.getDate()+' '+RUMI[m]+' '+(j.getFullYear()-(m>=2?584:585))}
 function hicri(n,t){if(t&&t.hicri)return String(t.hicri);
  try{var P=new Intl.DateTimeFormat('en-u-ca-islamic-umalqura',{day:'numeric',month:'numeric',year:'numeric'}).formatToParts(n),o={};P.forEach(function(x){o[x.type]=x.value});
   return parseInt(o.day,10)+' '+HAY[parseInt(o.month,10)-1]+' '+parseInt(o.year,10)}catch(e){return''}}
 var loc=J('mihrab.loc'),st=J('mihrab.pt2');
 function gun(x){if(!loc||!st)return null;var A=st[loc.k+'|'+x.getFullYear()+'-'+(x.getMonth()+1)];return A&&A[x.getDate()-1]}
 /* Şu ana göre: bugünün vakitleri, sıradaki vaktin sırası (6 = yarının imsakı), şu anki vakit */
 function durum(){var n=new Date(),t=gun(n);if(!t)return null;
  var b=new Date(n.getFullYear(),n.getMonth(),n.getDate()),T=function(x,g){return new Date(b.getTime()+(g||0)*864e5+dk(x)*6e4)};
  var L=VK.map(function(v){return{k:v[0],ad:v[1],ar:v[2],alt:v[3],s:String(t[v[0]]).slice(0,5),z:T(t[v[0]])}});
  for(var i=0;i<L.length;i++)if(L[i].z>n)return{L:L,i:i,sira:L[i],simdi:i?i-1:5,t:t,n:n};
  var y=gun(new Date(b.getTime()+864e5))||t;return{L:L,i:6,sira:{k:'Fajr',ad:'İmsak',ar:'الفجر',s:String(y.Fajr).slice(0,5),z:T(y.Fajr,1)},simdi:5,t:t,n:n}}
 function kerahat(D){var n=D.n.getTime(),M=45*6e4,L=D.L;
  if(n>=L[1].z&&n<L[1].z.getTime()+M)return'Kerahat · güneş yükseliyor';
  if(n>=L[2].z.getTime()-M&&n<L[2].z)return'Kerahat · istivâ';
  if(n>=L[4].z.getTime()-M&&n<L[4].z)return'Kerahat · güneş batıyor';return''}
 /* Nafile ve kerahat vakitleri */
 function nafile(D){var n=D.n.getTime(),L=D.L,M=45*6e4,g=L[1].z.getTime(),o=L[2].z.getTime(),a=L[4].z.getTime(),b=new Date(D.n.getFullYear(),D.n.getMonth(),D.n.getDate()),ak,im;
  if(n<L[0].z.getTime()){var y=gun(new Date(b.getTime()-864e5));ak=b.getTime()-864e5+dk(y?y.Maghrib:D.t.Maghrib)*6e4;im=L[0].z.getTime()}
  else{var t2=gun(new Date(b.getTime()+864e5));ak=a;im=b.getTime()+864e5+dk(t2?t2.Fajr:D.t.Fajr)*6e4}
  var th=ak+(im-ak)*2/3;
  return[{ad:'İşrak',z:g+M,c:n>=g+M&&n<o-M?'on':''},{ad:'İstivâ ker.',z:o-M,c:n>=o-M&&n<o?'ker':''},{ad:'İkindi ker.',z:a-M,c:n>=a-M&&n<a?'ker':''},{ad:'Teheccüd',z:th,c:n>=th&&n<im?'on':''}]}

 /* Hızlı erişim: anahtarlar index.html'deki Namaz menüsünün (NA) anahtarları; imsakiye bu ekranda açılır */
 var MENU=[['Kur’an ve namaz',[['kuran','Kur’ân-ı Kerîm'],['dinle','Kur’an Dinle'],['kible','Kıble Pusulası'],['zikirmatik','Zikirmatik'],['zikir','Tesbihat · Zikir'],['kaza','Kaza Namazı'],['imsakiye','İmsakiye'],['hatim','Hatim Takibi']]],
  ['İzle · Dinle',[['hutbe','Hutbe'],['vaaz','Vaazlar'],['canli','Canlı Yayın'],['sesli','Sesli Kitaplık']]],
  ['Gönül',[['ucaylar','Üç Aylar'],['delail','Delâil-i Hayrât'],['nasihat','Nasihatler'],['cami','Cami Bul']]]];
 var IKM='<rect x="4" y="5.5" width="16" height="14.5" rx="2"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4M8 13.5h2M14 13.5h2M8 16.5h2M14 16.5h2"/>';
 function ikon(k){if(k==='imsakiye')return IKM;if(k==='vaaz')k='hutbe';try{if(typeof NI!=='undefined'&&NI[k])return NI[k]}catch(e){}return'<circle cx="12" cy="12" r="8"/>'}

 var Y='#E6C987',G='#C39A45';
 var CSS='#slv{position:fixed;inset:0;z-index:2147483000;height:100vh;height:100dvh;overflow:hidden;color:#1C2B24;background:#F6F2E6;opacity:0;transition:opacity .28s;-webkit-tap-highlight-color:transparent}'+
  '#slv *{box-sizing:border-box;font-family:"MX Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif!important}'+
  '#slv .e-sr,#slv .e-sr *{font-family:"MX Serif","Cormorant Garamond",Georgia,serif!important}#slv .e-ar{font-family:Amiri,"Amiri Quran","Scheherazade New",serif!important;direction:rtl}'+
  '#slv.ac{opacity:1}#slv.kapan{opacity:0;pointer-events:none}'+
  '#slv .e-kf{position:absolute;inset:0;pointer-events:none;opacity:.055;background:url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'96\' height=\'96\' viewBox=\'0 0 96 96\'%3E%3Cg fill=\'none\' stroke=\'%239C7938\' stroke-width=\'1.1\'%3E%3Cpolygon points=\'48,4 60,36 92,48 60,60 48,92 36,60 4,48 36,36\'/%3E%3Cpolygon points=\'48,14 58,38 82,48 58,58 48,82 38,58 14,48 38,38\'/%3E%3Crect x=\'22\' y=\'22\' width=\'52\' height=\'52\'/%3E%3Crect x=\'22\' y=\'22\' width=\'52\' height=\'52\' transform=\'rotate(45 48 48)\'/%3E%3Ccircle cx=\'48\' cy=\'48\' r=\'8\'/%3E%3C/g%3E%3C/svg%3E") 0 0/96px 96px}'+
  '#slv .e-ic{position:relative;height:100%;overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;max-width:480px;margin:0 auto;display:flex;flex-direction:column;padding-bottom:calc(env(safe-area-inset-bottom,0px) + clamp(8px,1.8vh,18px))}'+
  /* kemerli başlık */
  '#slv .e-ust{position:relative;flex:none;padding-top:env(safe-area-inset-top,0px);background:#FBF8EF}'+
  '#slv .e-ub{position:relative;height:52px;border-bottom:1.5px solid '+G+';display:flex;align-items:center;justify-content:space-between;padding:0 10px}'+
  '#slv .e-ub button{position:relative;z-index:3;-webkit-appearance:none;appearance:none;border:0!important;background:none!important;box-shadow:none!important;color:#154736;display:flex;align-items:center;gap:5px;padding:8px;border-radius:12px;font-size:12.5px;font-weight:700;cursor:pointer;max-width:112px}'+
  '#slv .e-ub button span{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'+
  '#slv .e-ub .e-ay,#slv .e-ub .e-mn{flex-direction:column;gap:1px;padding:3px 6px;font-size:9.5px}'+
  '#slv .e-ub .e-ay i,#slv .e-ub .e-mn i{width:32px;height:32px;border-radius:50%;background:#154736;color:'+Y+';display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 1.5px '+G+'}'+
  '#slv .e-kem{position:absolute;left:50%;top:0;transform:translateX(-50%);height:62px;padding:4px 20px 6px 12px;background:#FBF8EF;border:1.5px solid '+G+';border-top:0;border-radius:0 0 28px 28px;box-shadow:0 5px 16px rgba(181,142,70,.14);display:flex;align-items:center;gap:9px;z-index:2}'+
  '#slv .e-kem img{width:38px;height:38px;border-radius:11px;background:#F4ECD8;border:1px solid rgba(222,200,152,.9);padding:2px}'+
  '#slv .e-kem b{font-size:21px;line-height:1;font-weight:700;color:#154736;white-space:nowrap}'+
  '#slv .e-sus{display:flex;justify-content:space-between;padding:0 6px;height:20px;margin-top:-1px;pointer-events:none}#slv .e-sus svg{width:110px;height:22px}'+
  /* gövde */
  '#slv .e-gv{flex:1 1 auto;min-height:0;display:flex;flex-direction:column;gap:clamp(7px,1.3vh,12px);padding:2px 14px 0;position:relative;z-index:1}'+
  '#slv .e-yr{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:0 2px;flex:none}'+
  '#slv .e-yr button{-webkit-appearance:none;appearance:none;border:0;background:none;padding:0;display:flex;align-items:center;gap:8px;text-align:left;cursor:pointer;color:inherit;min-width:0}'+
  '#slv .e-pin{flex:none;width:30px;height:30px;border-radius:50%;background:#154736;color:'+Y+';display:flex;align-items:center;justify-content:center;border:1px solid '+G+'}'+
  '#slv .e-yr b{display:block;font-size:14px;color:#154736;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#slv .e-yr small{display:block;font-size:11.5px;color:#5C6B63;font-weight:500}'+
  '#slv .e-tr{text-align:right;flex:none}#slv .e-tr b{font-size:12.5px}#slv .e-tr small{font-size:10.8px}'+
  /* koyu yeşil vakit kartı */
  '#slv .e-hero{position:relative;flex:none;overflow:hidden;border-radius:20px;border:1.5px solid '+G+';background:linear-gradient(155deg,#185040 0%,#0E3427 100%);color:#FAF6EC;padding:clamp(11px,1.8vh,16px) 16px clamp(8px,1.4vh,12px);box-shadow:0 10px 26px rgba(14,52,39,.22)}'+
  '#slv .e-hero::before{content:"";position:absolute;inset:5px;border:1px solid rgba(222,200,152,.32);border-radius:15px;pointer-events:none}'+
  '#slv .e-hp{position:absolute;right:-24px;bottom:-24px;width:170px;height:170px;opacity:.1;pointer-events:none}'+
  '#slv .e-ht{position:relative;display:flex;justify-content:space-between;align-items:flex-start;gap:8px}'+
  '#slv .e-nl{font-size:11px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:'+Y+'}'+
  '#slv .e-nn{display:flex;align-items:baseline;gap:8px;margin-top:2px}#slv .e-nn b{font-size:clamp(26px,3.6vh,32px);line-height:1.05;font-weight:700;color:#fff}#slv .e-nn span{font-size:clamp(19px,2.6vh,23px);color:'+Y+'}'+
  '#slv .e-kr{flex:none;margin-top:2px;padding:5px 10px;border-radius:999px;font-size:10.8px;font-weight:600;background:rgba(255,255,255,.1);border:1px solid rgba(230,201,135,.45);color:#FAF6EC}'+
  '#slv .e-kr.var{background:rgba(214,96,66,.22);border-color:rgba(240,150,120,.6);color:#FFE3D8}'+
  '#slv .e-cd{position:relative;text-align:center;margin:clamp(4px,1.2vh,12px) 0 2px}'+
  '#slv .e-cd b{display:block;font-size:clamp(38px,6.4vh,54px);line-height:1;font-weight:700;letter-spacing:.04em;color:#FFFDF7;font-variant-numeric:tabular-nums lining-nums;text-shadow:0 2px 10px rgba(0,0,0,.25)}'+
  '#slv .e-cd small{display:block;margin-top:5px;font-size:12px;color:#D7E5DE}#slv .e-cd small em{font-style:normal;font-weight:700;color:'+Y+'}'+
  '#slv .e-yay{position:relative;margin-top:clamp(12px,2.4vh,22px)}'+
  '#slv .e-sl{position:relative;display:grid;grid-template-columns:repeat(6,1fr);padding-top:2px;border-top:1px solid rgba(231,201,134,.16);padding-top:clamp(10px,1.8vh,14px)}'+
  '#slv .e-tk{position:absolute;left:8.333%;right:8.333%;top:calc(clamp(10px,1.8vh,14px) + 4.5px);height:1px;background:rgba(231,201,134,.22)}'+
  '#slv .e-tf{position:absolute;left:0;top:0;bottom:0;background:#D9BC78;transition:width .6s}'+
  '#slv .e-st{position:relative;display:flex;flex-direction:column;align-items:center;min-width:0}'+
  '#slv .e-st i{position:relative;width:10px;height:10px;border-radius:50%;background:#14432F;border:1px solid rgba(231,201,134,.5);box-sizing:border-box;margin-bottom:7px}'+
  '#slv .e-st span{font-size:9.5px;font-weight:600;letter-spacing:1.1px;text-transform:uppercase;color:rgba(232,220,190,.6);white-space:nowrap}'+
  '#slv .e-st b{font-family:"MX Serif","Cormorant Garamond",Georgia,serif!important;font-size:15px;font-weight:700;color:rgba(250,246,236,.86);font-variant-numeric:tabular-nums lining-nums;margin-top:1px}'+
  '#slv .e-st.g i{background:#C9AC6A;border-color:#C9AC6A}#slv .e-st.g span,#slv .e-st.g b{opacity:.5}'+
  '#slv .e-st.on i{width:11px;height:11px;border-radius:1.5px;transform:rotate(45deg);background:#E6C987;border:0;margin-top:-.5px;margin-bottom:7.5px;box-shadow:0 0 0 3px #14432F,0 0 0 4px rgba(230,201,135,.55)}'+
  '#slv .e-st.on span{color:#E6C987}#slv .e-st.on b{color:#F3DFA8}'+
  '#slv .e-st.s i{border-color:#E6C987}'+
  '#slv .e-yl{display:flex;justify-content:space-between;font-size:10.8px;color:#D4C39A;margin-top:3px}#slv .e-yl strong{color:#FAF6EC;font-weight:700}'+
  /* nafile ve kerahat şeridi */
  '#slv .e-nf{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;flex:none}'+
  '#slv .e-nf div{background:#FBF8EF;border:1px solid #DEC898;border-radius:12px;padding:6px 2px;text-align:center}'+
  '#slv .e-nf span{display:block;font-size:10.5px;font-weight:600;color:#5C6B63;white-space:nowrap}#slv .e-nf b{display:block;margin-top:1px;font-size:13.5px;font-weight:700;color:#154736;font-variant-numeric:tabular-nums}'+
  '#slv .e-nf .on{background:#E5EFEA;border-color:#154736}#slv .e-nf .ker{background:#FDF0EC;border-color:#E5A99B}#slv .e-nf .ker span,#slv .e-nf .ker b{color:#A63A24}'+
  /* altı vakit satırı */
  '#slv .e-pl{flex:1 1 auto;min-height:0;display:flex;flex-direction:column;gap:clamp(4px,.8vh,7px)}'+
  '#slv .e-pr{position:relative;flex:1 1 0;min-height:0;max-height:60px;display:flex;align-items:center;justify-content:space-between;gap:8px;padding:0 12px 0 10px;background:#FBF8EF;border:1.5px solid #DEC898;border-radius:14px;overflow:hidden}'+
  '#slv .e-pr.on{background:linear-gradient(90deg,#E6F0EA 0%,#FBF8EF 100%);border-color:#154736;box-shadow:0 4px 14px rgba(21,71,54,.11)}'+
  '#slv .e-pr.on::before{content:"";position:absolute;left:0;top:22%;bottom:22%;width:4px;border-radius:0 4px 4px 0;background:#154736}'+
  '#slv .e-pr.gc{opacity:.62}'+
  '#slv .e-pa{flex:none;width:30px;height:34px;max-height:80%;border-radius:15px 15px 5px 5px;background:#E5EFEA;border:1px solid rgba(21,71,54,.22);display:flex;align-items:center;justify-content:center;color:#154736}'+
  '#slv .e-pr.on .e-pa{background:#154736;color:#F4DFB0;border-color:'+G+'}'+
  '#slv .e-pl1{display:flex;align-items:center;gap:10px;min-width:0}'+
  '#slv .e-pn{font-size:15px;font-weight:700;color:#1C2B24;display:flex;align-items:center;gap:6px;white-space:nowrap}'+
  '#slv .e-pn i{font-style:normal;font-size:10px;background:#154736;color:#FAF6EC;padding:2px 7px;border-radius:999px;font-weight:600}'+
  '#slv .e-ps{font-size:11.5px;color:#5C6B63;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}'+
  '#slv .e-pr2{display:flex;align-items:center;gap:10px;flex:none}#slv .e-pr2 .e-ar{font-size:17px;color:#9B7427}'+
  '#slv .e-pt{font-size:18px;font-weight:700;color:#154736;min-width:52px;text-align:right;font-variant-numeric:tabular-nums lining-nums}'+
  /* giriş düğmesi: zarif, fildişi, altın çerçeve */
  '#slv .e-git{-webkit-appearance:none;appearance:none;flex:none;margin:clamp(8px,1.6vh,14px) 14px 0;height:clamp(54px,7.4vh,62px);border:1.5px solid '+G+';border-radius:18px;cursor:pointer;'+
  'background:linear-gradient(180deg,#FFFDF7 0%,#F3ECDC 100%);color:#154736;display:flex;align-items:center;gap:12px;padding:0 10px 0 8px;'+
  'box-shadow:inset 0 0 0 3px #FBF8EF,inset 0 0 0 4px rgba(195,154,69,.35),0 6px 16px -8px rgba(90,64,20,.45);touch-action:manipulation;transition:transform .1s}'+
  '#slv .e-git:active{transform:scale(.985)}#slv .e-git img{width:40px;height:40px;border-radius:11px;background:#F4ECD8;border:1px solid #DEC898;padding:2px}'+
  '#slv .e-git span{flex:1;text-align:left;line-height:1.15}#slv .e-git span b{display:block;font-size:19px;font-weight:700}#slv .e-git span small{display:block;font-size:11.5px;color:#5C6B63;font-weight:500}'+
  '#slv .e-git i{flex:none;width:38px;height:38px;border-radius:50%;background:#154736;color:'+Y+';display:flex;align-items:center;justify-content:center;font-style:normal;font-size:22px;line-height:1;box-shadow:0 0 0 1.5px '+G+'}'+
  '#slv .e-kon{-webkit-appearance:none;appearance:none;display:block;margin:12px auto 4px;border:1.5px solid '+Y+';background:rgba(255,255,255,.1);color:#FAF6EC;border-radius:14px;padding:11px 22px;font-size:15px;font-weight:700;cursor:pointer}'+
  /* hızlı erişim penceresi */
  '#slv .e-mw{position:absolute;inset:0;z-index:20;background:rgba(14,30,24,.45);display:flex;align-items:flex-end;justify-content:center;opacity:0;pointer-events:none;transition:opacity .22s}'+
  '#slv .e-mw.ac{opacity:1;pointer-events:auto}'+
  '#slv .e-mp{position:relative;width:100%;max-width:480px;max-height:88%;overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;background:#F6F2E6;border-radius:24px 24px 0 0;border-top:1.5px solid '+G+';'+
  'padding:10px 14px calc(16px + env(safe-area-inset-bottom,0px));transform:translateY(24px);transition:transform .22s;box-shadow:0 -12px 30px rgba(0,0,0,.2)}'+
  '#slv .e-mw.ac .e-mp{transform:none}'+
  '#slv .e-tu{width:42px;height:4px;border-radius:2px;background:rgba(92,77,46,.25);margin:0 auto 10px}'+
  '#slv .e-mb{display:flex;align-items:center;justify-content:space-between;margin:0 2px 10px}#slv .e-mb b{font-size:21px;line-height:1.1;font-weight:700;color:#154736}'+
  '#slv .e-mb button{-webkit-appearance:none;appearance:none;border:1px solid #DEC898;background:#FBF8EF;color:#5C4D2E;border-radius:12px;padding:7px 12px;font-size:13.5px;font-weight:600;cursor:pointer}'+
  '#slv .e-ns{display:block;width:100%;text-align:left;-webkit-appearance:none;appearance:none;cursor:pointer;color:inherit;margin:0 0 12px;padding:12px 14px;border-radius:16px;border:1px solid #DEC898;background:#FBF8EF linear-gradient(135deg,#FBF8EF,rgba(195,154,69,.12))}'+
  '#slv .e-ns .e-et{display:block;font-size:10.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#9B7427}'+
  '#slv .e-ns q{display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden;margin:5px 0 4px;font-size:15px;line-height:1.5;color:#1C2B24}'+
  '#slv .e-ns small{display:block;font-size:12px;color:#5C6B63}#slv .e-ns small em{font-style:normal;color:#154736;font-weight:700}'+
  '#slv .e-mh{margin:14px 2px 8px;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:#5C6B63}'+
  '#slv .e-mg{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}'+
  '#slv .e-mg button{-webkit-appearance:none;appearance:none;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:6px;padding:10px 2px 9px;border-radius:16px;border:1px solid #DEC898;background:#FBF8EF;color:#1C2B24;font-size:11.5px;line-height:1.2;font-weight:600;text-align:center;touch-action:manipulation;transition:transform .1s}'+
  '#slv .e-mg button:active{transform:scale(.95)}'+
  '#slv .e-mg i{width:42px;height:42px;border-radius:50%;background:#154736;color:'+Y+';display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 1.5px '+G+'}'+
  '#slv .e-mg i svg{width:22px;height:22px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}'+
  '#slv .e-im{width:100%;border-collapse:collapse;font-size:12.5px;font-variant-numeric:tabular-nums}'+
  '#slv .e-im th{position:sticky;top:-10px;background:#154736;color:'+Y+';font-weight:600;padding:7px 2px;font-size:11px}#slv .e-im th:first-child{border-radius:10px 0 0 0}#slv .e-im th:last-child{border-radius:0 10px 0 0}'+
  '#slv .e-im td{text-align:center;padding:7px 2px;border-bottom:1px solid rgba(222,200,152,.6)}#slv .e-im td:first-child{text-align:left;padding-left:6px;font-weight:600;white-space:nowrap}'+
  '#slv .e-im tr.bu td{background:rgba(195,154,69,.18);font-weight:700;color:#154736}#slv .e-im tr.cu td:first-child{color:#A63A24}'+
  '#slv .e-bos{padding:20px 6px;text-align:center;color:#5C6B63;font-size:14px}'+
  'html.slv-acik,html.slv-acik body{overflow:hidden!important}'+
  '@media(max-height:760px){#slv .e-ps{display:none}#slv .e-pr2 .e-ar{font-size:15px}}'+
  '@media(max-height:660px){#slv .e-yay,#slv .e-yl,#slv .e-tr small,#slv .e-pr2 .e-ar{display:none}#slv .e-pa{display:none}}'+
  '@media(prefers-reduced-motion:reduce){#slv,#slv .e-mw,#slv .e-mp{transition:none}}';

 var SUS='<svg viewBox="0 0 115 24" fill="none"><path d="M2 2H106C109 2 111 4 109 6C107 8 103 6 105 4" stroke="#B58E46" stroke-width="1.1" stroke-linecap="round"/><path d="M12 2C12 11 16 18 24 21M14 9C9 9 6 12 8 15C10 17 14 15 13 12M18 15C22 14 25 16 24 19" stroke="#9C8444" stroke-width="1.05" stroke-linecap="round"/><path d="M36 2C38 6 43 7 46 4M64 2C66 5 70 6 73 3" stroke="#B58E46" stroke-width="1" stroke-linecap="round"/><ellipse cx="10" cy="7" rx="2.5" ry="1.2" transform="rotate(-30 10 7)" fill="#9C8444" fill-opacity=".55"/><ellipse cx="19" cy="19" rx="2.5" ry="1.2" transform="rotate(25 19 19)" fill="#9C8444" fill-opacity=".55"/></svg>';
 var PIN='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-6-5.33-6-10a6 6 0 1 1 12 0c0 4.67-6 10-6 10z"/><circle cx="12" cy="11" r="2.2"/></svg>';
 var KEMER='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 21V11a7 7 0 0 1 14 0v10"/><circle cx="12" cy="11" r="2"/></svg>';
 /* Güneş yayı (Gemini tasarımı): imsaktan akşama kesik çizgili yay; geçen kısım altın, güneş/hilal yay üzerinde */
 /* Vakit şeridi: altı vakit eşit aralıkla dizilir; geçen vakitler dolu, şu anki vakit halkalı, sıradaki vakit hafifçe atar;
    altın çizgi şu anki vakitten sıradakine geçen süre oranında ilerler */
 function yay(D){var n=D.n.getTime(),L=D.L,cur=n<L[0].z.getTime()?-1:D.simdi,fr=0;
  if(cur>=0&&cur<5){var a=L[cur].z.getTime(),b=L[cur+1].z.getTime();fr=Math.min(1,Math.max(0,(n-a)/(b-a)))}
  var pos=cur<0?0:(cur+fr)/5,sira=D.i<6?D.i:-1;
  return'<div class="e-sl"><div class="e-tk"><i class="e-tf" style="width:'+(pos*100).toFixed(2)+'%"></i></div>'+L.map(function(x,k){
    var c=k<cur?'g':k===cur?'on':k===sira?'s':'';
    return'<div class="e-st '+c+'"><i></i><span>'+x.ad+'</span><b>'+x.s+'</b></div>'}).join('')+'</div>'}

 function kur(){if(document.getElementById('slv'))return;window.__salavatAcik=1;loc=J('mihrab.loc');st=J('mihrab.pt2');
  var s=document.createElement('style');s.textContent=CSS;document.head.appendChild(s);
  var d=document.createElement('div');d.id='slv';d.setAttribute('role','dialog');d.setAttribute('aria-label','Ezan vakti');
  var n=new Date(),D0=durum();
  var yer=loc?loc.name||'':'',kisa=loc?(loc.ilce||loc.sehir||loc.name||''):'';
  d.innerHTML='<div class="e-kf"></div><div class="e-ic">'+
   '<div class="e-ust"><div class="e-ub"><button type="button" class="e-ay" aria-label="Namaz vakti ayarları: şehir, dakika düzeltmesi, ezan bildirimi"><i><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2.3"/><circle cx="9" cy="17" r="2.3"/></svg></i>Ayarlar</button>'+
    '<div class="e-kem"><img src="icon-192.png" alt="" width="38" height="38"><b class="e-sr">el-Mihrâb</b></div>'+
    '<button type="button" class="e-mn" aria-label="Hızlı erişim: Kur’an, kıble, zikir, imsakiye"><i><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><rect x="4" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.6"/><circle cx="16.75" cy="16.75" r="3.4"/></svg></i>Menü</button></div>'+
    '<div class="e-sus">'+SUS+SUS.replace('<svg ','<svg style="transform:scaleX(-1)" ')+'</div></div>'+
   '<div class="e-gv">'+
    '<div class="e-yr"><button type="button" class="e-sc"><span class="e-pin">'+PIN+'</span><span style="min-width:0"><b>'+esc(yer||'Konumunu seç')+'</b><small>'+n.getDate()+' '+AY[n.getMonth()]+' '+n.getFullYear()+', '+GN[n.getDay()]+'</small></span></button>'+
     '<div class="e-tr"><b>'+esc(hicri(n,D0&&D0.t))+'</b><small>Rûmî: '+rumi(n)+'</small></div></div>'+
    '<div class="e-hero"><svg class="e-hp" viewBox="0 0 100 100" fill="none" stroke="#E7C986" stroke-width="1.2"><polygon points="50,5 62,25 85,18 78,41 95,50 78,59 85,82 62,75 50,95 38,75 15,82 22,59 5,50 22,41 15,18 38,25"/><circle cx="50" cy="50" r="18"/></svg><div class="e-hi"></div></div>'+
    '<div class="e-nf"></div><div class="e-pl"></div></div>'+
   '<button class="e-git" type="button"><img src="icon-192.png" alt="" width="40" height="40"><span><b class="e-sr">El-Mihrâb’a Gir</b><small>Kur’an · Dirâset · Medrese · Diller</small></span><i aria-hidden="true">›</i></button></div>'+
   '<div class="e-mw" aria-hidden="true"><div class="e-mp" role="dialog" aria-label="Hızlı erişim"></div></div>';
  document.documentElement.classList.add('slv-acik');document.body.appendChild(d);requestAnimationFrame(function(){d.classList.add('ac')});
  var hi=d.querySelector('.e-hi'),pl=d.querySelector('.e-pl'),nf=d.querySelector('.e-nf'),tm=0,sonI=-1,sonDk=-1;
  /* Ayarlar ve konum: eski Ezan Vakti sayfası açılmaz; pencere bu ekranın üstünde açılır, kapanınca bu ekrana dönülür */
  function gizle(){d.style.display='none';document.documentElement.classList.remove('slv-acik')}
  function geriGel(){loc=J('mihrab.loc');st=J('mihrab.pt2');sonI=-1;d.style.display='';document.documentElement.classList.add('slv-acik');ciz()}
  function pencere(fn,dene){if(!window.MV){if((dene||0)<25)return setTimeout(function(){pencere(fn,(dene||0)+1)},200);kapa();return setTimeout(function(){try{openVakit()}catch(e){}},60)}
   gizle();try{fn()}catch(e){}
   if(!document.querySelector('.vks,.mvs'))return geriGel();
   var mo=new MutationObserver(function(){if(!document.querySelector('.vks,.mvs')){mo.disconnect();setTimeout(geriGel,60)}});mo.observe(document.body,{childList:true})}
  function konum(){pencere(function(){vkKonumSec()})}
  function ayar(){pencere(function(){vkAyarlar()})}
  function ciz(){if(d.style.display==='none')return;var D=durum();
   var yb=d.querySelector('.e-sc b'),ya=loc&&loc.name||'Konumunu seç';if(yb.textContent!==ya)yb.textContent=ya;
   if(!D&&loc&&loc.ilce){hi.innerHTML='<div class="e-ht"><div><div class="e-nl">Ezan vakti</div><div class="e-nn"><b class="e-sr">'+esc(loc.name||'')+'</b></div></div></div><div class="e-cd"><small>'+(navigator.onLine===false?'Vakitler internet gelince indirilecek.':'Vakitler yükleniyor…')+'</small></div>';
    nf.style.display='none';pl.style.display='none';sonI=-1;loc=J('mihrab.loc');st=J('mihrab.pt2');return}
   if(!D){hi.innerHTML='<div class="e-ht"><div><div class="e-nl">Ezan vakti</div><div class="e-nn"><b class="e-sr">Konumunu seç</b></div></div></div>'+
     '<div class="e-cd"><small>Vakitlerin burada görünmesi için bir kez şehrini seç.</small></div><button class="e-kon" type="button">Şehrimi seç</button>';
    hi.querySelector('.e-kon').onclick=konum;nf.style.display='none';pl.style.display='none';sonI=-1;loc=J('mihrab.loc');st=J('mihrab.pt2');return}
   var kal=Math.max(0,Math.round((D.sira.z-D.n)/1000)),h=Math.floor(kal/3600),m=Math.floor(kal%3600/60),sn=kal%60;
   if(!hi.firstChild||D.i!==sonI){sonI=D.i;sonDk=-1;
    hi.innerHTML='<div class="e-ht"><div><div class="e-nl">Sıradaki vakit</div><div class="e-nn"><b class="e-sr">'+D.sira.ad+'</b><span class="e-ar">'+D.sira.ar+'</span></div></div><span class="e-kr"></span></div>'+
     '<div class="e-cd"><b></b><small>Vaktin girmesine kalan süre · Şu an <em>'+D.L[D.simdi].ad+'</em></small></div>'+
     '<div class="e-yay"></div>';
    pl.innerHTML=D.L.map(function(x,i){var on=i===D.simdi,gc=D.i<6&&i<D.simdi;
     return'<div class="e-pr'+(on?' on':gc?' gc':'')+'"><div class="e-pl1"><span class="e-pa">'+KEMER+'</span><div style="min-width:0"><div class="e-pn">'+x.ad+(on?' <i>Şu anki vakit</i>':'')+'</div><div class="e-ps">'+x.alt+'</div></div></div>'+
      '<div class="e-pr2"><span class="e-ar">'+x.ar+'</span><span class="e-pt e-sr">'+x.s+'</span></div></div>'}).join('');pl.style.display=''}
   hi.querySelector('.e-cd b').textContent=p2(h)+':'+p2(m)+':'+p2(sn);
   var dkk=Math.floor(D.n/6e4);if(dkk!==sonDk){sonDk=dkk;hi.querySelector('.e-yay').innerHTML=yay(D);
    var k=kerahat(D),ke=hi.querySelector('.e-kr');ke.textContent=k||'Kerahat dışı';ke.className='e-kr'+(k?' var':'');
    nf.innerHTML=nafile(D).map(function(x){return'<div class="'+x.c+'"><span>'+x.ad+'</span><b>'+hm(new Date(x.z))+'</b></div>'}).join('');nf.style.display=''}}
  ciz();tm=setInterval(function(){if(!document.hidden)ciz()},1000);
  function kapa(){if(d.classList.contains('kapan'))return;clearInterval(tm);d.classList.add('kapan');document.documentElement.classList.remove('slv-acik');window.__salavatAcik=0;
   try{if(window.showHome)showHome()}catch(e){}setTimeout(function(){d.remove();s.remove()},320)}
  d.querySelector('.e-git').onclick=kapa;d.querySelector('.e-ay').onclick=ayar;[].forEach.call(d.querySelectorAll('.e-sc'),function(b){b.onclick=konum});

  /* Hızlı erişim penceresi */
  var mw=d.querySelector('.e-mw'),mp=d.querySelector('.e-mp'),nas=null;
  function bolumAc(k){kapa();setTimeout(function(){donIsaret();try{var a=(typeof NA!=='undefined')&&NA[k];if(typeof a==='function')a();else location.href=(a||k)+'.html'}catch(e){location.href=k+'.html'}},60)}
  var mGec=0;
  function menuKapa(geriden){if(!mw.classList.contains('ac'))return;mw.classList.remove('ac');mw.setAttribute('aria-hidden','true');if(mGec&&!geriden){mGec=0;try{history.back()}catch(e){}}else mGec=0}
  /* Menü açıkken telefonun geri tuşu: İmsakiye açıksa Hızlı Erişim'e, değilse ezan vakti ekranına döner */
  addEventListener('popstate',function(e){if(!mGec||!document.getElementById('slv'))return;e.stopImmediatePropagation();
   if(mp.querySelector('[data-g]')){izgara();try{history.pushState({slvm:1},'')}catch(x){}return}menuKapa(true)},true);
  function menudenAc(f){if(mGec){mGec=0;mw.classList.remove('ac');var b=function(e){removeEventListener('popstate',b,true);e.stopImmediatePropagation();setTimeout(f,0)};addEventListener('popstate',b,true);try{history.back()}catch(x){f()}setTimeout(function(){removeEventListener('popstate',b,true)},1500)}else f()}
  function izgara(){mp.innerHTML='<div class="e-tu"></div><div class="e-mb"><b class="e-sr">Hızlı Erişim</b><button type="button" data-x>Kapat</button></div>'+
    '<button type="button" class="e-ns" hidden></button>'+
    MENU.map(function(G){return'<div class="e-mh">'+G[0]+'</div><div class="e-mg">'+G[1].map(function(x){return'<button type="button" data-k="'+x[0]+'"><i><svg viewBox="0 0 24 24">'+ikon(x[0])+'</svg></i>'+x[1]+'</button>'}).join('')+'</div>'}).join('');
   mp.querySelector('[data-x]').onclick=function(){menuKapa()};
   [].forEach.call(mp.querySelectorAll('.e-mg button'),function(b){b.onclick=function(){var k=b.dataset.k;if(k==='imsakiye')return imsakiye();menudenAc(function(){ac2(k)})}});
   function ac2(k){if(0);else if(k==='zikirmatik'&&window.Zikirmatik)Zikirmatik.ac();else if(k==='vaaz'){kapa();setTimeout(function(){donIsaret();location.href='vaaz.html'},60)}else bolumAc(k)}
   var N=mp.querySelector('.e-ns');N.onclick=function(){menudenAc(function(){bolumAc('nasihat')})};
   var yaz=function(x){N.innerHTML='<span class="e-et">Günün nasihati</span><q class="e-sr">'+esc(x.n)+'</q><small>'+(x.kim?'<em>'+esc(x.kim)+'</em> · ':'')+esc(x.k)+'</small>';N.hidden=false};
   if(nas)yaz(nas);else fetch('data/nasihat.json').then(function(r){return r.json()}).then(function(j){var L=j.n||[];if(L.length){nas=L[gunSira(L.length)];yaz(nas)}}).catch(function(){})}
  /* 30 günlük imsakiye (Diyanet tablosundan; telefonda kayıtlı aylar kadar) */
  function imsakiye(){var b=new Date(),b0=new Date(b.getFullYear(),b.getMonth(),b.getDate()),R=[];
   for(var i=0;i<30;i++){var g=new Date(b0.getTime()+i*864e5+36e5),t=gun(g);if(!t)break;
    R.push('<tr class="'+(i===0?'bu':'')+(g.getDay()===5?' cu':'')+'"><td>'+g.getDate()+' '+AY[g.getMonth()].slice(0,3)+' '+GN[g.getDay()].slice(0,3)+'</td>'+VK.map(function(v){return'<td>'+String(t[v[0]]).slice(0,5)+'</td>'}).join('')+'</tr>')}
   mp.innerHTML='<div class="e-tu"></div><div class="e-mb"><b class="e-sr">İmsakiye</b><button type="button" data-g>‹ Geri</button></div>'+
    (R.length?'<table class="e-im"><thead><tr><th>Tarih</th>'+VK.map(function(v){return'<th>'+v[1]+'</th>'}).join('')+'</tr></thead><tbody>'+R.join('')+'</tbody></table>'+(R.length<30?'<p class="e-bos">Sonraki günlerin vakitleri Ezan Vakti ekranı açılınca indirilir.</p>':''):'<p class="e-bos">Önce konumunu seç; vakitler indirilince imsakiye burada görünür.</p>');
   mp.querySelector('[data-g]').onclick=izgara;mp.scrollTop=0}
  d.querySelector('.e-mn').onclick=function(){izgara();mw.classList.add('ac');mw.setAttribute('aria-hidden','false');mp.scrollTop=0;if(!mGec)try{history.pushState({slvm:1},'');mGec=1}catch(e){}};
  mw.onclick=function(e){if(e.target===mw)menuKapa()};
  addEventListener('keydown',function k(e){if(e.key==='Escape'){if(mw.classList.contains('ac'))return menuKapa();kapa();removeEventListener('keydown',k)}});
 }
 function izle(){var h=document.getElementById('home');if(!h)return;var acik=function(i){var e=document.getElementById(i);return e&&!e.classList.contains('hide')};
  var mo=new MutationObserver(function(){try{if(sessionStorage.getItem(DON)==='1'&&acik('home')&&!acik('izle')&&!acik('vakit')&&!document.getElementById('slv')){sessionStorage.removeItem(DON);kur()}}catch(e){}});
  ['home','izle','vakit'].forEach(function(i){var e=document.getElementById(i);if(e)mo.observe(e,{attributes:true,attributeFilter:['class']})})}
 function basla(){if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',izle);else izle();if(ilk)kur();
  addEventListener('pageshow',function(e){try{if(e.persisted&&sessionStorage.getItem(DON)==='1'&&!document.getElementById('slv')){sessionStorage.removeItem(DON);kur()}}catch(x){}})}
 if(document.body)basla();else document.addEventListener('DOMContentLoaded',basla);
})();
