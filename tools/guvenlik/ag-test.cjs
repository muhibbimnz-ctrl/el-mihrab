/* Ağ ve eşitleme testleri: yarıda takılan dosya bırakılır, yavaş ama ilerleyen kesilmez, takılan yazı tipi sayfayı bekletmez, eşitleme veriyi bozmaz.
   Çalıştırma: node tools/guvenlik/ag-test.cjs  (yaklaşık 40 sn; canlı siteye istek gitmez) */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), p = require('path'), R = p.resolve(__dirname, '../..');
let bozuk = 0; const bak = (ad, t, ek) => { if (!t) bozuk++; console.log((t ? 'tamam ' : 'BOZUK ') + ad + (ek ? ' (' + ek + ')' : '')) };
const TIP = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json' };
const s = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]);
  if (u === '/takil') { r.writeHead(200, { 'content-type': 'application/json' }); return r.write('{"a":[1,') }
  if (u === '/yavas') { r.writeHead(200, { 'content-type': 'application/json' }); let i = 0; r.write('['); const t = setInterval(() => { if (++i < 6) r.write(i + ','); else { r.end('6]'); clearInterval(t) } }, 5500); return }
  const f = p.join(R, u); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end() } r.writeHead(200, { 'content-type': TIP[p.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r) });
const FB = `const D=window.__D={};export const initializeApp=()=>({}),getFirestore=()=>({}),getRedirectResult=async()=>{},onAuthStateChanged=(a,f)=>setTimeout(()=>f({uid:'u1',email:'a@x.co'}),0),serverTimestamp=()=>1,doc=(...a)=>a.slice(1).join('/'),getDoc=async d=>{const v=D[d]||window.__bulut;return{exists:()=>!!v,data:()=>v}},setDoc=async(d,v)=>{D[d]=v};export function getAuth(){return{currentUser:{uid:'u1'}}};export class GoogleAuthProvider{}`;
s.listen(0, '127.0.0.1', async () => { const K = 'http://127.0.0.1:' + s.address().port + '/', b = await chromium.launch();
  const sayfa = async (yon) => { const c = await b.newContext({ serviceWorkers: 'block' }); await c.route(u => u.hostname !== '127.0.0.1', yon || (r => r.abort())); return c.newPage() };
  await Promise.all([
    (async () => { const w = await sayfa(); await w.goto(K + 'gizlilik.html');
      const o = await w.evaluate(async () => { const x = {}; const t0 = Date.now();
        const [a, y, j, t, bl, ab, hed] = await Promise.all([fetch('/takil').then(r => r.json()).then(() => 'geldi', () => Date.now() - t0), fetch('/yavas').then(r => r.json()).then(v => [v.length, Date.now() - t0], e => String(e)),
          fetch('/data/hadis/takrib.json').then(r => r.json()).then(v => JSON.stringify(v).length), fetch('/data/hadis/erbain.json').then(r => r.text()).then(v => v.length), fetch('/icon-192.png').then(r => r.blob()).then(v => [v.size, v.constructor.name]), fetch('/icon-192.png').then(r => r.arrayBuffer()).then(v => v.byteLength),
          fetch('/data/yok.json').then(r => [r.ok, r.status, r.url.slice(-8)])]);
        const c = await fetch('/data/hadis/erbain.json'), k = c.clone(); await c.text(); return { a, y, j, t, bl, ab, hed, bu: c.bodyUsed, kl: (await k.text()).length } });
      const boy = f => fs.readFileSync(R + f, 'utf8');
      bak('yarıda takılan dosya bırakılır', o.a >= 24000 && o.a < 28000, o.a + ' ms'); bak('33 sn süren ama ilerleyen dosya kesilmez', o.y[0] === 6, o.y[1] + ' ms');
      bak('json aynı', o.j === JSON.stringify(JSON.parse(boy('/data/hadis/takrib.json'))).length); bak('text ve clone aynı', o.t === boy('/data/hadis/erbain.json').length && o.kl === o.t && o.bu);
      bak('blob ve arrayBuffer aynı', o.bl[0] === fs.statSync(R + '/icon-192.png').size && o.ab === o.bl[0]); bak('404 durumu korunur', o.hed[0] === false && o.hed[1] === 404) })(),
    ...['medrese.html', 'fikih.html', 'kadem.html'].map(async f => { const w = await sayfa(r => /fonts\.googleapis/.test(r.request().url()) ? null : r.abort()); const t = Date.now(); let ms = null;
      await w.goto(K + f, { waitUntil: 'commit' }); await w.waitForFunction(() => performance.getEntriesByName('first-contentful-paint').length, null, { timeout: 12000 }).then(() => ms = Date.now() - t, () => {});
      bak('yazı tipi sunucusu takılınca ' + f + ' açılır', ms !== null, ms === null ? '12 sn boş ekran' : ms + ' ms') }),
    (async () => { const w = await sayfa(r => /gstatic.*firebase/.test(r.request().url()) ? r.fulfill({ contentType: 'text/javascript', headers: { 'access-control-allow-origin': '*' }, body: FB }) : r.abort());
      await w.addInitScript(() => { if (sessionStorage.t) return; sessionStorage.t = 1; localStorage.setItem('hesap.uid', '"u1"'); localStorage.setItem('kadem.v1', '{"p.mbsts.a":80,"p.mbsts.b":70}'); localStorage.setItem('kadem.anahtar', 'GIZLI'); localStorage.setItem('buyuk', 'ب'.repeat(300000)) });
      await w.addInitScript(() => { window.__bulut = { veri: JSON.stringify({ d: { 'zikir.x': '"33"', 'kadem.v1': '{}' }, z: { 'zikir.x': 5, 'kadem.v1': 5 } }) } });
      await w.goto(K + 'yarisma.html'); await w.waitForTimeout(3000); /* buluttan kayıt gelince sayfa bir kez yenilenir */ await w.waitForFunction(() => window.__D && __D['kullanicilar/u1'], null, { timeout: 15000 });
      const v = JSON.parse(await w.evaluate(() => __D['kullanicilar/u1'].veri)), y = await w.evaluate(() => [localStorage['zikir.x'], localStorage['kadem.v1']]);
      bak('eşitleme: buluttaki kayıt cihaza geldi', y[0] === '"33"' && v.d['zikir.x'] === '"33"'); bak('eşitleme: dolu ilerleme boşla ezilmedi', y[1].includes('80') && v.d['kadem.v1'].includes('80')); bak('eşitleme: Kadem anahtarı gitmedi', !JSON.stringify(v).includes('GIZLI'));
      const d = await w.evaluate(async () => { localStorage.setItem('kadem.v1', '{"p.mbsts.a":99}'); const t = performance.now(); await Hesap.esitle(); const ms = performance.now() - t; return [JSON.parse(__D['kullanicilar/u1'].veri).d['kadem.v1'], Math.round(ms)] });
      bak('eşitleme: değişen kayıt gitti', d[0].includes('99'), d[1] + ' ms') })()]);
  console.log(bozuk ? bozuk + ' test BOZUK' : 'bütün ağ testleri geçti'); await b.close(); process.exit(bozuk ? 1 : 0) });
