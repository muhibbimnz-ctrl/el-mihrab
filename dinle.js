/* Kur'an Dinle (dinle.html). Kârî listesi: kariler.js (KARILER). Sesler archive.org'daki sûre (ya da cüz) dosyalarından çalınır.
   Kayıt: localStorage "mihrab.dinle" → {k:kârî, son:{k,n,t,l}, fk:[kârî], fs:[sûre], hat:{s:{n,t},c:{n,t}}, hiz}
   Metin ve meal sitenin kendi verisi: data/q/quran-uthmani, data/q/tr.yazir. */
(function(){
'use strict';
var AD="Fâtiha|Bakara|Âl-i İmrân|Nisâ|Mâide|En‘âm|A‘râf|Enfâl|Tevbe|Yûnus|Hûd|Yûsuf|Ra‘d|İbrâhîm|Hicr|Nahl|İsrâ|Kehf|Meryem|Tâhâ|Enbiyâ|Hac|Mü’minûn|Nûr|Furkân|Şuarâ|Neml|Kasas|Ankebût|Rûm|Lokmân|Secde|Ahzâb|Sebe’|Fâtır|Yâsîn|Sâffât|Sâd|Zümer|Mü’min|Fussilet|Şûrâ|Zuhruf|Duhân|Câsiye|Ahkâf|Muhammed|Fetih|Hucurât|Kâf|Zâriyât|Tûr|Necm|Kamer|Rahmân|Vâkıa|Hadîd|Mücâdele|Haşr|Mümtehine|Saf|Cum‘a|Münâfikûn|Tegâbün|Talâk|Tahrîm|Mülk|Kalem|Hâkka|Meâric|Nûh|Cin|Müzzemmil|Müddessir|Kıyâme|İnsân|Mürselât|Nebe’|Nâziât|Abese|Tekvîr|İnfitâr|Mutaffifîn|İnşikâk|Bürûc|Târık|A‘lâ|Gâşiye|Fecr|Beled|Şems|Leyl|Duhâ|İnşirâh|Tîn|Alak|Kadir|Beyyine|Zilzâl|Âdiyât|Kâria|Tekâsür|Asr|Hümeze|Fîl|Kureyş|Mâûn|Kevser|Kâfirûn|Nasr|Tebbet|İhlâs|Felak|Nâs".split('|');
var AR="الفاتحة|البقرة|آل عمران|النساء|المائدة|الأنعام|الأعراف|الأنفال|التوبة|يونس|هود|يوسف|الرعد|إبراهيم|الحجر|النحل|الإسراء|الكهف|مريم|طه|الأنبياء|الحج|المؤمنون|النور|الفرقان|الشعراء|النمل|القصص|العنكبوت|الروم|لقمان|السجدة|الأحزاب|سبأ|فاطر|يس|الصافات|ص|الزمر|غافر|فصلت|الشورى|الزخرف|الدخان|الجاثية|الأحقاف|محمد|الفتح|الحجرات|ق|الذاريات|الطور|النجم|القمر|الرحمن|الواقعة|الحديد|المجادلة|الحشر|الممتحنة|الصف|الجمعة|المنافقون|التغابن|الطلاق|التحريم|الملك|القلم|الحاقة|المعارج|نوح|الجن|المزمل|المدثر|القيامة|الإنسان|المرسلات|النبأ|النازعات|عبس|التكوير|الانفطار|المطففين|الانشقاق|البروج|الطارق|الأعلى|الغاشية|الفجر|البلد|الشمس|الليل|الضحى|الشرح|التين|العلق|القدر|البينة|الزلزلة|العاديات|القارعة|التكاثر|العصر|الهمزة|الفيل|قريش|الماعون|الكوثر|الكافرون|النصر|المسد|الإخلاص|الفلق|الناس".split('|');
var GR=[['hep','Hepsi'],['fav','Favorilerim'],['tr','Türk hafızlar'],['hrm','Mekke ve Medine'],['msr','Mısır'],['mshr','Meşhur kârîler'],['ogr','Öğretici'],['krt','Diğer kıraatler']];
var K={};KARILER.forEach(function(k){k.sn=k.s.split(' ').map(function(x){return parseInt(x,36)});K[k.id]=k});
function ara(a,b){var L=[];for(;a<=b;a++)L.push(a);return L}
var LISTE=[['Yatmadan önce',[32,67,112,113,114]],['Cuma günü',[18,62]],['Yâsîn · Mülk · Nebe’',[36,67,78]],['Namaz sûreleri',ara(105,114)],['Amme cüzü',ara(78,114)]];

var S={k:'afasy',fk:[],fs:[],hat:{},hiz:1};try{var o=JSON.parse(localStorage.getItem('mihrab.dinle')||'null');if(o&&typeof o==='object')for(var x in o)S[x]=o[x]}catch(e){}
if(!K[S.k])S.k='afasy';['fk','fs'].forEach(function(x){if(!Array.isArray(S[x]))S[x]=[]});if(!S.hat||typeof S.hat!=='object')S.hat={};if(S.son&&(!K[S.son.k]||!K[S.son.k].sn[S.son.n-1]))S.son=null;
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
 ay:sv('<path d="M20 14.5A8.5 8.5 0 0 1 9.5 4 8.5 8.5 0 1 0 20 14.5z"/>'),tek:sv('<path d="M4 11V9.5A3.5 3.5 0 0 1 7.500 6H19M16 3l3 3-3 3M20 13v1.500a3.500 3.500 0 0 1-3.500 3.500H5M8 21l-3-3 3-3"/>'),hiz:sv('<path d="M4.500 17a8.500 8.500 0 1 1 15 0M12 13.500l3.500-4.500"/>'),kitap:sv('<path d="M12 6.500C10 5 7 4.600 4 5v13c3-.4 6 0 8 1.500 2-1.500 5-1.900 8-1.500V5c-3-.4-6 0-8 1.500zM12 6.500v13"/>')};
function harf(ad){var p=ad.replace(/\(.*|—.*/,'').replace(/(^|\s)(el|es|eş|et|ed|er|ez|en)-/g,'$1').trim().split(/\s+/);return(p[0][0]+(p.length>1?p[p.length-1][0]:'')).toLocaleUpperCase('tr')}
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
/* cal: {k,n,L:sıra,i:sıradaki yer,l:liste adı,hat:hatim mi} */
function basla(k,n,o){o=o||{};var L=o.L||ara(1,k.sn.length),i=L.indexOf(n);if(i<0){L=[n];i=0}
 if(o.t==null)o.t=0;ornekDur();cal={k:k,n:n,L:L,i:i,l:o.l||'',hat:!!o.hat,t0:o.t};denendi=false;yukle(o.t,o.dur!==true)}
function yukle(t,oyna){var c=cal,u=adres(c.k,c.n);c.t0=t;A.src=u;A.playbackRate=S.hiz;A.defaultPlaybackRate=S.hiz;
 if(t>0)A.addEventListener('loadedmetadata',function(){if(cal===c&&A.src===u)try{A.currentTime=t}catch(e){}c.t0=0},{once:true});
 if(oyna){var p=A.play();if(p&&p.catch)p.catch(function(){goster()})}
 yaz();goster();ortam();icerik();if(metinAcik)metinYukle()}
function gec(y){if(!cal)return;var i=cal.i+y;if(i<0||i>=cal.L.length)return false;cal.i=i;cal.n=cal.L[i];denendi=false;yukle(0,true);return true}
function atla(s){if(!cal)return;var d=A.duration||cal.k.sn[cal.n-1];A.currentTime=Math.max(0,Math.min(d-1,(A.currentTime||0)+s));zaman()}
function oyDur(){if(!cal)return;ornekDur();if(A.paused){var p=A.play();if(p&&p.catch)p.catch(function(){})}else A.pause()}
function kapat(){if(!cal)return;yaz();cal=null;A.pause();A.removeAttribute('src');A.load();uyku=0;uykuSon=false;ortam();goster();icerik()}
function yaz(){if(!cal)return;var t=Math.floor(cal.t0||A.currentTime||0);S.son={k:cal.k.id,n:cal.n,t:t,l:cal.l,L:cal.l&&!cal.hat?cal.L:undefined,hat:cal.hat?1:undefined};
 if(cal.hat)S.hat[cal.k.c?'c':'s']={n:cal.n,t:t};kaydet()}
A.addEventListener('play',goster);A.addEventListener('pause',function(){yaz();goster()});
['waiting','playing','canplay','pause','error'].forEach(function(o){A.addEventListener(o,function(){document.body.classList.toggle('yuk',o==='waiting')})});
A.addEventListener('timeupdate',function(){zaman();if(Date.now()-yazT>5000){yazT=Date.now();yaz()}if(uyku&&Date.now()>=uyku){uyku=0;A.pause();goster();bilgi('Uyku zamanlayıcısı sesi durdurdu.')}});
A.addEventListener('ended',function(){if(!cal)return;if(tekrar){A.currentTime=0;A.play();return}
 var son=cal.i===cal.L.length-1;if(son&&cal.hat){delete S.hat[cal.k.c?'c':'s'];S.son=null;cal.hat=false;kaydet();bilgi('Hatim tamamlandı. Allah kabul etsin.')}
 if(uykuSon){uykuSon=false;if(!son){cal.i++;cal.n=cal.L[cal.i];denendi=false;yukle(0,false)}goster();return}
 if(!son)gec(1);else goster()});
/* Ses gelmezse bir kez kendiliğinden yeniden dener */
A.addEventListener('error',function(){if(!cal||!A.getAttribute('src'))return;if(!denendi&&navigator.onLine!==false){denendi=true;var c=cal,t=c.t0||A.currentTime||0;setTimeout(function(){if(cal===c)yukle(t,true)},1200);return}
 goster();bilgi(navigator.onLine===false?'İnternet yok. Bağlantı gelince yeniden dene.':'Bu kayıt şu an açılamadı. Biraz sonra dene ya da başka kârî seç.')});
function ortam(){if(!('mediaSession' in navigator))return;var M=navigator.mediaSession;try{M.metadata=cal?new MediaMetadata({title:parca(cal.k,cal.n),artist:cal.k.ad,album:'el-Mihrâb · Kur’an Dinle',artwork:[{src:'icon-192.png',sizes:'192x192',type:'image/png'},{src:'icon-512.png',sizes:'512x512',type:'image/png'}]}):null}catch(e){}}
if('mediaSession' in navigator)[['play',function(){A.play()}],['pause',function(){A.pause()}],['previoustrack',function(){onceki()}],['nexttrack',function(){gec(1)}],['seekbackward',function(){atla(-15)}],['seekforward',function(){atla(15)}],['seekto',function(e){if(e.seekTime!=null)A.currentTime=e.seekTime}]].forEach(function(x){try{navigator.mediaSession.setActionHandler(x[0],x[1])}catch(e){}});
function onceki(){if(!cal)return;if(A.currentTime>5||cal.i===0){A.currentTime=0;zaman()}else gec(-1)}
addEventListener('pagehide',yaz);document.addEventListener('visibilitychange',function(){if(document.hidden)yaz()});

/* Kârîyi kısaca dinleme: Fâtiha'dan (cüz okuyanda ilk cüzden) 20 saniye */
var D=new Audio(),orn='',ornT=0;D.preload='none';
function ornek(id){var a=orn;ornekDur();if(a===id)return;if(!A.paused)A.pause();orn=id;D.src=adres(K[id],1);var p=D.play();if(p&&p.catch)p.catch(function(){if(orn===id){ornekDur();bilgi('Bu kayıt şu an açılamadı.')}});ornT=setTimeout(ornekDur,25000);ornGor()}
function ornekDur(){clearTimeout(ornT);if(!orn)return;orn='';D.pause();ornGor()}
function ornGor(){$$('.dn').forEach(function(b){var on=b.dataset.d===orn;b.classList.toggle('on',on);b.innerHTML=on?IK.dur:IK.kulak;b.setAttribute('aria-pressed',on)})}
D.addEventListener('ended',ornekDur);

/* ——— Sayfa ——— */
var sek='sure',grp='hep',aS='',aK='';
function sec(){return K[S.k]}
function ust(){var k=sec();$('#kim').innerHTML='<span class="rz" aria-hidden="true">'+harf(k.ad)+'</span><span><b>'+esc(k.ad)+'</b><small>'+grup(k.g)+(k.c?' · cüz cüz':'')+'</small></span><em>Değiştir</em>';
 var d=$('#dev'),s=S.son;d.hidden=!s||!!cal;if(s&&!cal)d.innerHTML='<span><small>Kaldığın yerden devam et</small><b>'+parca(K[s.k],s.n)+'</b><small>'+esc(K[s.k].ad)+(s.t>5?' · '+saat(s.t):'')+'</small></span><i>'+IK.oy+'</i>';
 $$('#sek button').forEach(function(b){var on=b.dataset.s===sek;b.classList.toggle('on',on);b.setAttribute('aria-selected',on);if(b.dataset.s==='sure')b.textContent=k.c?'Cüzler':'Sûreler'})}
function sureSatir(k,n){var on=cal&&cal.k===k&&cal.n===n;return'<div class="k-r'+(on?' on':'')+'"><button type="button" class="a" data-n="'+n+'"><span class="no">'+n+'</span><span class="ad"><b>'+(k.c?n+'. cüz':AD[n-1])+'</b><small>'+sure(k.sn[n-1])+'</small></span>'+(k.c?'':'<span class="ar" lang="ar" dir="rtl">'+AR[n-1]+'</span>')+'</button>'+
  (k.c?'':'<button type="button" class="f'+(S.fs.indexOf(n)>=0?' on':'')+'" data-f="'+n+'" aria-label="'+AD[n-1]+' sûresini favorilere ekle ya da çıkar">'+IK.kalp+'</button>')+'</div>'}
function kariSatir(k){return'<div class="k-r'+(k.id===S.k?' on':'')+'"><button type="button" class="a" data-k="'+k.id+'"><span class="rz" aria-hidden="true">'+harf(k.ad)+'</span><span class="ad"><b>'+esc(k.ad)+'</b><small>'+(k.c?'Cüz cüz · ':'')+'Hatmi '+Math.round(topla(k,ara(1,k.sn.length))/3600)+' saat'+'</small></span></button><button type="button" class="f dn" data-d="'+k.id+'" aria-label="'+esc(k.ad)+': kısaca dinle">'+IK.kulak+'</button><button type="button" class="f'+(S.fk.indexOf(k.id)>=0?' on':'')+'" data-fk="'+k.id+'" aria-label="'+esc(k.ad)+': favorilere ekle ya da çıkar">'+IK.kalp+'</button></div>'}
function sureListe(){var k=sec(),q=duz(aS.trim()),L=ara(1,k.sn.length).filter(function(n){return!q||String(n)===q||!k.c&&(duz(AD[n-1]).indexOf(q)>=0||AR[n-1].indexOf(aS.trim())>=0)});
 return L.length?'<div class="k-l">'+L.map(function(n){return sureSatir(k,n)}).join('')+'</div>':'<p class="k-bos">Bu adla sûre bulunamadı.</p>'}
function kariListe(){var q=duz(aK.trim()),L=KARILER.filter(function(k){return(grp==='hep'||grp==='fav'&&S.fk.indexOf(k.id)>=0||k.g===grp)&&(!q||duz(k.ad).indexOf(q)>=0)});
 if(!L.length)return'<p class="k-bos">'+(grp==='fav'&&!q?'Kalbe dokunduğun kârîler burada toplanır.':'Bu adla kârî bulunamadı.')+'</p>';
 if(grp!=='hep'||q)return'<div class="k-l">'+L.map(kariSatir).join('')+'</div>';
 return GR.slice(2).map(function(g){return'<h2 class="k-bas">'+g[1]+'</h2><div class="k-l">'+L.filter(function(k){return k.g===g[0]}).map(kariSatir).join('')+'</div>'}).join('')}
function topla(k,L){return L.reduce(function(a,n){return a+k.sn[n-1]},0)}
function listeler(){var k=sec(),c=k.c?'c':'s',h=S.hat[c],N=k.sn.length,T=topla(k,ara(1,N)),y=h?Math.round(100*(topla(k,ara(1,h.n-1))+Math.min(h.t||0,k.sn[h.n-1]))/T):0;
 var sat=function(i,ad,alt,ek){return'<div class="k-r"><button type="button" class="a" data-l="'+i+'"><span class="ad"><b>'+ad+'</b><small>'+alt+'</small>'+(ek||'')+'</span><span class="no">'+IK.oy+'</span></button></div>'};
 var h1='<h2 class="k-bas">Hatim</h2><div class="k-l">'+sat('h',h?'Hatme devam et':'Hatme başla',h?parca(k,h.n)+' · %'+y:'Baştan sona '+sure(T)+'. Nerede kaldığını hatırlar.',h?'<div class="k-hat"><i style="width:'+y+'%"></i></div>':'')+'</div>';
 if(k.c)return h1+'<p class="k-not">Bu hafızın kaydı cüz cüz olduğu için sûre listeleri görünmez. Sûre sûre dinlemek için başka bir kârî seç.</p>';
 var fv=S.fs.slice().sort(function(a,b){return a-b});
 return h1+'<h2 class="k-bas">Hazır listeler</h2><div class="k-l">'+(fv.length?sat('f','Favori sûrelerim',fv.length+' sûre · '+sure(topla(k,fv))):'')+LISTE.map(function(l,i){return sat(i,l[0],(l[1].length>5?l[1].length+' sûre: '+AD[l[1][0]-1]+' – '+AD[l[1][l[1].length-1]-1]:l[1].map(function(n){return AD[n-1]}).join(', '))+' · '+sure(topla(k,l[1])))}).join('')+'</div>'+(fv.length?'':'<p class="k-not">Sûrelerin yanındaki kalbe dokunursan kendi listen de burada olur.</p>')}
function icerik(tam){var I=$('#ic');ust();
 if(sek==='liste'){I.innerHTML=listeler();return}
 if(tam||I.dataset.s!==sek+(sec().c||'')){I.dataset.s=sek+(sec().c||'');
  I.innerHTML=(sek==='kari'?'<input class="k-ara" type="search" placeholder="Kârî ara" aria-label="Kârî ara"><div class="k-gr">'+GR.map(function(g){return'<button type="button" data-g="'+g[0]+'">'+g[1]+'</button>'}).join('')+'</div>':sec().c?'':'<input class="k-ara" type="search" placeholder="Sûre ara" aria-label="Sûre ara">')+'<div class="lst"></div>'+(sek==='kari'?'<p class="k-not">Ses kayıtları archive.org’dan çalınır. Kayıtların hakkı okuyan hafızlara ve yayımlayanlara aittir.</p>':'');
  var a=$('.k-ara',I);if(a){a.value=sek==='kari'?aK:aS;a.oninput=function(){if(sek==='kari')aK=a.value;else aS=a.value;lst()}}}
 lst()}
function lst(){var l=$('#ic .lst');if(!l)return;l.innerHTML=sek==='kari'?kariListe():sureListe();$$('.k-gr button').forEach(function(b){b.classList.toggle('on',b.dataset.g===grp)});if(orn)ornGor()}
function sekme(s){sek=s;if(s!=='liste')delete $('#ic').dataset.s;else $('#ic').dataset.s='liste';ornekDur();icerik()}
$('#sek').onclick=function(e){var b=e.target.closest('button');if(b)sekme(b.dataset.s)};
$('#kim').onclick=function(){sekme('kari');$('#sek').scrollIntoView({block:'start'});scrollBy(0,-80)};
$('#dev').onclick=function(){var s=S.son;if(!s)return;S.k=s.k;basla(K[s.k],s.n,{t:s.t,L:s.L,l:s.l,hat:s.hat})};
function cevir(L,x){var i=L.indexOf(x);if(i<0)L.push(x);else L.splice(i,1);kaydet();return i<0}
/* Kârî değişince çalan sûre yeni kârî ile baştan başlar (sûre/cüz türü aynıysa) */
function kariSec(id){var k=K[id];S.k=id;kaydet();if(cal&&cal.k!==k&&!!cal.k.c===!!k.c)basla(k,cal.n,{L:cal.L,l:cal.l,hat:cal.hat,dur:A.paused});else sekme('sure')}
$('#ic').onclick=function(e){var b=e.target.closest('button');if(!b)return;var x=b.dataset,k=sec();
 if(x.n){var n=+x.n;if(cal&&cal.k===k&&cal.n===n){tamAc();return}basla(k,n);return}
 if(x.f){b.classList.toggle('on',cevir(S.fs,+x.f));return}
 if(x.fk){b.classList.toggle('on',cevir(S.fk,x.fk));if(grp==='fav')lst();return}
 if(x.d){ornek(x.d);return}if(x.g){grp=x.g;lst();return}
 if(x.k){ornekDur();kariSec(x.k);sekme('sure');scrollTo(0,0);bilgi(K[x.k].ad+' seçildi');return}
 if(x.l==='h'){var h=S.hat[k.c?'c':'s']||{n:1,t:0};basla(k,h.n,{t:h.t,l:'Hatim',hat:1});return}
 if(x.l){var L=x.l==='f'?S.fs.slice().sort(function(a,b){return a-b}):LISTE[+x.l][1];basla(k,L[0],{L:L,l:x.l==='f'?'Favori sûrelerim':LISTE[+x.l][0]})}};

/* ——— Oynatıcı: altta çubuk, dokununca tam ekran ——— */
var C=null,Tm=null,surukle=false,metinAcik=false;
function goster(){if(!cal){if(C){C.remove();C=null}if(Tm)katKapa();ust();return}
 if(!C){C=document.createElement('div');C.className='o-c';C.setAttribute('role','region');C.setAttribute('aria-label','Oynatıcı');C.innerHTML='<i class="z"></i><button type="button" class="y"><b></b><small></small></button><button type="button" class="t p"></button><button type="button" class="t n" aria-label="Sonraki">'+IK.ileri+'</button><button type="button" class="t x" aria-label="Oynatıcıyı kapat">'+IK.x+'</button>';
  document.body.appendChild(C);$('.y',C).onclick=function(){if(metinAcik)katKapa();else tamAc()};$('.p',C).onclick=oyDur;$('.n',C).onclick=function(){gec(1)};$('.x',C).onclick=function(){if(metinAcik)katKapa();else kapat()}}
 $('.y b',C).textContent=parca(cal.k,cal.n);$('.y small',C).textContent=cal.k.ad;
 var i=A.paused?IK.oy:IK.dur,e=A.paused?'Çal':'Durdur';[C,Tm].forEach(function(R){if(!R)return;var b=$('.p',R);if(b.dataset.d!==e){b.dataset.d=e;b.innerHTML=i;b.setAttribute('aria-label',e)}});
 $('.n',C).style.visibility=cal.i<cal.L.length-1?'':'hidden';
 if(Tm){$('.o-u span',Tm).textContent=cal.l||(cal.k.c?'Cüz '+cal.n+' / 30':'Sûre '+cal.n+' / 114');$('.o-k',Tm).textContent=cal.k.c?'الجزء '+cal.n.toLocaleString('ar-EG'):AR[cal.n-1];$('.o-ad',Tm).textContent=parca(cal.k,cal.n);$('.o-ki',Tm).innerHTML=esc(cal.k.ad)+IK.asagi;
  $('[data-son]',Tm).style.opacity=cal.i<cal.L.length-1?'':'.3';$('[data-metin]',Tm).hidden=!!cal.k.c;$('[data-hiz] em',Tm).textContent=String(S.hiz).replace('.',',')+'×';$('[data-hiz]',Tm).classList.toggle('on',S.hiz!==1);$('[data-tekrar]',Tm).classList.toggle('on',tekrar);uykuYaz();$('.o-a',Tm).style.gridTemplateColumns=cal.k.c?'repeat(3,1fr)':''}
 ust();zaman()}
function zaman(){if(!cal)return;var d=A.duration&&isFinite(A.duration)?A.duration:cal.k.sn[cal.n-1],t=cal.t0||A.currentTime||0;if(C)$('.z',C).style.width=100*t/d+'%';
 if(Tm&&!surukle){var r=$('.o-r',Tm);r.max=Math.round(d);r.value=t;r.setAttribute('aria-valuetext',saat(t)+' / '+saat(d));$('.o-s',Tm).innerHTML='<span>'+saat(t)+'</span><span>'+saat(d)+'</span>'}if(uyku&&Tm)uykuYaz()}
function uykuYaz(){var b=$('[data-uyku]',Tm);b.classList.toggle('on',!!(uyku||uykuSon));$('em',b).textContent=uykuSon?'Bitince':uyku?Math.max(1,Math.ceil((uyku-Date.now())/6e4))+' dk':'Uyku'}
function tamAc(){if(Tm||!cal)return;Tm=document.createElement('div');Tm.className='o-t';Tm.setAttribute('role','dialog');Tm.setAttribute('aria-label','Kur’an Dinle oynatıcısı');
 Tm.innerHTML='<div class="o-ic"><div class="o-u"><button type="button" data-in aria-label="Küçült">'+IK.asagi+'</button><span></span><button type="button" data-kp aria-label="Oynatıcıyı kapat">'+IK.x+'</button></div><div class="o-k" lang="ar" dir="rtl"></div><h2 class="o-ad"></h2><button type="button" class="o-ki" aria-label="Kârîyi değiştir"></button>'+
  '<input class="o-r" type="range" min="0" step="1" aria-label="Neresinde"><div class="o-s"></div>'+
  '<div class="o-d"><button type="button" data-onc aria-label="Önceki">'+IK.geri+'</button><button type="button" data-g aria-label="15 saniye geri">'+IK.g15+'<small>15</small></button><button type="button" class="p"></button><button type="button" data-i aria-label="15 saniye ileri">'+IK.i15+'<small>15</small></button><button type="button" data-son aria-label="Sonraki">'+IK.ileri+'</button></div>'+
  '<div class="o-a"><button type="button" data-metin>'+IK.kitap+'Metin</button><button type="button" data-uyku>'+IK.ay+'<em style="font-style:normal"></em></button><button type="button" data-tekrar>'+IK.tek+'Tekrar</button><button type="button" data-hiz>'+IK.hiz+'<em style="font-style:normal"></em></button></div></div>';
 document.body.appendChild(Tm);document.documentElement.style.overflow='hidden';C.hidden=true;
 katAc(function(){Tm.remove();Tm=null;document.documentElement.style.overflow='';if(C)C.hidden=false});
 $('[data-in]',Tm).onclick=katKapa;$('[data-kp]',Tm).onclick=kapat;$('.p',Tm).onclick=oyDur;$('[data-onc]',Tm).onclick=onceki;$('[data-son]',Tm).onclick=function(){gec(1)};$('[data-g]',Tm).onclick=function(){atla(-15)};$('[data-i]',Tm).onclick=function(){atla(15)};
 $('.o-ki',Tm).onclick=function(){katKapa();setTimeout(function(){sekme('kari');scrollTo(0,0)},60)};
 var r=$('.o-r',Tm);r.oninput=function(){surukle=true;$('.o-s span',Tm).textContent=saat(+r.value)};r.onchange=function(){A.currentTime=+r.value;surukle=false;zaman()};
 $('[data-tekrar]',Tm).onclick=function(){tekrar=!tekrar;goster();bilgi(tekrar?'Aynı '+(cal.k.c?'cüz':'sûre')+' tekrar tekrar çalacak.':'Tekrar kapandı.')};
 $('[data-hiz]',Tm).onclick=function(){pencere('Okuma hızı',[.75,1,1.25,1.5,1.75,2].map(function(h){return[String(h).replace('.',',')+'×',function(){S.hiz=h;A.playbackRate=h;A.defaultPlaybackRate=h;kaydet();goster()},S.hiz===h]}))};
 $('[data-uyku]',Tm).onclick=function(){pencere('Uyku zamanlayıcısı',[10,15,30,45,60].map(function(m){return[m+' dk',function(){uyku=Date.now()+m*6e4;uykuSon=false;goster();bilgi(m+' dakika sonra ses duracak.')}]}).concat([[cal.k.c?'Cüz bitince':'Sûre bitince',function(){uyku=0;uykuSon=true;goster()},uykuSon]],uyku||uykuSon?[['Kapat',function(){uyku=0;uykuSon=false;goster()}]]:[]))};
 $('[data-metin]',Tm).onclick=metinAc;goster()}
function pencere(ad,L){var w=document.createElement('div');w.className='o-p';w.innerHTML='<div role="dialog" aria-label="'+ad+'"><h2>'+ad+'</h2><div class="s">'+L.map(function(x,i){return'<button type="button" data-i="'+i+'"'+(x[2]?' class="on"':'')+'>'+x[0]+'</button>'}).join('')+'</div></div>';document.body.appendChild(w);katAc(function(){w.remove()});
 w.onclick=function(e){var b=e.target.closest('button');if(b){L[+b.dataset.i][1]();katKapa()}else if(e.target===w)katKapa()}}
/* Metin ve meal: okunurken takip etmek için sûrenin tamamı; sayfayı dinleyen kaydırır */
var Mt=null,mNo=0;
function metinAc(){if(!cal||cal.k.c||Mt)return;Mt=document.createElement('div');Mt.className='o-t';Mt.style.zIndex=65;Mt.style.paddingBottom='100px';Mt.setAttribute('role','dialog');Mt.setAttribute('aria-label','Metin ve meal');document.body.appendChild(Mt);metinAcik=true;C.hidden=false;C.classList.add('ust');
 katAc(function(){Mt.remove();Mt=null;metinAcik=false;if(C){C.classList.remove('ust');C.hidden=!!Tm}});metinYukle()}
function metinYukle(){if(!Mt)return;var n=cal.n,no=++mNo,B='<div class="o-m"><div class="o-u" style="border:0;padding:6px 0"><button type="button" data-in aria-label="Geri">'+IK.asagi+'</button><span>'+AD[n-1]+' Sûresi</span><i style="width:28px"></i></div>',ciz=function(h){Mt.innerHTML=B+h+'</div>';$('[data-in]',Mt).onclick=katKapa};
 ciz('<p class="k-bos">Yükleniyor…</p>');Mt.scrollTop=0;
 var al=function(e){return fetch('data/q/'+e+'/'+n+'.json').then(function(r){if(!r.ok)throw 0;return r.json()})};
 Promise.all([al('quran-uthmani'),al('tr.yazir')]).then(function(J){if(!Mt||no!==mNo)return;var bs='';if(n!==1&&n!==9){var w=J[0].a[0].t.split(' ');bs='<p class="q bs" lang="ar">'+esc(w.slice(0,4).join(' '))+'</p>';J[0].a[0]={n:1,t:w.slice(4).join(' ')}}
  ciz(bs+J[0].a.map(function(a,i){return'<div><p class="q" lang="ar">'+esc(a.t)+' <span class="n">﴿'+a.n.toLocaleString('ar-EG')+'﴾</span></p><p><span class="n">'+a.n+'.</span> '+esc(J[1].a[i].t)+'</p></div>'}).join('')+'<p class="k-not">Meal: Elmalılı M. Hamdi Yazır</p>')}).catch(function(){if(Mt&&no===mNo)ciz('<p class="k-bos">Metin açılamadı. İnternet bağlantını kontrol et.</p>')})}
icerik();
})();
