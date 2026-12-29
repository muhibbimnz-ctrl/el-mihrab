/* el-Mihrâb Tercüman: iki pencereli karşılıklı konuşma (Türkçe ↔ Arapça / Farsça / İngilizce).
   Söylenen cümle kendi listemizde (data/tercuman, üreten tools/tercuman/derle.py) aynen varsa hemen okunur; yoksa /api/ceviri (Workers AI) çevirir.
   İnternet ya da hizmet yoksa söz bilinen parçalara bölünür ya da anlamı değişmeyen en yakın cümle alınır (yakin). Seçim sorulmaz.
   İki görünüm: sohbet (balonlar, altta iki mikrofon) ve karşılıklı (yon; üst yarı karşıdakine döner).
   ?d=ar|fa|en dil · ?p Diller'den açılan konuşma (dil sabit): kartlı ekran; düğmeye basınca dinler, yeniden basınca çevirir (bas) */
(function(){'use strict';
var P=new URLSearchParams(location.search),PR=P.has('p'),SURUM=9;
var DIL={tr:{ad:'Türkçe',kod:'tr-TR',yer:'Mikrofona dokun, konuş',dinle:'Dinliyorum…',yok:'Bunu çeviremedim. Daha kısa söyleyin.',dig:'Diğer',yaz:'Yaz',gir:'Cümleyi yazın',cum:'Cümleler',tek:'Tekrar oku',kon:'Konuş',dur:'Durdur',duy:'Ses anlaşılmadı, bir daha deneyin.',izin:'Mikrofon izni verilmedi. Yazarak da kullanabilirsiniz.',cihaz:'Bu tarayıcı konuşmayı yazıya çeviremiyor. Yazarak kullanın.',ag:'Konuşmayı anlamak için internet gerekli.'},
 ar:{ad:'العربية',tr:'Arapça',kod:'ar-SA',yer:'اِلْمَسِ المِيكرُوفُونَ وَتَكَلَّمْ',dinle:'أستمع…',yok:'لم أستطع ترجمتها. قل جملة أقصر.',dig:'المزيد',yaz:'اكتب',gir:'اكتب الجملة',cum:'الجمل',tek:'أعد القراءة',bit:'اضغط عند الانتهاء',kon:'تكلم',dur:'توقف',duy:'لم أسمع جيدًا، حاول مرة أخرى.',izin:'لا يوجد إذن للميكروفون. يمكنك الكتابة.',cihaz:'هذا المتصفح لا يدعم التعرف على الكلام. استخدم الكتابة.',ag:'يلزم الاتصال بالإنترنت.'},
 fa:{ad:'فارسی',tr:'Farsça',kod:'fa-IR',yer:'میکروفون را لمس کنید و صحبت کنید',dinle:'گوش می‌دهم…',yok:'نتوانستم ترجمه کنم. کوتاه‌تر بگویید.',dig:'بیشتر',yaz:'بنویسید',gir:'جمله را بنویسید',cum:'جمله‌ها',tek:'دوباره بخوان',bit:'پایان: دوباره بزنید',kon:'صحبت',dur:'توقف',duy:'صدا واضح نبود، دوباره امتحان کنید.',izin:'اجازهٔ میکروفون داده نشد. می‌توانید بنویسید.',cihaz:'این مرورگر گفتار را تشخیص نمی‌دهد. بنویسید.',ag:'اینترنت لازم است.'},
 en:{ad:'English',tr:'İngilizce',kod:'en-US',yer:'Tap the microphone and speak',dinle:'Listening…',yok:'I could not translate that. Please say it shorter.',dig:'More',yaz:'Type',gir:'Type the sentence',cum:'Sentences',tek:'Read again',bit:'Tap when done',kon:'Speak',dur:'Stop',duy:'I couldn’t hear that, please try again.',izin:'Microphone permission was not given. You can type instead.',cihaz:'This browser cannot recognise speech. Please type.',ag:'An internet connection is needed.'}};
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
  var L=[];j.k.forEach(function(g){g[1].forEach(function(c){L.push(c)})});j.s.forEach(function(g){g[1].forEach(function(c){L.push(c)})});var o={kn:j.k.reduce(function(n,g){return n+g[1].length},0),k:j.k.concat(j.s),acik:j.k.length,oz:L.length,L:L,y:{},D:{}};o.kl=L.length;setTimeout(function(){hazir(o,'tr').then(function(){return hazir(o,l)}).then(function(){ustAl(l)})},300);return o}).catch(function(e){delete V[l];throw e})}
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
var SAYI={'iki':2,'üç':3,'dört':4,'beş':5,'altı':6,'yedi':7,'sekiz':8,'dokuz':9,'on':10,'yirmi':20,'otuz':30,'kırk':40,'elli':50,'altmış':60,'yetmiş':70,'seksen':80,'doksan':90,'yüz':100,'bin':1000};
function sayiya(s){var o=[],t=0,b=0,v=0;s.split(' ').concat('').forEach(function(w){var n=SAYI[w]||(v&&w==='bir'?1:0);if(n){v=1;if(n===1000){t+=(b||1)*1000;b=0}else if(n===100)b=(b||1)*100;else b+=n}else{if(v)o.push(t+b);t=b=v=0;if(w)o.push(w)}});return o.join(' ')}
function cesit(s,l){var A=[s],R=l==='tr'?[[/^.*$/,sayiya],[/ (?:kardeşim|abi|abla|hocam|amca|teyze)$/,''],[/^(?:kardeşim|abi|abla|hocam|amca|teyze) /,''],[/ bırak$/,' bırakın'],[/^(ben|biz|siz|sen) /,''],[/^(bana|bize) /,''],[/^biraz (?=indirim)/,''],[/^beni (.+) götür(?:ün|ür müsün|ür müsünüz)?$/,'$1 götürün beni'],[/ indirim (?:yap|yapın|olur mu|yok mu|var mı|yapar mısın)$/,' indirim yapar mısınız'],[/^indirim (?:yap|yapın|olur mu|yok mu|var mı)$/,'indirim yapar mısınız'],[/ (musun|misin|mısın|müsün)$/,function(a,m){return' '+m+{u:'uz',i:'iz','ı':'ız','ü':'üz'}[m[1]]}],[/([dt])([ıiuü])n (m[ıiuü])$/,'$1$2n$2z $3'],[/(^| )bir /,'$1'],[/ (gerek|gerekiyor|gerekli)$/,' lazım'],[/ (?:ver|verin|versene|verir|verebilir) ?(?:misin|misiniz)?$/,' verir misiniz'],[/ verir misiniz$/,' istiyorum'],[/ (?:alayım|alalım|rica ediyorum|rica edeyim|rica edecektim|istiyordum|isteyecektim|olsun lütfen)$/,' istiyorum'],[/nasıl (?:gidilir|gidebilirim|gideceğim|gidebiliriz|gideriz|gidiliyor)$/,'nasıl giderim'],[/nereden (?:alırım|bulurum|bulabilirim|alabiliriz|satın alabilirim|alacağım)$/,'nereden alabilirim'],[/(?:nun|nın|nin|nün)? (?:fiyatı ne kadar|fiyatı ne|fiyatı nedir|kaç para|kaça|kaç lira|kaç riyal|ne kadar tutar)$/,' ne kadar'],[/ (?:ne tarafta|nerde|nerededir|nerdedir)$/,' nerede'],[/ acıyor$/,' ağrıyor'],[/ (?:bulunur mu|bulunuyor mu|mevcut mu)$/,' var mı'],[/^şu /,'bu '],[/ istiyor musunuz$/,' ister misiniz'],[/^haydi /,'hadi '],[/ isterim$/,' istiyorum']]:l==='ar'?[[/^انا /,'']]:l==='fa'?[[/^من /,'']]:[[/^i would like/,'i want'],[/^id like/,'i want'],[/^(could|may) i /,'can i ']];
 R.forEach(function(r){A.slice().forEach(function(x){var y=x.replace(r[0],r[1]);if(y!==x&&y&&A.indexOf(y)<0)A.push(y)})});return A}
/* Telefondaki listede aynısı var mı (dizin hazırken anında) */
function telefonda(o,metin,l,k){var D=o.D[l];if(!D)return null;var C=cesit(dolgusuz(agiz(yalin(metin,l),l),l),l);
 for(var j=0;j<C.length;j++){var q=C[j],n=q.match(/\d+/g)||[],i=D.E.get(q),v='';if(i===undefined&&n.length===1){i=D.E.get(q.replace(/\d+/,'{n}'));v=n[0]}
  if(i!==undefined&&(!k||i<o.kn)&&(v||o.L[i][0].indexOf('{n}')<0))return[o.L[i][0].replace('{n}',v),o.L[i][1].replace('{n}',v)]}return null}
/* Uzun söz bilinen cümlelere bölünür: "merhaba otel nerede" = "Merhaba." + "Otel nerede?" Her söz karşılanmalı; tek kelimelik parça yalnız elle yazılan konulardan olur. */
function parcala(o,metin,l){var W=dolgusuz(agiz(yalin(metin,l),l),l).split(' '),n=W.length,B=[[]],BAG={tr:'ve ama',ar:'و ثم',fa:'و اما',en:'and but'}[l].split(' ');if(n<2||n>24)return null;
 for(var i=1;i<=n;i++){if(B[i-1]&&BAG.indexOf(W[i-1])>=0&&i<n)B[i]=B[i-1];for(var j=Math.max(0,i-9);j<i;j++)if(B[j]&&B[j].length<5&&(!B[i]||B[j].length+1<B[i].length)){var t=telefonda(o,W.slice(j,i).join(' '),l,i-j<2);if(t)B[i]=B[j].concat([t])}}
 return B[n]&&B[n].length?[B[n].map(function(c){return c[0]}).join(' '),B[n].map(function(c){return c[1]}).join(' ')]:null}
/* Aynısı yoksa: söylenenle aynı anlamı taşıyan en yakın cümle. Cümlede söylenmemiş söz olamaz; olumsuzluk, soru ve sayı sözü düşürülemez; kelime yerine başka kelime geçemez. NOTR: düşebilen söz; EKLI: cümlede fazladan durabilen söz. */
var NOTR={tr:'ben biz sen siz bana bize bir tane hadi ya yani işte peki abi abla kardeşim hocam amca teyze çok biraz de da ki o zaman şimdi hemen',ar:'انا انت يا اخي جدا الان هنا',fa:'من شما خيلي الان اينجا',en:'the a an some very now here just'};
var EKLI='ben biz siz sen bana bir de da انا من the a an'.split(' ');
var KRITIK={tr:/^(değil.*|yok.*|var.*|ne|neden|niye|niçin|nasıl|nere.*|kaç.*|kim.*|hangi.*|hiç|m[ıiuü](?:y[ıiuü][mz]|s[ıiuü]n.*)?|.*s[ıiuü]z|.*\d.*|iki|üç|dört|beş|altı|yedi|sekiz|dokuz|on|yirmi|otuz|kırk|elli|yüz|bin|yarım|buçuk|dışında|hariç|önce|sonra|dün|yarın|kadar|için)$/,ar:/^(لا|ما|لم|لن|ليس.*|غير|بدون|هل|اين|متي|كم|بكم|كيف|من|لماذا|ماذا|قبل|بعد|امس|غدا|.*\d.*)$/,fa:/^(نه|نيست.*|ندار.*|نمي.*|چه|چرا|کجا.*|كجا.*|كي|چند.*|آيا|ايا|بدون|قبل|بعد|ديروز|فردا|.*\d.*)$/,en:/^(not|no|never|without|what|where|when|who|how|why|which|is|are|do|does|did|can|will|before|after|yesterday|tomorrow|.*\d.*)$/};
function uyar(m,t,l){var N=NOTR[l].split(' '),Q=m.split(' '),son=Q[Q.length-1],T=dolgusuz(yalin(t,l),l).split(' '),dus=0,ds=0,ts=0,top=0;
 if(T.length<2&&Q.length>1)return -1;
 T=T.filter(function(w){var i=Q.indexOf(w);if(i<0)return true;Q.splice(i,1);if(N.indexOf(w)<0){top+=w.length;ts++}return false});
 T=T.filter(function(w){return EKLI.indexOf(w)<0});
 if(T.length)return -1;
 if(l==='tr'&&Q.length&&N.indexOf(son)<0&&Q.indexOf(son)>=0)return -1;
 for(var i=0;i<Q.length;i++){if(KRITIK[l].test(Q[i]))return -1;if(N.indexOf(Q[i])<0){dus+=Q[i].length;ds++}}
 return !ts||dus>top*.45||ds*2>ts?-1:1-dus/(top+dus)}
function ayniYon(a,b,l){var f=function(s){return yalin(s,l).split(' ').filter(function(w){return KRITIK[l].test(w)||l==='tr'&&/m[ıiuüae](yor|d[ıi]|y[ae]|m |z$)/.test(w)}).length};return f(a)===f(b)}
function yakin(b,metin,l){var y=l==='tr'?0:1,s=null,e=0;cesit(dolgusuz(agiz(yalin(metin,l),l),l),l).forEach(function(m){b.forEach(function(c){var p=uyar(m,c[y],l);if(p>e+.001){e=p;s=c}})});return s?{c:s,p:e}:null}
/* Önce telefondaki yolculuk cümleleri; aynısı yoksa arşiv de katılır */
function bul(o,metin,l){return hazir(o,l).then(function(){var t=telefonda(o,metin,l);if(t)return{a:t,b:[]};t=parcala(o,metin,l);if(t)return{a:t,b:[],s:1};var r=ara(o,metin,l);if(r.a)return r;var z=yakin(r.b,metin,l);if(z&&z.p>.85)return{a:z.c,b:[],s:1};
  return arsiv(d,metin,l).catch(function(){return null}).then(function(x){if(x&&x.a)return x;if(!x){if(z)return{a:z.c,b:[],s:1};throw 0}var g={},b=[],y=l==='tr'?0:1;
   r.b.concat(x.b).sort(function(p,q){return q.p-p.p}).forEach(function(c){if(!g[c[y]]){g[c[y]]=1;b.push(c)}});z=yakin(b,metin,l);return{a:z?z.c:null,b:[],s:1}})})}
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
 S.some(function(s){if(s[0]<.3||b.length>39)return true;var c=doldur(s[1]);if(!g[c[y]]){g[c[y]]=1;c.p=s[0];b.push(c)}return false});
 return{a:null,b:b}}

/* ---- Ses: önce telefonun kendi sesi, yoksa uygulamanın ses hattı (/api/ses, Arapça ve Farsça) ---- */
var sy=window.speechSynthesis||null,AU=new Audio(),tok=0,SESSIZ='data:audio/wav;base64,UklGRiQAAABXQVZFZm10IBAAAAABAAEAQB8AAEAfAAABAAgAZGF0YQAAAAA=';
if(sy)try{sy.getVoices();sy.addEventListener('voiceschanged',function(){})}catch(e){}
function sus(){tok++;AU.onerror=AU.onended=null;try{AU.pause()}catch(e){}if(sy)try{sy.cancel()}catch(e){}}
function ac(){if(ac.ok)return;ac.ok=1;try{AU.src=SESSIZ;var p=AU.play();if(p)p.catch(function(){})}catch(e){}}
function oku(metin,l,yv){sus();var t=tok,ses=sy?(sy.getVoices()||[]).filter(function(v){return v.lang.toLowerCase().replace('_','-').indexOf(l)===0})[0]:null;
 function cihaz(){if(t!==tok)return;if(!sy||(!ses&&(l==='ar'||l==='fa'))){toast('Ses şu an alınamadı');return}var u=new SpeechSynthesisUtterance(metin);u.lang=ses?ses.lang:DIL[l].kod;if(ses)u.voice=ses;u.rate=yv?.6:.92;sy.speak(u)}
 if(ses||l==='tr'||l==='en'){cihaz();return}
 AU.onerror=function(){if(t===tok)toast(navigator.onLine===false?'Ses için internet gerekli':'Ses şu an alınamadı')};
 /* ses hattı en çok 600 harf alır: uzun söz parça parça, art arda okunur */
 var L=metin.length<=500?[metin]:metin.match(/[\s\S]{1,500}(?=\s|$)/g)||[metin.slice(0,500)];
 (function cal(i){AU.onended=i+1<L.length?function(){if(t===tok)cal(i+1)}:null;AU.src=(window.mihrabApi?window.mihrabApi+'/':'')+'api/ses?d='+l+'&v=m&t='+encodeURIComponent(L[i].trim());AU.playbackRate=yv?.75:1;var p=AU.play();
  if(p)p.catch(function(e){if(t===tok&&e&&e.name==='NotAllowedError')toast('Dinlemek için hoparlöre dokunun')})})(0)}

/* ---- Ekran ---- */
var soru=0,K=$('#terc'),son=null,rec=null,yon=!PR&&LS.get('mihrab.terc',{}).kars===1,G=[];
function dilY(y){return y?d:'tr'}
function pen(y){var l=dilY(y),D=DIL[l];return'<section class="pn '+(y?'kar':'ben')+'" data-y="'+y+'" lang="'+l+'" dir="'+(l==='ar'||l==='fa'?'rtl':'ltr')+'"><div class="et"><b>'+D.ad+'</b></div><div class="mt" aria-live="polite"></div>'+
 '<form class="yz" hidden><input class="gir" enterkeyhint="go" autocomplete="off" maxlength="160" placeholder="'+esc(D.gir)+'" aria-label="'+esc(D.gir)+'"></form>'+
 '<div class="dg" hidden><button type="button" class="kc" data-i="yaz">'+D.yaz+'</button><button type="button" class="kc" data-i="cum">'+D.cum+'</button></div><div class="al"><button type="button" class="mik" data-i="mik" aria-label="'+D.kon+'">'+IK.mik+(PR?'<span>'+D.ad+'</span>':'')+'</button><button type="button" class="dgr" data-i="dig" aria-expanded="false" aria-label="'+D.dig+'">⋯</button></div></section>'}
function kutu(y){return $('.pn[data-y="'+y+'"]',K)}
/* Sohbet görünümünde canlı söz, akışın sonundaki geçici balona yazılır */
function can(y){var A=$('#akis'),c=$('.can',A);if(c&&+c.dataset.y!==y){c.remove();c=null}if(!c){var b=$('.bos',A),l=dilY(y);if(b)b.remove();c=document.createElement('div');c.className='bl can';c.dataset.y=y;c.lang=l;c.dir=l==='ar'||l==='fa'?'rtl':'ltr';A.appendChild(c)}return c}
function sona(){var A=$('#akis');if(A)A.scrollTop=A.scrollHeight}
function yon_(l){return' lang="'+l+'" dir="'+(l==='ar'||l==='fa'?'rtl':'ltr')+'"'}
/* Diller: öğrenilen dil her zaman büyük, Türkçesi altında */
function kart(g,i){return'<article class="kt" data-y="'+g.y+'"><p class="cm'+(g.c[1].length>60?' uz':'')+'"'+yon_(d)+'>'+esc(g.c[1])+'</p><p class="tr">'+esc(g.c[0])+'</p>'+(g.duy?'<small>“'+esc(g.duy)+'”</small>':'')+'<div class="kd"><button type="button" class="kc" data-k="'+i+'">'+IK.ses+'Dinle</button><button type="button" class="kc" data-k="'+i+'" data-yv>Yavaş dinle</button></div></article>'}
function balon(g,i){if(PR)return kart(g,i);var y=g.y,a=dilY(y),b=dilY(1-y);return'<div class="bl" data-y="'+y+'"><div class="ks"'+yon_(a)+'>'+(g.duy?'<small>“'+esc(g.duy)+'”</small>':'')+esc(g.c[y])+'</div><div class="kv"'+yon_(b)+'><p class="cm">'+esc(g.c[1-y])+'</p><button type="button" class="tk" data-b="'+i+'" aria-label="'+esc(DIL[b].tek)+'">'+IK.ses+'</button></div></div>'}
var BOS='<div class="bos"><b>Mikrofona dokun, konuş</b><p>Sözün hemen çevrilir ve sesli okunur.</p><small>Listemizde olmayan sözleri yapay zekâ çevirir; önemli işlerde teyit edin.</small></div>';
var BOSP='<div class="bos"><b>Düğmeye bas, konuş</b><p>Bitince yeniden bas. Bütün sözün çevrilir ve sesli okunur.</p><small>Listemizde olmayan sözleri yapay zekâ çevirir; önemli işlerde teyit edin.</small></div>';
function ipucu(y,m,c){if(!yon){if(m===DIL[dilY(y)].yer){var x=$('#akis .can');if(x)x.remove();return}can(y).innerHTML='<p class="ip'+(c?' '+c:'')+'">'+esc(m)+'</p>';return sona()}
 $('.mt',kutu(y)).innerHTML='<p class="ip'+(c?' '+c:'')+'">'+esc(m)+'</p>'}
function ciz(){sus();recDur();son=null;K.innerHTML=(yon?'':'<div id="akis" aria-live="polite">'+(G.map(balon).join('')||(PR?BOSP:BOS))+'</div>')+pen(1)+pen(0);K.className=yon?'ters':PR?'soh dil':'soh';sona();
 [0,1].forEach(function(y){ipucu(y,DIL[dilY(y)].yer)});
 $$('.dl button').forEach(function(b){var o=b.dataset.d===d;b.classList.toggle('on',o);b.setAttribute('aria-pressed',o)});
 $('#yon').setAttribute('aria-pressed',yon);yukle(d).catch(function(){ipucu(0,'Cümleler inemedi. İnternetinizi kontrol edip sayfayı yenileyin.')})}
/* c: [tr,x]; y: söyleyen pencere */
function goster(c,y,duy){soru++;G.push({c:c,y:y,duy:duy});if(!yon){son=null;var x=$('#akis .can'),b=$('#akis .bos');if(x)x.remove();if(b)b.remove();$('#akis').insertAdjacentHTML('beforeend',balon(G[G.length-1],G.length-1));sona();if(PR){var A=$('#akis'),kt=A.lastElementChild;if(kt.offsetHeight>A.clientHeight)A.scrollTop=kt.offsetTop-A.offsetTop}return oku(c[1-y],dilY(1-y))}
 son={c:c,y:y};[0,1].forEach(function(p){var D=DIL[dilY(p)],m=$('.mt',kutu(p));
  m.innerHTML=(duy&&p===y?'<p class="dy">“'+esc(duy)+'”</p>':'')+'<p class="cm'+(c[p].length>60?' uz':'')+'">'+esc(c[p])+'</p><button type="button" class="tk" data-i="tek" aria-label="'+esc(D.tek)+'">'+IK.ses+'</button>'});
 oku(c[1-y],dilY(1-y))}
var KAPALI=0;
/* Sunucudaki çeviri: sonucu verir, olmazsa reddeder (uygulama kendi listesine düşer) */
function cevir(t,k,h){if(Date.now()<KAPALI||navigator.onLine===false)return Promise.reject(0);var A=window.AbortController?new AbortController():null,z=setTimeout(function(){if(A)A.abort()},t.length>300?2e4:9000);
 return fetch((window.mihrabApi?window.mihrabApi+'/':'')+'api/ceviri',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({t:t.slice(0,1000),k:k,h:h}),signal:A?A.signal:undefined}).then(function(r){clearTimeout(z);
  if(!r.ok){if(r.status===503||r.status===404||r.status===429)KAPALI=Date.now()+6e4;throw 0}return r.json()}).then(function(j){if(!j.c)throw 0;return j.c})}
function buyuk(s,l){return l==='tr'?s.charAt(0).toLocaleUpperCase('tr')+s.slice(1):l==='en'?s.charAt(0).toUpperCase()+s.slice(1):s}
function coz(metin,y,oteki){metin=metin.trim();if(!metin)return;var l=dilY(y),h=dilY(1-y),D=DIL[l],sira_=++soru,bitti=0;ipucu(y,'“'+metin+'”','dn');
 function bit(c,duy){if(bitti||sira_!==soru||l!==dilY(y)||h!==dilY(1-y))return;bitti=1;goster(c,y,duy)}
 var hazir=yukle(d);
 /* Liste daha inmediyse beklenmez, çeviri sunucudan istenir */
 Promise.race([hazir.then(function(o){return telefonda(o,metin,l)}).catch(function(){return null}),new Promise(function(r){setTimeout(r,400)})]).then(function(t){if(t)return bit(t);
  var yerel=hazir.then(function(o){return bul(o,metin,l).then(function(r){ /* tanımanın öteki tahmini listede varsa ve olumsuzluğu, sorusu, sayısı aynıysa o alınır */
   if(!r.a)(oteki||[]).some(function(m){var t=telefonda(o,m,l);if(t&&ayniYon(metin,m,l)){r.a=t;r.s=1}return r.a});return r})});
  yerel.then(function(r){if(r.a&&!r.s)bit(r.a)}).catch(function(){});
  return cevir(metin,l,h).then(function(c){var p=[];p[y]=buyuk(metin,l);p[1-y]=c;bit(p)},function(){return yerel.then(function(r){if(bitti||sira_!==soru)return;if(r.a)return bit(r.a,metin);
   if(son){son=null;ipucu(1-y,DIL[h].yer)}(yon?$('.mt',kutu(y)):can(y)).innerHTML='<p class="dy">“'+esc(metin)+'”</p><p class="ip">'+esc(navigator.onLine===false?D.ag:D.yok)+'</p>';sona()},function(){if(!bitti&&sira_===soru)ipucu(y,D.ag,'ht')})})})}
var SR=window.SpeechRecognition||window.webkitSpeechRecognition;
function recDur(){if(rec){var r=rec;rec=null;r.onresult=r.onerror=r.onend=null;try{r.abort()}catch(e){}}$$('.mik',K).forEach(function(b){b.classList.remove('ac');if(PR){$('svg',b).outerHTML=IK.mik;$('span',b).textContent=DIL[dilY(+b.closest('.pn').dataset.y)].ad;return}b.innerHTML=IK.mik;b.setAttribute('aria-label',DIL[dilY(+b.closest('.pn').dataset.y)].kon)})}
function konus(y){var D=DIL[dilY(y)],k=kutu(y),b=$('.mik',k);if(b.classList.contains('ac')){if(rec)try{rec.stop()}catch(e){}return}
 recDur();sus();ac();if(!SR){ipucu(y,D.cihaz);yazAc(y);return}
 var r=rec=new SR(),bul='',hata='',oteki=[],bekle=0;r.lang=D.kod;r.interimResults=true;r.maxAlternatives=4;r.continuous=false;
 if(son){son=null;ipucu(1-y,DIL[dilY(1-y)].yer)} ipucu(y,D.dinle,'dn');b.classList.add('ac');b.innerHTML=IK.dur;b.setAttribute('aria-label',D.dur);
 r.onresult=function(e){bul='';for(var i=0;i<e.results.length;i++)bul+=e.results[i][0].transcript;ipucu(y,bul,'dn');clearTimeout(bekle);
  var s=e.results[e.results.length-1],m=bul;if(e.results.length===1){oteki=[];for(i=1;i<s.length;i++)oteki.push(s[i].transcript)}else oteki=[];
  if(!m.trim())return;if(s.isFinal&&s[0].confidence>0)return bitir(); /* Android ara sonuca da "son" der, güveni 0'dır */
  /* Söz durdu: listede aynen varsa 0,6 sn, yoksa 1,3 sn sonra çevrilir; telefonun "bitti" demesi beklenmez */
  bekle=setTimeout(function(){yukle(d).then(function(o){if(rec===r&&bul===m&&telefonda(o,m,dilY(y)))bitir()}).catch(function(){});if(m.trim().indexOf(' ')>0)bekle=setTimeout(function(){if(rec===r&&bul===m)bitir()},700)},m.trim().indexOf(' ')<0?1000:600)};
 function bitir(){if(rec!==r)return;var m=bul;clearTimeout(bekle);recDur();coz(m,y,oteki)}
 r.onerror=function(e){hata=e.error};
 r.onend=function(){if(rec!==r)return;if(bul.trim())return bitir();recDur();
  ipucu(y,hata==='not-allowed'||hata==='service-not-allowed'?D.izin:hata==='network'?D.ag:hata==='language-not-supported'?D.cihaz:D.duy)};
 try{r.start()}catch(e){recDur();ipucu(y,D.cihaz)}}
/* ---- Diller: basınca dinler, yeniden basınca çevirir; sessizlik sözü kesmez. Basılı tutulup bırakılırsa da biter. ---- */
/* Android sürekli dinlemede her ara sonucu ayrı ve baştan yazar ("otel", "otel nerede"); aynı sözle başlayan parça öncekinin yerine geçer */
function birlestir(L){var o=[];L.forEach(function(t){t=t.trim();if(!t)return;var a=o[o.length-1];if(!a){o.push(t);return}
 var p=a.toLowerCase().split(/\s+/),q=t.toLowerCase().split(/\s+/),n=Math.min(p.length,q.length),e=0;for(var i=0;i<n;i++)if(p[i]===q[i]||i===n-1&&(p[i].indexOf(q[i])===0||q[i].indexOf(p[i])===0))e++;
 if(e*2>n||e&&n<3&&p[0]===q[0]){if(q.length>=p.length)o[o.length-1]=t}else o.push(t)});return o.join(' ')}
var BS=null;
function bas(y){var D=DIL[dilY(y)],b=$('.mik',kutu(y));if(BS)return;recDur();sus();ac();soru++;if(!SR){ipucu(y,D.cihaz);yazAc(y);return}
 var B=BS={y:y,z:Date.now(),on:'',bul:'',oteki:[],acik:1,tut:1,acildi:0,hata:'',son:Date.now()};
 b.classList.add('ac');$('svg',b).outerHTML=IK.dur;$('span',b).textContent=y?D.bit:'Bitince bas';ipucu(y,D.dinle,'dn');try{navigator.vibrate&&navigator.vibrate(15)}catch(e){}
 (function dinle(){var r=rec=new SR();r.lang=D.kod;r.interimResults=true;r.maxAlternatives=4;r.continuous=true;
  r.onstart=function(){B.acildi=1};
  r.onresult=function(e){if(BS!==B)return;B.acildi=1;B.son=Date.now();var L=[];for(var i=0;i<e.results.length;i++)L.push(e.results[i][0].transcript);L=birlestir(L);B.bul=(B.on+' '+L).trim();B.oteki=[];
   if(e.results.length===1&&!B.on)for(i=1;i<e.results[0].length;i++)B.oteki.push(e.results[0][i].transcript);if(B.bul)ipucu(y,B.bul,'dn')};
  r.onerror=function(e){B.hata=e.error};
  r.onend=function(){if(BS!==B||rec!==r)return;var h=B.hata;
   /* telefon kendiliğinden kapattı: düğme açıkken hemen yeniden dinler; bir dakika hiç söz gelmezse kapanır */
   if(B.acik&&(!h||h==='no-speech')&&Date.now()-B.son<6e4){B.hata='';B.on=B.bul;return setTimeout(function(){if(BS!==B)return;if(B.acik)dinle();else basBit(B)},40)}
   basBit(B)};
  try{r.start()}catch(e){B.hata='language-not-supported';basBit(B)}})()}
function bitir(){var B=BS;if(!B||!B.acik)return;B.acik=0;$('span',$('.mik',kutu(B.y))).textContent='…';try{rec.stop()}catch(e){}
 /* Son sözcük kapatıldıktan biraz sonra gelir; telefon "bitti" demezse beklenmez */
 setTimeout(function(){if(BS===B)B.bul?basBit(B):setTimeout(function(){if(BS===B)basBit(B)},1500)},900)}
/* Parmak kalktı: kısa dokunuşsa açık kalır, basılı tutulup konuşulduysa biter */
function kalk(){var B=BS;if(!B||!B.tut)return;B.tut=0;if(B.acildi&&Date.now()-B.z>700)bitir()}
function basBit(B){if(BS!==B)return;BS=null;recDur();var D=DIL[dilY(B.y)],h=B.hata;if(B.bul.trim())return coz(B.bul,B.y,B.oteki);
 ipucu(B.y,h==='not-allowed'||h==='service-not-allowed'?D.izin:h==='network'?D.ag:h==='language-not-supported'?D.cihaz:D.duy)}
if(PR){K.addEventListener('pointerdown',function(e){var b=e.target.closest('.mik');if(!b||e.button)return;e.preventDefault();if(BS)return bitir();try{b.setPointerCapture(e.pointerId)}catch(x){}bas(+b.closest('.pn').dataset.y)});
 ['pointerup','pointercancel'].forEach(function(o){K.addEventListener(o,kalk)});
 K.addEventListener('contextmenu',function(e){if(e.target.closest('.mik'))e.preventDefault()});
 K.addEventListener('keydown',function(e){var b=e.target.closest('.mik');if(b&&(e.key===' '||e.key==='Enter')){e.preventDefault();if(e.repeat)return;if(BS)return bitir();bas(+b.closest('.pn').dataset.y);if(BS)BS.tut=0}});
 document.addEventListener('visibilitychange',function(){if(document.hidden)bitir()})}
function yazAc(y){var f=$('.yz',kutu(y));f.hidden=!f.hidden;if(!f.hidden)$('input',f).focus()}
K.addEventListener('submit',function(e){e.preventDefault();var k=e.target.closest('.pn'),i=$('input',e.target),v=i.value;if(!v.trim())return;ac();recDur();i.value='';i.blur();e.target.hidden=true;coz(v,+k.dataset.y)});
K.addEventListener('click',function(e){var b=e.target.closest('button');if(b&&b.dataset.k){ac();if(BS)return;return oku(G[+b.dataset.k].c[1],d,'yv'in b.dataset)}if(!b){var p=!PR&&!yon&&!e.target.closest('.yz')&&e.target.closest('.pn');if(p)konus(+p.dataset.y);return}
 if(b.dataset.b){var g=G[+b.dataset.b];ac();recDur();return oku(g.c[1-g.y],dilY(1-g.y))}var k=b.closest('.pn'),y=+k.dataset.y,i=b.dataset.i;
 if(i==='mik'){if(!PR)konus(y)}else if(i==='yaz'){recDur();yazAc(y)}else if(i==='cum'){recDur();sus();liste(y)}
 else if(i==='tek'&&son){ac();recDur();oku(son.c[y],dilY(y))}else if(i==='dig'){var g=$('.dg',k);g.hidden=!g.hidden;b.setAttribute('aria-expanded',!g.hidden)}});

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
addEventListener('pagehide',function(){BS=null;recDur();sus()});

function sakla(){if(!PR)LS.set('mihrab.terc',{d:d,kars:yon?1:0})}
$$('.dl button').forEach(function(b){b.onclick=function(){if(d!==b.dataset.d)G=[];d=b.dataset.d;sakla();ciz()}});
$('#yon').onclick=function(){yon=!yon;sakla();ciz()};
if(PR){$('.dl').hidden=$('#yon').hidden=true;$('#tb').textContent=DIL[d].tr+' – Türkçe';document.title=DIL[d].tr+' – Türkçe Konuşma | el-Mihrâb'}
ciz();window.__terc={yukle:yukle,ek:function(o,l){return ustAl(l)},ara:function(o,t,l,dl){if(dl)d=dl;return bul(o,t,l)}};
})();
