/* el-Mihrâb · Satır içi olay kodlarının (onclick="…", onerror="…") yerine geçen küçük betik; her sayfada kalkan.js'ten sonra gelir.
   CSP'de script-src-attr 'none' vardır: HTML içine yazılan on… kodları tarayıcıda HİÇ çalışmaz. Böylece bir metin yanlışlıkla HTML olarak
   basılsa bile içindeki kod işlemez. Yeni düğme için:
     HTML : <button data-olay="ad" data-oa='["değer",5]'>     Şablon: `<button ${olay('ad', 'değer', 5)}>`
     Sayfa: Olay({ad:function(a,b){…}})    (this = dokunulan öğe; false döndürürse bağlantı açılmaz)
   Resim : data-hata="sil" | "yok"         Yazı tipi: <link … media="print" data-yazi>
   Test  : tools/guvenlik/olay-test.cjs */
(function(){
'use strict';
var D=document,T=Object.create(null);
T.yenile=function(){location.reload()};
T.kaldir=function(){this.parentNode.remove()};
T.yazdir=function(){window.print()};
window.Olay=function(o){Object.keys(o).forEach(function(k){T[k]=o[k]})};
window.olay=function(ad){var a=[].slice.call(arguments,1);
  return 'data-olay="'+ad+'"'+(a.length?' data-oa="'+JSON.stringify(a).replace(/[&<>"']/g,function(c){return '&#'+c.charCodeAt(0)+';'})+'"':'')};
D.addEventListener('click',function(ev){
  var b=ev.target&&ev.target.closest&&ev.target.closest('[data-olay]');if(!b||b.disabled)return;
  var f=T[b.getAttribute('data-olay')],a=[];if(typeof f!=='function'){console.warn('olay yok',b.getAttribute('data-olay'));return}
  try{a=JSON.parse(b.getAttribute('data-oa')||'[]')}catch(x){return}
  if(f.apply(b,a.concat(ev))===false)ev.preventDefault();
},true);
/* Yüklenemeyen resim */
D.addEventListener('error',function(ev){var r=ev.target,h=r&&r.getAttribute&&r.getAttribute('data-hata');if(!h)return;
  if(h==='sil')r.remove();else if(h==='yok'&&r.parentNode)r.parentNode.classList.add('yok');
  else if(h==='cizelge'){var k=r.closest('.kl-qac');if(k)k.innerHTML='<p class=knote style=padding:10px>Çizelge resmi açılamadı (internet gerekli).</p>'}},true);
/* Google yazı tipleri sayfayı bekletmeden iner, inince uygulanır */
function ac(l){if(l.media!=='all')l.media='all'}
D.addEventListener('load',function(ev){var l=ev.target;if(l&&l.tagName==='LINK'&&l.hasAttribute('data-yazi'))ac(l)},true);
[].forEach.call(D.querySelectorAll('link[data-yazi]'),function(l){if(l.sheet)ac(l)});
})();
