/* el-Mihrâb kalkanı — her sayfada ilk yüklenen küçük koruma betiği.
   1) İnternet isteği sonsuza kadar beklemez (25 sn sonra bırakılır).
   2) Gizli sekme / dolu hafıza yüzünden localStorage çalışmazsa sayfa çökmez (geçici hafıza kullanılır).
   3) Sayfa açılırken bozulursa (boş ekran) "Onar" düğmesi çıkar; bozuk önbellek temizlenir, veriler korunur.
   4) Adrese ?onar yazılırsa aynı onarım kendiliğinden yapılır.
   5) Tarayıcıdan, indirilen Kur'an ve ders verisini silmemesi istenir.
   12) Yeni sürüm telefona inince altta "Yenilik hazır · Yenile" düğmesi çıkar.
   Bu dosya hiçbir koşulda hata fırlatmamalıdır; her şey try içindedir. */
(function(){
  'use strict';
  var W=window;

  /* 2) localStorage yedeği */
  try{var k='__mh';W.localStorage.setItem(k,'1');W.localStorage.removeItem(k)}catch(e){
    try{
      var M={};var mem={getItem:function(x){return Object.prototype.hasOwnProperty.call(M,x)?M[x]:null},
        setItem:function(x,v){M[x]=String(v)},removeItem:function(x){delete M[x]},clear:function(){M={}},
        key:function(i){return Object.keys(M)[i]||null},get length(){return Object.keys(M).length}};
      Object.defineProperty(W,'localStorage',{value:mem,configurable:true});
    }catch(x){}
  }

  /* 14) Android uygulaması artık el-mihrab.com'u açar. Uygulamadan ilk açılışta, eski adresteki (github.io) ilerleme bir kez buraya taşınır (tasi.html).
         İnternet yoksa beklemez, sonraki açılışta yeniden dener. */
  try{if(location.hostname==='el-mihrab.com'&&document.referrer.indexOf('android-app://app.elmihrab.quran')===0&&navigator.onLine!==false&&
      !W.localStorage.getItem('mihrab.tasindi')&&!W.sessionStorage.getItem('mihrab.tasiAtla')&&!/^\/tasi/.test(location.pathname)){
    W.sessionStorage.setItem('mihrab.uyg','1');W.localStorage.setItem('mihrab.twa','1');W.sessionStorage.setItem('mihrab.tasiDon',location.pathname+location.search+location.hash);location.replace('/tasi.html')}}catch(e){}

  /* 0) Android uygulamasının eski sürümü siteyi github.io'dan açar; orada sunucu işlevi yoktur. Fetva, ses, kıble ve vakit istekleri asıl siteye gider.
        Bildirim hariç: uygulama ezan bildirimini kendisi verir, ikinci kez gelmesin. */
  try{if(/\.github\.io$/.test(location.hostname))W.mihrabApi='https://el-mihrab.com'}catch(e){}

  /* 1) Zaman aşımı olan fetch. Cevap başladıktan sonra da izlenir: 25 sn boyunca hiç veri gelmezse bırakılır (toplam süre sınırsız,
        yavaş ama ilerleyen büyük dosya kesilmez). */
  function govde(r,c){
    try{
      if(!r||!r.body||!r.body.getReader)return r;
      var oku=function(){
        var o,L=[],n=0;try{o=r.body.getReader()}catch(e){return Promise.reject(e)}
        return new Promise(function(tamam,red){
          var t,kur=function(){clearTimeout(t);t=setTimeout(function(){try{c.abort()}catch(e){}red(new Error('zaman aşımı'))},25000)};
          (function sira(){kur();o.read().then(function(x){if(x.done){clearTimeout(t);return tamam({L:L,n:n})}L.push(x.value);n+=x.value.length;sira()},function(e){clearTimeout(t);red(e)})})()})};
      var bir=function(x){if(x.L.length===1&&x.L[0].byteLength===x.L[0].buffer.byteLength)return x.L[0];var u=new Uint8Array(x.n),i=0;x.L.forEach(function(p){u.set(p,i);i+=p.length});return u};
      var metin=function(){return oku().then(function(x){return new TextDecoder().decode(bir(x))})};
      r.text=metin;r.json=function(){return metin().then(JSON.parse)};
      r.arrayBuffer=function(){return oku().then(function(x){return bir(x).buffer})};
      r.blob=function(){var tur=r.headers.get('content-type')||'';return oku().then(function(x){return new Blob(x.L,{type:tur})})};
    }catch(e){}
    return r}
  try{
    var F=W.fetch;
    if(F&&typeof AbortController==='function'){
      W.fetch=function(u,o){
        o=o||{};if(W.mihrabApi&&typeof u==='string'&&/^\/api\/(?!bildirim)/.test(u))u=W.mihrabApi+u;
        if(o.signal)return F.call(this,u,o);
        var c=new AbortController(),t=setTimeout(function(){try{c.abort()}catch(e){}},25000);
        var o2={};for(var p in o)o2[p]=o[p];o2.signal=c.signal;
        return F.call(this,u,o2).then(function(r){clearTimeout(t);return govde(r,c)},function(e){clearTimeout(t);throw e});
      };
    }
  }catch(e){}

  /* 15) Güvenlik kuralları sunucudan başlıkla gelir (_headers). Sayfaya <meta CSP> YAZMAYIN: Chrome o satırı görünce dosyaları önceden indirmeyi bırakır,
         sayfa 2 kat yavaş açılır. Başlığın olmadığı eski adreste (github.io) kural buradan konur. */
  try{if(/\.github\.io$/.test(location.hostname)){var gm=document.createElement('meta');gm.httpEquiv='Content-Security-Policy';
    gm.content="object-src 'none'; base-uri 'self'; form-action 'self'";document.head.appendChild(gm)}}catch(e){}

  /* 13) Adresten (# ve ?) gelen değeri çözer. Bozuk değerde (ör. #/%) sayfayı çökertmez, boş metin döner; sayfa ana ekranını açar. */
  W.mihrabCoz=function(x){try{return decodeURIComponent(x)}catch(e){return ''}};

  /* 6) Ekran yönü (Ayarlar › Ekran yönü): 'oto' | 'portrait' | 'landscape'. Yüklü uygulamada çalışır; tarayıcı sekmesinde desteklenmezse sessizce geçilir. */
  try{
    var yon=function(v){try{var o=W.screen&&W.screen.orientation;if(!o)return;
      if(v==='portrait'||v==='landscape'){var p=o.lock(v);if(p&&p.catch)p.catch(function(){})}else if(o.unlock)o.unlock()}catch(e){}};
    W.mihrabYon=function(v){try{W.localStorage.setItem('mihrab.yon',v)}catch(e){}yon(v)};
    var kv=null;try{kv=W.localStorage.getItem('mihrab.yon')}catch(e){}
    if(kv==='portrait'||kv==='landscape'){yon(kv);W.addEventListener('pageshow',function(){yon(kv)})}
  }catch(e){}

  /* 3–4) Onarım */
  function onar(){
    var isler=[];
    try{if(navigator.serviceWorker&&navigator.serviceWorker.getRegistrations)
      isler.push(navigator.serviceWorker.getRegistrations().then(function(rs){return Promise.all(rs.map(function(r){return r.unregister()}))}))}catch(e){}
    try{if(W.caches)isler.push(caches.keys().then(function(ks){
      /* Uygulama kabuğu silinir; indirilmiş Kur'an/ders verisi (mihrab-data-*) korunur */
      return Promise.all(ks.filter(function(x){return x.indexOf('mihrab-v')===0}).map(function(x){return caches.delete(x)}))}))}catch(e){}
    var git=function(){try{var u=location.pathname+location.hash;location.replace(u)}catch(e){location.reload()}};
    Promise.all(isler).then(git,git);setTimeout(git,4000);
  }
  W.mihrabOnar=onar;
  try{if(/[?&]onar\b/.test(location.search)){onar();return}}catch(e){}

  var hatalar=0,ilk=Date.now();
  function kaydet(m){try{hatalar++;W.localStorage.setItem('mihrab.sonhata',JSON.stringify({t:new Date().toISOString(),s:location.pathname,m:String(m).slice(0,300)}))}catch(e){}}
  /* 16) Kendini onarma: sitenin bir betiği hiç inmezse ya da yerine sayfa gelmişse (yarım kalan güncelleme, bozuk kopya) o kopya silinir ve
         sayfa bir kez kendiliğinden yenilenir. Aynı sayfada 10 dakikada bir kereden fazla denenmez; internet yoksa hiç denenmez. */
  var duzeltildi=false;
  function duzelt(u){try{
    if(duzeltildi||navigator.onLine===false||!u||new URL(u,location.href).origin!==location.origin)return;
    var A='mihrab.duzelt:'+location.pathname,t=+W.sessionStorage.getItem(A)||0;if(Date.now()-t<6e5)return;
    W.sessionStorage.setItem(A,String(Date.now()));if(!W.sessionStorage.getItem(A))return;duzeltildi=true;
    var git=function(){location.reload()};
    if(!W.caches)return git();
    caches.keys().then(function(ks){return Promise.all(ks.filter(function(x){return x.indexOf('mihrab-')===0}).map(function(x){return caches.open(x).then(function(c){return c.delete(u)})}))}).then(git,git);setTimeout(git,3000);
  }catch(e){}}
  W.addEventListener('error',function(e){
    try{var ht=e&&e.target;if(ht&&ht.tagName==='SCRIPT'&&ht.src&&document.readyState!=='complete')duzelt(ht.src);
      else if(e&&e.filename&&/\.js(\?|$)/.test(e.filename)&&/SyntaxError: (Unexpected token '?<'?|expected expression, got '<')$/.test(e.message||''))duzelt(e.filename)}catch(x){}
    try{if(e&&e.target&&e.target!==W&&e.target.tagName)return; /* resim/ses yüklenemedi: önemsiz */
      kaydet((e&&e.message)||'hata')}catch(x){}
  },true);
  W.addEventListener('unhandledrejection',function(e){try{var r=e&&e.reason;
    if(r&&(r.name==='AbortError'))return; kaydet((r&&r.message)||r||'promise')}catch(x){}});

  function bosMu(){
    try{var b=document.body;if(!b)return true;
      var t=(b.innerText||'').replace(/\s+/g,'');return t.length<40}catch(e){return false}
  }
  function bar(){
    try{if(document.getElementById('mhOnar'))return;
      var d=document.createElement('div');d.id='mhOnar';d.setAttribute('role','alert');
      d.style.cssText='position:fixed;left:12px;right:12px;bottom:16px;z-index:2147483647;background:#1f2937;color:#fff;padding:14px 16px;border-radius:14px;font:15px/1.4 system-ui,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.3);display:flex;gap:10px;align-items:center;flex-wrap:wrap';
      d.innerHTML='<span style="flex:1;min-width:180px">Sayfa düzgün açılmadı. Onarmak indirdiğiniz verileri silmez.</span>';
      var a=document.createElement('button');a.textContent='Onar';a.style.cssText='background:#10b981;color:#fff;border:0;border-radius:10px;padding:9px 18px;font:600 15px system-ui,sans-serif';
      a.onclick=onar;
      var y=document.createElement('button');y.textContent='Yenile';y.style.cssText='background:transparent;color:#fff;border:1px solid #6b7280;border-radius:10px;padding:8px 14px;font:15px system-ui,sans-serif';
      y.onclick=function(){location.reload()};
      d.appendChild(a);d.appendChild(y);document.body.appendChild(d);
    }catch(e){}
  }
  /* Açılıştan birkaç saniye sonra ekran boşsa ve hata olduysa (ya da tamamen boşsa) onarım öner */
  W.addEventListener('load',function(){
    setTimeout(function(){try{if(bosMu()&&(hatalar>0||Date.now()-ilk>6000))bar()}catch(e){}},5000);
  });

  /* 5) Kalıcı depolama isteği (Android Chrome genelde sessizce kabul eder) */
  try{if(navigator.storage&&navigator.storage.persist&&!W.localStorage.getItem('mihrab.persist')){
    navigator.storage.persisted().then(function(p){if(p)return true;return navigator.storage.persist()})
      .then(function(){try{W.localStorage.setItem('mihrab.persist','1')}catch(e){}},function(){});
  }}catch(e){}

  /* 8) Bilgisayar ekranı: telefona göre 760 px'lik dar sütunla yazılmış sayfalar geniş ekranda genişler, kartlar çoğalır */
  try{
    var gs=document.createElement('style');
    gs.textContent='@media (min-width:1100px){html.genis main{max-width:1060px!important}'+
      'html.genis body.mdLanding #modes{grid-template-columns:repeat(4,1fr)!important}'+
      'html.genis .tiles{grid-template-columns:repeat(3,1fr)!important}}';
    (document.head||document.documentElement).appendChild(gs);
    var gk=function(){try{var m=document.querySelector('main');if(m&&getComputedStyle(m).maxWidth==='760px')document.documentElement.classList.add('genis')}catch(e){}};
    if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',gk);else gk();
  }catch(e){}

  /* 11) Tablet (dokunmatik, kısa kenarı 600 px ve üstü): sayfa telefon boyunda küçük kalmasın.
        Görünüm genişliği biraz daraltılır, böylece yazı, düğme ve kutular birlikte büyür (taşma olmaz);
        dar sütunlar genişler, kutucuk menüleri ekranı doldurur. Telefon ve bilgisayar etkilenmez. */
  try{
    var TD=document.documentElement,sc=W.screen||{},kisa=Math.min(sc.width||0,sc.height||0),uzun=Math.max(sc.width||0,sc.height||0);
    if(kisa>=600&&W.matchMedia&&W.matchMedia('(pointer:coarse)').matches){
      TD.classList.add('tbl');
      var olc=function(){var yatik=W.matchMedia('(orientation:landscape)').matches,g=yatik?uzun:kisa,d=W.outerWidth||0;
        if(d>0&&d<g*0.9)g=d; /* bölünmüş ekran */
        if(g<700)return 0;return Math.max(700,Math.round(g/(yatik?1.16:1.18)))};
      var asil=null,vp=function(){try{var m=document.querySelector('meta[name=viewport]');if(!m)return false;
        if(asil===null)asil=m.getAttribute('content')||'';
        var w=olc(),c=w?'width='+w+',viewport-fit=cover':asil;if(m.getAttribute('content')!==c)m.setAttribute('content',c);return true}catch(e){return true}};
      if(!vp()){var vo=new MutationObserver(function(){if(vp())vo.disconnect()});vo.observe(TD,{childList:true,subtree:true})}
      W.matchMedia('(orientation:landscape)').addEventListener('change',function(){vp();setTimeout(vp,300)});
      var ts=document.createElement('style');
      ts.textContent='@media (min-width:700px){'+
        'html.tbl main,html.tbl .wrap{max-width:1120px!important}'+
        'html.tbl #hd .top,html.tbl #hd .bas,html.tbl #kay,html.tbl .mx-ust-in{max-width:1120px!important}'+
        /* Dirâset: altı kutu ekranı doldurur */
        'html.tbl[data-mxs=diraset] main{display:flex;flex-direction:column;min-height:calc(100dvh - 146px);padding-bottom:18px}'+
        'html.tbl[data-mxs=diraset] .ds-l{flex:1;grid-auto-rows:1fr;gap:14px}'+
        'html.tbl .ds-k{padding:16px 40px 16px 20px;gap:20px;border-radius:20px}'+
        'html.tbl .ds-k .rk{width:88px;height:115px;border-radius:44px 44px 9px 9px;padding-top:30px}html.tbl .ds-k .rk>span{font-size:22px}'+
        'html.tbl .ds-k b{font-size:22px}html.tbl .ds-k small{font-size:16.5px}html.tbl .ds-k em{font-size:14px}'+
        /* Diller: kutular büyür */
        'html.tbl[data-mxs=diller] .ysec>a{min-height:max(96px,10.6vh)!important;box-sizing:border-box}html.tbl[data-mxs=diller] .ysec .ad{font-size:21px!important}html.tbl[data-mxs=diller] .ysec small{font-size:15.5px!important}'+
        '}'+
        '@media (min-width:700px) and (orientation:portrait){html.tbl .ds-k{padding:16px 34px 16px 16px;gap:14px}}'+
        '@media (min-width:900px) and (orientation:landscape){html.tbl .ds-l{grid-template-columns:repeat(3,1fr)}html.tbl .ds-k{padding:14px 32px 14px 16px;gap:14px}html.tbl .ds-k .rk{width:76px;height:100px;padding-top:26px}html.tbl .ds-k .rk>span{font-size:19px}html.tbl .ds-k b{font-size:20px}html.tbl .ds-k small{font-size:15.5px}html.tbl .tiles{grid-template-columns:repeat(3,1fr)!important}html.tbl body.mdLanding #modes{grid-template-columns:repeat(4,1fr)!important}}'+
        '@media (min-width:900px){html.tbl[data-mxs=ihtisas] main,html.tbl[data-mxs=kadem] main{max-width:1120px!important}}';
      (document.head||TD).appendChild(ts);
    }
  }catch(e){}

  /* 13) Geri dönünce aynı yer: listeden bir kayda girip geri gelince liste başa sarmaz, bırakılan yere iner.
        İçerik sonradan çizilebildiği için hedefe 3 sn boyunca yaklaşılır; kullanıcı ekrana dokunursa hemen bırakılır. */
  var yereDon=function(){};
  try{(function(){
    var YK=function(){return 'mihrab.yer:'+location.pathname+location.search},yig=[location.href],pos={},is=0,boy=history.length;
    var ust=function(){return Math.round(W.pageYOffset||0)};
    var birak=function(){is++};
    ['pointerdown','touchstart','wheel','keydown'].forEach(function(t){W.addEventListener(t,birak,{passive:true,capture:true})});
    yereDon=function(y){if(!(y>0))return;var no=++is,bas=Date.now(),tamam=0;(function sira(){if(no!==is)return;
      try{var enc=(document.scrollingElement||document.documentElement).scrollHeight-W.innerHeight;
        if(enc>=y-4){if(Math.abs(ust()-y)>2){W.scrollTo({top:y,left:0,behavior:'instant'});tamam=0}else tamam++}
        if(tamam>7||Date.now()-bas>3000){is++;return}}catch(e){return}
      setTimeout(sira,60)})()};
    /* adres değişti: geri mi dönüldü, ileri mi gidildi, yoksa adres yerinde mi değiştirildi? */
    var yerine=false,atla=-1;
    var degis=function(olay){var u=location.href,n=yig.length;if(u===yig[n-1])return;
      if(yerine){yerine=false;yig[n-1]=u;boy=history.length;return}
      if(atla>=0){var h=atla;atla=-1;if(yig[h]===u){yig.length=h+1;boy=history.length;if(olay)yereDon(pos[u]);return}}
      if(n>1&&yig[n-2]===u){yig.pop();if(olay)yereDon(pos[u])}
      else if(!olay&&history.length===boy)yig[n-1]=u;
      else{yig.push(u);if(yig.length>30)yig.shift()}
      boy=history.length};
    var yaz=function(){if(location.href===yig[yig.length-1])pos[location.href]=ust()};
    /* mihrabGit(#x): geçmişe adım eklemeden ekran değiştirir (okuyucuda ünite ve sekme değişimi; geri tuşu kitaba döner).
       mihrabGeri(#x, uygun): geçmişte o ekran (ya da uygun(adres) olan en yakın ekran) varsa ona döner, yoksa bulunulan adımın yerine onu açar. */
    W.mihrabGit=function(h){var u=new URL(h,location.href).href;if(u===location.href)return;yaz();yerine=true;location.replace(u)};
    W.mihrabGeri=function(h,uygun){var u=new URL(h,location.href).href,i=yig.length-2;yaz();
      for(;i>=0;i--)if(uygun?uygun(yig[i]):yig[i]===u){atla=i;history.go(i-yig.length+1);return}W.mihrabGit(h)};
    var bek=0;W.addEventListener('scroll',function(){if(bek)return;bek=1;setTimeout(function(){bek=0;if(location.href!==yig[yig.length-1])degis(false);else yaz()},120)},{passive:true});
    document.addEventListener('click',yaz,true);
    W.addEventListener('popstate',function(){degis(true)});W.addEventListener('hashchange',function(){degis(true)});
    W.addEventListener('pagehide',function(){try{yaz();var o={};yig.forEach(function(u){if(pos[u])o[u]=pos[u]});W.sessionStorage.setItem(YK(),JSON.stringify({y:yig,p:o}))}catch(e){}});
    /* başka sayfaya gidip geri gelince ya da sayfa yenilenince */
    var gt='';try{gt=performance.getEntriesByType('navigation')[0].type}catch(e){}
    if(gt==='back_forward'||gt==='reload'){var k=JSON.parse(W.sessionStorage.getItem(YK())||'null');
      if(k&&Array.isArray(k.y)&&k.y[k.y.length-1]===location.href&&k.p&&typeof k.p==='object'){yig=k.y;pos=k.p;yereDon(+pos[location.href])}}
  })()}catch(e){}

  /* 9) Geri tuşu (adresi değişmeden ekran değiştiren sayfalar): ekran değişince geçmişe bir adım yazılır;
        telefonun geri tuşuna basılınca sayfanın kendi "‹ … / ← Geri" düğmesine basılır, sayfadan çıkılmaz */
  try{if(/\/(almanca|fransizca|ispanyolca|siyer|fikih|hadis)(\.html)?$/.test(location.pathname)){
    var derin=0,ici=false,yerler=[];
    var ozet=function(){var m=document.querySelector('main')||document.body;return m?(m.innerText||'').slice(0,300):''};
    var yer=function(){return location.pathname+location.search};
    var gorunur=function(x){var r=x.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(x).visibility!=='hidden'};
    var geriBul=function(){var L=[].slice.call(document.querySelectorAll('button,a,[role=button]')).filter(gorunur),i,t;
      for(i=0;i<L.length;i++){t=(L[i].innerText||'').trim();if(/^(‹|←)/.test(t)&&!/Önceki|el-Mihr/i.test(t))return L[i]}
      for(i=0;i<L.length;i++){if(L[i].matches('[aria-pressed="true"],[aria-selected="true"],.on,.sec,.aktif')&&L[i].closest('nav,header,.sekme,.tabs,.sek,[role=tablist]'))return L[i]}
      return null};
    document.addEventListener('click',function(e){try{if(ici)return;var a=e.target.closest&&e.target.closest('a');
      if(a&&a.getAttribute('href')&&!/^#/.test(a.getAttribute('href')))return;if(e.target.closest&&e.target.closest('input,select,textarea'))return;
      var once=ozet(),y=yer(),py=W.pageYOffset||0;setTimeout(function(){try{if(yer()!==y||ozet()===once)return;derin++;yerler[derin]=py;history.pushState({mhg:derin},'',location.href)}catch(x){}},400)}catch(x){}},true);
    W.addEventListener('popstate',function(){try{if(derin<=0)return;var py=yerler[derin];derin--;var b=geriBul();if(!b)return;
      if(b.tagName==='A'&&!b.onclick&&b.getAttribute('href')&&!/^#/.test(b.getAttribute('href')))return;
      ici=true;b.click();yereDon(py);setTimeout(function(){ici=false},600)}catch(x){ici=false}});
  }}catch(e){}

  /* 10) Donma önleyici (bütün sayfalar).
     - Telefon takılırsa (ekran 2 sn'den uzun donarsa ya da kısa sürede çok uzun iş birikirse) "hafif mod" kendiliğinden açılır:
       animasyon, geçiş efekti, gölge bulanıklığı ve yumuşak kaydırma kapanır; sayfa aynı kalır, yalnız daha az yorar.
       Hafızası 2 GB ve altı olan telefonlarda baştan açıktır. Kendiliğinden açılan hafif mod 7 gün sonra yeniden denenir.
       Elle: mihrabHafif(true) açar, mihrabHafif(false) kapatır (seçim saklanır), mihrabHafif('oto') otomatiğe döner.
     - Sayfa arka plandayken (başka uygulamaya geçilince) animasyonlar durdurulur; ses ve vakit sayaçlarına dokunulmaz.
     - Resimler ekrana gelince yüklenir ve ana iş parçacığını kilitlemeden çözülür. */
  try{
    var DE=document.documentElement,HK='mihrab.hafif';
    var hs=document.createElement('style');
    hs.textContent='html.mh-hafif *,html.mh-hafif *::before,html.mh-hafif *::after{animation-duration:.001ms!important;animation-delay:0s!important;animation-iteration-count:1!important;transition-duration:.001ms!important;transition-delay:0s!important;scroll-behavior:auto!important;backdrop-filter:none!important;-webkit-backdrop-filter:none!important}'+
      'html.mh-hafif *{text-shadow:none!important}html.mh-gizli *,html.mh-gizli *::before,html.mh-gizli *::after{animation-play-state:paused!important}';
    (document.head||DE).appendChild(hs);
    var hOku=function(){try{return JSON.parse(W.localStorage.getItem(HK)||'null')}catch(e){return null}};
    var hYaz=function(v){try{if(v==null)W.localStorage.removeItem(HK);else W.localStorage.setItem(HK,JSON.stringify(v))}catch(e){}};
    var hAc=function(a){try{DE.classList.toggle('mh-hafif',!!a)}catch(e){}};
    var hv=hOku();
    if(hv&&hv.m==='oto'&&Date.now()-(hv.t||0)>7*864e5){hv=null;hYaz(null)}
    var dusuk=false;try{dusuk=(navigator.deviceMemory&&navigator.deviceMemory<=2)||(navigator.connection&&navigator.connection.saveData)}catch(e){}
    hAc(hv?hv.m!=='kapali':dusuk);
    W.mihrabHafif=function(v){if(v==='oto'){hYaz(null);hAc(dusuk);return}hYaz({m:v?'acik':'kapali',t:Date.now()});hAc(!!v)};
    /* otomatik açılma: yalnız kullanıcı kendisi kapatmadıysa */
    var otoAc=function(neden){try{if(DE.classList.contains('mh-hafif'))return;var x=hOku();if(x&&x.m==='kapali')return;
      hYaz({m:'oto',t:Date.now(),n:neden});hAc(true)}catch(e){}};
    /* a) Kalp atışı: sayfa görünürken saniyede bir; arada 2,5 sn'den uzun boşluk = ekran dondu */
    var son=Date.now(),donma=0,gor=!document.hidden;
    setInterval(function(){var n=Date.now();if(gor&&!document.hidden&&n-son>2500){donma++;if(donma>=2)otoAc('donma')}son=n},1000);
    /* b) Uzun işler: 20 sn içinde toplam 3 sn'yi geçerse */
    try{if(W.PerformanceObserver&&PerformanceObserver.supportedEntryTypes&&PerformanceObserver.supportedEntryTypes.indexOf('longtask')>=0){
      var uz=[];new PerformanceObserver(function(l){try{var n=performance.now();l.getEntries().forEach(function(x){uz.push([x.startTime,x.duration])});
        uz=uz.filter(function(x){return n-x[0]<20000});var top=0;uz.forEach(function(x){top+=x[1]});
        if(top>3000&&performance.now()>4000)otoAc('uzun-is')}catch(e){}}).observe({type:'longtask',buffered:false})}}catch(e){}
    /* c) Arka planda animasyonlar durur */
    document.addEventListener('visibilitychange',function(){try{gor=!document.hidden;son=Date.now();DE.classList.toggle('mh-gizli',document.hidden)}catch(e){}});
    W.addEventListener('pageshow',function(){son=Date.now();gor=!document.hidden;DE.classList.remove('mh-gizli')});
    /* d) Resimler: ekrandan uzaktakiler sonradan yüklenir, hepsi arka planda çözülür (tek geçiş, gözlemci yok) */
    var resim=function(){try{var h=(W.innerHeight||800)*1.5;[].forEach.call(document.images,function(i){
      if(!i.hasAttribute('decoding'))i.decoding='async';
      if(!i.hasAttribute('loading')&&!i.complete){var r=i.getBoundingClientRect();if(r.top>h)i.loading='lazy'}})}catch(e){}};
    if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){requestAnimationFrame(resim)});else resim();
  }catch(e){}

  /* 7) Uygulamanın bir bölümünü açan kişi, ana sayfaya dönünce tanıtım sayfasına yönlendirilmez */
  try{if(!/\/(index(\.html)?)?$/.test(location.pathname)&&!/tanitim/.test(location.pathname))W.localStorage.setItem('mihrab.tanitim','1')}catch(e){}

  /* 12) Yeni sürüm inince (service worker değişince) düğme gösterilir; sayfa habersiz yenilenmez, çalan ses kesilmez */
  try{var SW=navigator.serviceWorker;if(SW&&SW.controller){
    var yeniVar=false,bak=function(){try{SW.getRegistration().then(function(r){if(r)return r.update()}).catch(function(){})}catch(e){}};
    SW.addEventListener('controllerchange',function(){if(yeniVar)return;yeniVar=true;setTimeout(function(){try{
      if(!document.body||document.getElementById('mhYeni'))return;var d=document.createElement('div');d.id='mhYeni';d.setAttribute('role','status');
      d.style.cssText='position:fixed;left:50%;transform:translateX(-50%);bottom:calc(92px + env(safe-area-inset-bottom,0px));z-index:2147483646;background:#0e3b2b;color:#fff;border:1.5px solid #c8a052;border-radius:28px;padding:5px 6px 5px 18px;display:flex;align-items:center;gap:8px;white-space:nowrap;font:600 15px/1.2 system-ui,sans-serif;box-shadow:0 8px 26px rgba(0,0,0,.35)';
      d.innerHTML='<span>Yenilik hazır</span><button type="button" style="min-height:44px;padding:0 18px;border:0;border-radius:22px;background:#e6c27a;color:#1d2a20;font:700 15px system-ui,sans-serif">Yenile</button><button type="button" aria-label="Kapat" style="width:40px;height:44px;border:0;background:none;color:#fff;font:20px system-ui">×</button>';
      var b=d.getElementsByTagName('button');b[0].onclick=function(){try{W.sessionStorage.setItem('mihrab.salavat','1')}catch(e){}location.reload()};b[1].onclick=function(){d.remove()};
      document.body.appendChild(d)}catch(e){}},1200)});
    W.addEventListener('load',function(){setTimeout(bak,3000)});document.addEventListener('visibilitychange',function(){if(!document.hidden)bak()});
  }}catch(e){}

  /* 13) Kur'an Dinle / Sesli Kitaplık çalarken bölüm değişince ses sürer. Çalan sayfa ayrılırken mihrabSes.birak(kayıt) yazar;
         açılan sayfa sesin sahibiyse mihrabSes.al(tur, iş) ile kendisi, değilse küçük oynatıcı (ses-devam.js) devralır. */
  try{(function(){var SK='mihrab.ses',sahip='',is=null;
    var oku=function(){try{var s=JSON.parse(W.localStorage.getItem(SK)||'null');return s&&Array.isArray(s.u)&&s.u.length?s:null}catch(e){return null}};
    var koy=function(s){try{W.localStorage.setItem(SK,JSON.stringify(s))}catch(e){}};
    var bak=function(){if(document.prerendering)return;var s=oku();if(!s)return;var taze=s.devam&&Date.now()-s.devam<15000;
      if(s.tur===sahip){if(W.MihrabSes)W.MihrabSes.kapat();if(!taze&&!s.mini)return;var k=JSON.parse(JSON.stringify(s));s.devam=0;s.mini=0;koy(s);is(k,!!taze);return}
      if(!taze)return;s.devam=0;koy(s);if(W.MihrabSes){W.MihrabSes.bak(s);return}
      var e=document.createElement('script');e.src='/ses-devam.js?v=2';e.onload=function(){W.MihrabSes.bak(s)};document.head.appendChild(e)};
    /* Tarayıcı sayfayı hafızaya alırken sesi pagehide'dan ÖNCE kendisi durdurur; o durumda da "çalıyordu" sayılır */
    var izle=function(a){var dur=0,elle=0,es=a.pause;a.pause=function(){elle=1;return es.apply(a,arguments)};a.addEventListener('play',function(){dur=0;elle=0});a.addEventListener('pause',function(){dur=Date.now()});a.addEventListener('emptied',function(){dur=1});
      var basladi=0;a.addEventListener('playing',function(){basladi=1});a.addEventListener('emptied',function(){basladi=0});
      return function(){return!a.ended&&(!a.paused||!!basladi&&!elle&&(!dur||Date.now()-dur<400))}};
    W.mihrabSes={izle:izle,birak:function(s){s.devam=Date.now();s.mini=0;koy(s)},al:function(tur,f){sahip=tur;is=f;if(document.readyState==='complete')bak()}};
    var ilk=function(){setTimeout(bak,0)};
    if(document.prerendering)document.addEventListener('prerenderingchange',ilk,{once:true});
    if(document.readyState==='complete')ilk();else W.addEventListener('load',ilk);
    /* Hafızadan geri gelen sayfa, ayrılan sayfa kaydını yazmadan önce açılabilir: kayıt gelene kadar kısa süre yeniden bakılır */
    var bekle=0,birkac=function(){bekle=Date.now()+4000;[0,120,350,800,1600,3000].forEach(function(z){setTimeout(function(){if(!document.hidden)bak()},z)})};
    W.addEventListener('storage',function(e){if(e.key===SK&&Date.now()<bekle&&!document.hidden)bak()});
    W.addEventListener('pageshow',function(e){if(e.persisted)birkac()});
  })()}catch(e){}

  /* 6) Sayfadan çıkınca sesli okuma durur (Android'de başka sayfaya geçince ses devam edebiliyordu) */
  try{W.addEventListener('pagehide',function(){try{if(W.speechSynthesis)W.speechSynthesis.cancel()}catch(e){}})}catch(e){}
})();
