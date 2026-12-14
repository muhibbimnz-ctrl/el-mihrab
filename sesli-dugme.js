/* el-Mihrâb · Sesli Kitaplık düğmesi (ana ekrandaki kutucuğun küçük hâli).
   SesliDugme.ekle(hedefEl, 'fikih')  → hedefin hemen arkasına o bölümün sesli kitaplarını açan düğme ekler.
   Bölüm adları sesli.js'teki BOLUM ile aynıdır; kitap sayıları Sesli Kitaplık bir kez açılınca localStorage 'sesli.say'a yazılır. */
(function(){
 if(window.SesliDugme)return;
 var SVG='<svg viewBox="0 0 64 48" aria-hidden="true"><path d="M10 30v-4a22 22 0 0 1 44 0v4" fill="none" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/><rect x="6" y="28" width="10" height="16" rx="4" fill="none" stroke="currentColor" stroke-width="3"/><rect x="48" y="28" width="10" height="16" rx="4" fill="none" stroke="currentColor" stroke-width="3"/><path d="M24 40c3-2 6-2 8 0 2-2 5-2 8 0V28c-3-2-6-2-8 0-2-2-5-2-8 0z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/></svg>';
 var AD={tefsir:'Tefsir kitapları',fikih:'Fıkıh ve usûl kitapları',hadis:'Hadis kitapları',akaid:'Akaid kitapları',medrese:'Mütûn okumaları',arapca:'Arapça kitaplar',ingilizce:'English audiobooks'};
 function say(b){try{var s=JSON.parse(localStorage.getItem('sesli.say')||'{}');return s[b]||0}catch(e){return 0}}
 function stil(){if(document.getElementById('sdStil'))return;var st=document.createElement('style');st.id='sdStil';
  st.textContent='.sesli-dg{display:flex;align-items:center;gap:12px;margin:12px 0;padding:10px 14px;border-radius:16px;text-decoration:none;color:#fff;background:linear-gradient(135deg,#3a2a1c,#6b4a2a 55%,#b08a3e);box-shadow:0 10px 20px -14px rgba(40,25,5,.9)}.sesli-dg svg{flex:none;width:40px;height:30px;color:#f5dfae}.sesli-dg span{flex:1;min-width:0;display:flex;flex-direction:column;line-height:1.25}.sesli-dg b{font-size:16px}.sesli-dg small{font-size:12.5px;opacity:.88}.sesli-dg i{font-style:normal;font-size:22px;opacity:.8}';
  document.head.appendChild(st)}
 window.SesliDugme={svg:SVG,say:say,ekle:function(hedef,b){if(!hedef||!AD[b])return null;stil();
  var a=document.createElement('a');a.className='sesli-dg';a.href='sesli.html?bolum='+b;var n=say(b);
  a.innerHTML=SVG+'<span><b>Sesli kitaplar</b><small>'+AD[b]+(n?' · '+n+' kitap':'')+' · dinle, kaldığın yerden devam et</small></span><i>›</i>';
  hedef.insertAdjacentElement('afterend',a);return a}};
})();
