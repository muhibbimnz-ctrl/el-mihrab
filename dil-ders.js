/* Dil dersleri (Selîka · Core & Story · Âmûzeş) ortak arayüzü.
   - Üst çubuk: ses hızı (Yavaş 0.75 / Orta 1 / Hızlı 1.25), yazı boyutu (A− / A+), okuma renk teması (Otomatik / Beyaz / Sepya / Gece).
     Seçimler bütün dillerde ortaktır: localStorage 'dil.ayar' = {hz, yz, tm}.
   - Bitirilen üniteler her dilin kendi kaydında tutulur: S.d[ünite]._bitti = zaman damgası (eski kayıtlarda 1).
   - Teşvik kartı: dil ana sayfalarında (arapca.html, ingilizce.html, farsca.html) ilerleme, sıradaki ünite, tahmin, dönüşümlü teşvik.
   Ünite sayfalarında <head> içinde yüklenir (tema ilk boyamadan önce uygulanır). Hata fırlatmaz. */
(function(){
'use strict';
var AK='dil.ayar',HIZ=[[0.75,'Yavaş'],[1,'Orta'],[1.25,'Hızlı']],TEMA=[['','Otomatik'],['beyaz','Beyaz'],['sepya','Sepya (kâğıt)'],['gece','Gece']];
function J(k,d){try{var v=localStorage.getItem(k);return v?JSON.parse(v)||d:d}catch(e){return d}}
function Y(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
var A=J(AK,{});if([0.75,1,1.25].indexOf(+A.hz)<0)A.hz=1;A.yz=+A.yz||1;if(A.yz<0.8||A.yz>1.5)A.yz=1;if(['beyaz','sepya','gece'].indexOf(A.tm)<0)A.tm='';
var de=document.documentElement;
function uygula(){if(A.tm)de.setAttribute('data-okt',A.tm);else de.removeAttribute('data-okt');de.style.setProperty('--yz',A.yz)}
uygula();
function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}

/* ---------- Üst çubuk ---------- */
function ustCubuk(kap,o){
 o=o||{};if(!kap)return;
 var d=document.createElement('span');d.className='ayr';
 d.innerHTML='<span class="og" role="group" aria-label="Ses hızı">'+HIZ.map(function(h){return'<button type="button" data-hz="'+h[0]+'" title="Ses hızı: '+h[1]+' ('+h[0]+'x)">'+h[1]+'</button>'}).join('')+'</span>'+
  '<span class="og" role="group" aria-label="Yazı boyutu"><button type="button" data-yz="-1" aria-label="Yazıyı küçült">A−</button><button type="button" data-yz="1" aria-label="Yazıyı büyüt">A+</button></span>'+
  '<span class="og tm" role="group" aria-label="Okuma rengi">'+TEMA.map(function(t){return'<button type="button" data-tm="'+t[0]+'" title="'+t[1]+'" aria-label="Okuma rengi: '+t[1]+'"><i class="z z-'+(t[0]||'oto')+'"></i></button>'}).join('')+'</span>';
 kap.insertBefore(d,kap.firstChild);
 function isaret(){[].forEach.call(d.querySelectorAll('[data-hz]'),function(b){var on=+b.getAttribute('data-hz')===A.hz;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
  [].forEach.call(d.querySelectorAll('[data-tm]'),function(b){var on=b.getAttribute('data-tm')===A.tm;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on)});
  d.querySelector('[data-yz="-1"]').disabled=A.yz<=0.85;d.querySelector('[data-yz="1"]').disabled=A.yz>=1.45}
 d.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var t='';
  if(b.hasAttribute('data-hz')){A.hz=+b.getAttribute('data-hz');t='Ses hızı: '+b.textContent;if(o.hiz)try{o.hiz(A.hz)}catch(x){}}
  else if(b.hasAttribute('data-yz')){A.yz=Math.round(Math.min(1.45,Math.max(0.85,A.yz+0.1*b.getAttribute('data-yz')))*100)/100;t='Yazı boyutu: %'+Math.round(A.yz*100)}
  else if(b.hasAttribute('data-tm')){A.tm=b.getAttribute('data-tm');t='Okuma rengi: '+b.title}
  Y(AK,A);uygula();isaret();if(o.toast&&t)o.toast(t)});
 isaret();
}

/* ---------- Bitirilen üniteler ---------- */
function bitti(S,id){var d=S&&S.d&&S.d[id];return d&&d._bitti?d._bitti:0}
function isaretle(S,id,deger){S.d=S.d||{};var d=S.d[id]||(S.d[id]={});if(deger){if(!d._bitti)d._bitti=Date.now()}else{delete d._bitti;d._elle0=1}esitle()}
var esT=0;function esitle(){clearTimeout(esT);esT=setTimeout(function(){try{if(window.Hesap&&Hesap.kullanici&&Hesap.kullanici())Hesap.esitle()}catch(e){}},1500)}

/* ---------- Teşvik kartı ---------- */
var EK={g:{'Elifbâ':"'nın",Alfabe:"'nin",A1:"'in",A2:"'nin",B1:"'in",B2:"'nin",'B2+':"'nın",C1:"'in",C2:"'nin"},
        y:{'Elifbâ':"'ya",Alfabe:"'ye",A1:"'e",A2:"'ye",B1:"'e",B2:"'ye",'B2+':"'ya",C1:"'e",C2:"'ye"}};
function ek(sv,t){return sv+((EK[t]||{})[sv]||"'")}
var TESVIK=['Her gün bir parça: küçük adımlar büyük mesafeler kat ettirir.','Dinle, tekrar et, sesli oku: dil kulaktan girer, dilden çıkar.',
 'Bugün öğrendiğin 20 kelime, yarın okuyacağın bir hikâyenin anahtarı.','Yavaş ama düzenli: en hızlı ilerleyen, hiç bırakmayandır.',
 'Hata yapmak öğrenmenin parçası; yanlış cevap da bir derstir.','Bir ünite bugün, bir ünite yarın: bir yıl sonra bambaşka biri olacaksın.',
 'Bilgi damla damla birikir; damlaya damlaya göl olur.','Kendini başkasıyla değil, dünkü hâlinle kıyasla.'];
var BASLA=['İlk adım en değerlisidir: bugün bir üniteyle başla.','Her dil bir harfle, her yol bir adımla başlar.','Günde 20–30 dakika yeter; gerisini düzen halleder.'];
function css(){if(document.getElementById('tsvCss'))return;var s=document.createElement('style');s.id='tsvCss';s.textContent=
'.tsv{margin:12px 0 16px;padding:16px 16px 14px;border-radius:18px;background:linear-gradient(135deg,#1f5f63,#2f7d6f);color:#fff;box-shadow:0 6px 18px rgba(16,40,50,.18);font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;text-align:left;direction:ltr}'+
'.tsv .ts1{font-size:11.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;opacity:.85;margin:0}'+
'.tsv h3{margin:4px 0 6px;font-size:19px;line-height:1.3;font-weight:800;color:#fff}'+
'.tsv .ts2{margin:0 0 10px;font-size:14px;line-height:1.5;opacity:.95}'+
'.tsv .tbar{height:10px;border-radius:10px;background:rgba(255,255,255,.22);overflow:hidden}.tsv .tbar i{display:block;height:100%;border-radius:10px;background:linear-gradient(90deg,#f4d58d,#fff3c4);transition:width .8s}'+
'.tsv .tsy{display:flex;justify-content:space-between;gap:8px;font-size:12px;font-weight:700;opacity:.9;margin:5px 0 10px}'+
'.tsv .tsr{display:flex;flex-wrap:wrap;align-items:center;gap:8px;justify-content:space-between}'+
'.tsv a.tsn{display:inline-flex;align-items:center;gap:6px;padding:9px 14px;border-radius:12px;background:#fff;color:#1f5f63;font-weight:800;font-size:14px;text-decoration:none;max-width:100%}'+
'.tsv a.tsn span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'+
'.tsv .tsm{flex:1 1 220px;margin:0;font-size:13px;font-style:italic;opacity:.92;transition:opacity .4s;min-height:1.5em}'+
'.tsv .tsm.gz{opacity:0}'+
'@media(prefers-color-scheme:dark){.tsv{background:linear-gradient(135deg,#173f42,#1f5a50)}}';document.head.appendChild(s)}
function tesvik(o){
 /* o: {key, harita, sayfa, ad, yer (eleman), once (eleman, öncesine konur)} */
 try{css()}catch(e){}
 var kap=document.createElement('section');kap.className='tsv';kap.id='tsvKart';kap.setAttribute('aria-label','İlerlemen');kap.innerHTML='<p class="ts1">'+esc(o.ad)+' · İlerlemen</p><h3>Yükleniyor…</h3>';
 if(o.once&&o.once.parentNode)o.once.parentNode.insertBefore(kap,o.once);else if(o.yer)o.yer.insertBefore(kap,o.yer.firstChild);else return;
 fetch(o.harita).then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(H){ciz(kap,o,H)}).catch(function(){kap.remove()});
}
function ciz(kap,o,H){
 var S=J(o.key,{}),L=H.uniteler,bit=L.filter(function(u){return bitti(S,u.id)}),n=bit.length,tum=L.length;
 var sira=L.filter(function(u){return !bitti(S,u.id)}),son=sira.filter(function(u){return u.dosya})[0]||null,ilkB=sira[0]||null;
 var sv=(son||ilkB||L[L.length-1]).seviye,svL=L.filter(function(u){return u.seviye===sv}),svB=svL.filter(function(u){return bitti(S,u.id)}).length;
 var si=H.seviyeler.map(function(s){return s.id}).indexOf(sv),sonraki=H.seviyeler[si+1];
 var oran=svL.length?svB/svL.length:0,h='',alt='';
 if(!n){
  h='Hoş geldin! Yolculuğa ilk üniteyle başla.';
  alt=tum+' ünite, '+H.seviyeler.length+' seviye seni bekliyor. Her ünite bitince listede yanına ✓ konur.';
 }else if(!sira.length){
  h='Tebrikler! '+n+' ünitenin hepsini bitirdin.';alt='Şimdi tekrar zamanı: sevdiğin hikâyeleri yeniden dinle.';
 }else{
  var yer=svB===0?ek(sv,'y')+' yeni başlıyorsun':oran<0.2?ek(sv,'g')+' başlarındasın':oran<0.4?ek(sv,'g')+' ilk yarısındasın':oran<0.6?ek(sv,'g')+' yarısındasın':oran<0.9?ek(sv,'g')+' sonlarına yaklaştın':ek(sv,'g')+' bitirmek üzeresin';
  h=n+' ünite bitirdin, '+yer+'.';
  /* hız: son 28 günde bitirilen ünite / hafta (en az 1 hafta üzerinden) */
  var simdi=Date.now(),G=864e5,ts=bit.map(function(u){return bitti(S,u.id)}).filter(function(t){return t>1e12&&simdi-t<28*G});
  if(ts.length>=2){var bas=Math.min.apply(null,ts),hf=Math.max(1,(simdi-bas)/(7*G)),hiz=ts.length/hf,kal=svL.length-svB,gun=Math.ceil(kal/hiz*7);
   var ne=sonraki?ek(sonraki.id,'y')+' ulaşırsın':ek(sv,'y')+' tamamlarsın';
   alt='Böyle devam edersen '+(gun<=7?'bir hafta':gun<=60?Math.ceil(gun/7)+' hafta':Math.round(gun/30)+' ay')+' içinde '+ne+'!';
  }else alt=sonraki?'Bu seviyede '+(svL.length-svB)+' ünite kaldı; bitirince '+ek(sonraki.id,'y')+' geçiyorsun.':'Son seviyedesin; '+(svL.length-svB)+' ünite kaldı.';
 }
 var M=n?TESVIK:BASLA,mi=(new Date().getDate()+n)%M.length;
 kap.innerHTML='<p class="ts1">'+esc(o.ad)+' · İlerlemen</p><h3>'+esc(h)+'</h3><p class="ts2">'+esc(alt)+'</p>'+
  '<div class="tbar" role="progressbar" aria-label="'+esc(sv)+' seviyesi ilerlemesi" aria-valuemin="0" aria-valuemax="100" aria-valuenow="'+Math.round(oran*100)+'"><i style="width:0"></i></div>'+
  '<div class="tsy"><span>'+esc(sv)+': '+svB+'/'+svL.length+' ünite</span><span>Toplam: '+n+'/'+tum+' ✓</span></div>'+
  '<div class="tsr"><p class="tsm" aria-live="polite">'+esc(M[mi])+'</p>'+
  (son?'<a class="tsn" href="'+esc(o.sayfa)+'#'+esc(son.id)+'"><span>'+(n?'Sıradaki':'Başla')+': '+esc(son.seviye)+' · Ünite '+son.no+' — '+esc(son.ad)+'</span> →</a>':(sira.length?'<span class="ts2" style="margin:0">Yeni üniteler hazırlanıyor.</span>':''))+'</div>';
 requestAnimationFrame(function(){setTimeout(function(){var i=kap.querySelector('.tbar i');if(i)i.style.width=Math.max(n?3:0,Math.round(oran*100))+'%'},60)});
 var p=kap.querySelector('.tsm');if(M.length>1)setInterval(function(){if(document.hidden)return;p.classList.add('gz');setTimeout(function(){mi=(mi+1)%M.length;p.textContent=M[mi];p.classList.remove('gz')},420)},8000);
}

/* ---------- Geri tuşu (beş ünite sayfasında ortak) ----------
   Her ünite/sekme değişimi geçmişe bir adım yazar: history.state = {dd:1, n:kaçıncı adım, u:ünite, s:sekme, p:1 (pencere açık)}.
   Telefonun geri tuşu önceki sekmeye ya da üniteye döner; ünite listesi / kelime penceresi açıkken yalnız onu kapatır.
   Üstteki ‹ dersin bütün adımlarını geri sararak çıkar; sonra geri tuşu derse dönmez.
   gezinti({ust, pencere, an:()=>[ünite,sekme], yukle(id,sekme), sekme(n), liste(), kapat()}) →
     git(id,sekme): ünite yüklenmeye başlarken (belge no ve sekme döner) · gecer(no,hata): cevap hâlâ isteniyor mu · yaz(id,sekme): sekme çizilirken */
function gezinti(o){
 var H=history,no=0,biten=0,ilk=true,cik='',kapaniyor=false;
 function D(){var s=H.state;return s&&s.dd?s:null}
 function koy(st,yeni){try{H[yeni?'pushState':'replaceState'](st,'','#'+st.u)}catch(e){}}
 function yaz(u,s){var d=D();
  if(ilk||!d){ilk=false;koy({dd:1,n:d?d.n:0,u:u,s:s});return}
  if(d.p){koy({dd:1,n:d.n,u:u,s:s});return}          /* listeden seçildi: liste adımının yerine geçer */
  if(d.u===u&&d.s===s)return;
  koy({dd:1,n:d.n+1,u:u,s:s},1)}
 function git(u,s){var d=D();if(ilk&&d&&d.u===u&&d.s)s=d.s;   /* sayfa yenilendi ya da geri gelindi: aynı sekme */
  yaz(u,s);return{no:++no,s:s}}
 function acik(){return !!(o.pencere&&o.pencere.classList.contains('on'))}
 if(o.pencere&&window.MutationObserver)new MutationObserver(function(){var d=D();if(!d||ilk)return;
  if(acik()){if(!d.p)koy({dd:1,n:d.n+1,u:d.u,s:d.s,p:1},1)}
  else if(d.p){kapaniyor=true;H.back()}}).observe(o.pencere,{attributes:true,attributeFilter:['class']});
 addEventListener('popstate',function(){
  if(cik){var c=cik;cik='';location.replace(c);return}
  if(kapaniyor){kapaniyor=false;return}
  var d=D(),an=o.an();
  if(!d){var id=location.hash.slice(1);              /* adres elle ya da bağlantıyla değişti */
   if(id==='uniteler'){if(an[0]){koy({dd:1,n:0,u:an[0],s:an[1]});o.liste()}}else if(id)o.yukle(id,1);return}
  if(acik()&&!d.p){o.kapat();return}
  if(d.p){koy({dd:1,n:d.n,u:d.u,s:d.s})}             /* ileri tuşu: kapanmış pencere yeniden açılmaz */
  if(d.u!==an[0])o.yukle(d.u,d.s);else if(d.s!==an[1]||no!==biten){no++;biten=no;o.sekme(d.s)}});
 if(o.ust)o.ust.addEventListener('click',function(e){
  if(e.ctrlKey||e.metaKey||e.shiftKey)return;e.preventDefault();
  var d=D(),n=d?d.n:0,hedef=o.ust.href,r='';try{r=new URL(document.referrer);r=r.origin===location.origin?r.pathname:''}catch(x){r=''}
  var gel=hedef.replace(/[?#].*$/,'').replace(/^.*\//,'').replace(/\.html$/,'');
  var bekle=setTimeout(function(){location.replace(hedef)},700);addEventListener('pagehide',function(){clearTimeout(bekle)},{once:true});
  if(r.replace(/^.*\//,'').replace(/\.html$/,'')===gel&&H.length>n+1){cik='';H.go(-n-1)}   /* Diller'den gelindi: oraya geri dön */
  else if(n>0){cik=hedef;H.go(-n)}else location.replace(hedef)});
 return{git:git,yaz:yaz,gecer:function(x,hata){if(x!==no)return false;biten=hata?-1:no;return true}}
}

window.DilDers={gezinti:gezinti,ayar:A,hz:function(){return A.hz},ustCubuk:ustCubuk,bitti:bitti,isaretle:isaretle,esitle:esitle,tesvik:tesvik};
})();
