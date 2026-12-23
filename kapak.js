/* Cilt(ad, müellif, raf, anahtar, renk, {sol, sus}) → kitap kapağı (kapak.css, img/kapak/; ciltler tools/kapak/ciz.js ile çizilir) */
(function(){'use strict';
var EN={a:51,b:52,c:55,d:58},BOY={a:29,b:34,c:29,d:34};
function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function kis(s,n){s=String(s||'').replace(/\s+/g,' ').trim();if(s.length<=n)return s;s=s.slice(0,n);return s.slice(0,Math.max(s.lastIndexOf(' '),n*.6))+'…'}
/* adı 1-4 satıra bölüp kartuşa sığan en büyük yazıyı bulur */
function sigdir(ad,en,boy,sol){var K=ad.split(' '),kr=sol?.53:.385,ar=sol?1.14:1.16,iyi=[0,[ad]];
 for(var n=1;n<=Math.min(4,K.length);n++)for(var g=4;g<=60;g++){var L=[''];K.forEach(function(k){var s=L[L.length-1];if(s&&(s+' '+k).length>g)L.push(k);else L[L.length-1]=s?s+' '+k:k});if(L.length!==n)continue;
  var u=Math.max.apply(0,L.map(function(x){return x.replace(/[\u064B-\u0652]/g,'').length})),b=Math.min(en/(Math.max(u,3)*kr),boy/(n*ar),sol?13:21);if(b>iyi[0])iyi=[b,L]}
 return iyi}
window.Cilt=function(ad,my,raf,anahtar,renk,o){o=o||{};var h=0;String(anahtar).split('').forEach(function(c){h=(h*31+c.charCodeAt(0))>>>0});h=Math.imul(h^h>>>15,0x2c1b3c6d);h=Math.imul(h^h>>>12,0x297a2d39);h=(h^h>>>15)>>>0;
 var s=o.sus||(o.sol?'bd':'abcabcd').charAt(h%(o.sol?2:7)),x=sigdir(kis(String(ad).replace(/\s*[(（\[].*$/,'')||ad,54),EN[s]*.94,BOY[s],o.sol);
 return'<span class="cilt '+s+(o.sol?' sol':'')+'" style="background-image:url(img/kapak/'+s+'-'+renk+'.webp)"><span class="cb" style="font-size:'+x[0].toFixed(1)+'cqw"><i>'+x[1].map(esc).join('<br>')+'</i></span>'+(my?'<span class="cm">'+esc(kis(my,42))+'</span>':'')+(raf?'<span class="cr">'+esc(raf)+'</span>':'')+(o.ek||'')+'</span>'}
})();
