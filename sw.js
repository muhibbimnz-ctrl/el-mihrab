/* el-Mihrâb service worker
   - Uygulama kabuğu: önce telefondaki kopya (hemen açılır), arkada yenisi indirilir
   - Kur'an, meal, tefsir, kıraat servisleri: önce ağ (8 sn), olmazsa daha önce okunan kopya, o da yoksa bir kez daha dener */
const V='mihrab-v980', DATA='mihrab-data-v1';
/* Cloudflare Pages "x.html" adresini "x"e yönlendirir. Yönlendirilmiş cevap telefona olduğu gibi saklanırsa
   internetsiz açılışta tarayıcı onu reddeder; bu yüzden temiz bir kopyası saklanır ve iki adres de denenir. */
function temiz(r){return r&&r.redirected?new Response(r.body,{status:r.status,statusText:r.statusText,headers:r.headers}):r}
function esler(url){const u=new URL(url),p=u.pathname,o=u.origin;
  if(p.endsWith('/'))return[o+p+'index.html'];if(p.endsWith('/index.html'))return[o+p.slice(0,-10)];
  if(p.endsWith('.html'))return[o+p.slice(0,-5)];if(!/\.[a-z0-9]+$/i.test(p))return[o+p+'.html'];return[]}
async function sakla(c,key,r){const t=temiz(r);const ks=[key];if(r.redirected&&r.url)ks.push(r.url);
  await Promise.all(ks.map(k=>c.put(k,t.clone()).catch(()=>{})))}
const SHELL=['./','./index.html','./sesli.html','./sesli.js?v=22','./sesli-dugme.js?v=1','./vakit.js?v=4','./ust.js?v=6','./hesap.js?v=6','./hesap-ayar.js?v=8','./medrese.html','./kisayol.js?v=4','./ks-medrese.webmanifest','./img/ks/medrese-96.png','./ks-kadem.webmanifest','./ks-diller.webmanifest','./ks-ihtisas.webmanifest','./img/ks/diraset-96.png','./img/ks/kadem-96.png','./img/ks/diller-96.png','./img/ks/namaz-96.png','./img/ks/ihtisas-96.png','./safvet.html','./elifba.html','./ihtisas.html','./kadem.html','./diller.html','./ales.html','./ingilizce-unite.html','./ingilizce-kelime.html','./data/ingilizce-kelime/harita.json','./farsca-unite.html','./data/farsca-ders/harita.json','./arapca-unite.html','./data/arapca-ders/harita.json','./data/ingilizce/harita.json','./nasil.js?v=2','./cocuk.html','./cocuk-dil.js?v=2','./data/cocuk/dil.json?v=2','./cocuk-oyun.js','./cocuk-giydir.js?v=1','./data/cocuk/icerik.json?v=2','./medrese.js','./kk.js','./okuyucu.js','./kulliyat.js','./kilit.js?v=1','./kelime.js','./kalkan.js','./okuma-ayar.js','./hadis.html','./hadis-arama.js','./fikih.html','./siyer.html','./ahlak.html','./zikir.html','./delail.html','./nasihat.html','./vaaz.html','./salavat.js?v=4','./data/nasihat.json','./kible.html','./kaza.html','./ucaylar.html','./ingilizce-yds.html','./data/ucaylar.json?v=2','./ozel.html','./hatim.html','./haber.html','./soru.html','./cami.html','./arac.css?v=1','./mihrab-ui.css?v=8','./mihrab-ui.js?v=3','./arac.js?v=1','./data/delail.json?v=1','./akaid.html','./sozluk.html','./kitaplik.js','./data/zikir.json','./manifest.webmanifest','./icon-192.png','./icon-512.png','./apple-touch-icon.png'];
const API=['api.alquran.cloud','api.quran.com','api.qurancdn.com','api.quranpedia.net','quranenc.com','api.aladhan.com'];
const FONT=['fonts.googleapis.com','fonts.gstatic.com','api2.quranpedia.net','static.qurancdn.com','verses.quran.foundation'];
/* Kurulum: tek bir dosya inmezse bütün kurulum bozulmasın diye dosyalar tek tek saklanır */
self.addEventListener('install',e=>{e.waitUntil(caches.open(V).then(c=>Promise.all(SHELL.map(x=>fetch(x,{cache:'no-cache'}).then(r=>{if(r.ok)return sakla(c,new URL(x,location).href,r)}).catch(()=>{})))).then(()=>self.skipWaiting()))});
/* Önbellek şişmesin: servis cevapları en çok 1500, yazı tipleri en çok 300 kayıt (en eskiler silinir) */
async function budama(){try{const c=await caches.open(DATA),ks=await c.keys();const api=ks.filter(k=>API.includes(new URL(k.url).hostname));
  if(api.length>1500)await Promise.all(api.slice(0,api.length-1200).map(k=>c.delete(k)));
  const fo=ks.filter(k=>FONT.includes(new URL(k.url).hostname));if(fo.length>300)await Promise.all(fo.slice(0,fo.length-250).map(k=>c.delete(k)))}catch(e){}}
self.addEventListener('activate',e=>{budama();e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('mihrab-v')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
function timeout(p,ms){return Promise.race([p,new Promise((_,r)=>setTimeout(()=>r(new Error('timeout')),ms))])}
self.addEventListener('fetch',e=>{
  const req=e.request;if(req.method!=='GET')return;
  const u=new URL(req.url);
  /* Google girişi (/__/auth, /__/firebase) her zaman doğrudan ağdan; önbelleğe alınmaz. */
  if(u.origin===location.origin&&u.pathname.startsWith('/__/'))return;
  /* Sunucu işlevleri (Farsça ses /api/ses, fetva): tarayıcının kendi önbelleği yeter; ses dosyalarındaki parça (Range) istekleri bozulmasın diye dokunulmaz. */
  if(u.origin===location.origin&&u.pathname.startsWith('/api/'))return;
  if((u.origin===location.origin||u.hostname==='el-mihrab.pages.dev')&&u.pathname.includes('/data/q/')){
    e.respondWith(caches.open(DATA).then(c=>c.match(req).then(r=>r||fetch(req).then(n=>{if(n.ok)c.put(req,n.clone()).catch(()=>{});return n}))));return}
  /* Medrese verisi (kitaplar, YDS, kelime çözümlemesi): önce saklanan kopya, arkada güncelle */
  /* Dil sayfalarının ders verisi (veri/*.js?v=özet): adres özetle değiştiği için önce telefondaki kopya; yenisi gelince eskisi silinir */
  if(u.origin===location.origin&&u.pathname.includes('/veri/')&&u.pathname.endsWith('.js')){
    e.respondWith(caches.open(DATA).then(c=>c.match(req).then(r=>r||fetch(req).then(n=>{if(n.ok){c.put(req,n.clone()).catch(()=>{});c.keys().then(ks=>ks.forEach(k=>{const x=new URL(k.url);if(x.pathname===u.pathname&&x.search!==u.search)c.delete(k)}))}return n}).catch(()=>caches.match(req,{ignoreSearch:true}).then(r=>{if(r)return r;throw new Error('offline')})))));return}
  /* Hadis ve usûl verisi (büyük, nadiren değişen dosyalar): önce telefondaki kopya, arkada tekrar indirme yok; ?v= değişince yenisi alınır */
  if(u.origin===location.origin&&/\/data\/(hadis|usul|fikih|siyer|ahlak)\//.test(u.pathname)){
    e.respondWith(caches.open(DATA).then(c=>c.match(req).then(r=>r||fetch(req).then(n=>{if(n.ok){c.put(req,n.clone()).catch(()=>{});c.keys().then(ks=>ks.forEach(k=>{const x=new URL(k.url);if(x.pathname===u.pathname&&x.search!==u.search)c.delete(k)}))}return n}).catch(()=>caches.match(req,{ignoreSearch:true}).then(r=>{if(r)return r;throw new Error('offline')})))));return}
  /* Vaaz metinleri ve PDF'leri (?v=özet): özet değişince yenisi indirilir, eskisi silinir */
  if(u.origin===location.origin&&/\/data\/vaaz\/.+\.(html|pdf)$/.test(u.pathname)&&u.search){
    e.respondWith(caches.open(DATA).then(c=>c.match(req).then(r=>r||fetch(req,{cache:'no-cache'}).then(n=>{if(n.ok){c.put(req,n.clone()).catch(()=>{});c.keys().then(ks=>ks.forEach(k=>{const x=new URL(k.url);if(x.pathname===u.pathname&&x.search!==u.search)c.delete(k)}))}return n}))));return}
  /* Sık güncellenen veriler (ihtisas, romanlar, hutbe, vaaz, canlı yayın, haberler): önce ağ (5 sn), olmazsa telefondaki kopya */
  /* Büyük ve seyrek değişen veriler (sözlük/roman, Kadem, ihtisas): telefondaki kopya hemen verilir, yenisi arkada indirilir (bir sonraki açılışta görünür) */
  if(u.origin===location.origin&&/\/data\/(ihtisas|roman|kadem)\//.test(u.pathname)){
    e.respondWith(caches.open(DATA).then(c=>c.match(req).then(r=>{const f=timeout(fetch(req,{cache:'no-cache'}),20000).then(n=>{if(n.ok)c.put(req,n.clone()).catch(()=>{});return n});if(r){e.waitUntil(f.catch(()=>{}));return r}return f.catch(()=>caches.match(req,{ignoreSearch:true}).then(y=>{if(y)return y;throw new Error('offline')}))})));return}
  if(u.origin===location.origin&&/\/data\/(hutbe|vaaz|canli|haber|vaaz\/liste)\.json$/.test(u.pathname)){
    e.respondWith(timeout(fetch(req,{cache:'no-cache'}),5000).then(n=>{if(n.ok){const c=n.clone();caches.open(DATA).then(x=>x.put(req,c).catch(()=>{}))}return n}).catch(()=>caches.match(req,{ignoreSearch:true}).then(r=>{if(r)return r;throw new Error('offline')})));return}
  /* ALES sözel verisi (soru bankası, denemeler, konu kartları) sık güncellenir: önce ağ (6 sn), olmazsa telefondaki kopya */
  if(u.origin===location.origin&&/\/data\/ales\//.test(u.pathname)){
    e.respondWith(timeout(fetch(req,{cache:'no-cache'}),6000).then(n=>{if(n.ok){const c=n.clone();caches.open(DATA).then(x=>x.put(req,c).catch(()=>{}))}return n}).catch(()=>caches.match(req,{ignoreSearch:true}).then(r=>{if(r)return r;throw new Error('offline')})));return}
  /* YDS bankası ve okuma metinleri sık güncellenir: önce ağ (8 sn), olmazsa telefondaki kopya */
  if(u.origin===location.origin&&/\/data\/(yds|yds-fa|yds-en|modern|osmanlica-ders|ingilizce-kelime)\//.test(u.pathname)){
    e.respondWith(timeout(fetch(req,{cache:'no-cache'}),8000).then(n=>{if(n.ok){const c=n.clone();caches.open(DATA).then(x=>x.put(req,c).catch(()=>{}))}return n}).catch(()=>caches.match(req,{ignoreSearch:true}).then(r=>{if(r)return r;throw new Error('offline')})));return}
  if(u.origin===location.origin&&u.pathname.endsWith('/data/videolar.json')){
    e.respondWith(timeout(fetch(req,{cache:'no-cache'}),3500).then(n=>{if(n.ok){const c=n.clone();caches.open(DATA).then(x=>x.put(req,c).catch(()=>{}))}return n}).catch(()=>caches.match(req)));return}
  if(u.origin===location.origin&&u.pathname.includes('/data/')){
    e.respondWith(caches.open(DATA).then(c=>c.match(req).then(r=>{const f=fetch(req).then(n=>{if(n.ok)c.put(req,n.clone()).catch(()=>{});return n}).catch(()=>r);return r||f})));return}
  /* Uygulama kabuğu (sayfalar, betikler): telefonda kopyası varsa hemen o açılır, yenisi arkada indirilir (bir sonraki açılışta görünür).
     Kopya yoksa ağ beklenir; yavaş ağda başka sayfa (index.html) verilmez. index.html yedeği yalnız sayfa açılışında ve ağ tamamen yoksa. */
  if(u.origin===location.origin){
    e.respondWith(kabuk(e,req));return}
  if(FONT.includes(u.hostname)){
    e.respondWith(caches.match(req).then(r=>r||timeout(fetch(req),20000).then(n=>{if(n.ok||n.type==='opaque'){const c=n.clone();caches.open(DATA).then(x=>x.put(req,c).catch(()=>{}))}return n})));return}
  /* Dış servisler: 8 sn içinde cevap yoksa ya da sunucu hatası verirse telefondaki kopya; kopya yoksa bir kez daha denenir */
  if(API.includes(u.hostname)){
    e.respondWith(api(req));return}
});
async function kabuk(e,req){
  const c=await caches.open(V),gez=req.mode==='navigate';
  /* Sayfalar ve betikler önce ağdan (en çok 3,5 sn): eski sürüm bir an görünüp sonra değişmesin. Ağ yoksa ya da yavaşsa telefondaki kopya. */
  if(gez||/\.(js|css)$/.test(new URL(req.url).pathname)){
    try{const n=await timeout(fetch(req,{cache:'no-cache'}),gez?3500:3000);if(n&&n.ok){sakla(c,req.url,n.clone());return n}}catch(x){}
  }
  let r=await c.match(req)||(gez?await c.match(req,{ignoreSearch:true}):null);
  if(!r&&gez)for(const k of esler(req.url)){r=await c.match(k,{ignoreSearch:true});if(r)break}
  r=temiz(r);
  const f=timeout(fetch(req,{cache:'no-cache'}),r?30000:45000).then(n=>{if(n.ok)sakla(c,req.url,n.clone());return n});
  if(r){e.waitUntil(f.catch(()=>{}));return r}
  try{return await f}catch(err){
    const y=await caches.match(req,{ignoreSearch:true})||(gez?await c.match(new URL('./index.html',location).href)||await c.match(new URL('./',location).href):null);
    if(y)return temiz(y);throw err}
}
async function api(req){
  const c=await caches.open(DATA),kaydet=n=>{if(n.ok)c.put(req,n.clone()).catch(()=>{});return n};
  const dene=ms=>timeout(fetch(req),ms).then(n=>{if(n.status>=500)throw new Error('sunucu '+n.status);return kaydet(n)});
  try{return await dene(8000)}catch(e){}
  const r=await c.match(req);if(r)return r;
  return dene(12000);
}

/* ---- Namaz vakti bildirimleri ----
   Plan, uygulama tarafından (vakit.js) 'mihrab-plan' önbelleğine '/__vakit-plan' olarak yazılır: [{z:zaman(ms),tag,b:başlık,g:gövde}].
   Sunucudan (Web Push, /api/bildirim) içeriksiz bir uyarı gelince o dakikaya düşen bildirim gösterilir. */
async function vakitPlan(){try{const c=await caches.open('mihrab-plan'),r=await c.match('/__vakit-plan');return r?(await r.json()).P||[]:[]}catch(e){return[]}}
async function vakitGosterildi(tag,ekle){try{const c=await caches.open('mihrab-plan'),r=await c.match('/__vakit-gosterilen');let L=r?await r.json():[];if(!ekle)return L.includes(tag);L.push(tag);L=L.slice(-60);await c.put('/__vakit-gosterilen',new Response(JSON.stringify(L)))}catch(e){return false}}
async function vakitBildir(pencere){const P=await vakitPlan(),now=Date.now();let n=0;
  for(const p of P){if(p.z<=now+pencere[1]&&p.z>=now-pencere[0]&&!(await vakitGosterildi(p.tag))){await vakitGosterildi(p.tag,1);n++;
    await self.registration.showNotification(p.b,{body:p.g,tag:p.tag,icon:'icon-192.png',badge:'icon-192.png',vibrate:[200,100,200],renotify:true,data:{url:'./?vakit'}})}}
  return n}
self.addEventListener('push',e=>{e.waitUntil((async()=>{let veri=null;try{veri=e.data&&e.data.json()}catch(x){}
  if(veri&&veri.b){return self.registration.showNotification(veri.b,{body:veri.g||'',tag:veri.tag||'vakit',icon:'icon-192.png',badge:'icon-192.png',vibrate:[200,100,200],data:{url:'./?vakit'}})}
  const n=await vakitBildir([5*60e3,3*60e3]);
  if(!n){const P=await vakitPlan(),now=Date.now(),y=P.find(p=>Math.abs(p.z-now)<15*60e3);
    if(y&&await vakitGosterildi(y.tag))return;
    return self.registration.showNotification(y?y.b:'Namaz vakti',{body:y?y.g:'el-Mihrâb',tag:y?y.tag:'vakit',icon:'icon-192.png',badge:'icon-192.png',data:{url:'./?vakit'}})}})())});
self.addEventListener('notificationclick',e=>{e.notification.close();const url=new URL((e.notification.data&&e.notification.data.url)||'./',self.registration.scope).href;
  e.waitUntil(self.clients.matchAll({type:'window',includeUncontrolled:true}).then(L=>{for(const w of L){if('focus' in w){w.focus();try{w.postMessage({tip:'vakit-ac'})}catch(x){}return}}return self.clients.openWindow(url)}))});
self.addEventListener('periodicsync',e=>{if(e.tag==='vakit')e.waitUntil(vakitBildir([20*60e3,0]))});
self.addEventListener('message',e=>{if(e.data&&e.data.tip==='vakit-plan')e.waitUntil(vakitBildir([2*60e3,0]))});
