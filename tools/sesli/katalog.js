/* data/sesli/katalog.json'u üretir: sesli.html'i tarayıcıda açar, hazır katalog dosyasını vermeyip sayfaya listeyi baştan kurdurur, sonucu yazar.
   Kitap listesi (ia-ar.json, librivox.json, ih-ek.json, IZIN…) değişince: node tools/sesli/katalog.js ve sesli.js'te KATALOG_V artırılır.
   Gereken: playwright, curl, internet. */
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path'),{execFile}=require('child_process');
const R=path.join(__dirname,'../..'),MT={'.html':'text/html;charset=utf-8','.js':'text/javascript','.json':'application/json','.svg':'image/svg+xml'};
(async()=>{const s=http.createServer((q,a)=>{const u=decodeURIComponent(q.url.split('?')[0]),p=path.join(R,u);if(/katalog\.json$/.test(u)){a.writeHead(404);return a.end()}
  fs.readFile(p,(e,d)=>{a.writeHead(e?404:200,{'Content-Type':MT[path.extname(p)]||'application/octet-stream'});a.end(e?'':d)})});await new Promise(r=>s.listen(0,r));
 const b=await chromium.launch(),c=await b.newContext({serviceWorkers:'block'});let hata=0;
 await c.route(u=>u.hostname!=='localhost',r=>{const u=r.request().url();if(!/islamhouse\.com|archive\.org/.test(u))return r.abort();
  execFile('curl',['-sfL','--retry','2','-m','60',u],{maxBuffer:1e8},(e,o)=>{if(e){hata++;return r.abort()}r.fulfill({status:200,headers:{'Content-Type':'application/json','Access-Control-Allow-Origin':'*'},body:o})})});
 const p=await c.newPage();await p.goto('http://localhost:'+s.address().port+'/sesli.html');
 await p.waitForSelector('.sk-sat',{timeout:300000,state:'attached'});await p.waitForTimeout(1500);
 const j=JSON.parse(await p.evaluate(()=>caches.match('/__sesli-katalog').then(r=>r.text())));
 await b.close();s.close();if(hata){console.error(hata+' istek başarısız; dosya yazılmadı');process.exit(1)}
 delete j.zaman;const f=path.join(R,'data/sesli/katalog.json');fs.writeFileSync(f,JSON.stringify(j));console.log(j.kitaplar.length+' kitap, '+fs.statSync(f).size+' bayt')})();
