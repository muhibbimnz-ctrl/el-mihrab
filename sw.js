/* el-Mihrâb service worker
   - Uygulama kabuğu: önce telefondaki kopya (hemen açılır), arkada yenisi indirilir
   - Kur'an, meal, tefsir, kıraat servisleri: önce ağ (2,5 sn), olmazsa daha önce okunan kopya, o da yoksa bir kez daha dener */
const V='mihrab-v1296', DATA='mihrab-data-v1';
/* Cloudflare Pages "x.html" adresini "x"e yönlendirir. Yönlendirilmiş cevap telefona olduğu gibi saklanırsa
   internetsiz açılışta tarayıcı onu reddeder; bu yüzden temiz bir kopyası saklanır ve iki adres de denenir. */
function temiz(r){return r&&r.redirected?new Response(r.body,{status:r.status,statusText:r.statusText,headers:r.headers}):r}
function esler(url){const u=new URL(url),p=u.pathname,o=u.origin;
  if(p.endsWith('/'))return[o+p+'index.html'];if(p.endsWith('/index.html'))return[o+p.slice(0,-10)];
  if(p.endsWith('.html'))return[o+p.slice(0,-5)];if(!/\.[a-z0-9]+$/i.test(p))return[o+p+'.html'];return[]}
async function sakla(c,key,r){const t=temiz(r);const ks=[key];if(r.redirected&&r.url)ks.push(r.url);
  if(/html/.test(r.headers.get('content-type')||''))ks.push(...esler(key)); /* sayfanın iki adresi (x ve x.html) hep aynı sürüm kalsın */
  await Promise.all(ks.map(k=>c.put(k,t.clone()).catch(()=>{})))}
const SHELL=['./','./index.html','./genis.css?v=1','./genis.css?v=2','./diraset.html','./calismalar.js','./sesli.html','./dinle.html','./hava.html','./hava.js?v=1','./dinle.js?v=10','./vahiy.js?v=1','./ses-devam.js?v=2','./kariler.js?v=2','./sesli.js?v=43','./kapak.css?v=1','./kapak.js?v=1','./fonts/aref-ruqaa-700.woff2','./img/kapak/a-siyah.webp','./img/kapak/b-siyah.webp','./img/kapak/c-siyah.webp','./img/kapak/d-siyah.webp','./img/kapak/a-yesil.webp','./img/kapak/b-yesil.webp','./img/kapak/c-yesil.webp','./img/kapak/d-yesil.webp','./img/kapak/a-lacivert.webp','./img/kapak/b-lacivert.webp','./img/kapak/c-lacivert.webp','./img/kapak/d-lacivert.webp','./img/kapak/a-bordo.webp','./img/kapak/b-bordo.webp','./img/kapak/c-bordo.webp','./img/kapak/d-bordo.webp','./img/kapak/a-kahve.webp','./img/kapak/b-kahve.webp','./img/kapak/c-kahve.webp','./img/kapak/d-kahve.webp','./img/kapak/a-petrol.webp','./img/kapak/b-petrol.webp','./img/kapak/c-petrol.webp','./img/kapak/d-petrol.webp','./img/kapak/a-mor.webp','./img/kapak/b-mor.webp','./img/kapak/c-mor.webp','./img/kapak/d-mor.webp','./sesli-dugme.js?v=1','./img/sesli/akaid.webp','./img/sesli/hadis.webp','./img/sesli/fikih.webp','./img/sesli/usul.webp','./img/sesli/tefsir.webp','./img/sesli/tecvid.webp','./img/sesli/nahiv.webp','./img/sesli/mutun.webp','./img/sesli/ahlak.webp','./img/sesli/siyer.webp','./img/sesli/cami.webp','./img/sesli/fener.webp','./img/sesli/amblem.svg','./vakit.js?v=9','./zikirmatik.js?v=4','./hesap.js?v=14','./yarisma.js?v=7','./yarisma.html','./hesap-ayar.js?v=8','./medrese.html','./medreseler.html','./medreseler.js?v=101','./medreseler-veri.js?v=104','./kisayol.js?v=5','./ks-medrese.webmanifest','./img/ks/medrese-96.png','./ks-kadem.webmanifest','./ks-diller.webmanifest','./ks-ihtisas.webmanifest','./ks-sesli.webmanifest','./ks-dinle.webmanifest','./ks-sozluk.webmanifest','./ks-zikir.webmanifest','./ks-cocuk.webmanifest','./img/ks/sesli-96.png','./img/ks/sozluk-96.png','./img/ks/zikir-96.png','./img/ks/cocuk-96.png','./img/ks/diraset-96.png','./img/ks/kadem-96.png','./img/ks/diller-96.png','./img/ks/namaz-96.png','./img/ks/ihtisas-96.png','./safvet.html','./elifba.html','./ihtisas.html','./kadem.html','./diller.html','./ales.html','./dil-ders.js?v=4','./osmanlica-unite.html','./roman.html','./hac.html','./tercuman.html','./tercuman.js?v=11','./hesaplar.html','./miras.js?v=1','./farsca-yds.html','./arkok.js','./arkok.js?v=3','./beyit.js?v=15','./indir.js?v=2','./tema.css?v=2','./tema.js?v=2','./cocuk-savas.js?v=1','./ingilizce-unite.html','./ingilizce-kelime.html','./farsca-kelime.html','./arapca-kelime.html','./data/arapca-kelime/harita.json','./data/ingilizce-kelime/harita.json','./data/farsca-kelime/harita.json','./data/osmanlica-ders/harita.json?v=108','./farsca-unite.html','./data/farsca-ders/harita.json','./arapca-unite.html','./data/arapca-ders/harita.json','./data/ingilizce/harita.json','./nasil.js?v=6','./cocuk.html','./cocuk-dil.js?v=4','./data/cocuk/dil.json?v=2','./cocuk-oyun.js','./cocuk-giydir.js?v=1','./data/cocuk/icerik.json?v=2','./medrese.js','./medrese-ana-veri.js','./kk.js','./okuyucu.js','./kulliyat.js','./kilit.js?v=1','./kelime.js','./kalkan.js','./olay.js','./okuma-ayar.js','./hadis.html','./hadis-arama.js','./fikih.html','./siyer.html','./ahlak.html','./zikir.html','./delail.html','./nasihat.html','./vaaz.html','./salavat.js?v=26','./data/nasihat.json?v=2','./kible.html','./kaza.html','./ucaylar.html','./ingilizce-yds.html','./data/ucaylar.json?v=2','./ozel.html','./hatim.html','./haber.html','./soru.html','./cami.html','./vendor/leaflet/leaflet.js','./vendor/leaflet/leaflet.css','./arac.css?v=1','./mihrab-ui.css?v=19','./mihrab-ui.js?v=20','./giris.js?v=4','./ses/tekbir.mp3','./ses/ney-hicaz.mp3','./ses/ney-saba.mp3','./fonts/mx-sans.woff2','./fonts/mx-serif.woff2','./fonts/mx-serif-italic.woff2','./arac.js?v=3','./data/delail.json?v=1','./akaid.html','./sozluk.html','./kitaplik.js?v=12','./kitap-rafi.js?v=10','./data/zikir.json','./manifest.webmanifest','./icon-192.png','./icon-512.png','./apple-touch-icon.png'];
const API=['api.alquran.cloud','api.quran.com','api.qurancdn.com','api.quranpedia.net','quranenc.com','api.aladhan.com'];
const FONT=['fonts.googleapis.com','fonts.gstatic.com','api2.quranpedia.net','static.qurancdn.com','verses.quran.foundation','verses.quran.com'];
/* Kurulum: dosyalar tek tek (aynı anda en çok 2) indirilir ki açık sayfanın interneti tıkanmasın; biri inmezse kurulum bozulmaz.
   Sonra eski önbellekte olup yenisinde bulunmayan dosyalar (inmeyenler ve sonradan saklanan resimler) yeni önbelleğe taşınır. */
const yalin=u=>{const x=new URL(u);return x.origin+x.pathname};
/* Saklamaya değer cevap: betik, veri ya da resim adresinden sayfa (HTML) gelmişse o dosya yoktur; telefona yazılmaz */
const DOSYA=/\.(js|mjs|json|css|enc|webmanifest|woff2|png|jpe?g|webp|svg|wasm)$/i;
const iyi=(r,u)=>r.ok&&!(DOSYA.test(yalin(u||r.url||location.href))&&/text\/html/i.test(r.headers.get('content-type')||''));
/* Eskiden yanlış saklanmış böyle kopyalar bir kez ayıklanır; indirilmiş doğru veriye dokunulmaz */
async function ayikla(){try{const c=await caches.open(DATA);for(const k of await c.keys()){const u=new URL(k.url);if(u.origin!==location.origin||!DOSYA.test(u.pathname))continue;
  const r=await c.match(k);if(r&&/text\/html/i.test(r.headers.get('content-type')||''))await c.delete(k)}}catch(e){}}
async function tasi(c){try{
  const adlar=(await caches.keys()).filter(x=>x.startsWith('mihrab-v')&&x!==V).sort((a,b)=>b.slice(8)-a.slice(8)),var_=new Set((await c.keys()).map(k=>yalin(k.url)));
  for(const ad of adlar){const e=await caches.open(ad),yeni=new Set();
    for(const k of await e.keys()){const y=yalin(k.url);if(var_.has(y))continue;const r=await e.match(k);if(r&&(iyi(r,k.url)||!r.ok)){await c.put(k,r).catch(()=>{});yeni.add(y)}}
    yeni.forEach(y=>var_.add(y))}}catch(x){}}
/* Değişmeyen resim ve yazı tipleri eski önbellekten taşınır (yeniden indirilmez, yeni sürüm çabuk açılır).
   Listede olmayan ama telefonda duran sayfa ve betikler de yenilenir; eski hâlleri yeni sürümde görünmez. */
async function liste(){const L=SHELL.slice();try{
  const ad=(await caches.keys()).filter(x=>x.startsWith('mihrab-v')&&x!==V).sort((a,b)=>b.slice(8)-a.slice(8))[0];if(!ad)return L;
  const ks=(await (await caches.open(ad)).keys()).map(k=>k.url),eski=new Set(ks),bizim=new Set(L.flatMap(x=>{const u=new URL(x,location).href;return[yalin(u),...esler(yalin(u))]}));
  return L.filter(x=>!(/\.(webp|png|jpe?g|svg|woff2)(\?|$)/.test(x)&&eski.has(new URL(x,location).href)))
    .concat(ks.filter(k=>{const u=new URL(k);return u.origin===location.origin&&!u.search&&!bizim.has(k)&&(/\.(html|js|css)$/.test(u.pathname)&&!u.pathname.includes('/veri/')||/^\/[a-z0-9\/-]+$/.test(u.pathname))}))}catch(e){return L}}
async function kur(){const c=await caches.open(V),L=await liste();
  const isci=async()=>{while(L.length){const x=L.shift();try{const r=await timeout(fetch(x,{cache:'no-cache'}),60000);if(iyi(r))await sakla(c,new URL(x,location).href,r)}catch(e){}}};
  /* açılan sayfa önce kendi dosyalarını alsın: 2,5 sn bekle, sonra aynı anda en çok 2 dosya (yavaş internette uygulama takılmasın) */
  await new Promise(r=>setTimeout(r,2500));await Promise.all([1,2].map(isci));await tasi(c)}
self.addEventListener('install',e=>{e.waitUntil(kur().then(()=>self.skipWaiting()))});
/* Önbellek şişmesin: servis cevapları en çok 1500, yazı tipleri en çok 300 kayıt (en eskiler silinir) */
async function budama(){try{const c=await caches.open(DATA),ks=await c.keys();const api=ks.filter(k=>API.includes(new URL(k.url).hostname));
  if(api.length>1500)await Promise.all(api.slice(0,api.length-1200).map(k=>c.delete(k)));
  const fo=ks.filter(k=>FONT.includes(new URL(k.url).hostname));if(fo.length>300)await Promise.all(fo.slice(0,fo.length-250).map(k=>c.delete(k)))}catch(e){}}
self.addEventListener('activate',e=>{budama();e.waitUntil(ayikla());e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('mihrab-v')&&x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
function timeout(p,ms){return Promise.race([p,new Promise((_,r)=>setTimeout(()=>r(new Error('timeout')),ms))])}
self.addEventListener('fetch',e=>{
  const req=e.request;if(req.method!=='GET')return;
  const u=new URL(req.url);
  /* Google girişi (/__/auth, /__/firebase) her zaman doğrudan ağdan; önbelleğe alınmaz. */
  if(u.origin===location.origin&&u.pathname.startsWith('/__/'))return;
  /* Sunucu işlevleri (Farsça ses /api/ses, fetva): tarayıcının kendi önbelleği yeter; ses dosyalarındaki parça (Range) istekleri bozulmasın diye dokunulmaz. */
  if(u.origin===location.origin&&u.pathname.startsWith('/api/'))return;
  if((u.origin===location.origin||u.hostname==='el-mihrab.pages.dev')&&u.pathname.includes('/data/q/')){
    e.respondWith(caches.open(DATA).then(c=>c.match(req).then(r=>r||fetch(req).then(n=>{if(iyi(n))c.put(req,n.clone()).catch(()=>{});return n}))));return}
  /* Medrese verisi (kitaplar, YDS, kelime çözümlemesi): önce saklanan kopya, arkada güncelle */
  /* Dil sayfalarının ders verisi (veri/*.js?v=özet): adres özetle değiştiği için önce telefondaki kopya; yenisi gelince eskisi silinir */
  if(u.origin===location.origin&&u.pathname.includes('/veri/')&&u.pathname.endsWith('.js')){
    e.respondWith(caches.open(DATA).then(c=>c.match(req).then(r=>r||fetch(req).then(n=>{if(iyi(n)){c.put(req,n.clone()).catch(()=>{});c.keys().then(ks=>ks.forEach(k=>{const x=new URL(k.url);if(x.pathname===u.pathname&&x.search!==u.search)c.delete(k)}))}return n}).catch(()=>caches.match(req,{ignoreSearch:true}).then(r=>{if(r)return r;throw new Error('offline')})))));return}
  /* Hadis ve usûl verisi (büyük, nadiren değişen dosyalar): önce telefondaki kopya, arkada tekrar indirme yok; ?v= değişince yenisi alınır */
  if(u.origin===location.origin&&/\/data\/(hadis|usul|fikih|siyer|ahlak)\//.test(u.pathname)){
    e.respondWith(caches.open(DATA).then(c=>c.match(req).then(r=>r||fetch(req).then(n=>{if(iyi(n)){c.put(req,n.clone()).catch(()=>{});c.keys().then(ks=>ks.forEach(k=>{const x=new URL(k.url);if(x.pathname===u.pathname&&x.search!==u.search)c.delete(k)}))}return n}).catch(()=>caches.match(req,{ignoreSearch:true}).then(r=>{if(r)return r;throw new Error('offline')})))));return}
  /* Vaaz metinleri ve PDF'leri (?v=özet): özet değişince yenisi indirilir, eskisi silinir */
  if(u.origin===location.origin&&/\/data\/vaaz\/.+\.(html|pdf)$/.test(u.pathname)&&u.search){
    e.respondWith(caches.open(DATA).then(c=>c.match(req).then(r=>r||fetch(req,{cache:'no-cache'}).then(n=>{if(iyi(n)){c.put(req,n.clone()).catch(()=>{});c.keys().then(ks=>ks.forEach(k=>{const x=new URL(k.url);if(x.pathname===u.pathname&&x.search!==u.search)c.delete(k)}))}return n}))));return}
  /* Büyük ve seyrek değişen veriler (sözlük/roman, Kadem, ihtisas, Osmanlıca dersleri, İngilizce 4000 Kelime): telefondaki kopya hemen verilir, yenisi arkada indirilir (bir sonraki açılışta görünür) */
  if(u.origin===location.origin&&/\/data\/(hava|ihtisas|roman|kadem|osmanlica-ders|ingilizce-kelime|farsca-kelime|arapca-kelime)\//.test(u.pathname)){
    e.respondWith(onceKopya(e,req));return}
  /* Sık güncellenen veriler (ALES, YDS, okuma metinleri, hutbe, vaaz, canlı yayın, haber, videolar): ağ en çok 2,5 sn beklenir, sonra telefondaki kopya açılır */
  if(u.origin===location.origin&&(/\/data\/(hutbe|vaaz|canli|haber|videolar|vaaz\/liste)\.json$/.test(u.pathname)||/\/data\/(ales|yds|yds-fa|yds-en|modern)\//.test(u.pathname))){
    e.respondWith(onceAg(e,req,2500));return}
  if(u.origin===location.origin&&u.pathname.includes('/data/')){
    e.respondWith(caches.open(DATA).then(c=>c.match(req).then(r=>{const f=fetch(req).then(n=>{if(iyi(n))c.put(req,n.clone()).catch(()=>{});return n}).catch(()=>r);return r||f})));return}
  /* Bildirim sesleri: kısa olanlar telefonda hazırdır; ses çalar parça (Range) isterse kopyadan 206 ile verilir. Uzun ezan doğrudan ağdan. */
  if(u.origin===location.origin&&u.pathname.includes('/ses/')){
    e.respondWith(sesVer(req));return}
  /* Uygulama kabuğu (sayfalar, betikler): telefonda kopyası varsa hemen o açılır, yenisi arkada indirilir (bir sonraki açılışta görünür).
     Kopya yoksa ağ beklenir; yavaş ağda başka sayfa (index.html) verilmez. index.html yedeği yalnız sayfa açılışında ve ağ tamamen yoksa. */
  if(u.origin===location.origin){
    e.respondWith(kabuk(e,req));return}
  if(FONT.includes(u.hostname)){
    e.respondWith(caches.match(req).then(r=>r||timeout(fetch(req),20000).then(n=>{if(iyi(n)||n.type==='opaque'){const c=n.clone();caches.open(DATA).then(x=>x.put(req,c).catch(()=>{}))}return n})));return}
  /* Dış servisler: 2,5 sn içinde cevap yoksa ya da sunucu hatası verirse telefondaki kopya; kopya yoksa bir kez daha denenir */
  if(API.includes(u.hostname)){
    e.respondWith(api(e,req));return}
});
async function sesVer(req){
  const r=await (await caches.open(V)).match(req.url);if(!r)return fetch(req);
  const b=await r.arrayBuffer(),n=b.byteLength,H={'Content-Type':'audio/mpeg','Accept-Ranges':'bytes'},m=/^bytes=(\d+)-(\d*)$/.exec(req.headers.get('range')||'');
  if(!m)return new Response(b,{headers:{...H,'Content-Length':String(n)}});
  const s=+m[1],z=Math.min(m[2]?+m[2]:n-1,n-1);if(s>z)return new Response(null,{status:416,headers:{'Content-Range':'bytes */'+n}});
  return new Response(b.slice(s,z+1),{status:206,headers:{...H,'Content-Length':String(z-s+1),'Content-Range':`bytes ${s}-${z}/${n}`}})}
/* Önce telefondaki kopya, yenisi arkada; kopya yoksa ağ beklenir */
async function onceKopya(e,req){
  const c=await caches.open(DATA),r=await c.match(req)||await caches.match(req);
  /* Henüz yazılmamış içerik (404) de hatırlanır: Kadem her açılışta olmayan dosyaları bekleyip duruyordu. Dosya eklenince arkada öğrenilir. */
  const f=fetch(req,{cache:'no-cache'}).then(async n=>{if(iyi(n)||n.status===404&&!r)await c.put(req,n.clone()).catch(()=>{});return n});
  e.waitUntil(f.catch(()=>{}));if(r)return r;
  try{return await f}catch(x){const y=await caches.match(req,{ignoreSearch:true});if(y)return y;throw x}}
/* Önce ağ; ms içinde gelmezse (ya da hata verirse) telefondaki kopya. Geç gelen cevap yine saklanır. Kopya yoksa ağ sonuna kadar beklenir. */
async function onceAg(e,req,ms){
  const c=await caches.open(DATA);
  const f=fetch(req,{cache:'no-cache'}).then(async n=>{if(iyi(n))await c.put(req,n.clone()).catch(()=>{});return n});
  e.waitUntil(f.catch(()=>{}));
  try{const n=await timeout(f,ms);if(iyi(n))return n}catch(x){}
  return await c.match(req)||await caches.match(req,{ignoreSearch:true})||f}
/* Sayfa ve betikler: telefonda kopyası varsa hemen o açılır; yenisi sayfa açıldıktan sonra arkada indirilir, bir sonraki açılışta görünür.
   Sayfalar adresin ? kısmı olmadan saklanır (içerik aynıdır), yönlendirme izlenir: Cloudflare "x.html"i "x"e çevirir. */
const BAKILDI=new Map();
async function kabuk(e,req){
  const c=await caches.open(V),gez=req.mode==='navigate',key=gez?yalin(req.url):req.url;
  const indir=()=>fetch(gez?new Request(key,{cache:'no-cache',redirect:'follow',credentials:'same-origin'}):new Request(req,{cache:'no-cache'})).then(async n=>{if(iyi(n))await sakla(c,key,n.clone());return n});
  let r=await c.match(key);
  if(!r&&gez)for(const k of esler(key)){r=await c.match(k);if(r)break}
  if(!r&&gez)r=await caches.match(key,{ignoreSearch:true});
  if(r){const t=Date.now();if(t-(BAKILDI.get(key)||0)>60000){BAKILDI.set(key,t);e.waitUntil(new Promise(x=>setTimeout(x,2500)).then(indir).catch(()=>{}))}
    return temiz(r)}
  /* Kopya yok: ağ beklenir. Betiğin başka sürümü telefondaysa en çok 6 sn beklenip o kullanılır. */
  const f=indir(),eski=gez?null:await caches.match(req,{ignoreSearch:true});
  e.waitUntil(f.catch(()=>{}));
  try{return temiz(await timeout(f,eski?6000:45000))}catch(err){
    const y=eski||(gez?await c.match(new URL('./index.html',location).href)||await c.match(new URL('./',location).href):null);
    if(y)return temiz(y);throw err}
}
/* Dış servisler (Kur'an, tefsir, vakit): kopya varsa ağ en çok 2,5 sn beklenir; geç gelen cevap saklanır */
async function api(e,req){
  const c=await caches.open(DATA),r=await c.match(req);
  const dene=()=>fetch(req).then(async n=>{if(n.status>=500)throw new Error('sunucu '+n.status);if(iyi(n))await c.put(req,n.clone()).catch(()=>{});return n});
  const f=dene();e.waitUntil(f.catch(()=>{}));
  try{return await timeout(f,r?2500:8000)}catch(x){}
  return r||timeout(dene(),12000);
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
