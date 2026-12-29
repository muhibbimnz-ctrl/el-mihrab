/* el-Mihrâb Tercüman: iki pencereli karşılıklı konuşma (Türkçe ↔ Arapça / Farsça / İngilizce).
   Çeviri yalnız kendi cümlelerimizden gelir (data/tercuman, üreten tools/tercuman/derle.py); dış çeviri servisi yoktur.
   Söylenen cümle listede aynen varsa hemen okunur; yoksa en yakınları konuşanın kendi dilinde gösterilir, seçilen okunur. Seçilmeden hiçbir şey okunmaz.
   ?d=ar|fa|en dil · ?p Diller'den açılan pratik (dil sabit, pencereler aynı yöne bakar) */
(function(){'use strict';
var P=new URLSearchParams(location.search),PR=P.has('p'),SURUM=7;
var DIL={tr:{ad:'Türkçe',kod:'tr-TR',yer:'Mikrofona dokun, konuş',dinle:'Dinliyorum…',bunu:'Bunu mu demek istediniz?',yok:'Bu cümle listemizde yok. Daha kısa söyleyin ya da Cümleler’den seçin.',yaz:'Yaz',gir:'Cümleyi yazın',cum:'Cümleler',tek:'Tekrar oku',kon:'Konuş',dur:'Durdur',duy:'Ses anlaşılmadı, bir daha deneyin.',izin:'Mikrofon izni verilmedi. Yazarak da kullanabilirsiniz.',cihaz:'Bu tarayıcı konuşmayı yazıya çeviremiyor. Yazarak kullanın.',ag:'Konuşmayı anlamak için internet gerekli.'},
 ar:{ad:'العربية',tr:'Arapça',kod:'ar-SA',yer:'اِلْمَسِ المِيكرُوفُونَ وَتَكَلَّمْ',dinle:'أستمع…',bunu:'هل تقصد هذا؟',yok:'هذه الجملة غير موجودة. قل جملة أقصر أو اختر من الجمل.',yaz:'اكتب',gir:'اكتب الجملة',cum:'الجمل',tek:'أعد القراءة',kon:'تكلم',dur:'توقف',duy:'لم أسمع جيدًا، حاول مرة أخرى.',izin:'لا يوجد إذن للميكروفون. يمكنك الكتابة.',cihaz:'هذا المتصفح لا يدعم التعرف على الكلام. استخدم الكتابة.',ag:'يلزم الاتصال بالإنترنت.'},
 fa:{ad:'فارسی',tr:'Farsça',kod:'fa-IR',yer:'میکروفون را لمس کنید و صحبت کنید',dinle:'گوش می‌دهم…',bunu:'منظورتان این است؟',yok:'این جمله در فهرست نیست. کوتاه‌تر بگویید یا از جمله‌ها انتخاب کنید.',yaz:'بنویسید',gir:'جمله را بنویسید',cum:'جمله‌ها',tek:'دوباره بخوان',kon:'صحبت',dur:'توقف',duy:'صدا واضح نبود، دوباره امتحان کنید.',izin:'اجازهٔ میکروفون داده نشد. می‌توانید بنویسید.',cihaz:'این مرورگر گفتار را تشخیص نمی‌دهد. بنویسید.',ag:'اینترنت لازم است.'},
 en:{ad:'English',tr:'İngilizce',kod:'en-US',yer:'Tap the microphone and speak',dinle:'Listening…',bunu:'Did you mean this?',yok:'This sentence is not in our list. Say it shorter or pick one from Sentences.',yaz:'Type',gir:'Type the sentence',cum:'Sentences',tek:'Read again',kon:'Speak',dur:'Stop',duy:'I couldn’t hear that, please try again.',izin:'Microphone permission was not given. You can type instead.',cihaz:'This browser cannot recognise speech. Please type.',ag:'An internet connection is needed.'}};
var d=P.get('d');if(!/^(ar|fa|en)$/.test(d||''))d=LS.get('mihrab.terc',{}).d;if(!/^(ar|fa|en)$/.test(d||''))d='ar';
var IK={mik:'<svg viewBox="0 0 24 24"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v3M9 21h6"/></svg>',dur:'<svg viewBox="0 0 24 24"><rect x="7" y="7" width="10" height="10" rx="1.5"/></svg>',ses:'<svg viewBox="0 0 24 24"><path d="M4 9.5v5h3.5L12 18.5v-13L7.5 9.5zM15.5 9a4 4 0 0 1 0 6M18 6.5a7.6 7.6 0 0 1 0 11"/></svg>'};

/* ---- Cümle arama ---- */
var V={},rakam=function(s){return s.replace(/[٠-٩]/g,function(c){return c.charCodeAt(0)-1632}).replace(/[۰-۹]/g,function(c){return c.charCodeAt(0)-1776})};
var DOLGU={tr:'lütfen acaba efendim pardon affedersiniz şey',ar:'من فضلك لو سمحت يا اخي',fa:'لطفا ببخشيد اقا خانم',en:'please excuse me sir madam'};
function yalin(s,l){s=rakam(String(s));
 if(l==='tr')s=s.toLocaleLowerCase('tr').replace(/â/g,'a').replace(/î/g,'i').replace(/û/g,'u').replace(/(\d)['’]\S+/g,'$1').replace(/['’‘]/g,'');
 else if(l==='en')s=s.toLowerCase().replace(/[’‘]/g,"'").replace(/\bcan't\b/g,'can not').replace(/\bwon't\b/g,'will not').replace(/n't\b/g,' not').replace(/'m\b/g,' am').replace(/'re\b/g,' are').replace(/'ll\b/g,' will').replace(/'ve\b/g,' have').replace(/\b(what|where|it|that|how|who|there|here)'s\b/g,'$1 is').replace(/cannot/g,'can not').replace(/colour/g,'color').replace(/'/g,'');
 else s=s.replace(/[\u064b-\u065f\u0670\u0640]/g,'').replace(/[أإآٱ]/g,'ا').replace(/[ىی]/g,'ي').replace(/ک/g,'ك').replace(/[ةۀ]/g,'ه').replace(/ؤ/g,'و').replace(/ئ/g,'ي').replace(/ء/g,'').replace(/\u200c/g,'');
 s=s.replace(/[^\p{L}\p{N}{} ]/gu,' ').replace(/\s+/g,' ').trim();
 if(l==='ar')s=s.replace(/(\S{3})ا(?= |$)/g,'$1'); /* tenvin elifi: ريالا = ريال */
 if(l==='fa')s=s.replace(/(^| )(ن?مي) (?=\S)/g,'$1$2');
 return s}
/* Halk ağzı: söylenen yaygın sözler listedeki karşılığına çevrilir (yalnız aramada) */
var AGIZ={tr:{'nerde':'nerede','burda':'burada','orda':'orada','şurda':'şurada','nerden':'nereden','burdan':'buradan','bi':'bir','nası':'nasıl','istiyom':'istiyorum','gidiyom':'gidiyorum','geliyom':'geliyorum','bilmiyom':'bilmiyorum'},ar:{'وين':'اين','فين':'اين','رايح':'تذهب','ابغي':'اريد','ابي':'اريد','عاوز':'اريد','ايش':'ما','وش':'ما','تبغي':'تريد','فلوس':'نقود','مويه':'ماء','كويس':'بخير'},fa:{'چنده':'چند است','ميخوام':'ميخواهم','ميخواي':'ميخواهي','ميرين':'ميرويد','ميريد':'ميرويد','ميري':'ميروي','خوبين':'خوبيد','اينجاس':'اينجاست','نميدونم':'نميدانم','ميدونم':'ميدانم','ممنون':'متشكرم'}};
function agiz(s,l){var A=AGIZ[l];return A?s.split(' ').map(function(w){return Object.prototype.hasOwnProperty.call(A,w)?yalin(A[w],l):w}).join(' '):s}
function kok(w,l){if(/^\d|\{/.test(w))return w;if(l==='tr')return w.slice(0,5);if(l==='ar'){w=w.replace(/^(?:[وفبل](?=ال))?ال(?=..)/,'');return w.slice(0,5)}if(l==='en')return w.replace(/(ing|ed|es|s)$/,'').slice(0,6)||w;return w.slice(0,5)}
function dolgusuz(s,l){(l==='ar'?['من فضلك','لو سمحت']:l==='en'?['excuse me']:[]).forEach(function(k){s=s.replace(k,' ')});
 var D=DOLGU[l].split(' ');if(l==='ar'||l==='en')D=l==='ar'?['يا','اخي']:['please','sir','madam'];
 var r=s.split(' ').filter(function(w){return w&&D.indexOf(w)<0}).join(' ');return r||s.trim()}
/* Büyük arşiv parçalıdır: cümle en seyrek iki kökünün parçasında durur (tools/tercuman/arsiv.mjs aynı kodu kullanır) */
function kokleri(s,l){var k={};dolgusuz(yalin(s,l),l).split(' ').forEach(function(w){if(w)k[kok(w,l)]=1});return Object.keys(k)}
function parcaNo(w,p){var h=7;for(var i=0;i<w.length;i++)h=(h*31+w.charCodeAt(i))%1000003;return h%p}
function uclu(s){var o={},n=0;s=' '+s+' ';for(var i=0;i<s.length-2;i++){var k=s.substr(i,3);if(!o[k]){o[k]=1;n++}}return{o:o,n:n}}
/* Dizin parça parça kurulur; telefon donmasın (her parça en çok ~12 ms) */
/* setTimeout her turda en az 4 ms bekletir; ileti kanalı bekletmez, ekran yine arada çizilir */
function sonra(f){if(!window.MessageChannel)return setTimeout(f,0);var c=new MessageChannel();c.port1.onmessage=function(){c.port1.close();f()};c.port2.postMessage(0)}
function dizin(L,l,y){var I={},T=[],E=new Map(),i=0;
 return new Promise(function(tm){(function sira(){var z=performance.now();
  while(i<L.length){var s=dolgusuz(yalin(L[i][y],l),l),k={};s.split(' ').forEach(function(w){k[kok(w,l)]=1});k=Object.keys(k);k.forEach(function(w){(Object.prototype.hasOwnProperty.call(I,w)?I[w]:I[w]=[]).push(i)});T.push({s:s,k:k});if(!E.has(s))E.set(s,i);i++;if(!(i%40)&&performance.now()-z>12)break}
  if(i<L.length)sonra(sira);else tm({T:T,I:I,E:E,N:L.length})})()})}
function hazir(o,l){return o.y[l]||(o.y[l]=dizin(o.L,l,l==='tr'?0:1).then(function(D){o.D[l]=D;return D}))}
function yukle(l){if(V[l])return V[l];
 return V[l]=fetch('data/tercuman/'+l+'.json?v='+SURUM).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(j){
  var L=[];j.k.forEach(function(g){g[1].forEach(function(c){L.push(c)})});j.s.forEach(function(g){g[1].forEach(function(c){L.push(c)})});var o={k:j.k.concat(j.s),acik:j.k.length,oz:L.length,L:L,y:{},D:{}};o.kl=L.length;setTimeout(function(){hazir(o,'tr').then(function(){return hazir(o,l)}).then(function(){ustAl(l)})},300);return o}).catch(function(e){delete V[l];throw e})}
/* Arşiv: ders, hikâye, okuma metni, roman, sözlük ve Tatoeba cümleleri. Sorulan cümlenin en seyrek üç kökünün parçası iner. */
var UST={},PRC={};
function jal(u){return PRC[u]||(PRC[u]=fetch(u+'?v='+SURUM).then(function(r){if(!r.ok)throw 0;return r.json()}).catch(function(e){delete PRC[u];throw e}))}
function ustAl(dl){return UST[dl]||(UST[dl]=jal('data/tercuman/a/'+dl+'/m.json').then(function(m){[0,1].forEach(function(y){var o=Object.create(null);m['y'+y].split(' ').forEach(function(w,i){o[w]=i+1});m[y]=o});return m}).catch(function(e){delete UST[dl];throw e}))}
function arsiv(dl,metin,l){var y=l==='tr'?0:1;return ustAl(dl).then(function(m){var S=m[y],K=kokleri(agiz(yalin(metin,l),l),l).sort(function(a,b){return(S[b]||1e9)-(S[a]||1e9)||(a<b?-1:1)}).slice(0,3),N={};
  K.forEach(function(w){N[parcaNo(w,m.p)]=1});
  return Promise.all(Object.keys(N).map(function(n){return jal('data/tercuman/a/'+dl+'/'+y+'-'+n+'.json')})).then(function(P){
   var ks={},g={},C=[],T=[];K.forEach(function(w){ks[w]=1});
   P.forEach(function(p){p.forEach(function(c){var a=c[0]+'|'+c[1];if(g[a])return;g[a]=1;if(kokleri(c[y],l).some(function(w){return ks[w]}))(c[2]?T:C).push(c)})});
   var e={oz:0,L:C.concat(T),kl:C.length,y:{},D:{}};return hazir(e,l).then(function(){return ara(e,metin,l)})})})}
/* Aynı anlamı veren söyleyişler: "su istiyor musun" = "su istiyor musunuz", "ben su istiyorum" = "su istiyorum". Olumlu/olumsuz ve soru hâli değişmez. */
function cesit(s,l){var A=[s],R=l==='tr'?[[/^(ben|biz|siz|sen) /,''],[/ (musun|misin|mısın|müsün)$/,function(a,m){return' '+m+{u:'uz',i:'iz','ı':'ız','ü':'üz'}[m[1]]}],[/([dt])([ıiuü])n (m[ıiuü])$/,'$1$2n$2z $3'],[/(^| )bir /,'$1'],[/ (gerek|gerekiyor)$/,' lazım'],[/ istiyor musunuz$/,' ister misiniz'],[/^haydi /,'hadi '],[/ isterim$/,' istiyorum']]:l==='ar'?[[/^انا /,'']]:l==='fa'?[[/^من /,'']]:[[/^i would like/,'i want'],[/^id like/,'i want'],[/^(could|may) i /,'can i ']];
 R.forEach(function(r){A.slice().forEach(function(x){var y=x.replace(r[0],r[1]);if(y!==x&&y&&A.indexOf(y)<0)A.push(y)})});return A}
/* Telefondaki listede aynısı var mı (dizin hazırken anında) */
function telefonda(o,metin,l){var D=o.D[l];if(!D)return null;var C=cesit(dolgusuz(agiz(yalin(metin,l),l),l),l);
 for(var j=0;j<C.length;j++){var q=C[j],n=q.match(/\d+/g)||[],i=D.E.get(q),v='';if(i===undefined&&n.length===1){i=D.E.get(q.replace(/\d+/,'{n}'));v=n[0]}
  if(i!==undefined&&(v||o.L[i][0].indexOf('{n}')<0))return[o.L[i][0].replace('{n}',v),o.L[i][1].replace('{n}',v)]}return null}
/* Önce telefondaki yolculuk cümleleri; aynısı yoksa arşiv de katılır */
function bul(o,metin,l){return hazir(o,l).then(function(){var t=telefonda(o,metin,l);if(t)return{a:t,b:[]};var r=ara(o,metin,l);if(r.a)return r;
  return arsiv(d,metin,l).catch(function(){return null}).then(function(x){if(!x)return r;if(x.a)return x;var g={},b=[],y=l==='tr'?0:1;
   r.b.concat(x.b).sort(function(p,q){return q.p-p.p}).forEach(function(c){if(!g[c[y]]&&b.length<5){g[c[y]]=1;b.push(c)}});return{a:null,b:b}})})}
function ara(o,metin,l){ /* l: söylenen dil */
 var y=l==='tr'?0:1,D=o.D[l],q=dolgusuz(agiz(yalin(metin,l),l),l),say=(q.match(/\d+/g)||[]);if(!q)return{a:null,b:[]};
 var I=function(w){return Object.prototype.hasOwnProperty.call(D.I,w)?D.I[w]:[]},qs=say.length?q.replace(/\d+/,'{n}'):q,ks={},agir=function(w){return Math.log(1+D.N/((I(w)).length||.5))};
 qs.split(' ').forEach(function(w){ks[kok(w,l)]=1});ks=Object.keys(ks);
 var top=0,P={},tekk=qs.indexOf(' ')<0;ks.forEach(function(w){var a=agir(w);top+=a;I(w).forEach(function(i){P[i]=(P[i]||0)+a})});
 var u=uclu(qs),S=[],doldur=function(i){var c=D.sonuc=[o.L[i][0],o.L[i][1]];return say.length?[c[0].replace('{n}',say[0]),c[1].replace('{n}',say[0])]:c};
 for(var i in P){i=+i;if(i>=o.kl&&!tekk)continue;var t=D.T[i],kn=t.s.indexOf('{n}')>=0;if(kn!==(say.length>0)&&(kn||P[i]<top*.5))continue;
  if(!kn&&say.length&&say.some(function(n){return(' '+t.s+' ').indexOf(' '+n+' ')<0}))continue;
  if(t.s===qs||t.s===q){if(!kn||say.length===1)return{a:doldur(i),b:[]}}
  var tt=0;t.k.forEach(function(w){tt+=agir(w)});var f=2*P[i]/(top+tt);if(f<.3)continue;
  var v=uclu(t.s),e=0;for(var k in u.o)if(v.o[k])e++;var dc=2*e/(u.n+v.n);S.push([.55*f+.45*dc+(i<o.oz?.07:0),i])}
 S.sort(function(a,b){return b[0]-a[0]});var b=[],g={};
 S.some(function(s){if(s[0]<.42||b.length>3)return true;if(s[0]<S[0][0]-.28)return true;var c=doldur(s[1]);if(!g[c[y]]){g[c[y]]=1;c.p=s[0];b.push(c)}return false});
 return{a:null,b:b}}

/* ---- Ses: önce telefonun kendi sesi, yoksa uygulamanın ses hattı (/api/ses, Arapça ve Farsça) ---- */
var sy=window.speechSynthesis||null,AU=new Audio(),tok=0,SESSIZ='data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA=';
if(sy)try{sy.getVoices();sy.addEventListener('voiceschanged',function(){})}catch(e){}
function sus(){tok++;AU.onerror=AU.onended=null;try{AU.pause()}catch(e){}if(sy)try{sy.cancel()}catch(e){}}
function ac(){if(ac.ok)return;ac.ok=1;try{AU.src=SESSIZ;var p=AU.play();if(p)p.catch(function(){})}catch(e){}}
function oku(metin,l){sus();var t=tok,ses=sy?(sy.getVoices()||[]).filter(function(v){return v.lang.toLowerCase().replace('_','-').indexOf(l)===0})[0]:null;
 function cihaz(){if(t!==tok)return;if(!sy||(!ses&&(l==='ar'||l==='fa'))){toast('Ses şu an alınamadı');return}var u=new SpeechSynthesisUtterance(metin);u.lang=ses?ses.lang:DIL[l].kod;if(ses)u.voice=ses;u.rate=.92;sy.speak(u)}
 if(ses||l==='tr'||l==='en'){cihaz();return}
 AU.onerror=function(){if(t===tok)toast(navigator.onLine===false?'Ses için internet gerekli':'Ses şu an alınamadı')};
 AU.src=(window.mihrabApi?window.mihrabApi+'/':'')+'api/ses?d='+l+'&v=m&t='+encodeURIComponent(metin);var p=AU.play();
 if(p)p.catch(function(e){if(t===tok&&e&&e.name==='NotAllowedError')toast('Dinlemek için hoparlöre dokunun')})}

/* ---- Ekran ---- */
var soru=0,K=$('#terc'),son=null,rec=null,yon=PR?false:LS.get('mihrab.terc',{}).yon!==0;
function dilY(y){return y?d:'tr'}
function pen(y){var l=dilY(y),D=DIL[l];return'<section class="pn '+(y?'kar':'ben')+'" data-y="'+y+'" lang="'+l+'" dir="'+(l==='ar'||l==='fa'?'rtl':'ltr')+'"><div class="et"><b>'+D.ad+'</b></div><div class="mt" aria-live="polite"></div>'+
 '<form class="yz" hidden><input class="gir" enterkeyhint="go" autocomplete="off" maxlength="160" placeholder="'+esc(D.gir)+'" aria-label="'+esc(D.gir)+'"></form>'+
 '<div class="al"><button type="button" class="kc" data-i="yaz">'+D.yaz+'</button><button type="button" class="mik" data-i="mik" aria-label="'+D.kon+'">'+IK.mik+'</button><button type="button" class="kc" data-i="cum">'+D.cum+'</button></div></section>'}
function kutu(y){return $('.pn[data-y="'+y+'"]',K)}
function ipucu(y,m,c){$('.mt',kutu(y)).innerHTML='<p class="ip'+(c?' '+c:'')+'">'+esc(m)+'</p>'}
function ciz(){sus();recDur();son=null;K.innerHTML=pen(1)+pen(0);K.classList.toggle('ters',yon);
 [0,1].forEach(function(y){ipucu(y,DIL[dilY(y)].yer)});
 $$('.dl button').forEach(function(b){var o=b.dataset.d===d;b.classList.toggle('on',o);b.setAttribute('aria-pressed',o)});
 $('#yon').setAttribute('aria-pressed',yon);yukle(d).catch(function(){ipucu(0,'Cümleler inemedi. İnternetinizi kontrol edip sayfayı yenileyin.')})}
/* c: [tr,x]; y: söyleyen pencere */
function goster(c,y){soru++;son={c:c,y:y};[0,1].forEach(function(p){var D=DIL[dilY(p)],m=$('.mt',kutu(p));
  m.innerHTML='<p class="cm'+(c[p].length>60?' uz':'')+'">'+esc(c[p])+'</p><button type="button" class="tk" data-i="tek" aria-label="'+esc(D.tek)+'">'+IK.ses+'</button>'});
 oku(c[1-y],dilY(1-y))}
function coz(metin,y,oteki){metin=metin.trim();if(!metin)return;var l=dilY(y),D=DIL[l];
 var sor=metin,sira_=++soru;ipucu(y,'“'+metin+'”','dn');
 yukle(d).then(function(o){return bul(o,sor,l).then(function(r){ /* tanımanın öteki tahminleri listede varsa öneri olarak başa gelir, kendiliğinden okunmaz */
  if(!r.a)(oteki||[]).slice().reverse().forEach(function(m){var t=telefonda(o,m,l);if(t){r.b=[t].concat(r.b.filter(function(c){return c[y]!==t[y]})).slice(0,5)}});return r})}).then(function(r){if(l!==dilY(y)||sira_!==soru)return;if(r.a)return goster(r.a,y);
  if(son){son=null;ipucu(1-y,DIL[dilY(1-y)].yer)}var m=$('.mt',kutu(y));m._b=r.b;m.innerHTML='<p class="dy">“'+esc(metin)+'”</p>'+(r.b.length?'<p class="sr">'+D.bunu+'</p><div class="ad">'+r.b.map(function(c,i){return'<button type="button" data-i="sec" data-n="'+i+'">'+esc(c[y])+'</button>'}).join('')+'</div>':'<p class="ip">'+esc(D.yok)+'</p>')})
 .catch(function(){ipucu(y,D.ag,'ht')})}
var SR=window.SpeechRecognition||window.webkitSpeechRecognition;
function recDur(){if(rec){var r=rec;rec=null;r.onresult=r.onerror=r.onend=null;try{r.abort()}catch(e){}}$$('.mik',K).forEach(function(b){b.classList.remove('ac');b.innerHTML=IK.mik;b.setAttribute('aria-label',DIL[dilY(+b.closest('.pn').dataset.y)].kon)})}
function konus(y){var D=DIL[dilY(y)],k=kutu(y),b=$('.mik',k);if(b.classList.contains('ac')){if(rec)try{rec.stop()}catch(e){}return}
 recDur();sus();ac();if(!SR){ipucu(y,D.cihaz);yazAc(y);return}
 var r=rec=new SR(),bul='',hata='',oteki=[],bekle=0;r.lang=D.kod;r.interimResults=true;r.maxAlternatives=4;r.continuous=false;
 if(son){son=null;ipucu(1-y,DIL[dilY(1-y)].yer)} ipucu(y,D.dinle,'dn');b.classList.add('ac');b.innerHTML=IK.dur;b.setAttribute('aria-label',D.dur);
 r.onresult=function(e){bul='';for(var i=0;i<e.results.length;i++)bul+=e.results[i][0].transcript;ipucu(y,bul,'dn');clearTimeout(bekle);
  var s=e.results[e.results.length-1],m=bul;if(e.results.length===1){oteki=[];for(i=1;i<s.length;i++)oteki.push(s[i].transcript)}else oteki=[];
  if(!m.trim())return;if(s.isFinal&&s[0].confidence>0)return bitir(); /* Android ara sonuca da "son" der, güveni 0'dır */
  /* Söz durdu ve cümle listede aynen var: telefonun "bitti" demesi beklenmez */
  bekle=setTimeout(function(){yukle(d).then(function(o){if(rec===r&&bul===m&&telefonda(o,m,dilY(y)))bitir()}).catch(function(){})},m.trim().indexOf(' ')<0?1000:600)};
 function bitir(){if(rec!==r)return;var m=bul;clearTimeout(bekle);recDur();coz(m,y,oteki)}
 r.onerror=function(e){hata=e.error};
 r.onend=function(){if(rec!==r)return;if(bul.trim())return bitir();recDur();
  ipucu(y,hata==='not-allowed'||hata==='service-not-allowed'?D.izin:hata==='network'?D.ag:hata==='language-not-supported'?D.cihaz:D.duy)};
 try{r.start()}catch(e){recDur();ipucu(y,D.cihaz)}}
function yazAc(y){var f=$('.yz',kutu(y));f.hidden=!f.hidden;if(!f.hidden)$('input',f).focus()}
K.addEventListener('submit',function(e){e.preventDefault();var k=e.target.closest('.pn'),i=$('input',e.target),v=i.value;if(!v.trim())return;ac();recDur();i.value='';i.blur();e.target.hidden=true;coz(v,+k.dataset.y)});
K.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var k=b.closest('.pn'),y=+k.dataset.y,i=b.dataset.i;
 if(i==='mik')konus(y);else if(i==='yaz'){recDur();yazAc(y)}else if(i==='cum'){recDur();sus();liste(y)}
 else if(i==='tek'&&son){ac();recDur();oku(son.c[y],dilY(y))}else if(i==='sec'){ac();goster($('.mt',k)._b[+b.dataset.n],y)}});

/* ---- Cümleler (konu konu, seçenin kendi dilinde) ve Diyaloglar (ders ve kelime ünitelerimizden; Türkçe pencereden açılır) ---- */
var W=$('#clist'),acik=0,DV={},SEV={e:'Başlangıç',a1:'A1',a2:'A2',b1:'B1',b2:'B2',b2p:'B2+',c1:'C1',c2:'C2'},sv='';
function baslik(ad,geri){return'<div class="cb">'+(geri?'<button type="button" data-g2 aria-label="Diyaloglara dön">‹</button>':'')+'<b>'+esc(ad)+'</b><button type="button" data-x aria-label="Kapat">✕</button></div>'}
function sekme(i){return'<div class="ct" role="group"><button type="button" data-s="0" aria-pressed="'+(i===0)+'">Cümleler</button><button type="button" data-s="1" aria-pressed="'+(i===1)+'">Diyaloglar</button></div>'}
function liste(y){var l=dilY(y);yukle(d).then(function(o){W.className='cl'+(y&&yon?' ters':'');W.setAttribute('dir',l==='ar'||l==='fa'?'rtl':'ltr');W.lang=l;
  W.innerHTML=baslik(DIL[l].cum)+(y?'':sekme(0))+'<div class="cg">'+o.k.map(function(g,gi){if(gi>=o.acik)return y?'':'<button type="button" class="gb" data-ac="'+gi+'" aria-expanded="false"><b>'+esc(g[0])+'</b><span>'+g[1].length+' cümle</span></button><div class="gl" hidden></div>';var L=g[1].map(function(c,i){return c[0].indexOf('{n}')<0?'<button type="button" data-g="'+gi+'" data-n="'+i+'">'+esc(c[y])+'</button>':''}).join('');return(y?'':'<h2>'+esc(g[0])+'</h2>')+'<div>'+L+'</div>'}).join('')+(y?'':'<p class="ky">Cümleler el-Mihrâb’ın ders, hikâye, okuma metni, roman ve sözlüklerindendir. Bir kısmı <a href="https://tatoeba.org" target="_blank" rel="noopener">Tatoeba</a> gönüllülerinindir (<a href="https://creativecommons.org/licenses/by/2.0/fr/deed.tr" target="_blank" rel="noopener">CC BY 2.0 FR</a>); içlerinden seçme yapılmıştır.</p>')+'</div>';
  W.hidden=false;W._=[o,y];if(!acik){acik=1;history.pushState({cl:1},'')}$('[data-x]',W).focus()}).catch(function(){ipucu(y,DIL[l].ag,'ht')})}
function diyalogAl(){var l=d;return DV[l]||(DV[l]=fetch('data/tercuman/diyalog-'+l+'.json?v='+SURUM).then(function(r){if(!r.ok)throw 0;return r.json()}).catch(function(e){delete DV[l];throw e}))}
function diyaloglar(){W.innerHTML=baslik(DIL[d].tr+' diyaloglar')+sekme(1)+'<div class="cg"><p class="ip">Yükleniyor…</p></div>';
 diyalogAl().then(function(D){if(!acik||!$('[data-s="1"][aria-pressed=true]',W))return;var S=[];D.forEach(function(g){if(S.indexOf(g[0])<0)S.push(g[0])});if(S.indexOf(sv)<0)sv=S.indexOf('a1')<0?S[0]:'a1';
  $('.cg',W).innerHTML='<div class="sv">'+S.map(function(x){return'<button type="button" data-v="'+x+'" aria-pressed="'+(x===sv)+'">'+(SEV[x]||x)+'</button>'}).join('')+'</div><div>'+D.map(function(g,i){return g[0]===sv?'<button type="button" data-dy="'+i+'"><b>'+esc(g[1])+'</b><small>'+esc(g[2])+'</small></button>':''}).join('')+'</div>'})
 .catch(function(){var c=$('.cg',W);if(c)c.innerHTML='<p class="ip">Diyaloglar inemedi. İnternetinizi kontrol edin.</p>'})}
function diyalogAc(i){diyalogAl().then(function(D){var g=D[i],fa=d!=='en';W.innerHTML=baslik(g[1],1)+'<div class="cg dg2"><p class="ip">'+esc(g[2])+'</p>'+g[3].map(function(r,n){return'<button type="button" class="ds" data-ds="'+n+'"><small>'+esc(r[0])+'</small><span class="yb2" lang="'+d+'"'+(fa?' dir="rtl"':'')+'>'+esc(r[1])+'</span><span>'+esc(r[2])+'</span></button>'}).join('')+'</div>';W._d=g;acik=2;history.pushState({cl:2},'');$('[data-g2]',W).focus()})}
function kapat(geri){if(!acik)return;var n=acik;acik=0;W.hidden=true;sus();if(!geri)history.go(-n)}
W.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var t=b.dataset;
 if(t.ac){var o=W._[0],gl=b.nextElementSibling;gl.hidden=!gl.hidden;b.setAttribute('aria-expanded',!gl.hidden);if(!gl.innerHTML)gl.innerHTML=o.k[+t.ac][1].map(function(c,i){return'<button type="button" data-g="'+t.ac+'" data-n="'+i+'">'+esc(c[0])+'</button>'}).join('');return}
 if(t.s==='0')return liste(0);if(t.s==='1')return diyaloglar();if(t.v){sv=t.v;return diyaloglar()}if(t.dy)return diyalogAc(+t.dy);if('g2'in t)return history.back();
 if(t.ds){ac();$$('.ds',W).forEach(function(x){x.classList.toggle('on',x===b)});return oku(W._d[3][+t.ds][1],d)}
 kapat();if(t.g){ac();goster(W._[0].k[+t.g][1][+t.n],W._[1])}});
addEventListener('popstate',function(){if(acik===2){acik=1;sus();diyaloglar()}else kapat(true)});
addEventListener('keydown',function(e){if(e.key==='Escape')kapat()});
addEventListener('pagehide',function(){recDur();sus()});

function sakla(){if(!PR)LS.set('mihrab.terc',{d:d,yon:yon?1:0})}
$$('.dl button').forEach(function(b){b.onclick=function(){d=b.dataset.d;sakla();ciz()}});
$('#yon').onclick=function(){yon=!yon;sakla();K.classList.toggle('ters',yon);this.setAttribute('aria-pressed',yon)};
if(PR){$('.dl').hidden=true;$('#tb').textContent=DIL[d].tr+' – Türkçe';document.title=DIL[d].tr+' – Türkçe Konuşma | el-Mihrâb'}
ciz();window.__terc={yukle:yukle,ek:function(o,l){return ustAl(l)},ara:function(o,t,l,dl){if(dl)d=dl;return bul(o,t,l)}};
})();
