/* Fıkıh'ın Bidâye'den kurulan sayfaları: bölüm (#b=<bölüm>) ve mesele (#m=<id>, meseleler.json'da `ders` alanı olanlar).
   Veri: data/fikih/ders/<bölüm>.json, ders/liste.json, terimler.json (tools/medreseler/kaynak/bidaye-fikih.py yazar). fikih.html'in esc, getJ, pop, MS ve kayıt işlevlerini kullanır.
   Cihazda: mihrab.fikihCalis {id:1|0, _<bölüm>:son mesele} · mihrab.fikihNot {id:not, silinen ''} (hesap.js ikisini birleştirir). */
(function(){'use strict';
var D={},T=null,L=null,CK='mihrab.fikihCalis',NK='mihrab.fikihNot',tr=false,S={},hd=document.getElementById('hd'),top0=hd.querySelector('.top'),ub=null;
var AD={hanefi:'Hanefî',maliki:'Mâlikî',safii:'Şâfiî',hanbeli:'Hanbelî'},SK=[['serh','Şerh'],['mez','Mezhepler'],['sebep','Sebep'],['delil','Delil'],['usul','Usûl']];
function oku(k){try{var v=JSON.parse(localStorage.getItem(k));return v&&typeof v==='object'&&!Array.isArray(v)?v:{}}catch(e){return{}}}
function yaz(k,i,d){var v=oku(k);v[i]=d;try{localStorage.setItem(k,JSON.stringify(v));return true}catch(e){pop('<p>Kaydedilemedi: cihazda yer kalmamış olabilir.</p>');return false}}
function al(b){return Promise.all([D[b]||getJ('data/fikih/ders/'+b+'.json').then(function(d){return D[b]=d}),T||getJ('data/fikih/terimler.json').then(function(d){return T=d})]).then(function(a){return a[0]})}
/* yazı içi işaretler */
function yz(t){return esc(t).replace(/\*\*([^*]+)\*\*/g,'<b>$1</b>').replace(/⟦s\|([^⟧]*)⟧/g,'<span class="sbp" role="button" tabindex="0">$1</span>').replace(/⟦k\|([^⟧]*)⟧/g,'<span class="ky">($1)</span>')}
function p(L,ar){return L.map(function(t){return '<p>'+yz(t)+'</p>'}).join('')}
/* harekesiz karşılaştırma: sade metindeki yerden asıl yere harita */
function sade(t,ar){var o='',h=[];for(var i=0;i<t.length;i++){var c=t[i];if(ar){if(/[\u0610-\u061a\u064b-\u065f\u0670\u0640]/.test(c))continue;c=c.replace(/[أإآٱ]/,'ا')}else c=c.toLocaleLowerCase('tr')[0];o+=c;h.push(i)}h.push(t.length);return[o,h]}
function yazilar(k){var w=document.createTreeWalker(k,4,null),L=[],n;while(n=w.nextNode())if(!n.parentNode.closest('.trm,.ky,h3,a,button,textarea,[data-ad]'))L.push(n);return L}
function sar(n,a,b,el){var r=document.createRange();r.setStart(n,a);r.setEnd(n,b);r.surroundContents(el)}
function ara(kl,re,ar,yap,hepsi){for(var x=0;x<kl.length;x++){var Y=yazilar(kl[x]);for(var i=0;i<Y.length;i++){var s=sade(Y[i].data,ar),m,R=[];re.lastIndex=0;while(m=re.exec(s[0])){var a=m.index+m[1].length,b=a+m[2].length;R.push([s[1][a],s[1][b-1]+1]);if(!hepsi)break}
  if(ar)R.forEach(function(q){while(q[1]<Y[i].data.length&&/[\u064b-\u065f\u0670]/.test(Y[i].data[q[1]]))q[1]++});
  for(var j=R.length-1;j>=0;j--)yap(Y[i],R[j][0],R[j][1]);if(R.length&&!hepsi)return}}}
function kac(t){return t.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')}
/* terim, sayfada (Arapçada ve Türkçede ayrı ayrı) ilk geçtiği yerde işaretlenir */
function terimler(kok){var A=[].slice.call(kok.querySelectorAll('.ar')),R=[].slice.call(kok.querySelectorAll('.tm')).filter(function(x){return!x.closest('.ar')});
  T.forEach(function(t,i){[[t.ab,A,1],[t.tr,R,0]].forEach(function(q){var f=q[0].filter(Boolean).slice().sort(function(a,b){return b.length-a.length}).map(function(x){return kac(sade(x,q[2])[0])}).join('|');if(!f)return;
    var re=q[2]?new RegExp('(^|[^\\u0621-\\u064a])((?:[وفبك]{0,2})(?:'+f+')(?![\\u0621-\\u064a]))','g'):new RegExp('(^|[^a-zçğıöşüâîûēō’])((?:'+f+')[a-zçğıöşüâîû]*)','g');
    ara(q[1],re,q[2],function(n,a,b){var e=document.createElement('span');e.className='trm';e.setAttribute('role','button');e.tabIndex=0;e.setAttribute('data-t',i);sar(n,a,b,e)})})})}
/* metinde dört imam: “Enes b. Mâlik” gibi adlar dışarıda kalır */
var IM=[['hanefi',/(^|[^\u0621-\u064a])([وفبلك]?اب[ويا] حنيفه|[وفبلك]?اب[ويا] حنيفة)(?![\u0621-\u064a])/g,/(^|[^a-zçğıöşüâîû])(ebû hanîfe)/g],['maliki',/(^|(?:^|[^\u0621-\u064a])(?!بن |ابن )(?:[\u0621-\u064a]+)?[^\u0621-\u064a])([وفبلك]?مالك)(?![\u0621-\u064a])/g,/(^|[^a-zçğıöşüâîû])(mâlik)(?![a-zçğıöşüâîû])/g],['safii',/(^|[^\u0621-\u064a])([وفبك]?الشافعي|للشافعي)(?![\u0621-\u064a])/g,/(^|[^a-zçğıöşüâîû])(şâfiî)(?!l|[ -]*mezheb)/g],['hanbeli',/(^|[^\u0621-\u064a])([وفبلك]?احمد)(?! بن (?!حنبل))(?![\u0621-\u064a])/g,/(^|[^a-zçğıöşüâîû])(ahmed)(?! b\. (?!hanbel))(?![a-zçğıöşüâîû])/g]];
function imamlar(kok){[].forEach.call(kok.querySelectorAll('.mt'),function(k){var ar=k.classList.contains('ar');IM.forEach(function(m){ara([k],m[ar?1:2],ar,function(n,a,b){var o=n.data.slice(0,a);if(ar?/ب[\u064b-\u0652]*ن[\u064b-\u0652]*\s$/.test(o):/\bb\. $/.test(o))return;var e=document.createElement('span');e.className=m[0];sar(n,a,b,e)},1)})})}
/* üst satır: solda dönüş, sağda Tercüme / Arapça */
function ust(geri,ad,git,degis){if(!ub){ub=document.createElement('div');ub.className='fd-u';hd.insertBefore(ub,top0)}
  document.body.classList.add('fd-ac');top0.style.display='none';ub.style.display='';ub.innerHTML='<button class="fd-d" id="fdG">‹ '+esc(geri)+'</button><b>'+esc(ad)+'</b><button class="fd-d" id="fdT"></button>';
  document.getElementById('fdG').onclick=git;var t=document.getElementById('fdT');t.onclick=degis;document.title=ad+' | el-Mihrâb';document.documentElement.style.setProperty('--ust',hd.offsetHeight+'px')}
function kapat(){if(!ub)return;document.body.classList.remove('fd-ac');ub.style.display='none';top0.style.display='';document.getElementById('pop').classList.remove('on')}
/* ——— bölüm ——— */
function bolum(b){M.innerHTML='<p class="not">Yükleniyor…</p>';
  al(b).then(function(d){var c=oku(CK),n=oku(NK),ids=Object.keys(d.M),son=c['_'+b],h='',on=null;
    d.o.forEach(function(o,i){var ilk=!o.m||o.m!==on,m=o.m?d.M[o.m]:null;
      if(ilk){if(i)h+='</section>';h+='<section'+(m?' data-m="'+m.id+'"':'')+'><h2>'+(m?'<a href="#m='+m.id+'"><span>'+(ids.indexOf(m.id)+1)+'. '+esc(m.b)+'</span><span class="cl">'+(c[m.id]?'Çalışıldı ✓':'')+' ›</span></a>':esc(o.b))+'</h2>'}
      h+=o.p.map(function(x,j){return '<div class="mt ar" lang="ar"><p>'+yz(x)+'</p></div><div class="mt tm tc" hidden><p>'+yz(o.t[j]||'')+'</p></div>'}).join('');on=o.m});
    var N=ids.filter(function(i){return n[i]});
    M.innerHTML='<div class="fd fd-b"><div style="display:flex;justify-content:space-between;align-items:baseline;gap:10px"><h1>'+esc(d.ad)+'</h1><span class="ar" lang="ar">'+esc(d.ar)+'</span></div><p class="sl">İbn Rüşd, Bidâyetü’l-müctehid · '+ids.length+' mesele'+(function(k){return k?' · '+k+' çalışıldı':''})(ids.filter(function(i){return c[i]}).length)+'</p>'+
      (son&&d.M[son]?'<p><a class="fd-d" href="#m='+son+'">Kaldığın yerden devam et: '+esc(d.M[son].b)+'</a></p>':'')+h+'</section><section id="fdN"></section></div>';
    ust('Fıkıh',d.ad,function(){kapat();meseleListe()},function(){tr=!tr;cev()});
    function cev(){[].forEach.call(M.querySelectorAll('.tc'),function(x){x.hidden=!tr});var t=document.getElementById('fdT');t.textContent='Tercüme';t.setAttribute('aria-pressed',tr)}
    cev();imamlar(M);terimler(M.firstChild);notlar();
    function notlar(){n=oku(NK);N=ids.filter(function(i){return n[i]});var k=document.getElementById('fdN');k.innerHTML='<h2>Bu bölümün notları</h2>'+(N.length?N.map(function(i){return '<div class="dl" data-n="'+i+'"><a href="#m='+i+'">'+esc(d.M[i].b)+'</a><p style="white-space:pre-wrap">'+esc(n[i])+'</p><button class="fd-d" data-y="duz">Düzelt</button> <button class="fd-d" data-y="sil">Sil</button></div>'}).join(''):'<p class="sl">Henüz not yok. Mesele sayfasında “Not” düğmesiyle yazılır.</p>');
      [].forEach.call(k.querySelectorAll('[data-y]'),function(q){q.onclick=function(){var kt=q.parentNode,i=kt.getAttribute('data-n');if(q.getAttribute('data-y')==='sil'){if(!confirm('Bu not silinsin mi?'))return;yaz(NK,i,'');notlar();return}
        notKutu(kt,i,notlar)}})}
    M.onclick=function(e){if(!M.querySelector('.fd-b'))return;if(e.target.closest('.trm,a,button,textarea,#fdN'))return;var s=e.target.closest('section[data-m]');if(s&&!String(getSelection()))gitM(s.getAttribute('data-m'),e.target.closest('.sbp')?'sebep':'')};
    history.replaceState(null,'','#b='+b);var z=S.don&&M.querySelector('section[data-m="'+S.don+'"]');S.don='';if(z){z.scrollIntoView();scrollBy(0,-hd.offsetHeight)}else scrollTo(0,0)}).catch(hata)}
function notKutu(kt,i,son){kt.innerHTML='<textarea aria-label="Not" maxlength="2000">'+esc(oku(NK)[i]||'')+'</textarea><p style="margin:8px 0"><button class="fd-d" data-y="k">Notu kaydet</button> <button class="fd-d" data-y="v">Vazgeç</button></p>';var a=kt.querySelector('textarea');a.focus();
  kt.querySelector('[data-y=k]').onclick=function(){if(yaz(NK,i,a.value.trim()))son()};kt.querySelector('[data-y=v]').onclick=son}
function hata(e){if(e&&e.stack)console.error(e);M.innerHTML='<p class="not">Yüklenemedi. İnternet bağlantınızı kontrol edip sayfayı yenileyin.</p>'}
function gitM(id,sek){for(var i=0;i<MS.length;i++)if(MS[i].id===id)return mesele(i,sek)}
/* ——— mesele ——— */
function mes(x,sek){M.onclick=null;M.innerHTML='<p class="not">Yükleniyor…</p>';
  al(x.ders).then(function(d){var m=d.M[x.id],ids=Object.keys(d.M),k=ids.indexOf(x.id),O=d.o.filter(function(o){return o.m===x.id}),c=oku(CK);
    var G={serh:m.k&&m.k.length?m.k:m.ak,mez:m.mz,sebep:m.st,delil:m.dl,usul:m.us},A=SK.filter(function(s){return G[s[0]]&&G[s[0]].length});if(!A.some(function(s){return s[0]===sek}))sek=A[0][0];var ar=true;
    yaz(CK,'_'+x.ders,x.id);
    M.innerHTML='<div class="fd"><div class="fd-m"><div class="bk" tabindex="0"></div><div class="fd-s" role="tablist">'+A.map(function(s){return '<button class="fd-d" role="tab" data-s="'+s[0]+'">'+s[1]+'</button>'}).join('')+'</div></div><div class="fd-p" role="tabpanel"></div><div id="fdK"></div>'+
      '<div class="fd-i"><button class="fd-d" id="fdN">Not</button><button class="fd-d" id="fdS"></button><button class="fd-d" id="fdP">Paylaş</button><button class="fd-d" id="fdC">Kopyala</button><a class="fd-d" href="medreseler.html#o-bidaye-'+d.n[m.u]+'">Kitapta oku</a></div></div>'+
      '<div class="fd-a fd"><div><button class="fd-d" id="fdO"'+(k?'':' disabled')+'>‹ Önceki</button><button class="fd-d" id="fdZ"></button><button class="fd-d" id="fdR"'+(k<ids.length-1?'':' disabled')+'>Sonraki ›</button></div></div>';
    var bk=M.querySelector('.bk'),pn=M.querySelector('.fd-p');
    ust(IL?'İlmihal':d.ad,m.b,function(){if(IL){kapat();meseleListe();return}S.don=x.id;bolum(x.ders)},function(){ar=!ar;bk.scrollTop=0;ciz()});
    function ic(){
      if(sek==='serh')return p(m.k||[])+(m.ak?'<div class="ak"><h3 style="margin-top:0">Aklında kalsın</h3><p>'+yz(m.ak)+'</p></div>':'');
      if(sek==='mez')return (m.it?'<h3 style="margin-top:0">İttifak</h3><p>'+yz(m.it)+'</p>':'')+'<h3>'+yz(m.mb||'')+'</h3><table>'+m.mz.map(function(z){return '<tr><th scope="row" class="'+z[0]+'" data-ad>'+AD[z[0]]+'</th><td><b>'+esc(z[1])+'.</b> '+yz(z[2])+'</td></tr>'}).join('')+'</table>'+(m.ob?'<h3>İbn Rüşd’ün andığı öbür âlimler</h3>'+m.ob.map(function(z){return '<p><b>'+esc(z[0])+':</b> '+yz(z[1])+'.</p>'}).join(''):'');
      if(sek==='sebep')return '<div class="ik">'+m.st.map(function(z){return '<div><b>'+esc(z[0])+'</b><p>'+yz(z[1])+'</p><p class="sl">'+esc(z[2])+'</p></div>'}).join('')+'</div>';
      if(sek==='delil')return m.dl.map(function(z){return '<div class="dl"><div class="ar" lang="ar">'+esc(z.ar)+'</div>'+(z.tr?'<p>'+esc(z.tr)+'</p>':'')+'<p>'+yz(z.iz)+'</p><a href="'+esc(z.u)+'">'+esc(z.ad)+' ›</a></div>'}).join('');
      return p(m.us)}
    function ciz(){bk.innerHTML=O.map(function(o){return '<div class="mt '+(ar?'ar" lang="ar"':'tm"')+'>'+p(ar?o.p:o.t)+'</div>'}).join('');pn.innerHTML='<div class="tm">'+ic()+'</div>';
      [].forEach.call(M.querySelectorAll('[role=tab]'),function(b){b.setAttribute('aria-selected',b.getAttribute('data-s')===sek)});var t=document.getElementById('fdT');t.textContent=ar?'Tercüme':'Arapça';
      imamlar(bk);terimler(M.firstChild)}
    ciz();
    [].forEach.call(M.querySelectorAll('[role=tab]'),function(b){b.onclick=function(){sek=b.getAttribute('data-s');var y=bk.scrollTop;ciz();bk.scrollTop=y;scrollTo(0,0)}});
    bk.addEventListener('click',function(e){if(e.target.closest('.sbp')&&!e.target.closest('.trm')&&G.sebep){sek='sebep';var y=bk.scrollTop;ciz();bk.scrollTop=y;scrollTo(0,0)}});
    var Z=document.getElementById('fdZ'),V=document.getElementById('fdS');function z(){var v=!!oku(CK)[x.id];Z.textContent=v?'Çalıştım ✓':'Çalıştım';Z.setAttribute('aria-pressed',v)}z();Z.onclick=function(){yaz(CK,x.id,oku(CK)[x.id]?0:1);z()};
    function v(){var q=kayitlar().indexOf(x.id)>=0;V.textContent=q?'Kaydedildi':'Kaydet';V.setAttribute('aria-pressed',q)}v();V.onclick=function(){kayitDegis(x.id);v()};
    var K=document.getElementById('fdK');function nt(){var n=oku(NK)[x.id];K.innerHTML=n?'<div class="ak"><h3 style="margin-top:0">Notum</h3><p style="white-space:pre-wrap">'+esc(n)+'</p></div>':'';document.getElementById('fdN').textContent=n?'Notu düzelt':'Not'}nt();
    document.getElementById('fdN').onclick=function(){notKutu(K,x.id,nt);K.scrollIntoView({block:'center'})};
    document.getElementById('fdP').onclick=function(){var u=location.origin+location.pathname+'#m='+x.id;if(navigator.share)navigator.share({title:m.b,url:u}).catch(function(){});else kop(u,'Bağlantı kopyalandı.')};
    document.getElementById('fdC').onclick=function(){var s=function(t){return t.replace(/⟦s\|([^⟧]*)⟧/g,'$1').replace(/⟦k\|([^⟧]*)⟧/g,'($1)').replace(/\*\*/g,'')};kop(m.b+' ('+m.ar+')\n\n'+O.map(function(o){return s(o.p.join('\n'))}).join('\n')+'\n\n'+O.map(function(o){return s(o.t.join('\n'))}).join('\n')+'\n\n'+(m.mz||[]).map(function(q){return AD[q[0]]+': '+q[1]+'. '+s(q[2])}).join('\n')+'\n— İbn Rüşd, Bidâyetü’l-müctehid · el-Mihrâb','Kopyalandı.')};
    document.getElementById('fdO').onclick=function(){gitM(ids[k-1])};document.getElementById('fdR').onclick=function(){gitM(ids[k+1])};
    history.replaceState(null,'','#m='+x.id);scrollTo(0,0)}).catch(hata)}
function kop(t,n){try{navigator.clipboard.writeText(t).then(function(){pop('<p>'+n+'</p>')},function(){pop('<p>Kopyalanamadı.</p>')})}catch(e){pop('<p>Kopyalanamadı.</p>')}}
/* terim açıklaması; klavye ile de açılır */
document.addEventListener('click',function(e){var t=e.target.closest&&e.target.closest('.fd .trm[data-t]');if(!t)return;var x=T[+t.getAttribute('data-t')];pop('<h3>'+esc(x.ad)+' <span class="ar" lang="ar">'+esc(x.ar)+'</span></h3><p>'+esc(x.m)+'</p><p style="font-size:13px;margin:0">Kaynak: '+esc(x.k)+'</p>')});
document.addEventListener('keydown',function(e){if((e.key==='Enter'||e.key===' ')&&e.target.getAttribute&&e.target.getAttribute('role')==='button'&&e.target.closest('.fd')){e.preventDefault();e.target.click()}});
/* bölüm sayfasındaki #m=… bağları */
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.fd a[href^="#m="]');if(a){e.preventDefault();e.stopPropagation();gitM(a.getAttribute('href').slice(3))}},true);
/* ana listenin başındaki bölüm satırları */
function satir(k){(L?Promise.resolve(L):getJ('data/fikih/ders/liste.json').then(function(d){return L=d})).then(function(L){if(!k.isConnected)return;var c=oku(CK);k.innerHTML='<h2 style="font-size:15px;margin:14px 4px 2px;color:#6d7a72">Bidâyetü’l-müctehid’den okunan bölümler</h2>'+L.map(function(b){var n=b[4].filter(function(i){return c[i]}).length;return '<a class="fd-l" href="#b='+b[0]+'" data-b="'+b[0]+'"><span>'+esc(b[1])+'<br><small>'+b[4].length+' mesele'+(n?' · '+n+' çalışıldı':'')+'</small></span><span class="ar" lang="ar">'+esc(b[2])+'</span></a>'}).join('');
  [].forEach.call(k.querySelectorAll('[data-b]'),function(a){a.onclick=function(e){e.preventDefault();bolum(a.getAttribute('data-b'))}})}).catch(function(){})}
window.FikihDers={bolum:bolum,mesele:mes,kapat:kapat,satir:satir};
})();
