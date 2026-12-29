/* el-Mihrâb açılış ekranı: Ezan Vakti (dosya adı eski "salavat" ekranından kaldı; salavat ekranı yok).
   Uygulama her açıldığında bir kez gösterilir (oturum başına; sayfa içi geçişlerde ve adresle doğrudan bir bölüm açılınca çıkmaz).
   Sade düzen (28 Aralık 2026), yukarıdan aşağı:
     solda Ayarlar, ortada küçük amblem + el-Mihrâb, sağda Menü (Hızlı Erişim)
     zil (bildirimler) · yer adı (dokununca iki yer arasında geçilir, bkz. vkYerler) · ay (koyu görünüm, mihrab.slvGece 0/1/'oto')
     sıradaki vakte geri sayım, ilerleme çizgisi, tarih; kerahatte uyarı satırı
     altı vakit (sıradaki vurgulu) · "El-Mihrâb'a Gir" (ana sayfayı açar)
   Nafile ve kerahat saatleri ile Rûmî tarih Menü > İmsakiye > Nafile ve kerahat vakitleri içinde.
   Vakitler Diyanet tablosundan okunur (localStorage mihrab.loc + mihrab.pt2; bkz. vakit.js).
   Kerahat: güneş doğduktan sonra 45 dk, öğleden önce 45 dk, akşamdan önce 45 dk. Teheccüd: gecenin son üçte biri.
   Bütün sınıflar "e-" önekli (index.html'in sınıflarıyla çakışmasın).
   window.gunNasihati(liste) → bugünkü nasihatin sırası (nasihat.html kullanır). */
(function(){
 function gunSira(n){var d=new Date();return Math.floor((Date.UTC(d.getFullYear(),d.getMonth(),d.getDate()))/864e5)%n}
 window.gunNasihati=function(L){return L&&L.length?gunSira(L.length):0};
 if(!document.getElementById('home'))return;
 /* Ezan vakti ekranından bir bölüm açıldıysa (DON işareti) geri dönülünce bu ekran yeniden açılır:
    uygulama içi bölümlerde ana sayfa görününce, ayrı sayfalarda (kıble, kaza…) index.html yeniden yüklenince */
 /* Bilgisayarda (fare ile kullanılan, dokunmatik olmayan cihaz) bu ekran kendiliğinden açılmaz (yalnız Namaz menüsünden); doğrudan ana sayfa (eski hâli) gelir.
    Telefon ve tablette (iPad dâhil) her açılışta görünmeye devam eder. */
 var MAS=(function(){try{var u=navigator.userAgent||'';if(/Android|iPhone|iPad|iPod|Mobi|Tablet|Silk|Kindle|PlayBook|BlackBerry|Opera Mini|IEMobile/i.test(u))return false;
  if(/Macintosh/.test(u)&&navigator.maxTouchPoints>1)return false;return matchMedia('(pointer:fine)').matches&&matchMedia('(hover:hover)').matches}catch(e){return false}})();
 window.mihrabMasaustu=MAS;
 /* DON işareti ekran AÇIKKEN de durur: sayfa kendiliğinden yenilenirse (yeni sürüm, telefonun belleği boşaltması) yine bu ekran gelir;
    el-Mihrâb'a yalnız "Gir" düğmesiyle geçilir. Alt menüdeki "Ana Sayfa" (mihrab.eveDon) açık bir istek olduğundan işareti siler. */
 var DON='mihrab.slvDon',ilk=false,donus=false; /* donus: bir bölümden geri gelindi; ekran belirmeden, doğrudan gelir */
 try{if(sessionStorage.getItem('mihrab.eveDon'))sessionStorage.removeItem(DON)}catch(e){}
 if(MAS)try{sessionStorage.removeItem(DON)}catch(e){}
 else try{if(sessionStorage.getItem(DON)==='1'){if(!location.hash||location.hash==='#namaz'){if(location.hash)history.replaceState(null,'',location.pathname);sessionStorage.setItem('mihrab.scr','home');ilk=donus=true}}
  else if(!(location.hash||location.search.indexOf('dirase=')>=0||sessionStorage.getItem('mihrab.salavat'))){var r=document.referrer;if(!(r&&r.indexOf(location.origin)===0))ilk=true}
  if(ilk)sessionStorage.setItem('mihrab.salavat','1')}catch(e){}
 function donIsaret(){if(MAS)return;try{sessionStorage.setItem(DON,'1')}catch(e){}}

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
 function simdi(){return window.MV&&MV.simdi?MV.simdi():new Date()}
 function durum(){var n=simdi(),t=gun(n);if(!t)return null;
  var T=function(x,g){return new Date(n.getFullYear(),n.getMonth(),n.getDate()+(g||0),0,dk(x))};
  var L=VK.map(function(v){return{k:v[0],ad:v[1],ar:v[2],alt:v[3],s:String(t[v[0]]).slice(0,5),z:T(t[v[0]])}});
  for(var i=0;i<L.length;i++)if(L[i].z>n)return{L:L,i:i,sira:L[i],simdi:i?i-1:5,t:t,n:n};
  var y=gun(T('12:00',1))||t;return{L:L,i:6,sira:{k:'Fajr',ad:'İmsak',ar:'الفجر',s:String(y.Fajr).slice(0,5),z:T(y.Fajr,1)},simdi:5,t:t,n:n}}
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
 var MENU=[['Kur’an ve namaz',[['kuran','Kur’ân-ı Kerîm'],['dinle','Kur’an Dinle'],['kible','Kıble Pusulası'],['zikirmatik','Zikirmatik'],['zikir','Tesbihat · Zikir'],['kaza','Kaza Namazı'],['imsakiye','İmsakiye'],['dingun','Dinî Günler'],['hava','Hava Durumu'],['hatim','Hatim Takibi'],['hac','Hac ve Umre'],['tercuman','Tercüman']]],
  ['İzle · Dinle',[['hutbe','Hutbe'],['vaaz','Vaazlar'],['canli','Televizyon'],['sesli','Sesli Kitaplık']]],
  ['Gönül',[['ucaylar','Üç Aylar'],['delail','Delâil-i Hayrât'],['nasihat','Nasihatler'],['cami','Cami Bul']]]];
 var IKM='<rect x="4" y="5.5" width="16" height="14.5" rx="2"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4M8 13.5h2M14 13.5h2M8 16.5h2M14 16.5h2"/>';
 var IKH='<path d="M8 4.2V3M3.6 6.1l-.9-.8M12.4 6.1l.9-.8M2.9 10.6H1.7"/><path d="M4.9 12.6A3.7 3.7 0 1 1 11 8.4"/><path d="M8.4 19.5h8.8a3.9 3.9 0 0 0 .5-7.8 5.3 5.3 0 0 0-10.2.9 3.5 3.5 0 0 0 .9 6.9z"/>';
 function ikon(k){if(k==='hava')return IKH;if(k==='imsakiye')return IKM;if(k==='dingun')return IK.hilal;if(k==='vaaz')k='hutbe';try{if(typeof NI!=='undefined'&&NI[k])return NI[k]}catch(e){}return'<circle cx="12" cy="12" r="8"/>'}

 var CSS='#slv{--z:var(--mx-bg,#F6F0E3);--k:var(--mx-kart,#FCF8EF);--i:var(--mx-ink,#25261F);--s:var(--mx-ink2,#4D4A3F);--c:var(--mx-cizgi,#E6D5AE);--y:var(--mx-koyu,#1E5A44);--a:var(--mx-koyuS,#E3EDE5);--g:#fff;--u:#a2391f;--v:var(--mx-altin,#B8924A);--d:var(--mx-desen,none);position:fixed;inset:0;z-index:2147483000;height:100vh;height:100dvh;overflow:hidden;color:var(--i);background:var(--z) var(--d);opacity:0;transition:opacity .28s;-webkit-tap-highlight-color:transparent}'+
  'html.slv-gece #slv{--v:#d9b86c;--d:none;--z:#121614;--k:#1b211e;--i:#f1f0ea;--s:#adb3ad;--c:#2b332f;--y:#d9b86c;--a:#262a22;--g:#17130a;--u:#f0a48c}'+
  '#slv *{box-sizing:border-box;font-family:"MX Sans",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif!important}'+
  '#slv.ac{opacity:1}#slv.kapan{opacity:0;pointer-events:none}'+
  '#slv button{-webkit-appearance:none;appearance:none;border:0;background:none;box-shadow:none;margin:0;padding:0;color:inherit;cursor:pointer;touch-action:manipulation}'+
  '#slv button:focus-visible{outline:2px solid var(--y);outline-offset:2px}'+
  '#slv svg{fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round;flex:none}'+
  '#slv .e-ic{height:100%;overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;max-width:480px;margin:0 auto;display:flex;flex-direction:column;padding:calc(env(safe-area-inset-top,0px) + clamp(6px,1.6vh,14px)) 22px calc(env(safe-area-inset-bottom,0px) + clamp(10px,2.2vh,20px))}'+
  '#slv .e-ub{flex:none;display:flex;align-items:center;justify-content:space-between;margin:0 -8px}'+
  '#slv .e-ub button{width:62px;height:54px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;font-size:13px;color:var(--s)}'+
  '#slv .e-kem span{font-family:"MX Serif",Georgia,serif!important}'+
  '#slv .e-kem{display:flex;align-items:center;gap:9px;font-size:24px;font-weight:700;color:var(--y);white-space:nowrap}'+
  '#slv .e-kem img{width:38px;height:38px;border-radius:9px;display:block}'+
  '#slv .e-yr{flex:none;display:flex;align-items:center;justify-content:center;gap:2px;margin-top:clamp(4px,1.6vh,14px)}'+
  '#slv .e-yr>button{height:44px;display:flex;align-items:center;justify-content:center}'+
  '#slv .e-zl,#slv .e-gc{flex:none;width:44px;color:var(--s)}'+
  '#slv .e-sc{min-width:0;gap:6px;padding:0 6px!important;font-size:18px}'+
  '#slv .e-sc b{font-weight:500;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'+
  '#slv .e-hi{flex:none;text-align:center;padding:clamp(6px,2.4vh,20px) 0 clamp(10px,2.8vh,24px)}'+
  '#slv .e-nl{font-size:16px;letter-spacing:.06em;color:var(--s)}'+
  '#slv .e-cd{font-size:clamp(50px,min(17.4vw,8.6vh),74px);font-weight:400;line-height:1.1;letter-spacing:-.01em;font-variant-numeric:tabular-nums lining-nums;margin-top:2px;color:var(--y)}'+
  '#slv .e-cz{height:3px;border-radius:2px;background:var(--c);margin:clamp(8px,1.8vh,16px) 26px clamp(8px,1.7vh,15px)}'+
  '#slv .e-cz i{display:block;height:100%;border-radius:2px;background:var(--v)}'+
  '#slv .e-tr{font-size:15.5px;line-height:1.35;color:var(--s)}'+
  '#slv .e-kr{margin-top:6px;font-size:15px;font-weight:600;color:var(--u)}#slv .e-kr:empty{display:none}'+
  '#slv .e-pl{flex:0 1 auto;display:flex;flex-direction:column}'+
  '#slv .e-pr{flex:none;height:clamp(38px,6.1vh,53px);display:flex;justify-content:space-between;align-items:center;padding:0 16px 0 34px;font-size:19px;border-bottom:1px solid var(--c);position:relative;font-variant-numeric:tabular-nums lining-nums}'+
  '#slv .e-pr:last-child{border-bottom:0}#slv .e-pr b{font-weight:inherit}'+
  '#slv .e-pr.on{background:var(--a);border-radius:14px;border-bottom-color:transparent;font-weight:600}'+
  '#slv .e-pr.on:before{content:"";position:absolute;left:14px;width:8px;height:8px;border-radius:50%;background:var(--y)}'+
  '#slv .e-bos{padding:18px 6px;text-align:center;color:var(--s);font-size:16px;line-height:1.5}'+
  '#slv .e-git,#slv .e-kon{flex:none;width:100%;height:clamp(50px,6.8vh,58px);border-radius:16px;background:var(--y);color:var(--g);font-size:19px;font-weight:600}'+
  '#slv .e-git{margin-top:auto;transition:transform .1s}#slv .e-git:active{transform:scale(.985)}'+
  '#slv .e-ara{flex:none;height:12px}'+
  '#slv .e-mw{position:absolute;inset:0;z-index:20;background:rgba(10,18,14,.45);display:flex;align-items:flex-end;justify-content:center;opacity:0;pointer-events:none;transition:opacity .22s}'+
  '#slv .e-mw.ac{opacity:1;pointer-events:auto}'+
  '#slv .e-mp{position:relative;width:100%;max-width:480px;max-height:88%;overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;background:var(--z);border-radius:24px 24px 0 0;padding:10px 16px calc(18px + env(safe-area-inset-bottom,0px));transform:translateY(24px);transition:transform .22s}'+
  '#slv .e-mw.ac .e-mp{transform:none}'+
  '#slv .e-tu{width:42px;height:4px;border-radius:2px;background:var(--c);margin:0 auto 8px}'+
  '#slv .e-mb{display:flex;align-items:center;justify-content:space-between;margin:0 2px 8px}#slv .e-mb b{font-size:21px;font-weight:600}'+
  '#slv .e-mb button{min-height:44px;padding:0 6px;font-size:16px;font-weight:600;color:var(--y)}'+
  '#slv .e-ns{display:block;width:100%;text-align:left;margin:0 0 10px;padding:12px 14px;border-radius:16px;background:var(--a)}#slv .e-ns[hidden]{display:none}'+
  '#slv .e-ns .e-et{display:block;font-size:13px;font-weight:600;color:var(--y)}'+
  '#slv .e-ns q{display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden;margin:4px 0;font-size:16px;line-height:1.5}'+
  '#slv .e-ns small{display:block;font-size:13px;color:var(--s)}#slv .e-ns small em{font-style:normal;font-weight:600}'+
  '#slv .e-mh{margin:14px 2px 6px;font-size:14px;font-weight:600;color:var(--s)}'+
  '#slv .e-mg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}'+
  '#slv .e-mg button{display:flex;flex-direction:column;align-items:center;gap:6px;min-height:84px;padding:12px 2px 9px;border-radius:16px;border:1px solid var(--c);background:var(--k);font-size:13px;line-height:1.2;text-align:center;overflow-wrap:anywhere}'+
  '#slv .e-mg button:active{background:var(--a)}'+
  '#slv .e-mg i{color:var(--y);display:flex}#slv .e-mg i svg{width:26px;height:26px}'+
  '#slv .e-im{width:100%;border-collapse:collapse;font-size:14px;font-variant-numeric:tabular-nums}'+
  '#slv .e-im th{position:sticky;top:-10px;background:var(--z);color:var(--s);font-weight:600;padding:9px 2px;font-size:12.5px;border-bottom:1px solid var(--c)}'+
  '#slv .e-im td{text-align:center;padding:9px 1px;border-bottom:1px solid var(--c)}#slv .e-im td:first-child{text-align:left;padding-left:4px;white-space:nowrap;font-size:13px}'+
  '#slv .e-im tr.bu td{background:var(--a);font-weight:700}#slv .e-im tr.cu td:first-child{color:var(--u)}'+
  '#slv .e-nb{display:flex;justify-content:space-between;align-items:center;width:100%;min-height:50px;padding:0 14px;margin-bottom:6px;border-radius:14px;background:var(--a);font-size:16px;font-weight:600;color:var(--y)}'+
  '#slv .e-nf div{display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:58px;padding:6px 12px;border-bottom:1px solid var(--c);font-size:17.5px}#slv .e-nf div:last-child{border-bottom:0}#slv .e-nf small{display:block;font-size:13.5px;line-height:1.35;color:var(--s)}#slv .e-nf b{font-weight:600;font-variant-numeric:tabular-nums;white-space:nowrap}'+
  '#slv .e-nf .on{background:var(--a);border-radius:14px}#slv .e-nf .ker span,#slv .e-nf .ker b{color:var(--u)}'+
  'html.slv-acik,html.slv-acik body{overflow:hidden!important}'+
  'html.slv-acik .vks{z-index:2147483100}html.slv-acik .mvs{z-index:2147483200}html.slv-acik .toast{z-index:2147483300}'+
  'html.slv-acik .vks,html.slv-acik .mvs{--bg:var(--mx-bg,#F6F0E3);--card:var(--mx-kart,#FCF8EF);--paper:#fff;--ink:var(--mx-ink,#25261F);--ink2:var(--mx-ink2,#4D4A3F);--muted:#655f50;--line:var(--mx-cizgi,#E6D5AE);--line2:var(--mx-altin2,#D8BE86);--accent:var(--mx-koyu,#1E5A44);font-family:"MX Sans",system-ui,sans-serif}'+
  'html.slv-gece.slv-acik .vks,html.slv-gece.slv-acik .mvs{--bg:#121614;--card:#1b211e;--paper:#17130a;--ink:#f1f0ea;--ink2:#d5d6ce;--muted:#adb3ad;--line:#2b332f;--line2:#4a554f;--accent:#d9b86c}'+
  'html.slv-gece.slv-acik .vks-x,html.slv-gece.slv-acik .mvs-gps,html.slv-gece.slv-acik .vks-ch button.on{color:#17130a!important}'+
  'html.slv-acik .vks-h b{font-family:inherit;font-weight:600}html.slv-acik .vks-b{font-size:14px;font-weight:600;letter-spacing:0;text-transform:none}'+
  '@media(max-height:700px){#slv .e-pr{font-size:17.5px}#slv .e-kem img{width:34px;height:34px}#slv .e-ub button{height:48px}}'+
  '@media(prefers-reduced-motion:reduce){#slv,#slv .e-mw,#slv .e-mp,#slv .e-git{transition:none}}';

 function sv(p,b){return'<svg width="'+(b||22)+'" height="'+(b||22)+'" viewBox="0 0 24 24" aria-hidden="true">'+p+'</svg>'}
 var IK={ay:'<path d="M4 7h9M17 7h3M4 17h3M11 17h9"/><circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>',mn:'<rect x="4" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1.6"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1.6"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.6"/>',
  zil:'<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15zM10.5 21h3"/>',zilK:'<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15zM10.5 21h3M4 4l16 16"/>',hilal:'<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4 8.5 8.5 0 1 0 20 14.5z"/>',gunes:'<circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6 7 7M17 17l1.4 1.4M5.6 18.4 7 17M17 7l1.4-1.4"/>',ok:'<path d="m6 9 6 6 6-6"/>'};
 /* Koyu görünüm: 0 açık (varsayılan), 1 koyu, 'oto' telefona göre */
 function geceMi(){var g=J('mihrab.slvGece');try{return g==='oto'?matchMedia('(prefers-color-scheme:dark)').matches:!!g}catch(e){return false}}
 function geceUygula(){var g=geceMi();document.documentElement.classList.toggle('slv-gece',g);return g}

 /* ic: uygulamanın içinden (Namaz menüsü, vakit bildirimi) açıldı → kapanınca altındaki ekrana dönülür, geri tuşu da kapatır */
 function kur(ic){if(document.getElementById('slv'))return;window.__salavatAcik=1;donIsaret();loc=J('mihrab.loc');st=J('mihrab.pt2');
  var s=document.createElement('style');s.textContent=CSS;document.head.appendChild(s);geceUygula();
  var d=document.createElement('div');d.id='slv';d.setAttribute('role','dialog');d.setAttribute('aria-label','Ezan vakti');
  d.innerHTML='<div class="e-ic">'+
   '<div class="e-ub"><button type="button" class="e-ay" aria-label="Ayarlar: yerler, bildirimler, görünüm">'+sv(IK.ay)+'Ayarlar</button>'+
    '<div class="e-kem"><img src="icon-192.png" alt="" width="38" height="38"><span>el-Mihrâb</span></div>'+
    '<button type="button" class="e-mn" aria-label="Menü: Kur’an, kıble, zikir, imsakiye">'+sv(IK.mn)+'Menü</button></div>'+
   '<div class="e-yr"><button type="button" class="e-zl"></button><button type="button" class="e-sc"><b></b>'+sv(IK.ok,17)+'</button><button type="button" class="e-gc"></button></div>'+
   '<div class="e-hi"></div><div class="e-pl"></div><div class="e-ara"></div>'+
   '<button class="e-git" type="button">'+(ic?'Geri dön':'El-Mihrâb’a Gir')+'</button></div>'+
   '<div class="e-mw" aria-hidden="true"><div class="e-mp" role="dialog" aria-label="Hızlı erişim"></div></div>';
  document.documentElement.classList.add('slv-acik');if(donus){d.style.transition='none';d.classList.add('ac')}document.body.appendChild(d);if(donus)setTimeout(function(){d.style.transition=''},60);else requestAnimationFrame(function(){d.classList.add('ac')});donus=false;
  var hi=d.querySelector('.e-hi'),pl=d.querySelector('.e-pl'),yb=d.querySelector('.e-sc b'),zl=d.querySelector('.e-zl'),gc=d.querySelector('.e-gc'),tm=0,imza='',bosN=0;
  /* Pencereler (yerler, ayarlar, bildirimler) bu ekranın üstünde açılır; kapanınca ekran tazelenir */
  function yenile(){if(!d.isConnected)return;loc=J('mihrab.loc');st=J('mihrab.pt2');imza='';dugmeler();ciz()}
  function pencere(fn,dene){if(!window.MV){if((dene||0)<25)setTimeout(function(){pencere(fn,(dene||0)+1)},200);return}
   try{fn()}catch(e){}
   if(!document.querySelector('.vks,.mvs'))return yenile();
   var mo=new MutationObserver(function(){if(!document.querySelector('.vks,.mvs')){mo.disconnect();setTimeout(yenile,60)}});mo.observe(document.body,{childList:true})}
  function konum(){pencere(function(){if(J('mihrab.loc'))vkYerler();else vkKonumSec()})}
  function ayar(){pencere(function(){vkAyarlar()})}
  function dugmeler(){var g=geceUygula(),b=J('mihrab.vk.bil'),on=false;try{on=!!(b&&b.acik)&&Notification.permission==='granted'}catch(e){}
   zl.innerHTML=sv(on?IK.zil:IK.zilK);zl.setAttribute('aria-label',on?'Bildirimler açık':'Bildirimler kapalı');
   gc.innerHTML=sv(g?IK.gunes:IK.hilal);gc.setAttribute('aria-label',g?'Açık görünüme geç':'Koyu görünüme geç')}
  function bosYaz(h){if(imza!==h){imza=h;hi.innerHTML=h;pl.innerHTML='';var k=hi.querySelector('.e-kon');if(k)k.onclick=konum}}
  function ciz(){var D=durum(),ya=loc&&loc.name||'Yerini seç';if(yb.textContent!==ya)yb.textContent=ya;
   if(!D){loc=J('mihrab.loc');st=J('mihrab.pt2');
    if(!loc||!loc.ilce&&loc.lat==null)return bosYaz('<div class="e-bos">Vakitlerin görünmesi için bir kez şehrini seç.</div><button class="e-kon" type="button">Şehrimi seç</button>');
    bosYaz('<div class="e-bos">'+(navigator.onLine===false?'Bu yerin vakitleri internet gelince inecek.':'Vakitler iniyor…')+'</div>');
    if(++bosN%20===0&&window.MV)MV.hazirla().catch(function(){});return}
   bosN=0;
   /* Sıradaki vakit ya da gün değişince ekran baştan yazılır; gece yarısını açık geçiren telefonda da tarih doğru kalır */
   var n=D.n,im=[loc.k,D.i,n.getDate(),D.L.map(function(x){return x.s}).join()].join('|');
   if(im!==imza){imza=im;
    hi.innerHTML='<div class="e-nl">'+(D.sira.k==='Sunrise'?'Güneşin doğmasına kalan':D.sira.ad+' vaktine kalan')+'</div><div class="e-cd"></div><div class="e-cz"><i></i></div>'+
     '<div class="e-tr">'+n.getDate()+' '+AY[n.getMonth()]+' '+n.getFullYear()+' '+GN[n.getDay()]+' · <span style="white-space:nowrap">'+esc(hicri(n,D.t))+'</span></div><div class="e-kr" role="status"></div>';
    pl.innerHTML=D.L.map(function(x,i){var on=i===D.i%6;return'<div class="e-pr'+(on?' on':'')+'"><span>'+x.ad+'</span><b>'+(on?D.sira.s:x.s)+'</b></div>'}).join('')}
   var kal=Math.max(0,Math.ceil((D.sira.z-n)/1000)),g0=new Date(n.getFullYear(),n.getMonth(),n.getDate()-1),o=D.i===0?new Date(g0.getFullYear(),g0.getMonth(),g0.getDate(),0,dk((gun(g0)||D.t).Isha)):D.L[D.i-1].z;
   hi.querySelector('.e-cd').textContent=p2(Math.floor(kal/3600))+':'+p2(Math.floor(kal%3600/60))+':'+p2(kal%60);
   hi.querySelector('.e-cz i').style.width=Math.min(100,Math.max(0,(n-o)/(D.sira.z-o)*100)).toFixed(1)+'%';
   var k=kerahat(D),ke=hi.querySelector('.e-kr');if(ke.textContent!==k)ke.textContent=k}
  /* Her saniyenin başında çalışır: sayaç kaymaz, saniye atlamaz */
  function say(){tm=setTimeout(function(){if(!document.hidden)ciz();say()},1010-Date.now()%1000)}
  function gorunur(){if(!document.hidden)yenile()}
  dugmeler();ciz();say();
  addEventListener('mihrab-vakit',yenile);addEventListener('mihrab-konum',yenile);addEventListener('mihrab-slv',yenile);document.addEventListener('visibilitychange',gorunur);
  function kapa(){if(d.classList.contains('kapan'))return;clearTimeout(tm);d.classList.add('kapan');document.documentElement.classList.remove('slv-acik','slv-gece');window.__salavatAcik=0;try{sessionStorage.removeItem(DON)}catch(e){}
   removeEventListener('mihrab-vakit',yenile);removeEventListener('mihrab-konum',yenile);removeEventListener('mihrab-slv',yenile);document.removeEventListener('visibilitychange',gorunur);
   if(!ic)try{if(window.showHome)showHome()}catch(e){}setTimeout(function(){d.remove();s.remove()},320)}
  var icG=0;if(ic)try{history.pushState({slve:1},'');icG=1}catch(e){}
  function geriTus(e){if(!icG||mGec||gecis)return;if(!d.isConnected||d.classList.contains('kapan')){removeEventListener('popstate',geriTus,true);return}
   e.stopImmediatePropagation();icG=0;removeEventListener('popstate',geriTus,true);var p=document.querySelector('.vks,.mvs');if(p)p.remove();kapa()}
  if(ic)addEventListener('popstate',geriTus,true);
  d.querySelector('.e-git').onclick=function(){if(icG)try{history.back();return}catch(e){}kapa()};d.querySelector('.e-ay').onclick=ayar;d.querySelector('.e-sc').onclick=konum;
  zl.onclick=function(){pencere(function(){vkAyarlar('bil')})};
  gc.onclick=function(){try{localStorage.setItem('mihrab.slvGece',geceMi()?'0':'1')}catch(e){}dugmeler()};

  /* Hızlı erişim penceresi */
  var mw=d.querySelector('.e-mw'),mp=d.querySelector('.e-mp'),nas=null;
  function bolumAc(k){kapa();setTimeout(function(){donIsaret();try{var a=(typeof NA!=='undefined')&&NA[k];if(typeof a==='function')a();else location.href=(a||k)+'.html'}catch(e){location.href=k+'.html'}},60)}
  var mGec=0,gecis=0;
  function menuKapa(geriden){if(!mw.classList.contains('ac'))return;mw.classList.remove('ac');mw.setAttribute('aria-hidden','true');if(mGec&&!geriden){mGec=0;try{history.back()}catch(e){}}else mGec=0}
  /* Menü açıkken telefonun geri tuşu: İmsakiye açıksa Hızlı Erişim'e, değilse ezan vakti ekranına döner */
  addEventListener('popstate',function(e){if(!mGec||!document.getElementById('slv'))return;e.stopImmediatePropagation();
   if(mp.querySelector('[data-g]')){izgara();try{history.pushState({slvm:1},'')}catch(x){}return}menuKapa(true)},true);
  /* gecis: menü kapanırken gelen popstate'i geriTus yutmasın, yoksa seçilen bölüm açılmaz */
  function menudenAc(f){if(mGec){mGec=0;gecis=1;mw.classList.remove('ac');var b=function(e){gecis=0;removeEventListener('popstate',b,true);e.stopImmediatePropagation();setTimeout(f,0)};addEventListener('popstate',b,true);try{history.back()}catch(x){gecis=0;f()}setTimeout(function(){gecis=0;removeEventListener('popstate',b,true)},1500)}else f()}
  function izgara(){mp.innerHTML='<div class="e-tu"></div><div class="e-mb"><b>Menü</b><button type="button" data-x>Kapat</button></div>'+
    '<button type="button" class="e-ns" hidden></button>'+
    MENU.map(function(G){return'<div class="e-mh">'+G[0]+'</div><div class="e-mg">'+G[1].map(function(x){return'<button type="button" data-k="'+x[0]+'"><i><svg viewBox="0 0 24 24">'+ikon(x[0])+'</svg></i>'+x[1]+'</button>'}).join('')+'</div>'}).join('');
   mp.querySelector('[data-x]').onclick=function(){menuKapa()};
   [].forEach.call(mp.querySelectorAll('.e-mg button'),function(b){b.onclick=function(){var k=b.dataset.k;if(k==='imsakiye')return imsakiye();if(k==='dingun')return dinGun();menudenAc(function(){ac2(k)})}});
   function ac2(k){if(0);else if(k==='zikirmatik'&&window.Zikirmatik)Zikirmatik.ac();else if(k==='vaaz'){kapa();setTimeout(function(){donIsaret();location.href='vaaz.html'},60)}else bolumAc(k)}
   var N=mp.querySelector('.e-ns');N.onclick=function(){menudenAc(function(){bolumAc('nasihat')})};
   var yaz=function(x){N.innerHTML='<span class="e-et">Günün nasihati</span><q>'+esc(x.n)+'</q><small>'+(x.kim?'<em>'+esc(x.kim)+'</em> · ':'')+esc(x.k)+'</small>';N.hidden=false};
   if(nas)yaz(nas);else fetch('data/nasihat.json?v=2').then(function(r){return r.json()}).then(function(j){var L=j.n||[];if(L.length){nas=L[gunSira(L.length)];yaz(nas)}}).catch(function(){})}
  /* 30 günlük imsakiye (Diyanet tablosundan; telefonda kayıtlı aylar kadar) */
  function imsakiye(){var b=simdi(),R=[];
   for(var i=0;i<30;i++){var g=new Date(b.getFullYear(),b.getMonth(),b.getDate()+i,12),t=gun(g);if(!t)break;
    R.push('<tr class="'+(i===0?'bu':'')+(g.getDay()===5?' cu':'')+'"><td>'+g.getDate()+' '+AY[g.getMonth()].slice(0,3)+' '+['Paz','Pzt','Sal','Çar','Per','Cum','Cmt'][g.getDay()]+'</td>'+VK.map(function(v){return'<td>'+String(t[v[0]]).slice(0,5)+'</td>'}).join('')+'</tr>')}
   mp.innerHTML='<div class="e-tu"></div><div class="e-mb"><b>İmsakiye</b><button type="button" data-g>‹ Geri</button></div>'+
    (R.length?'<button type="button" class="e-nb" data-n>Nafile ve kerahat vakitleri <span aria-hidden="true">›</span></button>':'')+
    (R.length?'<table class="e-im"><thead><tr><th>Tarih</th>'+VK.map(function(v){return'<th>'+v[1]+'</th>'}).join('')+'</tr></thead><tbody>'+R.join('')+'</tbody></table>'+(R.length<30?'<p class="e-bos">Sonraki günler internet varken kendiliğinden iner.</p>':''):'<p class="e-bos">Önce konumunu seç; vakitler indirilince imsakiye burada görünür.</p>');
   mp.querySelector('[data-g]').onclick=izgara;var nb=mp.querySelector('[data-n]');if(nb)nb.onclick=nafileAc;mp.scrollTop=0}
  function dinGun(){var bas='<div class="e-tu"></div><div class="e-mb"><b>Dinî Günler</b><button type="button" data-g>‹ Geri</button></div>',b=simdi(),bg=b.getFullYear()+'-'+p2(b.getMonth()+1)+'-'+p2(b.getDate());
   function yaz(h){mp.innerHTML=bas+h;mp.querySelector('[data-g]').onclick=izgara;mp.scrollTop=0}
   yaz('<p class="e-bos">Yükleniyor…</p>');
   fetch('data/dinigunler.json').then(function(r){return r.json()}).then(function(j){if(!mp.querySelector('[data-g]')||mp.querySelector('.e-mb b').textContent!=='Dinî Günler')return;
    var L=(j.gunler||[]).filter(function(g){return g[0]>=bg}).slice(0,12);
    yaz(L.length?'<div class="e-nf">'+L.map(function(g){var t=new Date(g[0]+'T12:00'),n=Math.round((t-new Date(bg+'T12:00'))/864e5);return'<div class="'+(n?'':'on')+'"><span>'+esc(g[1])+'<small>'+t.getDate()+' '+AY[t.getMonth()]+' '+t.getFullYear()+' '+GN[t.getDay()]+'</small></span><b>'+(n===0?'Bugün':n===1?'Yarın':n+' gün')+'</b></div>'}).join('')+'</div><p class="e-bos">Kaynak: Diyanet İşleri Başkanlığı. Kandiller, belirtilen günün akşamı idrak edilir.</p>':'<p class="e-bos">Yeni yılın listesi henüz yayımlanmadı.</p>')
   }).catch(function(){yaz('<p class="e-bos">İnternet gelince burada görünür.</p>')})}
  function nafileAc(){var D=durum(),A=['Güneşten 45 dakika sonra başlar','Öğleden önceki 45 dakika, namaz kılınmaz','Akşamdan önceki 45 dakika, yalnız o günün ikindisi kılınır','Gecenin son üçte biri, imsaka kadar'],N=['İşrak','İstivâ kerahati','İkindi kerahati','Teheccüd'];
   mp.innerHTML='<div class="e-tu"></div><div class="e-mb"><b>Nafile Vakitleri</b><button type="button" data-g>‹ Geri</button></div>'+
    (D?'<div class="e-nf">'+nafile(D).map(function(x,i){return'<div class="'+x.c+'"><span>'+N[i]+'<small>'+A[i]+'</small></span><b>'+hm(new Date(x.z))+'</b></div>'}).join('')+'</div><p class="e-bos">Rûmî tarih: '+rumi(D.n)+'</p>':'<p class="e-bos">Vakitler inince burada görünür.</p>');
   mp.querySelector('[data-g]').onclick=izgara;mp.scrollTop=0}
  d.querySelector('.e-mn').onclick=function(){izgara();mw.classList.add('ac');mw.setAttribute('aria-hidden','false');mp.scrollTop=0;if(!mGec)try{history.pushState({slvm:1},'');mGec=1}catch(e){}};
  mw.onclick=function(e){if(e.target===mw)menuKapa()};
  addEventListener('keydown',function k(e){if(e.key==='Escape'){if(!d.isConnected)return removeEventListener('keydown',k);if(document.querySelector('.vks,.mvs'))return;if(mw.classList.contains('ac'))return menuKapa();kapa();removeEventListener('keydown',k)}});
 }
 function donBak(){try{if(sessionStorage.getItem(DON)!=='1'||document.getElementById('slv'))return;
   var acik=function(i){var e=document.getElementById(i);return e&&!e.classList.contains('hide')};
   if(acik('izle')||document.getElementById('zm'))return;
   donus=true;if(acik('home'))kur();else if(acik('namaz'))kur(true);donus=false}catch(e){}}
 function izle(){if(!document.getElementById('home'))return;var mo=new MutationObserver(donBak);
  ['home','namaz','izle'].forEach(function(i){var e=document.getElementById(i);if(e)mo.observe(e,{attributes:true,attributeFilter:['class']})})}
 window.ezanEkrani=function(){kur(true)};
 function basla(){if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',izle);else izle();if(ilk){if(!donus&&window.girisSalavat)girisSalavat();kur()}
  addEventListener('pageshow',function(e){try{if(!e.persisted)return;if(sessionStorage.getItem('mihrab.eveDon'))sessionStorage.removeItem(DON);else if(!document.getElementById('slv')&&sessionStorage.getItem(DON)==='1'){if(window.showHome)showHome();donBak()}}catch(x){}})}
 if(document.body)basla();else document.addEventListener('DOMContentLoaded',basla);
})();
