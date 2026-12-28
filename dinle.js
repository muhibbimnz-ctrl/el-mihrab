/* Kur'an Dinle (dinle.html). Kârî listesi: kariler.js (KARILER). Sesler archive.org'daki sûre (ya da cüz) dosyalarından çalınır.
   Kayıt: localStorage "mihrab.dinle" → {k:kârî, son:{k,n,t,l}, fk:[kârî], fs:[sûre], hat:{s:{n,t},c:{n,t}}, hiz}
   cl: çalışılan yerler {s, y:{sûre: âyet}}, tk: kullanıcının düzelttiği takip noktaları, ez: son ezber ayarı.
   mt (oynatıcıda sayfa: 0 kapalı), ms, ml, hat2, boy, yz: Ayarlar sekmesi (mushaf türü, meal, yazı hattı, yazı boyutu, yazım).
   Metin takibi: data/dinle/<kârî>.json (kesin; [giriş, âyet süreleri] saniyenin onda biri, 36'lık; 0 = o sûrede kesin veri yok),
   data/dinle/ortak.json (yaklaşık; giriş + her âyetin sûredeki payı, yüz binde). Ezber sesleri everyayah.com'un âyet âyet dosyalarıdır (kariler.js "a").
   Metin ve meal sitenin kendi verisi: data/q/quran-uthmani, data/q/quran-simple, data/q/tr.yazir. */
(function(){
'use strict';
var AD="Fâtiha|Bakara|Âl-i İmrân|Nisâ|Mâide|En‘âm|A‘râf|Enfâl|Tevbe|Yûnus|Hûd|Yûsuf|Ra‘d|İbrâhîm|Hicr|Nahl|İsrâ|Kehf|Meryem|Tâhâ|Enbiyâ|Hac|Mü’minûn|Nûr|Furkân|Şuarâ|Neml|Kasas|Ankebût|Rûm|Lokmân|Secde|Ahzâb|Sebe’|Fâtır|Yâsîn|Sâffât|Sâd|Zümer|Mü’min|Fussilet|Şûrâ|Zuhruf|Duhân|Câsiye|Ahkâf|Muhammed|Fetih|Hucurât|Kâf|Zâriyât|Tûr|Necm|Kamer|Rahmân|Vâkıa|Hadîd|Mücâdele|Haşr|Mümtehine|Saf|Cum‘a|Münâfikûn|Tegâbün|Talâk|Tahrîm|Mülk|Kalem|Hâkka|Meâric|Nûh|Cin|Müzzemmil|Müddessir|Kıyâme|İnsân|Mürselât|Nebe’|Nâziât|Abese|Tekvîr|İnfitâr|Mutaffifîn|İnşikâk|Bürûc|Târık|A‘lâ|Gâşiye|Fecr|Beled|Şems|Leyl|Duhâ|İnşirâh|Tîn|Alak|Kadir|Beyyine|Zilzâl|Âdiyât|Kâria|Tekâsür|Asr|Hümeze|Fîl|Kureyş|Mâûn|Kevser|Kâfirûn|Nasr|Tebbet|İhlâs|Felak|Nâs".split('|');
var AR="الفاتحة|البقرة|آل عمران|النساء|المائدة|الأنعام|الأعراف|الأنفال|التوبة|يونس|هود|يوسف|الرعد|إبراهيم|الحجر|النحل|الإسراء|الكهف|مريم|طه|الأنبياء|الحج|المؤمنون|النور|الفرقان|الشعراء|النمل|القصص|العنكبوت|الروم|لقمان|السجدة|الأحزاب|سبأ|فاطر|يس|الصافات|ص|الزمر|غافر|فصلت|الشورى|الزخرف|الدخان|الجاثية|الأحقاف|محمد|الفتح|الحجرات|ق|الذاريات|الطور|النجم|القمر|الرحمن|الواقعة|الحديد|المجادلة|الحشر|الممتحنة|الصف|الجمعة|المنافقون|التغابن|الطلاق|التحريم|الملك|القلم|الحاقة|المعارج|نوح|الجن|المزمل|المدثر|القيامة|الإنسان|المرسلات|النبأ|النازعات|عبس|التكوير|الانفطار|المطففين|الانشقاق|البروج|الطارق|الأعلى|الغاشية|الفجر|البلد|الشمس|الليل|الضحى|الشرح|التين|العلق|القدر|البينة|الزلزلة|العاديات|القارعة|التكاثر|العصر|الهمزة|الفيل|قريش|الماعون|الكوثر|الكافرون|النصر|المسد|الإخلاص|الفلق|الناس".split('|');
var GR=[['hep','Hepsi'],['fav','Favorilerim'],['tr','Türk hafızlar'],['hrm','Mekke ve Medine'],['msr','Mısır'],['mshr','Meşhur kârîler'],['ogr','Öğretici'],['krt','Diğer kıraatler']];
var K={};KARILER.forEach(function(k){k.sn=k.s.split(' ').map(function(x){return parseInt(x,36)});K[k.id]=k});
function ara(a,b){var L=[];for(;a<=b;a++)L.push(a);return L}
var LISTE=[['Yatmadan önce',[32,67,112,113,114]],['Cuma günü',[18,62]],['Yâsîn · Mülk · Nebe’',[36,67,78]],['Namaz sûreleri',ara(105,114)],['Amme cüzü',ara(78,114)]];

var S={k:'afasy',fk:[],fs:[],hat:{},hiz:1};try{var o=JSON.parse(localStorage.getItem('mihrab.dinle')||'null');if(o&&typeof o==='object')for(var x in o)S[x]=o[x]}catch(e){}
if(!K[S.k])S.k='afasy';['fk','fs'].forEach(function(x){if(!Array.isArray(S[x]))S[x]=[]});if(S.cl&&(typeof S.cl!=='object'||!AD[S.cl.s-1]||!S.cl.y||typeof S.cl.y!=='object'))S.cl=null;['hat','tk'].forEach(function(x){if(!S[x]||typeof S[x]!=='object')S[x]={}});if(S.son&&(!K[S.son.k]||!K[S.son.k].sn[S.son.n-1]))S.son=null;
function kaydet(){try{localStorage.setItem('mihrab.dinle',JSON.stringify(S))}catch(e){}}

var $=function(s,k){return(k||document).querySelector(s)},$$=function(s,k){return[].slice.call((k||document).querySelectorAll(s))};
function esc(s){return String(s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function duz(s){return s.toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f‘’'ʻ\-]/g,'').replace(/ı/g,'i')}
function p2(n){return(n<10?'0':'')+n}
function saat(t){t=Math.max(0,Math.floor(t||0));var h=Math.floor(t/3600);return(h?h+':'+p2(Math.floor(t%3600/60)):Math.floor(t/60))+':'+p2(t%60)}
function sure(t){var d=Math.round(t/60),h=Math.floor(d/60);return t<60?t+' sn':h?h+' sa'+(d%60?' '+d%60+' dk':''):d+' dk'}
function sv(p,c){return'<svg class="i'+(c?' '+c:'')+'" viewBox="0 0 24 24" aria-hidden="true">'+p+'</svg>'}
var IK={oy:sv('<path d="M8 5v14l11-7z"/>','d'),dur:sv('<path d="M7 5h3.6v14H7zM13.4 5H17v14h-3.6z"/>','d'),ileri:sv('<path d="M6 5l9 7-9 7zM16.5 5H19v14h-2.5z"/>','d'),geri:sv('<path d="M18 5l-9 7 9 7zM5 5h2.5v14H5z"/>','d'),
 g15:sv('<path d="M5 12a7 7 0 1 0 2.2-5.1M7.5 3.5v3.7h3.7"/>'),i15:sv('<path d="M19 12a7 7 0 1 1-2.2-5.1M16.5 3.5v3.7h-3.7"/>'),kalp:sv('<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.2 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/>'),
 kulak:sv('<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3.5" y="14" width="4" height="6" rx="1.6"/><rect x="16.5" y="14" width="4" height="6" rx="1.6"/>'),asagi:sv('<path d="M6 9l6 6 6-6"/>'),x:sv('<path d="M6 6l12 12M18 6 6 18"/>'),
 ay:sv('<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4 8.5 8.5 0 1 0 20 14.5z"/>'),tek:sv('<path d="M4 11V9.5A3.5 3.5 0 0 1 7.500 6H19M16 3l3 3-3 3M20 13v1.500a3.500 3.500 0 0 1-3.500 3.500H5M8 21l-3-3 3-3"/>'),hiz:sv('<path d="M4.500 17a8.500 8.500 0 1 1 15 0M12 13.500l3.500-4.500"/>'),ez:sv('<path d="M12 4a8 8 0 1 0 8 8M12 8v4l3 2M15 4.500h5M17.500 2v5"/>'),mus:sv('<rect x="5" y="3.5" width="14" height="17" rx="2"/><path d="M8.500 8h7M8.500 11.500h7M8.500 15h7"/>'),tam:sv('<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>'),kitap:sv('<path d="M12 6.500C10 5 7 4.600 4 5v13c3-.4 6 0 8 1.500 2-1.500 5-1.900 8-1.500V5c-3-.4-6 0-8 1.500zM12 6.500v13"/>')};
function harf(ad){var p=ad.replace(/\(.*|—.*/,'').replace(/(^|\s)(el|es|eş|et|ed|er|ez|en)-/g,'$1').trim().split(/\s+/);return(p[0][0]+(p.length>1?p[p.length-1][0]:'')).toLocaleUpperCase('tr')}
function rz(k,c){return'<span class="rz'+(k.r?' rs':'')+(c||'')+'" aria-hidden="true">'+(k.r?'<img src="img/kari/'+k.r+'.webp" alt="" loading="lazy" width="84" height="100">':harf(k.ad))+'</span>'}
function grup(g){for(var i=0;i<GR.length;i++)if(GR[i][0]===g)return GR[i][1];return''}
function parca(k,n){return k.c?n+'. cüz':AD[n-1]+' Sûresi'}
function adres(k,n){var f=k.f?k.f[n-1]:k.d===2?p2(n):('00'+n).slice(-3);return'https://archive.org/download/'+encodeURIComponent(k.k)+'/'+f.split('/').map(encodeURIComponent).join('/')+'.mp3'}
var bT=0;function bilgi(t){var e=$('.o-b');if(!e){e=document.createElement('div');e.className='o-b';e.setAttribute('role','status');document.body.appendChild(e)}e.textContent=t;clearTimeout(bT);bT=setTimeout(function(){e.remove()},3600)}

/* ——— Telefonun geri tuşu: açık pencereleri sırayla kapatır ——— */
var kat=[];function katAc(f){kat.push(f);try{history.pushState({kd:kat.length},'')}catch(e){}}
addEventListener('popstate',function(){var f=kat.pop();if(f)f()});
function katKapa(){if(kat.length)history.back()}

/* ——— Ses ——— */
var A=new Audio(),cal=null,tekrar=false,uyku=0,uykuSon=false,denendi=false,yazT=0;A.preload='metadata';
/* Beklemeyi azaltır: çalınacak sesin adresi ve ilk parçası önceden istenir (veri tasarrufu açıksa yapılmaz) */
var W=new Audio(),Wu='';W.muted=true;W.addEventListener('error',function(){});
function isit(k,n,tam){var u=adres(k,n);if(u===Wu||cal&&cal.k===k&&cal.n===n||navigator.connection&&navigator.connection.saveData)return;Wu=u;W.preload=tam?'auto':'metadata';W.src=u}
/* metin, meal ve takip verisi çalarken arkada hazırlanır; “Metin” beklemeden açılır */
function hazirla(){var c=cal;if(c&&!c.k.c)setTimeout(function(){if(cal===c&&!Mt){metin(c.n).catch(function(){});zamanlar(c.k,c.n).catch(function(){});if(S.mt!==0)sayfalar().then(function(J){var p=PY[c.n+':1'];return S.ms==='nk'?nkVeri(J[p-1]):msFont(S.ms,p)}).catch(function(){})}},900)}
/* cal: {k,n,L:sıra,i:sıradaki yer,l:liste adı,hat:hatim mi} */
function basla(k,n,o){o=o||{};var L=o.L||ara(1,k.sn.length),i=L.indexOf(n);if(i<0){L=[n];i=0}
 if(o.t==null)o.t=0;ornekDur();cal={k:k,n:n,L:L,i:i,l:o.l||'',hat:!!o.hat,t0:o.t};denendi=false;yukle(o.t,o.dur!==true)}
function yukle(t,oyna){var c=cal,u=adres(c.k,c.n);c.t0=t;A.src=u;A.playbackRate=S.hiz;A.defaultPlaybackRate=S.hiz;
 if(t>0)A.addEventListener('loadedmetadata',function(){if(cal===c&&A.src===u)try{A.currentTime=t}catch(e){}c.t0=0},{once:true});
 if(oyna){var p=A.play();if(p&&p.catch)p.catch(function(){goster()})}
 yaz();goster();ortam();icerik();hazirla();if(Mt)metinYukle();else if(Ms)msYukle()}
function gec(y){if(!cal)return;var i=cal.i+y;if(i<0||i>=cal.L.length)return false;cal.i=i;cal.n=cal.L[i];denendi=false;yukle(0,true);return true}
function atla(s){if(!cal)return;var d=A.duration||cal.k.sn[cal.n-1];A.currentTime=Math.max(0,Math.min(d-1,(A.currentTime||0)+s));zaman()}
function oyDur(){if(!cal)return;ornekDur();if(A.paused){var p=A.play();if(p&&p.catch)p.catch(function(){})}else A.pause()}
function kapat(){if(!cal)return;yaz();cal=null;A.pause();A.removeAttribute('src');A.load();uyku=0;uykuSon=false;ortam();goster();icerik()}
function yaz(){if(!cal)return;var t=Math.floor(cal.t0||A.currentTime||0);S.son={k:cal.k.id,n:cal.n,t:t,l:cal.l,L:cal.l&&!cal.hat?cal.L:undefined,hat:cal.hat?1:undefined};
 if(cal.hat)S.hat[cal.k.c?'c':'s']={n:cal.n,t:t};kaydet()}
A.addEventListener('play',goster);A.addEventListener('pause',function(){yaz();goster()});
['waiting','playing','canplay','pause','error'].forEach(function(o){A.addEventListener(o,function(){document.body.classList.toggle('yuk',o==='waiting')})});
A.addEventListener('timeupdate',function(){zaman();if(Mt)takip();else if(Ms)msTakip();if(cal&&!tekrar&&!uykuSon&&cal.i<cal.L.length-1&&A.duration-A.currentTime<40)isit(cal.k,cal.L[cal.i+1],1);if(Date.now()-yazT>5000){yazT=Date.now();yaz()}if(uyku&&Date.now()>=uyku){uyku=0;A.pause();goster();bilgi('Uyku zamanlayıcısı sesi durdurdu.')}});
A.addEventListener('ended',function(){if(!cal)return;if(tekrar){A.currentTime=0;A.play();return}
 var son=cal.i===cal.L.length-1;if(son&&cal.hat){delete S.hat[cal.k.c?'c':'s'];S.son=null;cal.hat=false;kaydet();bilgi('Hatim tamamlandı. Allah kabul etsin.')}
 if(uykuSon){uykuSon=false;if(!son){cal.i++;cal.n=cal.L[cal.i];denendi=false;yukle(0,false)}goster();return}
 if(!son)gec(1);else goster()});
/* Ses gelmezse bir kez kendiliğinden yeniden dener */
A.addEventListener('error',function(){if(!cal||!A.getAttribute('src'))return;if(!denendi&&navigator.onLine!==false){denendi=true;var c=cal,t=c.t0||A.currentTime||0;setTimeout(function(){if(cal===c)yukle(t,true)},1200);return}
 goster();bilgi(navigator.onLine===false?'İnternet yok. Bağlantı gelince yeniden dene.':'Bu kayıt şu an açılamadı. Biraz sonra dene ya da başka kârî seç.')});
function ortam(){if(!('mediaSession' in navigator))return;var M=navigator.mediaSession;try{M.metadata=ez?new MediaMetadata({title:AD[ez.q.s-1]+' '+ez.n+'. âyet',artist:K[ez.q.k].ad,album:'el-Mihrâb · Ezber',artwork:[{src:'icon-512.png',sizes:'512x512',type:'image/png'}]}):cs?new MediaMetadata({title:AD[cs.s-1]+' '+cs.a+'. âyet',artist:cs.k.ad,album:'el-Mihrâb · Çalış',artwork:[{src:'icon-512.png',sizes:'512x512',type:'image/png'}]}):cal?new MediaMetadata({title:parca(cal.k,cal.n),artist:cal.k.ad,album:'el-Mihrâb · Kur’an Dinle',artwork:[{src:'icon-192.png',sizes:'192x192',type:'image/png'},{src:'icon-512.png',sizes:'512x512',type:'image/png'}]}):null}catch(e){}}
if('mediaSession' in navigator)[['play',function(){ez?ezDur(0):cs?csOyna():A.play()}],['pause',function(){ez?ezDur(1):cs?cs.au.pause():A.pause()}],['previoustrack',function(){ez?ezGit(-1):cs?csGit(cs.a-1):onceki()}],['nexttrack',function(){ez?ezGit(1):cs?csGit(cs.a+1):gec(1)}],['seekbackward',function(){if(!ez&&!cs)atla(-15)}],['seekforward',function(){if(!ez&&!cs)atla(15)}],['seekto',function(e){if(!ez&&!cs&&e.seekTime!=null)A.currentTime=e.seekTime}]].forEach(function(x){try{navigator.mediaSession.setActionHandler(x[0],x[1])}catch(e){}});
function onceki(){if(!cal)return;if(A.currentTime>5||cal.i===0){A.currentTime=0;zaman()}else gec(-1)}
/* Sayfadan çıkılırken çalıyorsa ses öbür bölümde sürer (kalkan.js 13, ses-devam.js); dönünce buradan devam eder */
var caliyor=window.mihrabSes?mihrabSes.izle(A):function(){return false};
addEventListener('pagehide',function(){yaz();if(cal&&caliyor()){var c=cal;mihrabSes.birak({tur:'dinle',k:c.k.id,L:c.L,l:c.l,hat:c.hat?1:0,i:c.i,t:c.t0||A.currentTime||0,u:c.L.map(function(n){return adres(c.k,n)}),b:c.L.map(function(n){return parca(c.k,n)}),alt:c.k.ad,hiz:S.hiz,tek:tekrar?1:0,uyku:uyku||0,uykuSon:uykuSon?1:0,don:'/dinle.html'})}if(!A.paused)A.pause()});
document.addEventListener('visibilitychange',function(){if(document.hidden)yaz()});

/* Kârîyi kısaca dinleme: Fâtiha'dan (cüz okuyanda ilk cüzden) 20 saniye */
var D=new Audio(),orn='',ornT=0;D.preload='none';
function ornek(id){var a=orn;ornekDur();if(a===id)return;if(!A.paused)A.pause();orn=id;D.src=adres(K[id],1);var p=D.play();if(p&&p.catch)p.catch(function(){if(orn===id){ornekDur();bilgi('Bu kayıt şu an açılamadı.')}});ornT=setTimeout(ornekDur,25000);ornGor()}
function ornekDur(){clearTimeout(ornT);if(!orn)return;orn='';D.pause();ornGor()}
function ornGor(){$$('.dn').forEach(function(b){var on=b.dataset.d===orn;b.classList.toggle('on',on);b.innerHTML=on?IK.dur:IK.kulak;b.setAttribute('aria-pressed',on)})}
D.addEventListener('ended',ornekDur);

/* ——— Sayfa ——— */
var sek='sure',grp='hep',aS='',aK='';
function sec(){return K[S.k]}
function ust(){var k=sec();$('#kim').innerHTML=rz(k)+'<span><b>'+esc(k.ad)+'</b><small>'+grup(k.g)+(k.c?' · cüz cüz':'')+'</small></span><em>Değiştir</em>';
 var d=$('#dev'),s=S.son;d.hidden=!s||!!cal;if(s&&!cal)d.innerHTML='<span><small>Kaldığın yerden devam et</small><b>'+parca(K[s.k],s.n)+'</b><small>'+esc(K[s.k].ad)+(s.t>5?' · '+saat(s.t):'')+'</small></span><i>'+IK.oy+'</i>';
 $$('#sek button').forEach(function(b){var on=b.dataset.s===sek;b.classList.toggle('on',on);b.setAttribute('aria-selected',on);if(b.dataset.s==='sure')b.textContent=k.c?'Cüzler':'Sûreler'})}
function sureSatir(k,n){var on=cal&&cal.k===k&&cal.n===n;return'<div class="k-r'+(on?' on':'')+'"><button type="button" class="a" data-n="'+n+'"><span class="no">'+n+'</span><span class="ad"><b>'+(k.c?n+'. cüz':AD[n-1])+'</b><small>'+sure(k.sn[n-1])+'</small></span>'+(k.c?'':'<span class="ar" lang="ar" dir="rtl">'+AR[n-1]+'</span>')+'</button>'+
  (k.c?'':'<button type="button" class="f'+(S.fs.indexOf(n)>=0?' on':'')+'" data-f="'+n+'" aria-label="'+AD[n-1]+' sûresini favorilere ekle ya da çıkar">'+IK.kalp+'</button>')+'</div>'}
function kariSatir(k){return'<div class="k-r'+(k.id===S.k?' on':'')+'"><button type="button" class="a" data-k="'+k.id+'">'+rz(k)+'<span class="ad"><b>'+esc(k.ad)+'</b><small>'+(k.c?'Cüz cüz · ':'')+'Hatmi '+Math.round(topla(k,ara(1,k.sn.length))/3600)+' saat'+'</small></span></button><button type="button" class="f dn" data-d="'+k.id+'" aria-label="'+esc(k.ad)+': kısaca dinle">'+IK.kulak+'</button><button type="button" class="f'+(S.fk.indexOf(k.id)>=0?' on':'')+'" data-fk="'+k.id+'" aria-label="'+esc(k.ad)+': favorilere ekle ya da çıkar">'+IK.kalp+'</button></div>'}
function sureListe(){var k=sec(),q=duz(aS.trim()),L=ara(1,k.sn.length).filter(function(n){return!q||String(n)===q||!k.c&&(duz(AD[n-1]).indexOf(q)>=0||AR[n-1].indexOf(aS.trim())>=0)});
 return L.length?'<div class="k-l">'+L.map(function(n){return sureSatir(k,n)}).join('')+'</div>':'<p class="k-bos">Bu adla sûre bulunamadı.</p>'}
function kariListe(){var q=duz(aK.trim()),L=KARILER.filter(function(k){return(grp==='hep'||grp==='fav'&&S.fk.indexOf(k.id)>=0||k.g===grp)&&(!q||duz(k.ad).indexOf(q)>=0)});
 if(!L.length)return'<p class="k-bos">'+(grp==='fav'&&!q?'Kalbe dokunduğun kârîler burada toplanır.':'Bu adla kârî bulunamadı.')+'</p>';
 if(grp!=='hep'||q)return'<div class="k-l">'+L.map(kariSatir).join('')+'</div>';
 return GR.slice(2).map(function(g){return'<h2 class="k-bas">'+g[1]+'</h2><div class="k-l">'+L.filter(function(k){return k.g===g[0]}).map(kariSatir).join('')+'</div>'}).join('')}
function resimler(){return'<details class="k-kay"><summary>Resimlerin kaynağı</summary><p>Resimler Wikimedia Commons’tan alındı, kırpılıp küçültüldü.</p><ul>'+Object.keys(RESIM).map(function(i){var x=RESIM[i];return'<li><a href="https://commons.wikimedia.org/wiki/File:'+encodeURIComponent(x[0])+'" target="_blank" rel="noopener">'+esc(K[i].ad.replace(/ \(.*/,''))+'</a>: '+esc(x[1])+', '+(x[3]?'<a href="'+x[3]+'" target="_blank" rel="noopener">'+esc(x[2])+'</a>':esc(x[2]))+'</li>'}).join('')+'</ul></details>'}
/* ——— Ayarlar: Kur'an hattı, yazı boyutu, yazım (Metin, Ezber ve Çalış'taki âyetlerde geçerli) ———
   HAT: [kimlik, ad, açıklama, CSS yazı tipi, Google Fonts adı, boy çarpanı]. Kayıt: hat2, boy, yz. İlk açılışta Kur'ân-ı Kerîm bölümünün ayarı (beyan2.set) alınır. */
var HAT=[['amiriq','Klasik mushaf nesihi','Amiri Quran','"Amiri Quran"','',1],['medine','Medine Mushafı','Kral Fehd Mushaf Kurumu','"KFGQPC Hafs 18"','',1.04],['sch','İri harekeli','Scheherazade','"Scheherazade New"','Scheherazade+New',1.08],['noto','Sade nesih','Noto Naskh','"Noto Naskh Arabic"','Noto+Naskh+Arabic',.94],['amiri','Bulak nesihi','Amiri','Amiri','',1],['harm','Kalın çizgili','Harmattan','Harmattan','Harmattan',1.12],['lateef','İnce ve sık','Lateef','Lateef','Lateef',1.3]];
var BOY=[22,46],medOk=0,medP=null,hatK={};
function hat(id){return HAT.filter(function(h){return h[0]===id})[0]||HAT[0]}
(function(){var m={};try{m=JSON.parse(localStorage.getItem('beyan2.set')||'{}')||{}}catch(e){}
 if(!S.hat2)S.hat2=({"'KFGQPC Hafs'":'medine',"'Scheherazade New'":'sch',"'Noto Naskh Arabic'":'noto',"'Amiri'":'amiri'})[m.font]||'amiriq';
 if(S.yz!=='simple'&&S.yz!=='uthmani')S.yz=m.script==='simple'?'simple':'uthmani';S.boy=Math.min(BOY[1],Math.max(BOY[0],+S.boy||27))})();
function hatIndir(h){if(h[0]==='medine'){if(!medP)medP=new FontFace('KFGQPC Hafs 18','url(https://verses.quran.com/fonts/quran/hafs/uthmanic_hafs/UthmanicHafs1Ver18.woff2)').load().then(function(f){document.fonts.add(f);medOk=1;return 1},function(){medP=null;return 0});return medP}
 if(h[4]&&!hatK[h[0]]){hatK[h[0]]=1;var l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family='+h[4]+'&display=swap';l.onerror=function(){hatK[h[0]]=0};document.head.appendChild(l)}
 return Promise.resolve(1)}
/* Metnimizde tenvin + küçük mim, birleşik (idgam/ihfâ) tenvini ya da iklâbı bildirir. Yazı tipleri bunu Unicode'daki açık tenvinle bekler; harf ve hareke değişmez.
   Medine hattı sükûn, küçük yuvarlak ve açık tenvin için kendi işaretlerini kullanır; yazı tipi inmeden o yazıma geçilmez. */
var TN={'\u064b\u06ed':'\u08f0','\u064c\u06ed':'\u08f1','\u064d\u06e2':'\u08f2','\u064b\u06e2':'\u064e\u06e2','\u064c\u06e2':'\u064f\u06e2','\u064d\u06ed':'\u0650\u06ed'},MD={'\u0652':'\u06e1','\u06df':'\u0652','\u08f0':'\u0657','\u08f1':'\u065e','\u08f2':'\u0656'};
function yaz2(t,md){t=t.replace(/[\u064b-\u064d][\u06e2\u06ed]/g,function(x){return TN[x]||x});return md?t.replace(/[\u0652\u06df\u08f0-\u08f2]/g,function(x){return MD[x]}):t}
function ay(t){return esc(yaz2(t,S.hat2==='medine'&&medOk))}
function hatUygula(){var h=hat(S.hat2),r=document.documentElement.style,md=h[0]==='medine'&&!medOk;r.setProperty('--kf',md?HAT[0][3]:h[3]);r.setProperty('--ko',S.boy/27*(md?1:h[5]))}
function hatSec(id){S.hat2=id;kaydet();hatUygula();return hatIndir(hat(id)).then(function(o){if(S.hat2!==id)return 1;hatUygula();
 if(Mt&&cal)metinYukle();if(cs)csCiz();if(ez){$('.e-me',ez.w).dataset.h='';ezCiz()}if(sek==='ayar'){ayarHat();ayarOrn()}return o})}
var ORN='أَلَمْ يَجِدْكَ يَتِيمًۭا فَـَٔاوَىٰ';
function ayarOrn(){var e=$('#ic .h-o');if(e)e.innerHTML=ay(ORN)}
function ayarMs(){var e=$('#ic .h-m');if(!e)return;e.innerHTML=[['nk','Namaz ve Kur’an’daki mushaf','Oradaki hat ve yazımla'],['v2','Medine Mushafı','Sade, basılı sayfa'],['v4','Tecvidli mushaf','Kaideler renkli']].map(function(m){var on=S.ms===m[0];return'<button type="button" role="radio" aria-checked="'+on+'" data-ms="'+m[0]+'"'+(on?' class="on"':'')+'><span><b>'+m[1]+'</b><small>'+m[2]+'</small></span><span class="o" lang="ar" dir="rtl" data-o="'+m[0]+'"></span></button>'}).join('');var na=nkAyar();hatIndir(na.h).then(function(){var o=$('#ic [data-o="nk"]');if(o){o.style.fontFamily=na.h[3]+",'Amiri Quran',serif";o.style.fontSize='20px';o.innerHTML=lafz('قُلْ هُوَ اللَّهُ أَحَدٌ')}});
 ['v2','v4'].forEach(function(v){msFont(v,604).then(function(id){var o=$('#ic [data-o="'+v+'"]');if(o){o.style.fontFamily="'"+id+"'";o.style.fontSize='25px';o.textContent='\ufc41\ufc42\ufc43\ufc44\ufc45'}},function(){})})}
function ayarHat(){var e=$('#ic .h-h');if(!e)return;e.innerHTML=HAT.map(function(h){var on=h[0]===S.hat2,y=h[0]==='medine'&&!medOk;return'<button type="button" role="radio" aria-checked="'+on+'" data-hat="'+h[0]+'"'+(on?' class="on"':'')+'><span><b>'+h[1]+'</b><small>'+h[2]+'</small></span>'+(y?'':'<span class="o" lang="ar" dir="rtl" style="font-family:'+esc(h[3])+',\'Amiri Quran\',serif;font-size:'+Math.round(23*h[5])+'px">'+esc(yaz2(ORN.split(' ').slice(1,3).join(' '),h[0]==='medine'))+'</span>')+'</button>'}).join('')}
function ayarlar(){$('#ic').innerHTML='<h2 class="k-bas">Mushaf</h2><div class="h-l h-m" role="radiogroup" aria-label="Mushaf"></div><p class="k-not">Dinlerken okunan sayfa ekranda durur; sayfaya dokununca tam ekran olur.</p>'+
 '<h2 class="k-bas">Meal</h2><label class="e-b"><select class="h-ml" aria-label="Meal">'+MEAL.map(function(m){return'<option value="'+m[0]+'"'+(m===meal()?' selected':'')+'>'+m[2]+': '+esc(m[1])+'</option>'}).join('')+'</select></label>'+
 '<h2 class="k-bas">Yazı hattı</h2><div class="h-l h-h" role="radiogroup" aria-label="Yazı hattı"></div><h2 class="k-bas">Yazı boyutu</h2><div class="h-b"><p class="h-o" lang="ar" dir="rtl"></p><input type="range" min="'+BOY[0]+'" max="'+BOY[1]+'" value="'+S.boy+'" aria-label="Âyet yazısının boyutu"></div><h2 class="k-bas">Yazım</h2>'+
 '<div class="e-s h-y">'+[['uthmani','Mushaf yazımı'],['simple','Kolay okunur']].map(function(x){return'<button type="button" data-yz="'+x[0]+'" aria-pressed="'+(S.yz===x[0])+'"'+(S.yz===x[0]?' class="on"':'')+'>'+x[1]+'</button>'}).join('')+'</div><p class="k-not">Hat ve boyut Meal, Ezber ve Çalış’taki âyetlerde, yazım Meal ve Ezber’de geçerlidir. Mushaf sayfasının kendi hattı vardır.</p>';
 ayarMs();$('.h-ml').onchange=function(){mealSec(this.value)};ayarHat();ayarOrn();HAT.forEach(function(h){hatIndir(h).then(function(){if(h[0]==='medine'&&sek==='ayar'){hatUygula();ayarHat();ayarOrn()}})});
 $('.h-b input').oninput=function(){S.boy=+this.value;hatUygula();kaydet()}}
/* ——— Meal seçimi (S.ml): Mealli sayfa, Ezber ve Çalış'ın Meal sekmesi ——— */
var MEAL=[['tr.yazir','Elmalılı M. Hamdi Yazır','Türkçe'],['tr.ates','Süleyman Ateş','Türkçe'],['tr.yildirim','Suat Yıldırım','Türkçe'],['tr.bulac','Ali Bulaç','Türkçe'],['en.sahih','Saheeh International','İngilizce'],['en.pickthall','Pickthall','İngilizce'],['en.yusufali','Abdullah Yusuf Ali','İngilizce']];
function meal(){return MEAL.filter(function(m){return m[0]===S.ml})[0]||MEAL[0]}
function mealSec(id){S.ml=id;kaydet();if(Mt&&cal)metinYukle();if(cs)csYukle()}
function mealPencere(){pencere('Meal',MEAL.map(function(m){return[m[2]+': '+esc(m[1]),function(){mealSec(m[0])},m===meal()]}),1)}
/* ——— Mushaf: Medine Mushafı'nın basılı sayfası, tam ekran (S.ms: v2 sade, v4 renkli tecvidli) ———
   data/dinle/sayfa.json: sayfa başına [[sûre, ilk âyet, âyetlerin işaret sayıları…]…], satırlardaki işaret sayıları, [[satır, sûre (başlık) ya da −sûre (besmele)]…].
   İşaretler sayfanın kendi yazı tipinde U+FC41'den başlayarak sırayla dizilidir (Kral Fehd Kurumu; verses.quran.com'dan iner). */
var Ms=null,PY=null,MF={},MSR=window.CSS&&CSS.supports&&CSS.supports('font-tech(color-COLRv1)')?'v4/colrv1':'v4/ot-svg/light';/* nk: Namaz ve Kur'an bölümünün mushafı (site metni, oradaki hat ve yazım ayarı); ilk açılan budur */
if(!S.mn){S.mn=1;S.ms='nk'}if(S.ms!=='v4'&&S.ms!=='v2')S.ms='nk';
var BSM='بِسْمِ ٱللَّهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ';
function sayfalar(){return veri('data/dinle/sayfa.json').then(function(J){if(!PY){PY={};J.forEach(function(p,i){p[0].forEach(function(g){for(var x=2;x<g.length;x++)PY[g[0]+':'+(g[1]+x-2)]=i+1})})}return J})}
function msFont(v,p){var id='ms-'+v+'-'+p;if(!MF[id]){var f=new FontFace(id,'url(https://verses.quran.com/fonts/quran/hafs/'+(v==='v4'?MSR:'v2')+'/woff2/p'+p+'.woff2)');MF[id]={f:f,p:p,y:f.load().then(function(){document.fonts.add(f);return id},function(e){delete MF[id];throw e})}}return MF[id].y}
function msSil(p){Object.keys(MF).forEach(function(id){var m=MF[id];if(Math.abs(m.p-p)>3&&m.p!==604){delete MF[id];m.y.then(function(){document.fonts.delete(m.f)},function(){})}})}
function msAc(){if(!cal||cal.k.c||buyuk())return;var w=document.createElement('div');Ms={w:w,p:0,no:0,a:-9,el:0,ac:0,t:0};w.className='o-t m-s';w.setAttribute('role','dialog');w.setAttribute('aria-label','Mushaf');
 w.innerHTML='<div class="m-ub"><div class="o-u"><button type="button" data-in aria-label="Geri">'+IK.asagi+'</button><span></span><button type="button" class="m-tv" data-tv aria-pressed="false">Tecvid</button></div><div class="m-sg"><button type="button" data-sg="1">‹ Sonraki sayfa</button><button type="button" data-sg="-1">Önceki sayfa ›</button></div></div><div class="m-sy"><p class="k-bos">Yükleniyor…</p></div><button type="button" class="m-dn" data-dn hidden>Okunan âyete dön</button>';
 document.body.appendChild(w);metinAcik=true;uyanik(1);C.classList.add('ust');msCubuk(1);Ms.t=setTimeout(function(){if(Ms)msCubuk(0)},3500);
 w.onclick=function(e){var b=e.target.closest('button');if(!b){clearTimeout(Ms.t);msCubuk(!Ms.ac);return}var x=b.dataset;clearTimeout(Ms.t);if(x.in!=null)katKapa();else if(x.tv!=null){if(S.ms==='v4')S.ms=S.mo||'nk';else{S.mo=S.ms;S.ms='v4'}kaydet();msGit(Ms.p)}else if(x.sg)msCevir(+x.sg);else if(x.dn!=null){Ms.el=0;Ms.a=-9;msTakip()}else if(x.yn!=null)msGit(Ms.p)};
 msKay(w);
 document.addEventListener('keydown',msTus);
 katAc(function(){clearTimeout(Ms.t);w.remove();Ms=null;Zv=null;metinAcik=false;document.removeEventListener('keydown',msTus);uyanik(0);if(C){C.classList.remove('ust');C.hidden=!!Tm}gomDon()});msYukle()}
/* oynatıcının içindeki sayfa (Go): kemerin yerinde durur, okunanı izler; "Metin" düğmesi açıp kapatır (S.mt), dokununca tam ekran olur */
var Go=null;
function buyuk(){return!!(Mt||ez||cs||Ms&&Ms!==Go)}
function gomKur(){var v=!!(Tm&&cal&&!cal.k.c&&S.mt!==0);if(Tm){Tm.classList.toggle('gm',v);$('[data-takip]',Tm).classList.toggle('on',v);$('[data-takip]',Tm).setAttribute('aria-pressed',v)}
 if(v&&!Go){var w=document.createElement('div');w.className='o-g';w.innerHTML='<div class="o-gs"><div class="m-sy"><p class="k-bos">Yükleniyor…</p></div></div><button type="button" class="m-dn" data-dn hidden>Okunan âyete dön</button>';$('.o-ad',Tm).before(w);Go={w:w,g:1,p:0,no:0,a:-9,el:0,dk:0};msKay(w);
  w.onclick=function(e){var b=e.target.closest('button');if(b&&b.dataset.dn!=null){Ms.el=0;Ms.a=-9;msTakip()}else if(b&&b.dataset.yn!=null)msGit(Ms.p||PY&&PY[cal.n+':1']||1);else msAc()};
  if(!Ms){Ms=Go;if(!Mt)msYukle()}}
 else if(!v&&Go){if(Ms===Go){Ms=null;if(!Mt)Zv=null}Go.w.remove();Go=null}}
function gomDon(){if(Go){Ms=Go;msYukle()}}
function msKay(w){var x0=0,y0=0,cok=0;w.addEventListener('touchstart',function(e){cok=e.touches.length>1;x0=e.touches[0].clientX;y0=e.touches[0].clientY},{passive:true});
 w.addEventListener('touchend',function(e){if(cok||!Ms||!e.changedTouches[0])return;var dx=e.changedTouches[0].clientX-x0,dy=e.changedTouches[0].clientY-y0;if(Math.abs(dy)>12)Ms.dk=Date.now();if(Math.abs(dx)>55&&Math.abs(dx)>2*Math.abs(dy))msCevir(dx>0?1:-1)},{passive:true})}
addEventListener('resize',function(){msSigdir()});
/* yazı tipi sonradan inerse sayfa yeniden sığdırılır */
if(document.fonts&&document.fonts.addEventListener)document.fonts.addEventListener('loadingdone',function(){msSigdir()});
function msTus(e){if(!Ms||$('.o-p'))return;if(e.key==='ArrowLeft'||e.key==='PageDown')msCevir(1);else if(e.key==='ArrowRight'||e.key==='PageUp')msCevir(-1)}
function msCubuk(v){if(Ms.g)return;Ms.ac=v?1:0;Ms.w.classList.toggle('ac',!!v);if(C)C.hidden=!v}
function msCevir(y){var p=Ms.p+y;if(!Ms.p||p<1||p>604)return;Ms.el=1;msGit(p)}
/* çalan sûre değişince de buraya gelir */
function msYukle(){if(!Ms)return;var k=cal.k,n=cal.n,s=++mNo;Zv=null;Ms.a=-9;Ms.el=0;sayfalar().then(function(){return zamanlar(k,n).catch(function(){return null})}).then(function(z){if(!Ms||s!==mNo)return;Zv=z;if(z)msTakip();else msGit(PY[n+':1'])},function(){if(Ms&&s===mNo)msHata()})}
function msTakip(){if(!Ms||!Zv||!PY||!cal)return;var t=(cal.t0||A.currentTime||0)+.15,b=Zv.b,i=-1;while(i+1<b.length&&b[i+1]<=t)i++;if(i===Ms.a){msSatir(t,i);return}Ms.a=i;Ms.sn=-1;var p=PY[cal.n+':'+(Math.max(i,0)+1)];if(!p)return;if(p===Ms.p)Ms.el=0;if(p!==Ms.p&&!Ms.el)msGit(p);else msBoya()}
/* sayfa ekrana sığmıyorsa okunan satıra kaydırır (uzun âyette, geçen süreye göre) */
function msSatir(t,i){if(!Ms||!Ms.kay||Ms.el||!Zv||Date.now()-(Ms.dk||0)<6000)return;var L=[];$$('.oku',Ms.w).forEach(function(e){[].push.apply(L,[].slice.call(e.getClientRects()).filter(function(r){return r.width>30}))});if(!L.length)return;var a=Zv.b[Math.max(i,0)]||0,b=i+1<Zv.b.length?Zv.b[i+1]:A.duration||a+1,n=i<0?0:Math.min(L.length-1,Math.max(0,Math.floor(L.length*(t-a)/((b-a)||1))));if(n===Ms.sn)return;Ms.sn=n;
 var s=Ms.g?$('.o-gs',Ms.w):Ms.w,y=L[n].top-s.getBoundingClientRect().top+s.scrollTop-s.clientHeight*.3;s.scrollTo({top:Math.max(0,y),behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'})}
function msBoya(){if(!Ms||!cal)return;$$('.oku',Ms.w).forEach(function(e){e.classList.remove('oku')});var i=Ms.a,L=i<-1?[]:i<0&&cal.n!==1&&cal.n!==9?$$('[data-bs="'+cal.n+'"]',Ms.w):$$('[data-y="'+cal.n+':'+(Math.max(i,0)+1)+'"]',Ms.w);L.forEach(function(e){e.classList.add('oku')});$('.m-dn',Ms.w).hidden=!(Ms.el&&i>-9&&PY[cal.n+':'+(Math.max(i,0)+1)]!==Ms.p)}
function msHata(){$('.m-sy',Ms.w).innerHTML='<p class="k-bos">Sayfa inmedi. İnternet bağlantını kontrol et.<br><button type="button" class="c-yn" data-yn>Yeniden dene</button></p>'}
function nkAyar(){var m={};try{m=JSON.parse(localStorage.getItem('beyan2.set')||'{}')||{}}catch(e){}
 return{h:hat({"'KFGQPC Hafs'":'medine',"'Scheherazade New'":'sch',"'Noto Naskh Arabic'":'noto',"'Amiri'":'amiri'}[m.font]||'amiriq'),e:m.script==='simple'?'simple':'uthmani',lh:Math.min(2.6,+m.okLh||2.3)}}
function nkVeri(P){var a=nkAyar();return Promise.all(P[0].map(function(g){return veri('data/q/quran-'+a.e+'/'+g[0]+'.json')}).concat([Promise.race([hatIndir(a.h),new Promise(function(r){setTimeout(r,2500)})])])).then(function(J){return{a:a,J:J}})}
/* Allah lafzı (index.html'deki lafz ile aynı kural) */
function lafz(t){return t.split(' ').map(function(w){var n=w.replace(/[\u064b-\u065f\u0670\u0640\u06d6-\u06ed\u08f0-\u08f2]/g,'').replace(/[ٱأإآ]/g,'ا');return/^[وفا]?[بتل]?(?:ال|ل)لهم?$/.test(n)?'<b class="lf">'+w+'</b>':w}).join(' ')}
function nkYaz(P,v){var h='',md=v.a.h[0]==='medine'&&medOk,yz=function(t){return lafz(esc(yaz2(t,md))).replace(/ (?=[\u06d6-\u06dc](?: |$))/g,'\u00a0')};P[0].forEach(function(g,i){var s=g[0],A=v.J[i].a;
  for(var x=2;x<g.length;x++){var n=g[1]+x-2,t=A[n-1].t;if(n===1){h+='<div class="nb">سُورَةُ '+AR[s-1]+'</div>';if(s!==1&&s!==9){t=t.split(' ').slice(4).join(' ');h+='<div class="bs" data-bs="'+s+'">'+BSM+'</div>'}}
   h+='<i data-y="'+s+':'+n+'">'+yz(t)+' <span class="no">'+String(n).replace(/\d/g,function(c){return'٠١٢٣٤٥٦٧٨٩'[c]})+'</span></i> '}});
 return'<div class="n-c"><div class="n-c2"><div class="m-yz nk" lang="ar" dir="rtl" data-v="nk" style="font-family:'+esc(md||v.a.h[0]!=='medine'?v.a.h[3]:HAT[0][3])+',\'Amiri Quran\',Amiri,serif;line-height:'+v.a.lh+'">'+h+'</div></div></div>'}
/* sayfa her zaman bütün görünür: yazı çerçeveye sığan en büyük boyda durur, satır aralığı sayfayı dibine kadar doldurur. Yalnız yan tutulan telefonda (yazı okunmayacak kadar küçülürse) kayar */
function nkSigdir(y){var c=y.parentNode,sy=$('.m-sy',Ms.w),az=11.5,lo=az,hi=Math.min(64,Math.max(26,Ms.w.clientWidth/11)),m,i,l=Math.min(nkAyar().lh,Ms.g?2.05:2.3);sy.classList.remove('kay');Ms.sn=-1;
 var sig=function(f,a){y.style.fontSize=f+'px';y.style.lineHeight=a;return y.offsetHeight<=c.clientHeight-10};Ms.kay=!sig(az,l);if(Ms.kay){sy.classList.add('kay');sig(Math.max(20,Math.min(30,Ms.w.clientWidth/17)),l);return}
 if(sig(hi,l))lo=hi;else for(i=0;i<9;i++){m=(lo+hi)/2;if(sig(m,l))lo=m;else hi=m}
 var a=l,b=l*1.6;for(i=0;i<8;i++){m=(a+b)/2;if(sig(lo,m))a=m;else b=m}sig(lo,a)}
function msGit(p){if(!Ms||!p)return;Ms.p=p;var s=++Ms.no,v=S.ms,M=Ms,tv=$('.m-tv',Ms.w);if(tv){tv.classList.toggle('on',v==='v4');tv.setAttribute('aria-pressed',v==='v4');
 $('[data-sg="1"]',Ms.w).disabled=p>603;$('[data-sg="-1"]',Ms.w).disabled=p<2}
 sayfalar().then(function(J){return(v==='nk'?nkVeri(J[p-1]):msFont(v,p)).then(function(id){if(Ms!==M||s!==M.no)return;var P=J[p-1],bas={},Y=[],h='',c=0xfc41,q=0,n=0,l=0,ad=AD[P[0][P[0].length-1][0]-1];(P[2]||[]).forEach(function(b){bas[b[0]]=b[1]});
  P[0].forEach(function(g){for(var x=2;x<g.length;x++)Y.push([g[0]+':'+(g[1]+x-2),g[x]])});
  if(v!=='nk')for(var r=1;l<P[1].length||bas[r];r++){if(bas[r]){h+=bas[r]>0?'<div class="b"><b>سورة '+AR[bas[r]-1]+'</b></div>':'<div class="bs" data-bs="'+(-bas[r])+'">'+BSM+'</div>';continue}
   var k=P[1][l++];h+='<div class="l"><span>';while(k){var a=Math.min(k,Y[q][1]-n),t='';for(var x=0;x<a;x++)t+=String.fromCharCode(c++);h+='<i data-y="'+Y[q][0]+'">'+t+'</i>';n+=a;k-=a;if(n===Y[q][1]){q++;n=0}}h+='</span></div>'}
  if(M.g)M.w.classList.toggle('cer',v==='nk');if(tv)$('.o-u span',Ms.w).textContent=ad+' Sûresi · '+p+'. sayfa';$('.m-sy',Ms.w).innerHTML='<div class="m-bs"><span>'+ad+'</span>'+(M.g?'<button type="button" class="m-te" aria-label="Tam ekran">'+IK.tam+'Tam ekran</button>':'')+'<span>'+p+'</span></div>'+(v==='nk'?nkYaz(P,id):'<div class="m-yz" lang="ar" dir="rtl" style="font-family:\''+id+'\'" data-v="'+v+'">'+h+'</div>');
  msSigdir();msBoya();msSil(p);if(!(navigator.connection&&navigator.connection.saveData))[p+1,p-1].forEach(function(x){if(x>0&&x<605)(v==='nk'?nkVeri(J[x-1]):msFont(v,x)).catch(function(){})})})}).catch(function(){if(Ms===M&&s===M.no)msHata()})}
/* yazı boyu: 15 satır ekrana sığar; yan tutulan telefonda enine sığar ve sayfa kayar. Satır enleri baskıdaki gibi eşitlenir */
function msSigdir(){var y=Ms&&$('.m-yz',Ms.w);if(!y||!y.clientWidth)return;if(y.dataset.v==='nk'){nkSigdir(y);return}var W=y.clientWidth,H=Ms.w.clientHeight-$('.m-bs',Ms.w).offsetHeight-parseFloat(getComputedStyle(Ms.w).paddingTop)-parseFloat(getComputedStyle(Ms.w).paddingBottom)-8,em=y.dataset.v==='v4'?16.45:15.75,f=Math.min(W/em,46),r=H/15,or=Ms.g?1.35:1.45,kay=r<f*or;if(kay&&(H>520||Ms.g&&r/or>=f*.72)){f=r/or;kay=false}
 y.style.fontSize=f+'px';y.style.setProperty('--r',(kay?f*1.9:Math.min(r,f*2.7))+'px');$('.m-sy',Ms.w).classList.toggle('kay',kay);Ms.kay=kay;Ms.sn=-1;
 var S0=$$('.l>span',y),T=Math.min(W,f*em),olc=function(){return S0.map(function(e){e.style.transform='';return e.offsetWidth})},E=olc(),m=Math.max.apply(0,E)/T;if(m>1.09){y.style.fontSize=f*1.09/m+'px';E=olc()}
 S0.forEach(function(e,i){var o=T/E[i];if(o<1.25)e.style.transform='scaleX('+o.toFixed(4)+')'})}
function topla(k,L){return L.reduce(function(a,n){return a+k.sn[n-1]},0)}
function listeler(){var k=sec(),c=k.c?'c':'s',h=S.hat[c],N=k.sn.length,T=topla(k,ara(1,N)),y=h?Math.round(100*(topla(k,ara(1,h.n-1))+Math.min(h.t||0,k.sn[h.n-1]))/T):0;
 var sat=function(i,ad,alt,ek){return'<div class="k-r"><button type="button" class="a" data-l="'+i+'"><span class="ad"><b>'+ad+'</b><small>'+alt+'</small>'+(ek||'')+'</span><span class="no">'+IK.oy+'</span></button></div>'};
 var h1='<h2 class="k-bas">Hatim</h2><div class="k-l">'+sat('h',h?'Hatme devam et':'Hatme başla',h?parca(k,h.n)+' · %'+y:'Baştan sona '+sure(T)+'. Nerede kaldığını hatırlar.',h?'<div class="k-hat"><i style="width:'+y+'%"></i></div>':'')+'</div>';
 
 if(k.c)return h1+'<p class="k-not">Bu hafızın kaydı cüz cüz olduğu için sûre listeleri görünmez. Sûre sûre dinlemek için başka bir kârî seç.</p>';
 var fv=S.fs.slice().sort(function(a,b){return a-b});
 return h1+'<h2 class="k-bas">Hazır listeler</h2><div class="k-l">'+(fv.length?sat('f','Favori sûrelerim',fv.length+' sûre · '+sure(topla(k,fv))):'')+LISTE.map(function(l,i){return sat(i,l[0],(l[1].length>5?l[1].length+' sûre: '+AD[l[1][0]-1]+' – '+AD[l[1][l[1].length-1]-1]:l[1].map(function(n){return AD[n-1]}).join(', '))+' · '+sure(topla(k,l[1])))}).join('')+'</div>'+(fv.length?'':'<p class="k-not">Sûrelerin yanındaki kalbe dokunursan kendi listen de burada olur.</p>')}
function icerik(tam){var I=$('#ic');ust();
 if(sek==='liste'){I.innerHTML=listeler();return}
 if(sek==='ayar'){if(I.dataset.s!=='ayar'){I.dataset.s='ayar';ayarlar()}return}
 if(sek==='calis'&&I.dataset.s!=='calis'){I.dataset.s='calis';I.innerHTML='<div class="us"></div><input class="k-ara" type="search" placeholder="Çalışacağın sûreyi ara" aria-label="Çalışacağın sûreyi ara"><div class="lst"></div>';var ca=$('.k-ara',I);ca.value=aS;ca.oninput=function(){aS=ca.value;lst()}}
 if(sek==='calis'){calUst();lst();return}
 if(tam||I.dataset.s!==sek+(sec().c||'')){I.dataset.s=sek+(sec().c||'');
  I.innerHTML=(sek==='kari'?'<input class="k-ara" type="search" placeholder="Kârî ara" aria-label="Kârî ara"><div class="k-gr">'+GR.map(function(g){return'<button type="button" data-g="'+g[0]+'">'+g[1]+'</button>'}).join('')+'</div>':sec().c?'':'<input class="k-ara" type="search" placeholder="Sûre ara" aria-label="Sûre ara">')+'<div class="lst"></div>'+(sek==='kari'?'<p class="k-not">Ses kayıtları archive.org’dan çalınır. Kayıtların hakkı okuyan hafızlara ve yayımlayanlara aittir.</p>'+resimler():'');
  var a=$('.k-ara',I);if(a){a.value=sek==='kari'?aK:aS;a.oninput=function(){if(sek==='kari')aK=a.value;else aS=a.value;lst()}}}
 lst()}
function lst(){var l=$('#ic .lst');if(!l)return;l.innerHTML=sek==='kari'?kariListe():sek==='calis'?calListe():sureListe();$$('.k-gr button').forEach(function(b){b.classList.toggle('on',b.dataset.g===grp)});if(orn)ornGor()}
function sekme(s){sek=s;if(s!=='liste')delete $('#ic').dataset.s;else $('#ic').dataset.s='liste';ornekDur();icerik()}
$('#sek').onclick=function(e){var b=e.target.closest('button');if(b)sekme(b.dataset.s)};
$('#ic').addEventListener('pointerdown',function(e){var b=e.target.closest('[data-n]');if(b)isit(sec(),+b.dataset.n)},{passive:true});
$('#kim').onclick=function(){sekme('kari');$('#sek').scrollIntoView({block:'start'});scrollBy(0,-80)};
$('#dev').onclick=function(){var s=S.son;if(!s)return;S.k=s.k;basla(K[s.k],s.n,{t:s.t,L:s.L,l:s.l,hat:s.hat})};
function cevir(L,x){var i=L.indexOf(x);if(i<0)L.push(x);else L.splice(i,1);kaydet();return i<0}
/* Kârî değişince çalan sûre yeni kârî ile baştan başlar (sûre/cüz türü aynıysa) */
function kariSec(id){var k=K[id];S.k=id;kaydet();if(cal&&cal.k!==k&&!!cal.k.c===!!k.c)basla(k,cal.n,{L:cal.L,l:cal.l,hat:cal.hat,dur:A.paused});else sekme('sure')}
$('#ic').onclick=function(e){var b=e.target.closest('button');if(!b)return;var x=b.dataset,k=sec();
 if(x.hat){hatSec(x.hat).then(function(o){if(!o)bilgi('Bu hat inmedi. İnternet bağlantını kontrol et.')});ayarHat();ayarOrn();return}
 if(x.ms){S.ms=x.ms;kaydet();ayarMs();return}
 if(x.yz){S.yz=x.yz;kaydet();$$('.h-y button').forEach(function(z){z.classList.toggle('on',z===b);z.setAttribute('aria-pressed',z===b)});return}
 if(x.n){var n=+x.n;if(cal&&cal.k===k&&cal.n===n){tamAc();return}basla(k,n);return}
 if(x.f){b.classList.toggle('on',cevir(S.fs,+x.f));return}
 if(x.fk){b.classList.toggle('on',cevir(S.fk,x.fk));if(grp==='fav')lst();return}
 if(x.d){ornek(x.d);return}if(x.g){grp=x.g;lst();return}
 if(x.k){ornekDur();kariSec(x.k);sekme('sure');scrollTo(0,0);bilgi(K[x.k].ad+' seçildi');return}
 if(x.l==='h'){var h=S.hat[k.c?'c':'s']||{n:1,t:0};basla(k,h.n,{t:h.t,l:'Hatim',hat:1});return}
 if(x.l==='e'){ezKur();return}
 if(x.cs){calAc(+x.cs,S.cl&&S.cl.y[x.cs]||1);return}
 if(x.l){var L=x.l==='f'?S.fs.slice().sort(function(a,b){return a-b}):LISTE[+x.l][1];basla(k,L[0],{L:L,l:x.l==='f'?'Favori sûrelerim':LISTE[+x.l][0]})}};

/* ——— Oynatıcı: altta çubuk, dokununca tam ekran ——— */
var C=null,Tm=null,surukle=false,metinAcik=false;
function goster(){if(!cal){if(C){C.remove();C=null}if(Tm)katKapa();ust();return}
 if(!C){C=document.createElement('div');C.className='o-c';C.setAttribute('role','region');C.setAttribute('aria-label','Oynatıcı');C.innerHTML='<i class="z"></i><button type="button" class="y"><b></b><small></small></button><button type="button" class="t p"></button><button type="button" class="t n" aria-label="Sonraki">'+IK.ileri+'</button><button type="button" class="t x" aria-label="Oynatıcıyı kapat">'+IK.x+'</button>';
  document.body.appendChild(C);$('.y',C).onclick=function(){if(metinAcik)katKapa();else tamAc()};$('.p',C).onclick=oyDur;$('.n',C).onclick=function(){gec(1)};$('.x',C).onclick=function(){if(metinAcik)katKapa();else kapat()}}
 $('.y b',C).textContent=parca(cal.k,cal.n);$('.y small',C).textContent=cal.k.ad;
 var i=A.paused?IK.oy:IK.dur,e=A.paused?'Çal':'Durdur';[C,Tm].forEach(function(R){if(!R)return;var b=$('.p',R);if(b.dataset.d!==e){b.dataset.d=e;b.innerHTML=i;b.setAttribute('aria-label',e)}});
 $('.n',C).style.visibility=cal.i<cal.L.length-1?'':'hidden';
 if(Tm){$('.o-u span',Tm).textContent=cal.l||(cal.k.c?'Cüz '+cal.n+' / 30':'Sûre '+cal.n+' / 114');$('.o-k',Tm).textContent=cal.k.c?'الجزء '+cal.n.toLocaleString('ar-EG'):AR[cal.n-1];$('.o-ad',Tm).textContent=parca(cal.k,cal.n);$('.o-ki',Tm).innerHTML=(cal.k.r?rz(cal.k,' kc'):'')+'<span class="kad">'+esc(cal.k.ad)+'</span>'+IK.asagi;
  $('[data-son]',Tm).style.opacity=cal.i<cal.L.length-1?'':'.3';$('[data-takip]',Tm).hidden=$('[data-metin]',Tm).hidden=$('[data-ezber]',Tm).hidden=!!cal.k.c;$('[data-hiz] em',Tm).textContent=String(S.hiz).replace('.',',')+'×';$('[data-hiz]',Tm).classList.toggle('on',S.hiz!==1);$('[data-tekrar]',Tm).classList.toggle('on',tekrar);uykuYaz();$('.o-a',Tm).style.gridTemplateColumns=cal.k.c?'repeat(3,1fr)':'';gomKur()}
 ust();zaman()}
function zaman(){if(!cal)return;var d=A.duration&&isFinite(A.duration)?A.duration:cal.k.sn[cal.n-1],t=cal.t0||A.currentTime||0;if(C)$('.z',C).style.width=100*t/d+'%';
 if(Tm&&!surukle){var r=$('.o-r',Tm);r.max=Math.round(d);r.value=t;r.setAttribute('aria-valuetext',saat(t)+' / '+saat(d));$('.o-s',Tm).innerHTML='<span>'+saat(t)+'</span><span>'+saat(d)+'</span>'}if(uyku&&Tm)uykuYaz()}
function uykuYaz(){var b=$('[data-uyku]',Tm);b.classList.toggle('on',!!(uyku||uykuSon));$('em',b).textContent=uykuSon?'Bitince':uyku?Math.max(1,Math.ceil((uyku-Date.now())/6e4))+' dk':'Uyku'}
function tamAc(){if(Tm||!cal)return;Tm=document.createElement('div');Tm.className='o-t';Tm.setAttribute('role','dialog');Tm.setAttribute('aria-label','Kur’an Dinle oynatıcısı');
 Tm.innerHTML='<div class="o-ic"><div class="o-u"><button type="button" data-in aria-label="Küçült">'+IK.asagi+'</button><span></span><button type="button" data-kp aria-label="Oynatıcıyı kapat">'+IK.x+'</button></div><div class="o-k" lang="ar" dir="rtl"></div><h2 class="o-ad"></h2><button type="button" class="o-ki" aria-label="Kârîyi değiştir"></button>'+
  '<input class="o-r" type="range" min="0" step="1" aria-label="Neresinde"><div class="o-s"></div>'+
  '<div class="o-d"><button type="button" data-onc aria-label="Önceki">'+IK.geri+'</button><button type="button" data-g aria-label="15 saniye geri">'+IK.g15+'<small>15</small></button><button type="button" class="p"></button><button type="button" data-i aria-label="15 saniye ileri">'+IK.i15+'<small>15</small></button><button type="button" data-son aria-label="Sonraki">'+IK.ileri+'</button></div>'+
  '<div class="o-a"><button type="button" data-takip>'+IK.mus+'Metin</button><button type="button" data-metin>'+IK.kitap+'Meal</button><button type="button" data-ezber>'+IK.ez+'Ezber</button><button type="button" data-uyku>'+IK.ay+'<em style="font-style:normal"></em></button><button type="button" data-tekrar>'+IK.tek+'Tekrar</button><button type="button" data-hiz>'+IK.hiz+'<em style="font-style:normal"></em></button></div></div>';
 document.body.appendChild(Tm);document.documentElement.style.overflow='hidden';C.hidden=true;
 katAc(function(){Tm.remove();Tm=null;gomKur();document.documentElement.style.overflow='';if(C)C.hidden=false});
 $('[data-in]',Tm).onclick=katKapa;$('[data-kp]',Tm).onclick=kapat;$('.p',Tm).onclick=oyDur;$('[data-onc]',Tm).onclick=onceki;$('[data-son]',Tm).onclick=function(){gec(1)};$('[data-g]',Tm).onclick=function(){atla(-15)};$('[data-i]',Tm).onclick=function(){atla(15)};
 $('.o-ki',Tm).onclick=function(){katKapa();setTimeout(function(){sekme('kari');scrollTo(0,0)},60)};
 var r=$('.o-r',Tm);r.oninput=function(){surukle=true;$('.o-s span',Tm).textContent=saat(+r.value)};r.onchange=function(){A.currentTime=+r.value;surukle=false;zaman()};
 $('[data-tekrar]',Tm).onclick=function(){tekrar=!tekrar;goster();bilgi(tekrar?'Aynı '+(cal.k.c?'cüz':'sûre')+' tekrar tekrar çalacak.':'Tekrar kapandı.')};
 $('[data-hiz]',Tm).onclick=function(){pencere('Okuma hızı',[.75,1,1.25,1.5,1.75,2].map(function(h){return[String(h).replace('.',',')+'×',function(){S.hiz=h;A.playbackRate=h;A.defaultPlaybackRate=h;kaydet();goster()},S.hiz===h]}))};
 $('[data-uyku]',Tm).onclick=function(){pencere('Uyku zamanlayıcısı',[10,15,30,45,60].map(function(m){return[m+' dk',function(){uyku=Date.now()+m*6e4;uykuSon=false;goster();bilgi(m+' dakika sonra ses duracak.')}]}).concat([[cal.k.c?'Cüz bitince':'Sûre bitince',function(){uyku=0;uykuSon=true;goster()},uykuSon]],uyku||uykuSon?[['Kapat',function(){uyku=0;uykuSon=false;goster()}]]:[]))};
 $('[data-takip]',Tm).onclick=function(){S.mt=S.mt===0?1:0;kaydet();goster()};$('[data-metin]',Tm).onclick=metinAc;$('[data-ezber]',Tm).onclick=function(){ezKur(cal.n)};goster()}
function pencere(ad,L,tek){var w=document.createElement('div');w.className='o-p'+(tek?' tek':'');w.innerHTML='<div role="dialog" aria-label="'+ad+'"><h2>'+ad+'</h2><div class="s">'+L.map(function(x,i){return'<button type="button" data-i="'+i+'"'+(x[2]?' class="on"':'')+'>'+x[0]+'</button>'}).join('')+'</div></div>';document.body.appendChild(w);katAc(function(){w.remove()});
 w.onclick=function(e){var b=e.target.closest('button');if(b){L[+b.dataset.i][1]();katKapa()}else if(e.target===w)katKapa()}}
/* ——— Metin ve meal, okunan âyeti izler ——— */
var Mt=null,mNo=0,Zv=null,mSon=-9,mEl=0,uyan=null,ZD={};
function veri(u){return ZD[u]||(ZD[u]=fetch(u).then(function(r){if(!r.ok)throw 0;return r.json()}).catch(function(e){delete ZD[u];throw e}))}
function on6(s){return s.split(' ').map(function(x){return parseInt(x,36)})}
/* → {k:kesin mi, b:[âyetlerin başlama sâniyesi]} */
function zamanlar(k,n){var or=function(){return veri('data/dinle/ortak.json').then(function(J){var L=on6(J[n-1]),g=L.shift()/10,c=0,T=L.reduce(function(a,x){return a+x},0);return{k:0,g:g,pay:L.map(function(x){var y=c/T;c+=x;return y}),id:k.id+':'+n}})};
 return(k.z?veri('data/dinle/'+k.id+'.json').then(function(J){if(!J[n-1])return or();var c=0,b=on6(J[n-1]).map(function(x){return(c+=x)/10});b.pop();return{k:1,b:b}},or):or()).then(function(z){if(!z.k)yakin(z,k.sn[n-1]);return z})}
/* yaklaşık takip: âyet payları, kullanıcının dokunduğu yerlerden geçecek şekilde gerilir */
function yakin(z,T){z.T=T;var D=[[0,z.g]].concat((S.tk[z.id]||[]).map(function(x){return[z.pay[x[0]],x[1]]}),[[1,T]]);if(D[1][0]===0)D.shift();else if(D[1][1]<=D[0][1])D[0][1]=D[1][1]*.2;
 z.b=z.pay.map(function(p){var i=1;while(i<D.length-1&&p>D[i][0])i++;var a=D[i-1],b=D[i];return a[1]+(p-a[0])*(b[1]-a[1])/((b[0]-a[0])||1)})}
function duzelt(z,a,t){var L=(S.tk[z.id]||[]).filter(function(x){return x[0]<a&&x[1]<t||x[0]>a&&x[1]>t});L.push([a,Math.round(t*10)/10]);L.sort(function(x,y){return x[0]-y[0]});delete S.tk[z.id];S.tk[z.id]=L.slice(-40);var K2=Object.keys(S.tk);if(K2.length>80)delete S.tk[K2[0]];kaydet();yakin(z,z.T)}
function takip(z){if(!Mt||!Zv||cal.t0)return;var t=A.currentTime+.15,b=Zv.b,i=-1;while(i+1<b.length&&b[i+1]<=t)i++;if(i===mSon&&!z)return;mSon=i;
 $$('.oku',Mt).forEach(function(e){e.classList.remove('oku')});var e=i<0?$('.bs',Mt):$('[data-a="'+i+'"]',Mt);if(!e)return;e.classList.add('oku');
 if(z||Date.now()-mEl>6000)getir(e,z||matchMedia('(prefers-reduced-motion:reduce)').matches,0)}
/* âyeti ekranın üst yarısına getirir. Ekran dışındaki âyetlerin boyu tahminîdir (content-visibility); varınca yeri bir iki kez düzeltilir */
function getir(e,hemen,kez){if(!Mt||!e.isConnected)return;var y=e.getBoundingClientRect(),h=innerHeight-150,u=y.height>h*.7?70:Math.max(70,(h-y.height)*.38),f=y.top-u;if(Math.abs(f)<4||kez&&Math.abs(f)<40)return;
 Mt.scrollTo({top:Mt.scrollTop+f,behavior:hemen||Math.abs(f)>2500?'auto':'smooth'});if(kez<3)setTimeout(function(){if(e.classList.contains('oku')&&Date.now()-mEl>6000)getir(e,hemen,kez+1)},hemen?60:650)}
function uyanik(v){try{if(v&&!uyan&&navigator.wakeLock)navigator.wakeLock.request('screen').then(function(w){if(buyuk())uyan=w;else w.release();w.addEventListener('release',function(){if(uyan===w)uyan=null})},function(){});else if(!v&&uyan&&!buyuk()){uyan.release();uyan=null}}catch(e){}}
document.addEventListener('visibilitychange',function(){if(!document.hidden&&buyuk())uyanik(1)});
function metinAc(){if(!cal||cal.k.c||Mt||Ms&&Ms!==Go)return;Mt=document.createElement('div');Mt.className='o-t';Mt.style.zIndex=65;Mt.style.paddingBottom='100px';Mt.setAttribute('role','dialog');Mt.setAttribute('aria-label','Metin ve meal');document.body.appendChild(Mt);metinAcik=true;C.hidden=false;C.classList.add('ust');uyanik(1);
 ['touchmove','wheel'].forEach(function(o){Mt.addEventListener(o,function(){mEl=Date.now()},{passive:true})});
 Mt.onclick=function(e){if(e.target.closest('[data-in]')){katKapa();return}if(e.target.closest('[data-ml]')){mealPencere();return}var cb=e.target.closest('[data-cl]');if(cb){calAc(cal.n,+cb.dataset.cl);return}var d=e.target.closest('[data-a]');if(!d||!Zv||!cal)return;var a=+d.dataset.a;mEl=0;
  if(Zv.k){A.currentTime=Zv.b[a]+.05;if(A.paused)oyDur()}else{if(cal.t0||!(A.currentTime>0))return;duzelt(Zv,a,Math.max(0,A.currentTime-.6));bilgi('Tamam, takip buradan devam ediyor.')}mSon=-9;takip()};
 katAc(function(){Mt.remove();Mt=null;Zv=null;metinAcik=false;uyanik(0);if(C){C.classList.remove('ust');C.hidden=!!Tm}gomDon()});metinYukle()}
/* sûre metni: başa eklenmiş besmele ayrılır */
function metin(n){return Promise.all([veri('data/q/quran-'+S.yz+'/'+n+'.json'),veri('data/q/'+meal()[0]+'/'+n+'.json')]).then(function(J){var bs='',L=J[0].a.map(function(a,i){var t=a.t;if(!i&&n!==1&&n!==9){var w=t.split(' ');bs=w.slice(0,4).join(' ');t=w.slice(4).join(' ')}return{n:a.n,t:t,m:J[1].a[i].t}});return{bs:bs,L:L}})}
function no(n){return'<span class="n">﴿'+String(n).replace(/\d/g,function(d){return'٠١٢٣٤٥٦٧٨٩'[d]})+'﴾</span>'}
function metinYukle(){if(!Mt)return;var k=cal.k,n=cal.n,s=++mNo;Zv=null;mSon=-9;mEl=0;var B='<div class="o-m"><div class="o-u"><button type="button" data-in aria-label="Geri">'+IK.asagi+'</button><span>'+AD[n-1]+' Sûresi</span><button type="button" class="m-ml" data-ml aria-label="Meali değiştir">Meal</button></div>';
 Mt.innerHTML=B+'<p class="k-bos">Yükleniyor…</p></div>';Mt.scrollTop=0;
 metin(n).then(function(J){if(!Mt||s!==mNo)return;Mt.innerHTML=B+'<p class="k-not" id="tn"></p>'+(J.bs?'<p class="q bs" lang="ar">'+ay(J.bs)+'</p>':'')+J.L.map(function(a,i){return'<div data-a="'+i+'"><p class="q" lang="ar">'+ay(a.t)+' '+no(a.n)+'</p><p><span class="n">'+a.n+'.</span> '+esc(a.m)+'</p><button type="button" class="m-c" data-cl="'+(i+1)+'">Bu âyeti çalış</button></div>'}).join('')+'<p class="k-not">Meal: '+esc(meal()[1])+'</p></div>';
  return zamanlar(k,n).then(function(z){if(!Mt||s!==mNo)return;Zv=z;$('#tn').textContent=z.k?'Bir âyete dokunursan okuyuş oradan devam eder.':'Bu kayıtta takip yaklaşıktır. Kayarsa o an okunan âyete dokun, düzelir.';takip(1)},function(){})})
 .catch(function(){if(Mt&&s===mNo)Mt.innerHTML=B+'<p class="k-bos">Metin açılamadı. İnternet bağlantını kontrol et.</p></div>'})}

/* ——— Ezber: seçilen âyetler tek tek, istenen sayıda tekrarlanır ——— */
var ez=null,EzK=KARILER.filter(function(k){return k.a}),SAY=null;
function sec1(ad,x,L,v){return'<div class="e-b"><b>'+ad+'</b><div class="e-s" data-x="'+x+'">'+L.map(function(l){return'<button type="button" data-v="'+l[0]+'"'+(l[0]===v?' class="on" aria-pressed="true"':'')+'>'+l[1]+'</button>'}).join('')+'</div></div>'}
function ezKur(n){var o=S.ez||{},q={s:n||o.s||(cal&&!cal.k.c?cal.n:78),a:1,b:5,t:o.t||3,d:o.d||1,ara:o.ara||0,k:K[S.k].a?S.k:K[o.k]&&K[o.k].a?o.k:'husary'};if(q.s===o.s){q.a=o.a;q.b=o.b}
 (SAY?Promise.resolve():veri('data/dinle/ortak.json').then(function(J){SAY=J.map(function(x){return x.split(' ').length-1})})).then(function(){
 var w=document.createElement('div');w.className='o-t e-k';w.setAttribute('role','dialog');w.setAttribute('aria-label','Ezber');document.body.appendChild(w);var eski=document.documentElement.style.overflow;document.documentElement.style.overflow='hidden';if(C)C.hidden=true;
 katAc(function(){w.remove();document.documentElement.style.overflow=eski;if(C&&!Tm)C.hidden=false});
 var ciz=function(){var N=SAY[q.s-1];q.a=Math.min(Math.max(1,q.a),N);q.b=Math.min(Math.max(q.a,q.b),N);var op=function(a,b,v){return ara(a,b).map(function(i){return'<option value="'+i+'"'+(i===v?' selected':'')+'>'+i+'. âyet</option>'}).join('')};
  w.innerHTML='<div class="o-ic e-ic"><div class="o-u"><button type="button" data-in aria-label="Kapat">'+IK.asagi+'</button><span></span><i style="width:28px"></i></div><h2 class="o-ad">Ezber</h2><p class="e-ac">Âyetleri seç, istediğin kadar tekrar etsin.</p>'+
  '<label class="e-b"><b>Sûre</b><select data-q="s">'+AD.map(function(a,i){return'<option value="'+(i+1)+'"'+(i+1===q.s?' selected':'')+'>'+(i+1)+'. '+a+'</option>'}).join('')+'</select></label>'+
  '<div class="e-2"><label class="e-b"><b>Nereden</b><select data-q="a">'+op(1,N,q.a)+'</select></label><label class="e-b"><b>Nereye</b><select data-q="b">'+op(q.a,N,q.b)+'</select></label></div>'+
  sec1('Her âyet kaç kez okunsun?','t',[[1,'1'],[3,'3'],[5,'5'],[7,'7'],[10,'10']],q.t)+sec1('Hepsi baştan kaç kez dönsün?','d',[[1,'1'],[2,'2'],[3,'3'],[5,'5'],[99,'Sürekli']],q.d)+sec1('Her okuyuştan sonra','ara',[[0,'Hemen devam'],[1,'Bana süre bırak']],q.ara)+
  '<label class="e-b"><b>Kârî</b><select data-q="k">'+EzK.map(function(k){return'<option value="'+k.id+'"'+(k.id===q.k?' selected':'')+'>'+esc(k.ad)+'</option>'}).join('')+'</select></label>'+(K[S.k].a?'':'<p class="k-not" style="margin:-4px 2px 12px">'+esc(K[S.k].ad)+' için âyet âyet kayıt yok; ezberde başka kârî okur.</p>')+
  '<button type="button" class="e-git">Başla</button></div>'};
 ciz();w.onchange=function(e){var x=e.target.dataset.q;if(!x)return;q[x]=x==='k'?e.target.value:+e.target.value;if(x==='s'){q.a=1;q.b=5}if(x==='a'&&q.b<q.a)q.b=q.a+4;if(x!=='k'){var y=w.scrollTop;ciz();w.scrollTop=y}};
 w.onclick=function(e){var b=e.target.closest('button');if(!b)return;if(b.dataset.in!=null){katKapa();return}if(b.dataset.v!=null){q[b.parentNode.dataset.x]=+b.dataset.v;$$('button',b.parentNode).forEach(function(z){z.classList.toggle('on',z===b);z.setAttribute('aria-pressed',z===b)});return}
  S.ez=q;kaydet();ezAc(q)}},function(){bilgi('Açılamadı. İnternet bağlantını kontrol et.')})}
function ezAdres(n){return'https://everyayah.com/data/'+K[ez.q.k].a+'/'+('00'+ez.q.s).slice(-3)+('00'+n).slice(-3)+'.mp3'}
function ezAc(q){if(!A.paused)A.pause();ornekDur();var w=document.createElement('div'),au=new Audio(),on=new Audio();on.preload='auto';ez={q:q,w:w,au:au,on:on,n:q.a,t:1,d:1,bek:0,dur:0,gz:0,L:null,den:0};
 w.className='o-t e-o';w.style.zIndex=66;w.setAttribute('role','dialog');w.setAttribute('aria-label','Ezber çalışması');
 w.innerHTML='<div class="o-ic"><div class="o-u"><button type="button" data-in aria-label="Ezberi bitir">'+IK.asagi+'</button><span>'+AD[q.s-1]+' '+q.a+'–'+q.b+'. âyetler</span><i style="width:28px"></i></div><div class="e-me"></div><p class="e-du" role="status"></p><div class="o-d"><button type="button" data-onc aria-label="Önceki âyet">'+IK.geri+'</button><button type="button" class="p"></button><button type="button" data-son aria-label="Sonraki âyet">'+IK.ileri+'</button></div><div class="o-a"><button type="button" data-gz>'+IK.kitap+'<em></em></button><button type="button" data-hz>'+IK.hiz+'<em></em></button></div></div>';
 document.body.appendChild(w);uyanik(1);katAc(function(){clearTimeout(ez.bek);au.pause();au.removeAttribute('src');on.removeAttribute('src');w.remove();ez=null;uyanik(0);ortam();if(sek==='calis')icerik()});
 $('[data-in]',w).onclick=katKapa;$('[data-onc]',w).onclick=function(){ezGit(-1)};$('[data-son]',w).onclick=function(){ezGit(1)};$('.p',w).onclick=function(){ezDur(!ez.dur)};
 $('[data-gz]',w).onclick=function(){ez.gz=!ez.gz;ezCiz()};$('[data-hz]',w).onclick=function(){var H=[.75,1,1.25],i=H.indexOf(ez.hz||1);ez.hz=H[(i+1)%3];au.playbackRate=au.defaultPlaybackRate=ez.hz;ezCiz()};
 au.onended=function(){if(!ez||ez.au!==au)return;if(q.ara){ez.sira=1;ezCiz();ez.bek=setTimeout(function(){ez.bek=0;ez.sira=0;ezIleri()},Math.max(2500,(au.duration||4)*1100))}else ezIleri()};
 au.onerror=function(){if(!ez||!au.getAttribute('src'))return;if(!ez.den){ez.den=1;setTimeout(function(){if(ez&&ez.au===au&&!ez.dur)ezCal()},1200);return}ezDur(1);bilgi(navigator.onLine===false?'İnternet yok. Bağlantı gelince yeniden dene.':'Âyet sesi gelmedi. Yeniden dene ya da başka kârî seç.')};
 au.onplaying=function(){if(ez)ez.den=0};
 ezCiz();ezCal();metin(q.s).then(function(J){if(ez&&ez.w===w){ez.L=J.L;ezCiz()}}).catch(function(){bilgi('Metin açılamadı, ses devam ediyor.')})}
function ezCal(){clearTimeout(ez.bek);ez.bek=0;ez.sira=0;ez.dur=0;var u=ezAdres(ez.n),a=ez.au;if(a.src!==u||a.error)a.src=u;else a.currentTime=0;a.playbackRate=ez.hz||1;var p=a.play();if(p&&p.catch)p.catch(function(){});if(ez.n<ez.q.b)ez.on.src=ezAdres(ez.n+1);ezCiz();ortam()}
function ezIleri(){if(!ez)return;var q=ez.q;if(ez.t<q.t)ez.t++;else{ez.t=1;if(ez.n<q.b)ez.n++;else if(q.d===99||ez.d<q.d){ez.d++;ez.n=q.a}else{ez.n=q.a;ez.d=1;ez.dur=1;ezCiz();bilgi('Bitti. Allah hıfzını kolaylaştırsın.');return}}ezCal()}
function ezGit(y){if(!ez)return;var q=ez.q;ez.t=1;ez.n=Math.min(q.b,Math.max(q.a,ez.n+y));ezCal()}
function ezDur(v){if(!ez)return;if(v){clearTimeout(ez.bek);ez.bek=0;ez.dur=1;ez.au.pause();ezCiz()}else if(ez.sira||ez.au.ended||ez.au.error||!ez.au.src){if(ez.sira){ez.sira=0;ez.dur=0;ezIleri()}else ezCal()}else{ez.dur=0;var p=ez.au.play();if(p&&p.catch)p.catch(function(){});ezCiz()}}
function ezCiz(){var w=ez.w,q=ez.q,x=ez.L&&ez.L[ez.n-1],m=$('.e-me',w),h=ez.gz?'<p class="e-gz">Metin gizli. Ezberinden takip et.</p>':x?'<p class="q" lang="ar">'+ay(x.t)+' '+no(x.n)+'</p><p>'+esc(x.m)+'</p>':'';if(m.dataset.h!==ez.n+'/'+ez.gz+'/'+!!x){m.dataset.h=ez.n+'/'+ez.gz+'/'+!!x;m.innerHTML=h;m.scrollTop=0}
 $('.e-du',w).innerHTML=(ez.sira?'<b>Sıra sende, oku</b>':'<b>'+ez.n+'. âyet</b>')+'<span>'+(q.t>1?'Tekrar '+ez.t+' / '+q.t:'')+(q.t>1&&q.d>1?' · ':'')+(q.d>1?'Tur '+ez.d+(q.d===99?'':' / '+q.d):'')+'</span>';
 var b=$('.p',w),e=ez.dur?'Çal':'Durdur';b.innerHTML=ez.dur?IK.oy:IK.dur;b.setAttribute('aria-label',e);$('[data-gz] em',w).textContent=ez.gz?'Metni göster':'Metni gizle';$('[data-gz]',w).classList.toggle('on',!!ez.gz);$('[data-hz] em',w).textContent='Hız '+String(ez.hz||1).replace('.',',')+'×'}
/* ——— Çalış: âyeti dinle; meal, kelime, sarf, nahiv ——— */
var cs=null,cSek='kelime',cTek=false,CSK=[['kelime','Kelime'],['meal','Meal'],['sarf','Sarf'],['irab','Nahiv']],vhP=null;
function ayetSay(){return SAY?Promise.resolve():veri('data/dinle/ortak.json').then(function(J){SAY=J.map(function(x){return x.split(' ').length-1})})}
function calUst(){var y=S.cl,o=y&&y.y[y.s];$('#ic .us').innerHTML=(o?'<button type="button" class="k-dev" data-cs="'+y.s+'"><span><small>Kaldığın yerden çalış</small><b>'+AD[y.s-1]+', '+o+'. âyet</b></span><i>'+IK.oy+'</i></button>':'')+
 '<div class="k-l"><div class="k-r"><button type="button" class="a" data-l="e"><span class="ad"><b>'+(S.ez?'Ezbere devam et':'Ezber yap')+'</b><small>'+(S.ez?AD[S.ez.s-1]+' '+S.ez.a+'–'+S.ez.b+'. âyetler':'Seçtiğin âyetleri tekrar tekrar dinle')+'</small></span><span class="no">'+IK.oy+'</span></button></div></div><h2 class="k-bas">Âyet âyet çalış</h2>'+(o?'':'<p class="k-not" style="margin:-2px 4px 10px">Âyeti dinle; kelime anlamını, mealini, sarfını ve nahvini öğren.</p>')}
function calListe(){var q=duz(aS.trim()),y=S.cl?S.cl.y:{},L=ara(1,114).filter(function(n){return!q||String(n)===q||duz(AD[n-1]).indexOf(q)>=0});if(!SAY)ayetSay().then(function(){if(sek==='calis')lst()},function(){});
 return L.length?'<div class="k-l">'+L.map(function(n){return'<div class="k-r"><button type="button" class="a" data-cs="'+n+'"><span class="no">'+n+'</span><span class="ad"><b>'+AD[n-1]+'</b><small>'+(y[n]?y[n]+'. âyette kaldın':SAY?SAY[n-1]+' âyet':'&nbsp;')+'</small></span><span class="ar" lang="ar" dir="rtl">'+AR[n-1]+'</span></button></div>'}).join('')+'</div>':'<p class="k-bos">Bu adla sûre bulunamadı.</p>'}
function vahiy(){return window.Vahiy?Promise.resolve(window.Vahiy):vhP||(vhP=new Promise(function(o,h){var s=document.createElement('script');s.src='vahiy.js?v=1';s.onload=function(){o(window.Vahiy)};s.onerror=function(){vhP=null;s.remove();h()};document.head.appendChild(s)}))}
function calAc(s,a){if(cs)return;cSek='kelime';if(!A.paused)A.pause();ornekDur();var w=document.createElement('div'),au=new Audio(),k=K[S.k].a?K[S.k]:S.ez&&K[S.ez.k]&&K[S.ez.k].a?K[S.ez.k]:K.husary;cs={s:s,a:a,w:w,au:au,k:k,kw:0,kk:null,me:null,no:0,den:0};
 w.className='o-t c-t';w.style.zIndex=67;w.setAttribute('role','dialog');w.setAttribute('aria-label','Çalış');
 w.innerHTML='<div class="c-ic"><div class="o-u"><button type="button" data-in aria-label="Geri">'+IK.asagi+'</button><span>'+AD[s-1]+' Sûresi</span><i class="c-bs"></i></div><p class="c-a" lang="ar" dir="rtl"></p><p class="c-kr">'+esc(k.ad)+'</p>'+
 '<div class="o-d c-d"><i class="c-bs"></i><button type="button" class="p"></button><button type="button" data-tk aria-label="Âyeti sürekli tekrarla">'+IK.tek+'</button></div>'+
 '<div class="k-sek c-sk" role="tablist">'+CSK.map(function(x){return'<button type="button" role="tab" data-cb="'+x[0]+'">'+x[1]+'</button>'}).join('')+'</div><div class="c-k"></div><div class="c-al"><button type="button" data-onc>Önceki</button><label><span></span><select class="c-s" aria-label="Âyet seç"></select></label><button type="button" class="c-sn" data-son>Sonraki âyet</button></div></div>';
 document.body.appendChild(w);var es=document.documentElement.style.overflow;document.documentElement.style.overflow='hidden';if(C)C.style.visibility='hidden';uyanik(1);
 katAc(function(){au.pause();au.removeAttribute('src');w.remove();cs=null;document.documentElement.style.overflow=es;if(C)C.style.visibility='';uyanik(0);ortam();if(sek==='calis')icerik()});
 ['play','pause','ended'].forEach(function(o){au.addEventListener(o,csDug)});au.onplaying=function(){if(cs)cs.den=0};au.onended=function(){if(cs&&cTek){au.currentTime=0;au.play()}};
 au.onerror=function(){if(!cs||cs.au!==au||!au.getAttribute('src'))return;if(!cs.den){cs.den=1;setTimeout(function(){if(cs&&cs.au===au)csSes()},1200);return}csDug();bilgi(navigator.onLine===false?'İnternet yok; ses çalınamadı.':'Âyet sesi gelmedi. Çal’a basıp yeniden dene.')};
 w.onclick=function(e){var b=e.target.closest('button');if(!b)return;var x=b.dataset;if(x.in!=null)katKapa();else if(x.onc!=null)csGit(cs.a-1);else if(x.son!=null)csGit(cs.a+1);else if(x.tk!=null){cTek=!cTek;csDug();bilgi(cTek?'Âyet sürekli tekrarlanacak.':'Tekrar kapandı.')}else if(x.cb)csSekme(x.cb);
  else if(x.kw){cs.kw=+x.kw;if(cSek==='kelime'||cSek==='meal')csSekme('sarf');else csCiz()}else if(b.classList.contains('p'))csOyna();else if(x.yn!=null)csYukle()};
 $('.c-s',w).onchange=function(){csGit(+this.value)};csYukle();csSes()}
function csYukle(){var c=cs;$('.c-k',c.w).innerHTML='<p class="k-bos">Yükleniyor…</p>';Promise.all([veri('data/kk/'+c.s+'.json'),veri('data/q/'+meal()[0]+'/'+c.s+'.json'),ayetSay()]).then(function(J){if(cs!==c)return;c.kk=J[0].a;c.me=J[1].a;c.a=Math.min(c.a,c.kk.length);$('.c-s',c.w).innerHTML=c.kk.map(function(x,i){return'<option value="'+(i+1)+'">'+(i+1)+'. âyet</option>'}).join('');csCiz(1)},function(){if(cs===c)$('.c-k',c.w).innerHTML='<p class="k-bos">Açılamadı. İnternet bağlantını kontrol et.<br><button type="button" class="c-yn" data-yn>Yeniden dene</button></p>'})}
function csAdres(a){return'https://everyayah.com/data/'+cs.k.a+'/'+('00'+cs.s).slice(-3)+('00'+a).slice(-3)+'.mp3'}
function csSes(){cs.dv=0;cs.au.src=csAdres(cs.a);csOyna(1);ortam()}
function csOyna(v){var a=cs.au;cs.dv=0;if(!v&&!a.paused){a.pause();return}if(a.error&&!v){csSes();return}var p=a.play();if(p&&p.catch)p.catch(function(){})}
function csDug(){if(!cs)return;var b=$('.p',cs.w),d=cs.au.paused||cs.au.ended,e=d?'Dinle':'Durdur';if(b.dataset.d!==e){b.dataset.d=e;b.innerHTML=d?IK.oy:IK.dur;b.setAttribute('aria-label',e)}var t=$('[data-tk]',cs.w);t.classList.toggle('on',cTek);t.setAttribute('aria-pressed',cTek)}
function csGit(a){if(!cs||!cs.kk||a<1||a>cs.kk.length)return;cs.a=a;cs.kw=0;csCiz(1);cs.w.scrollTop=0;if(cSek==='sarf'||cSek==='irab'){cs.au.pause();cs.au.src=csAdres(a);ortam();csDug()}else csSes()}
/* sarf ve nahiv okunurken ses durur, kelime ya da meale dönünce sürer */
function csSekme(x){var d=function(s){return s==='sarf'||s==='irab'};if(d(x)&&!d(cSek)&&!cs.au.paused){cs.au.pause();cs.dv=1}else if(!d(x)&&d(cSek)&&cs.dv)csOyna(1);cSek=x;csCiz()}
function csCiz(yeni){var c=cs,w=c.w,a=c.a,k=$('.c-k',w);if(!c.kk)return;var W=c.kk[a-1].w,der=cSek==='sarf'||cSek==='irab';
 if(yeni){$('.c-s',w).value=a;$('[data-onc]',w).disabled=a<2;$('[data-son]',w).disabled=a>=c.kk.length;$('.c-al span',w).textContent=a+' / '+c.kk.length;var y=S.cl?S.cl.y:{};y[c.s]=a;S.cl={s:c.s,y:y};kaydet()}
 if(yeni)setTimeout(function(){if(cs!==c||c.a!==a||navigator.connection&&navigator.connection.saveData)return;vahiy().then(function(V){return V.ayet(c.s,a,W)}).catch(function(){});if(a<c.kk.length){c.on=c.on||new Audio();c.on.preload='auto';c.on.src=csAdres(a+1)}},900);
 $('.c-a',w).innerHTML=W.map(function(x,i){return'<button type="button" data-kw="'+i+'"'+(der&&i===c.kw?' class="on"':'')+'>'+ay(x[0])+'</button>'}).join(' ')+' '+no(a);
 $$('[data-cb]',w).forEach(function(b){var o=b.dataset.cb===cSek;b.classList.toggle('on',o);b.setAttribute('aria-selected',o)});csDug();var s=++c.no;
 if(cSek==='meal'){k.innerHTML='<p class="c-m">'+esc(c.me[a-1].t)+'</p><p class="k-not">Meal: '+esc(meal()[1])+'</p>';return}
 if(cSek==='kelime'){k.innerHTML='<div class="k-l">'+W.map(function(x,i){return'<div class="k-r"><button type="button" class="a" data-kw="'+i+'"><span class="ad"><b>'+esc(x[3])+'</b><small>'+esc(x[1])+'</small></span><span class="ar" lang="ar" dir="rtl">'+ay(x[0])+'</span></button></div>'}).join('')+'</div><p class="k-not">Kelimeye dokun, sarfı ve nahvi açılsın.</p>';return}
 c.kw=Math.min(c.kw,W.length-1);var x=W[c.kw],bas='<div class="c-kb"><button type="button" data-kw="'+(c.kw+1)+'"'+(c.kw>=W.length-1?' disabled':'')+' aria-label="Sonraki kelime">'+IK.asagi+'</button><div><b lang="ar" dir="rtl">'+ay(x[0])+'</b><small>'+esc(x[3])+' · '+(c.kw+1)+' / '+W.length+'</small></div><button type="button" data-kw="'+(c.kw-1)+'"'+(c.kw<1?' disabled':'')+' aria-label="Önceki kelime">'+IK.asagi+'</button></div>';
 k.innerHTML=bas+'<p class="k-bos">Yükleniyor…</p>';
 vahiy().then(function(V){return V.ayet(c.s,a,W).then(function(R){if(cs!==c||s!==c.no)return;var r=R[c.kw],t=r&&r[cSek==='sarf'?3:1];k.innerHTML=bas+(t?'<div class="c-v" lang="ar" dir="rtl">'+V.bicim(t)+'</div><p class="k-not">Kaynak: Vahiy (Merkezü Tefsîr), Arapça metin aynen.</p>':'<p class="k-bos">Bu kelime için bilgi yok.</p>')})}).catch(function(){if(cs===c&&s===c.no)k.innerHTML=bas+'<p class="k-bos">Bilgi alınamadı. İnternet bağlantını kontrol et.<br><button type="button" class="c-yn" data-kw="'+c.kw+'">Yeniden dene</button></p>'})}
if(window.mihrabSes)mihrabSes.al('dinle',function(r,oyna){var k=K[r.k];if(!k||!Array.isArray(r.L)||!r.L[r.i]||ez||cs)return;tekrar=!!r.tek;uyku=r.uyku>Date.now()?r.uyku:0;uykuSon=!!r.uykuSon;
 if(oyna)basla(k,r.L[r.i],{L:r.L,l:r.l,hat:r.hat,t:r.t});else if(cal)basla(k,r.L[r.i],{L:r.L,l:r.l,hat:r.hat,t:r.t,dur:true});
 else{S.son={k:k.id,n:r.L[r.i],t:Math.floor(r.t),l:r.l,L:r.l&&!r.hat?r.L:undefined,hat:r.hat?1:undefined};if(r.hat)S.hat[k.c?'c':'s']={n:r.L[r.i],t:Math.floor(r.t)};kaydet();icerik()}});
hatUygula();if(S.hat2!=='amiriq')hatSec(S.hat2);icerik();if(S.son)setTimeout(function(){if(!cal&&S.son)isit(K[S.son.k],S.son.n)},2500);
})();
