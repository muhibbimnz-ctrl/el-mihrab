/* Bölüm girişinde salavat ekranı (29 Aralık 2026, sahibinin isteği): Namaz (ezan vakti ve Namaz ve Kur'an), Dirâset, İhtisas, Medrese, Kur'ân-ı Kerîm, Diller.
   Görünüş, 27 Kasım'daki açılış ekranındandır: koyu yeşil zemin, salavat, altta bir nasihat (data/nasihat.json).
   Dokununca hemen, dokunulmazsa SR sonunda kendiliğinden kapanır. Yalnız bölüme girerken çıkar; geri dönüşte, yenilemede ve bölümün iç sayfalarından gelince çıkmaz.
   Sayfa kendisi karar verir (dosya adından); index.html içindeki bölümler window.girisSalavat() çağırır. */
(function(){
var SR=7000,EN=130,AN='mihrab.nsh',H=document.documentElement,acik=null;
function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function oku(){try{return JSON.parse(localStorage.getItem(AN)||'null')}catch(e){return null}}
/* Bir sonraki giriş için nasihat hazırlanır; böylece ekran beklemeden dolu açılır */
function sonraki(f){fetch('data/nasihat.json?v=2').then(function(r){return r.json()}).then(function(j){var L=(j.n||[]).filter(function(x){return x.n&&x.n.length<=EN});if(!L.length)return;
 var s=function(){var x=L[Math.floor(Math.random()*L.length)];return{n:x.n,k:x.k,kim:x.kim}};if(f)f(s());try{localStorage.setItem(AN,JSON.stringify(s()))}catch(e){}}).catch(function(){})}
var CSS='#gsl{position:fixed;inset:0;z-index:2147483400;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:clamp(20px,4.5vh,44px);box-sizing:border-box;overflow-y:auto;padding:calc(20px + env(safe-area-inset-top,0px)) 22px calc(20px + env(safe-area-inset-bottom,0px));background:radial-gradient(120% 80% at 50% 0%,#17322B 0%,#0D1B18 62%) #0D1B18;color:#EFE6D2;text-align:center;cursor:pointer;font-family:"MX Sans","Source Sans 3",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;transition:opacity .3s;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none}'+
 '#gsl.git{opacity:0;pointer-events:none}#gsl *{box-sizing:border-box;margin:0}#gsl>div{width:100%;max-width:560px}'+
 '#gsl svg{display:block;width:150px;height:14px;margin:0 auto clamp(14px,2.6vh,24px);opacity:.75}'+
 '#gsl .g-ar{font-family:"Amiri Quran",Amiri,"Scheherazade New","Noto Naskh Arabic",serif;direction:rtl;font-size:clamp(27px,2.6vh + 1.6vw,48px);line-height:1.9;color:#D9B868}'+
 '#gsl .g-b{font-family:"MX Serif","Source Serif 4",Georgia,serif;font-weight:600;font-size:clamp(18px,1.2vh + 1.1vw,26px);line-height:1.35;color:#F4ECDA;margin-top:clamp(8px,1.6vh,18px);text-wrap:balance}'+
 '#gsl button{position:relative;overflow:hidden;display:block;width:100%;max-width:420px;min-height:52px;margin:clamp(18px,3vh,30px) auto 0;padding:13px 16px;border:1px solid rgba(217,184,104,.55);border-radius:14px;background:rgba(217,184,104,.1);color:#F4ECDA;font-family:inherit;font-size:17px;line-height:1.4;font-weight:600;cursor:pointer;-webkit-appearance:none;appearance:none}'+
 '#gsl button i{position:absolute;inset:0;background:rgba(217,184,104,.24);transform:scaleX(0);transform-origin:left;animation:gslD '+SR+'ms linear forwards}#gsl button span{position:relative}#gsl button:focus-visible{outline:2px solid #D9B868;outline-offset:3px}@keyframes gslD{to{transform:scaleX(1)}}'+
 '#gsl .g-n{min-height:128px;padding:16px 18px;border-radius:16px;background:rgba(244,236,218,.06);border:1px solid rgba(244,236,218,.1);text-align:left;visibility:hidden}#gsl .g-n.var{visibility:visible}'+
 '#gsl .g-n b{display:block;font-size:14px;font-weight:600;color:#D9B868;margin-bottom:6px}#gsl .g-n q{display:block;quotes:"“" "”";font-family:"MX Serif","Source Serif 4",Georgia,serif;font-size:clamp(16px,1vh + .7vw,20px);line-height:1.5;color:#EFE6D2}#gsl .g-n small{display:block;font-size:14px;line-height:1.4;color:rgba(239,230,210,.72);margin-top:8px}'+
 '@media(max-height:540px) and (min-width:600px){#gsl{flex-direction:row;gap:36px}#gsl .g-ar{font-size:26px;line-height:1.75}#gsl svg{display:none}#gsl button{margin-top:12px}}@media print{#gsl{display:none}}';
var AR='اللّٰهُمَّ صَلِّ عَلٰى<br>سَيِّدِنَا مُحَمَّدٍ<br>وَعَلٰى آلِهِ وَصَحْبِهِ وَسَلِّمْ';
var CER='<svg viewBox="0 0 150 14" fill="none" stroke="#D9B868" aria-hidden="true"><path d="M0 7h58M92 7h58"/><path d="M75 1l6 6-6 6-6-6z"/><circle cx="63" cy="7" r="1.6" fill="#D9B868" stroke="none"/><circle cx="87" cy="7" r="1.6" fill="#D9B868" stroke="none"/></svg>';
function goster(){if(acik||document.getElementById('gsl'))return;
 if(navigator.webdriver&&!window.__girisSina)return; /* öteki sınamaların dokunuşlarını kapatmasın; giris-test.cjs açar */
 if(!document.getElementById('gslS')){var st=document.createElement('style');st.id='gslS';st.textContent=CSS;(document.head||H).appendChild(st)}
 var d=acik=document.createElement('div'),t0=Date.now(),T;d.id='gsl';d.setAttribute('role','dialog');d.setAttribute('aria-label','Salavat');
 d.innerHTML='<div>'+CER+'<div class="g-ar" lang="ar">'+AR+'</div><p class="g-b">Peygamber Efendimize salavat getirelim</p><button type="button"><i></i><span>Sallallâhu aleyhi ve sellem</span></button></div><div class="g-n"></div>';
 function yaz(x){var N=d.querySelector('.g-n');N.innerHTML='<b>Nasihat</b><q>'+esc(x.n)+'</q><small>'+(x.kim?esc(x.kim)+' · ':'')+esc(x.k)+'</small>';N.classList.add('var')}
 var x=oku();if(x&&x.n){yaz(x);sonraki()}else sonraki(function(y){if(acik===d)yaz(y)});
 function bit(){if(acik!==d)return;acik=null;clearTimeout(T);removeEventListener('keydown',tus,true);window.__salavatAcik=document.getElementById('slv')?1:0;d.classList.add('git');setTimeout(function(){d.remove()},320)}
 function tus(e){if(e.key==='Escape'||e.key==='Enter'||e.key===' '){e.preventDefault();e.stopPropagation();bit()}}
 d.onclick=function(e){e.stopPropagation();if(Date.now()-t0>300)bit()}; /* bölümü açan dokunuş ekranı kapatmasın */
 addEventListener('keydown',tus,true);window.__salavatAcik=1;H.appendChild(d);T=setTimeout(bit,SR)}
window.girisSalavat=goster;
/* Ayrı sayfalar: ana ekrandan, alt menüden ya da dışarıdan gelindiyse */
var ANA=/\/(?:index(?:\.html)?)?$/,BOL=/\/(diraset|ihtisas|medrese|kadem|diller|dinle|sesli)(?:\.html)?$/,bu=(BOL.exec(location.pathname)||[])[1];
function giris(){try{var g=performance.getEntriesByType('navigation')[0];if(g&&g.type!=='navigate')return false}catch(e){}
 var r=null;try{r=document.referrer?new URL(document.referrer):null}catch(e){}
 if(!r||r.origin!==location.origin)return true;
 var b=(BOL.exec(r.pathname)||[])[1];if(b)return b!==bu;
 var p=r.pathname.replace(/^\/el-mihrab(?=\/)/,'');if(!ANA.test(p)||p.lastIndexOf('/')>0)return false;
 try{return sessionStorage.getItem('mihrab.scr')!=='study'}catch(e){return true}}
function basla(){if(/^(diraset|ihtisas|medrese|diller)$/.test(bu||'')){if(!location.hash&&giris())goster()}
 else if(!bu&&location.hash==='#namaz'&&document.referrer&&BOL.test(document.referrer.split(/[?#]/)[0])&&giris())goster()}
/* Alt menü sayfaları önceden arkada hazırlanır; ekran, sayfa gerçekten açılınca başlar */
if(document.prerendering)document.addEventListener('prerenderingchange',basla,{once:true});else basla();
})();
