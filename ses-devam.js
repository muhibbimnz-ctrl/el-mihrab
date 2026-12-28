/* Kur'an Dinle ya da Sesli Kitaplık çalarken başka bölüme geçilince ses burada sürer (v1222).
   kalkan.js yalnız böyle bir ses varken bu dosyayı indirir. Kayıt: localStorage "mihrab.ses"
   {tur,kim,u:[adres],b:[ad],i,t,alt,hiz,tek,uyku,uykuSon,don, devam:ayrılma zamanı, mini:1 = yer burada ilerledi} */
(function(){'use strict';
if(window.MihrabSes)return;
var K='mihrab.ses',A=new Audio(),W=new Audio(),r=null,B=null,t0=0,den=0,yz=0,d=document.documentElement;W.muted=true;
var caliyor=mihrabSes.izle(A);
function yaz(gidis){if(!r)return;r.t=t0||A.currentTime||0;r.mini=1;r.devam=gidis&&caliyor()?Date.now():0;try{localStorage.setItem(K,JSON.stringify(r))}catch(e){}}
var OY='<path d="M8 5v14l11-7z"/>',DU='<path d="M7 5h4v14H7zM13 5h4v14h-4z"/>';
function sv(p){return'<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">'+p+'</svg>'}
function kur(){if(B)return;var s=document.createElement('style');
 s.textContent='#sesMini{position:fixed;left:8px;right:8px;bottom:calc(var(--sesAlt,0px) + 6px);z-index:69;max-width:620px;margin:0 auto;height:52px;box-sizing:border-box;display:flex;align-items:center;gap:2px;padding:0 4px 0 6px;border-radius:16px;background:#1F5A43;color:#fff;box-shadow:0 4px 14px rgba(0,0,0,.22);font-family:"MX Sans","Source Sans 3",system-ui,sans-serif;direction:ltr}'+
 '#sesMini button,#sesMini a{all:unset;box-sizing:border-box;cursor:pointer;color:#fff;-webkit-tap-highlight-color:transparent}#sesMini button{flex:none;width:44px;height:44px;display:grid;place-items:center;border-radius:50%}#sesMini :focus-visible{outline:2px solid #F1D99B}#sesMini svg{width:24px;height:24px}#sesMini [data-kp] svg{width:20px;height:20px}'+
 '#sesMini a{flex:1;min-width:0;padding:4px 6px}#sesMini b,#sesMini small{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}#sesMini b{font-size:16px;font-weight:700;line-height:1.25}#sesMini small{font-size:13px;line-height:1.25;color:#F1D99B}'+
 'html.ses-mini{--mx-oyH:60px!important}html.ses-mini body{padding-bottom:calc(66px + var(--sesAlt,0px))}@media print{#sesMini{display:none}}';
 document.head.appendChild(s);B=document.createElement('div');B.id='sesMini';B.setAttribute('role','region');B.setAttribute('aria-label','Çalan ses');
 B.innerHTML='<button type="button" data-oy></button><a><b dir="auto"></b><small dir="auto"></small></a><button type="button" data-sn aria-label="Sonraki">'+sv('<path d="M5 5v14l10-7zM16 5h3v14h-3z"/>')+'</button><button type="button" data-kp aria-label="Kapat">'+sv('<path d="M6.4 5 12 10.6 17.6 5 19 6.4 13.4 12l5.6 5.6-1.4 1.4-5.6-5.6L6.4 19 5 17.6l5.6-5.6L5 6.4z"/>')+'</button>';
 document.body.appendChild(B);
 B.querySelector('[data-oy]').onclick=function(){A.paused?oyna():A.pause()};B.querySelector('[data-sn]').onclick=function(){gec(1)};B.querySelector('[data-kp]').onclick=kapat;
 document.addEventListener('click',function(){setTimeout(yer,450)},true);addEventListener('resize',yer);addEventListener('hashchange',function(){setTimeout(yer,300)});addEventListener('popstate',function(){setTimeout(yer,450)})}
/* Sayfanın kendi alt çubuğu varsa onun üstünde durur */
function yer(){if(!B||!r)return;var h=0;try{document.elementsFromPoint(innerWidth/2,innerHeight-3).some(function(e){for(;e&&e!==document.body&&e!==d;e=e.parentElement){if(B.contains(e))return false;if(getComputedStyle(e).position==='fixed'){var q=e.getBoundingClientRect();if(q.height<150&&q.width>innerWidth*.6&&q.bottom>innerHeight-4){h=innerHeight-q.top;return true}return false}}return false})}catch(e){}
 d.style.setProperty('--sesAlt',Math.round(h)+'px')}
function goster(){if(!r)return;kur();B.style.display='';d.classList.add('ses-mini');var a=B.querySelector('a');a.href=r.don;a.firstChild.textContent=r.b[r.i]||'';a.lastChild.textContent=r.alt||'';
 var o=B.querySelector('[data-oy]');o.innerHTML=sv(A.paused?OY:DU);o.setAttribute('aria-label',A.paused?'Oynat':'Duraklat');B.querySelector('[data-sn]').style.display=r.i<r.u.length-1?'':'none';yer();ortam()}
function ortam(){if(!('mediaSession' in navigator))return;var M=navigator.mediaSession;try{M.metadata=new MediaMetadata({title:r.b[r.i]||'',artist:r.alt||'',album:'el-Mihrâb',artwork:[{src:'/icon-512.png',sizes:'512x512',type:'image/png'}]})}catch(e){}
 [['play',oyna],['pause',function(){A.pause()}],['nexttrack',function(){gec(1)}],['previoustrack',function(){if(A.currentTime>5||!gec(-1))A.currentTime=0}],['seekbackward',function(){A.currentTime=Math.max(0,A.currentTime-15)}],['seekforward',function(){A.currentTime=Math.min((A.duration||1e9)-1,A.currentTime+15)}],['seekto',function(e){if(e.seekTime!=null)A.currentTime=e.seekTime}]].forEach(function(x){try{M.setActionHandler(x[0],x[1])}catch(e){}})}
/* Tarayıcı dokunulmadan ses başlatmaya izin vermezse, sayfaya ilk dokunuşta sürer */
var izin=0;function ilkDok(e){if(!e||!B||!B.contains(e.target)){if(r&&A.paused)oyna()}izinKapa()}
function izinKapa(){izin=0;['pointerup','click','keydown'].forEach(function(o){document.removeEventListener(o,ilkDok,true)})}
function oyna(){var p=A.play();if(p&&p.catch)p.catch(function(e){if(e&&e.name==='NotAllowedError'&&!izin){izin=1;['pointerup','click','keydown'].forEach(function(o){document.addEventListener(o,ilkDok,true)})}goster()})}
function yukle(t,cal){t0=t||0;var u=r.u[r.i];A.src=u;A.defaultPlaybackRate=A.playbackRate=r.hiz||1;
 if(t0>0)A.addEventListener('loadedmetadata',function(){if(r&&A.src===u)try{A.currentTime=t0}catch(e){}t0=0},{once:true});if(cal)oyna();goster()}
function gec(y){if(!r||r.i+y<0||r.i+y>=r.u.length)return false;r.i+=y;den=0;yukle(0,true);yaz();return true}
function kapat(){if(!r)return;A.pause();yaz();r=null;A.removeAttribute('src');A.load();W.removeAttribute('src');d.classList.remove('ses-mini');if(B)B.style.display='none';try{navigator.mediaSession.metadata=null}catch(e){}}
A.addEventListener('play',goster);A.addEventListener('pause',function(){if(r){yaz();goster()}});
A.addEventListener('timeupdate',function(){if(!r)return;if(r.uyku&&Date.now()>=r.uyku){r.uyku=0;A.pause();return}
 if(Date.now()-yz>5000){yz=Date.now();yaz()}var n=r.u[r.i+1],c=navigator.connection;if(n&&!r.tek&&!r.uykuSon&&A.duration-A.currentTime<40&&W.src!==n&&!(c&&c.saveData)){W.preload='auto';W.src=n}});
A.addEventListener('ended',function(){if(!r)return;if(r.tek){A.currentTime=0;oyna();return}if(r.uykuSon){r.uykuSon=0;if(r.i<r.u.length-1){r.i++;yukle(0,false);yaz()}return}if(!gec(1)){t0=0;goster()}});
A.addEventListener('error',function(){if(!r||!A.getAttribute('src'))return;if(!den){den=1;var t=t0||A.currentTime||0,k=r;setTimeout(function(){if(r===k)yukle(t,true)},1500)}else goster()});
/* Sayfada başka bir ses başlarsa bu susar */
var P=HTMLMediaElement.prototype,eski=P.play;P.play=function(){if(this!==A&&!this.muted&&!A.paused)A.pause();return eski.apply(this,arguments)};
/* Ayrılırken bu sayfadaki oynatıcı tamamen bırakır: hafızadan dönülürse eski kayıt yenisinin üstüne yazmasın */
function birak(){r=null;t0=0;izinKapa();A.pause();A.removeAttribute('src');W.removeAttribute('src');d.classList.remove('ses-mini');if(B)B.style.display='none'}
addEventListener('pagehide',function(){if(!r)return;yaz(1);birak()});
window.MihrabSes={bak:function(k){A.pause();r=k;r.devam=0;den=0;yukle(r.t,true);yaz()},kapat:birak,A:A};
})();
