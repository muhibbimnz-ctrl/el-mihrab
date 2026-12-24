/* Okuma metni ayar çubuğu (İngilizce, Farsça ve Arapça YDS / okuma metinleri için ortak).
   Kullanım: okumaAyar(kapsayiciEleman, 'anahtar', {dil:'en'|'fa'|'ar'})
   Yazı boyutu (A− / A+), sayfa genişliği (Dar / Geniş) ve zemin (Beyaz / Sepya / Gece) cihazda saklanır (localStorage: okuma.<anahtar>). */
(function(){
'use strict';
var TABAN={en:19,fa:22,ar:26};
var css=''+
'.okuma-bar{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:0 0 10px;padding:6px;border-radius:14px;background:rgba(127,127,127,.10);font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;direction:ltr}'+
'.okuma-bar .og{display:inline-flex;border-radius:10px;overflow:hidden;border:1px solid rgba(127,127,127,.35)}'+
'.okuma-bar button{font:inherit;font-size:14px;font-weight:600;line-height:1;padding:9px 12px;border:0;background:transparent;color:inherit;cursor:pointer;min-width:42px}'+
'.okuma-bar .og button+button{border-left:1px solid rgba(127,127,127,.35)}'+
'.okuma-bar button.on{background:rgba(31,111,139,.18)}'+
'.okuma-bar .yb{font-variant-numeric:tabular-nums;font-size:13px;opacity:.75;padding:0 4px;min-width:40px;text-align:center}'+
'.okuma-bar .z{width:14px;height:14px;border-radius:50%;display:inline-block;vertical-align:-2px;border:1px solid rgba(0,0,0,.25)}'+
'.okuma{border-radius:16px!important;padding:22px 22px 10px!important;box-shadow:0 2px 14px rgba(16,40,77,.08);transition:background .2s,color .2s}'+
'@media(max-width:520px){.okuma{padding:16px 14px 6px!important}}'+
'.okuma.ok-en p.en,.okuma.ok-fa p.fa,.okuma.ok-ar .mpa{font-size:var(--ofs)!important;margin:0 0 .45em!important}'+
'.okuma.ok-en p.en{line-height:1.8!important;letter-spacing:.005em}'+
'.okuma.ok-fa p.fa{line-height:2.15!important}'+
'.okuma.ok-ar .mpa{line-height:2.2!important}'+
'.okuma.ok-ar .mara{font-size:calc(var(--ofs) * 1.05)!important}'+
'.okuma p.tr,.okuma .mtr,.okuma .mtrh{font-size:calc(var(--ofs) * .78)!important;line-height:1.65!important;margin:0 0 1.2em!important;padding:8px 12px!important;border-radius:10px;background:rgba(127,127,127,.09)}'+
'.okuma.ok-en p.en+p.en,.okuma.ok-fa p.fa+p.fa,.okuma.ok-ar .mpa+.mpa{margin-top:.9em!important}'+
'.okuma.ok-sepya{background:#f6eedb!important;color:#3b2f1e!important;border-color:#e2d3ae!important}'+
'.okuma.ok-sepya p.tr,.okuma.ok-sepya .mtr{background:rgba(120,90,40,.09);color:#5a4a33!important}'+
'.okuma.ok-gece{background:#11182a!important;color:#e4e9f4!important;border-color:#26314d!important}'+
'.okuma.ok-gece p.tr,.okuma.ok-gece .mtr{background:rgba(255,255,255,.06);color:#aeb9d2!important}'+
'.okuma.ok-beyaz{background:#fff!important;color:#14213d!important}'+
'body.okuma-genis .wrap{max-width:1080px!important}';
function ekleCss(){if(document.getElementById('okumaAyarCss'))return;var s=document.createElement('style');s.id='okumaAyarCss';s.textContent=css;document.head.appendChild(s)}
function al(k){try{return (function(v){return v&&typeof v==='object'?v:{}})(JSON.parse(localStorage.getItem('okuma.'+k)))}catch(e){return{}}}
function yaz(k,v){try{localStorage.setItem('okuma.'+k,JSON.stringify(v))}catch(e){}}
window.okumaAyar=function(el,anahtar,o){
 if(!el)return;ekleCss();o=o||{};var dil=o.dil||'en',taban=TABAN[dil]||19;
 var A=al(anahtar);A.o=+A.o||1;if(A.o<.7||A.o>1.9)A.o=1;A.z=A.z||'';A.g=!!A.g;
 el.classList.add('okuma','ok-'+dil);
 var bar=document.createElement('div');bar.className='okuma-bar';bar.setAttribute('role','toolbar');bar.setAttribute('aria-label','Okuma ayarları');
 bar.innerHTML='<span class="og"><button type="button" data-a="k" aria-label="Yazıyı küçült">A−</button><span class="yb" id="okYb"></span><button type="button" data-a="b" aria-label="Yazıyı büyüt">A+</button></span>'+
  '<span class="og"><button type="button" data-a="dar">Dar</button><button type="button" data-a="gen">Geniş</button></span>'+
  '<span class="og"><button type="button" data-z="" title="Sayfa rengi"><i class="z" style="background:var(--card,#fff)"></i></button><button type="button" data-z="beyaz" title="Beyaz"><i class="z" style="background:#fff"></i></button><button type="button" data-z="sepya" title="Sepya"><i class="z" style="background:#f6eedb"></i></button><button type="button" data-z="gece" title="Gece"><i class="z" style="background:#11182a"></i></button></span>';
 el.parentNode.insertBefore(bar,el);
 function uygula(){
  el.style.setProperty('--ofs',Math.round(taban*A.o)+'px');
  bar.querySelector('.yb').textContent=Math.round(A.o*100)+'%';
  ['beyaz','sepya','gece'].forEach(function(z){el.classList.toggle('ok-'+z,A.z===z)});
  [].forEach.call(bar.querySelectorAll('[data-z]'),function(b){b.classList.toggle('on',b.getAttribute('data-z')===A.z)});
  document.body.classList.toggle('okuma-genis',A.g);
  bar.querySelector('[data-a="gen"]').classList.toggle('on',A.g);bar.querySelector('[data-a="dar"]').classList.toggle('on',!A.g);
  yaz(anahtar,A)}
 bar.addEventListener('click',function(e){var b=e.target.closest('button');if(!b)return;var a=b.getAttribute('data-a');
  if(a==='k')A.o=Math.max(.75,Math.round((A.o-.1)*100)/100);else if(a==='b')A.o=Math.min(1.8,Math.round((A.o+.1)*100)/100);
  else if(a==='dar')A.g=false;else if(a==='gen')A.g=true;else if(b.hasAttribute('data-z'))A.z=b.getAttribute('data-z');uygula()});
 uygula();
};
/* Sayfadan ayrılınca geniş düzen başka ekranlara taşmasın */
window.okumaAyarKapat=function(){document.body.classList.remove('okuma-genis')};
})();
(function(){var bek=0;new MutationObserver(function(){if(bek)return;bek=requestAnimationFrame(function(){bek=0;if(document.body.classList.contains('okuma-genis')&&!document.querySelector('.okuma'))document.body.classList.remove('okuma-genis')})}).observe(document.documentElement,{childList:true,subtree:true})})();
