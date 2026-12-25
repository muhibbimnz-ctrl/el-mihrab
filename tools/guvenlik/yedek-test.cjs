/* Zararlı .mihrab yedeği testi: yedekteki kod çalışmamalı, dış resim yüklenmemeli, yalnız ihtisas.* kayıtları yazılmalı; sağlam yedek kayıpsız geri gelmeli.
   Çalıştırma: node tools/guvenlik/yedek-test.cjs   (playwright gerekir). Dış adreslere istek gitmez. */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), p = require('path'), R = p.resolve(__dirname, '../..');
const TIP = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.wasm': 'application/wasm' };
const CSP = fs.readFileSync(R + '/_headers', 'utf8').match(/Content-Security-Policy: (.*)/)[1];
const s = http.createServer((q, r) => { const f = p.join(R, decodeURIComponent(q.url.split('?')[0])); if (!f.startsWith(R) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end() } r.writeHead(200, { 'content-type': TIP[p.extname(f)] || 'application/octet-stream', 'content-security-policy': CSP }); fs.createReadStream(f).pipe(r) });
const X = n => `<img src=x onerror=window.__xss=(window.__xss||'')+'${n},'>`;
function pdf() { let o = '%PDF-1.4\n'; const yer = [], n = ['<</Type/Catalog/Pages 2 0 R>>', '<</Type/Pages/Kids[3 0 R 4 0 R]/Count 2>>', '<</Type/Page/Parent 2 0 R/MediaBox[0 0 300 400]>>', '<</Type/Page/Parent 2 0 R/MediaBox[0 0 300 400]>>'];
  n.forEach((x, i) => { yer.push(o.length); o += `${i + 1} 0 obj${x}endobj\n` }); const b = o.length;
  return Buffer.from(o + `xref\n0 5\n0000000000 65535 f \n` + yer.map(y => String(y).padStart(10, '0') + ' 00000 n \n').join('') + `trailer<</Size 5/Root 1 0 R>>\nstartxref\n${b}\n%%EOF`) }
function yedek(h, parca, kes = 0) { const b = Buffer.from(JSON.stringify(h)), u = Buffer.alloc(4); u.writeUInt32LE(b.length); const t = Buffer.concat([Buffer.from('MIHRABK1'), u, b, ...parca]); return kes ? t.subarray(0, t.length - kes) : t }
let hata = 0; const bak = (ad, olan, bek) => { const t = JSON.stringify(olan) === JSON.stringify(bek); if (!t) hata++; console.log((t ? 'tamam ' : 'BOZUK ') + ad + (t ? '' : ` → ${JSON.stringify(olan)}, beklenen ${JSON.stringify(bek)}`)) };
s.listen(0, '127.0.0.1', async () => {
  const K = 'http://127.0.0.1:' + s.address().port + '/', b = await chromium.launch(), P = pdf(), KAPAK = 'data:image/jpeg;base64,/9j/4AAQSkZJRg==';
  const ac = async () => { const c = await b.newContext({ serviceWorkers: 'block' }), dis = []; await c.route(u => u.hostname !== '127.0.0.1', r => { dis.push(r.request().url()); r.abort() }); const w = await c.newPage(); await w.goto(K + 'yarisma.html'); 
    await w.evaluate(() => new Promise((o, n) => { document.body.innerHTML = '<div id="kap"></div>'; const x = document.createElement('script'); x.src = 'kitaplik.js'; x.onload = o; x.onerror = n; document.head.appendChild(x) }));
    await w.evaluate(() => Kitaplik.goster(document.getElementById('kap'), { ilim: 'akaid', ad: 'Akaid' })); return { c, w, dis } };
  const yukle = async (w, d) => { await w.setInputFiles('[data-gy]', { name: 'y.mihrab', mimeType: 'application/octet-stream', buffer: d }); await w.waitForFunction(() => /tamam|yüklenemedi/.test((document.querySelector('.kt-ys') || {}).textContent || ''), null, { timeout: 15000 }); const m = await w.textContent('.kt-ys'); await w.click('[data-x]'); await w.waitForTimeout(300); return m };
  const db = w => w.evaluate(() => new Promise(o => { const r = indexedDB.open('mihrab-kitaplik', 2); r.onsuccess = () => { const t = r.result.transaction(['kitap', 'not']), a = t.objectStore('kitap').getAll(), n = t.objectStore('not').getAll(); t.oncomplete = () => { r.result.close(); o({ k: a.result.map(({ blob, ...x }) => ({ ...x, blob: blob && blob.size })), n: n.result }) } } }));
  const yerImleri = async w => { await w.click('.kt-k .ki'); await w.waitForSelector('#kt-in .sy'); await w.click('#kt-b [data-pn]'); await w.click('.kt-tb [data-t="yi"]'); await w.waitForTimeout(300); return w.$$eval('.kt-pi .kt-li', L => L.map(x => x.textContent)) };
  /* zararlı */
  { const { c, w, dis } = await ac(); dis.length = 0;
    const m = await yukle(w, yedek({ v: 1, kitaplar: [{ id: 'k1', ilim: 'akaid', ad: X('ad'), boyut: X('boyut'), toplam: X('toplam'), sayfa: X('sayfa'), kapak: 'https://example.invalid/kapak.png', eklendi: 1, boy: P.length, uydurma: 1 }], notlar: [{ id: 'k1', y: [X('yer'), 2, '1', [X('dizi')]], s: { [X('anahtar')]: [1], 1: [{ t: X('tur'), d: [1, 2] }, { t: 'k', r: X('renk'), w: 'x', d: [1, 2, 3, 4] }] }, n: { 1: [{ x: X('x'), y: 5, m: X('not') }] } }], ls: { 'mihrab.zararli': '"1"', 'ihtisas.defter.v1': '{"akaid":[]}', 'yarisma.ad': '"x"' } }, [P]));
    bak('zararlı yedek süzülerek yüklenir', /tamam/.test(m), true); const d = await db(w);
    bak('kitap alanları temiz', [d.k[0].toplam, d.k[0].sayfa, d.k[0].kapak, d.k[0].uydurma, d.k[0].blob], [undefined, 1, undefined, undefined, P.length].map(x => x === undefined ? null : x));
    bak('yalnız ihtisas kayıtları yazılır', await w.evaluate(() => ['mihrab.zararli', 'yarisma.ad', 'ihtisas.defter.v1'].map(k => localStorage.getItem(k))), [null, null, '{"akaid":[]}']);
    bak('notlar temiz', d.n, [{ id: 'k1', s: { 1: [{ t: 'k', r: '#222222', w: 3, d: [1, 2, 3, 4] }] }, n: { 1: [{ x: 0, y: 5, m: X('not') }] }, y: [1, 2] }]);
    bak('yer imleri', await yerImleri(w), ['🔖Sayfa 1', '🔖Sayfa 2']); await w.click('.kt-tb [data-t="nt"]'); await w.waitForTimeout(300);
    bak('kod çalışmadı', await w.evaluate(() => window.__xss || null), null); bak('dış resim istenmedi', dis.filter(u => u.includes('example.invalid')), []); await c.close() }
  /* güncellemeden önce yüklenmiş zararlı kayıt */
  { const { c, w, dis } = await ac(); await w.evaluate(async ([x, B]) => { const d = await new Promise(o => { const r = indexedDB.open('mihrab-kitaplik', 2); r.onsuccess = () => o(r.result) }); const t = d.transaction(['kitap', 'not'], 'readwrite'); t.objectStore('kitap').put({ id: 'e1', ilim: 'akaid', ad: 'Eski', boyut: x, toplam: x, sayfa: x, kapak: 'https://example.invalid/e.png', eklendi: 1, blob: new Blob([new Uint8Array(B)]) }); t.objectStore('not').put({ id: 'e1', y: [x] }); await new Promise(o => t.oncomplete = o); d.close(); Kitaplik.goster(document.getElementById('kap'), { ilim: 'akaid', ad: 'Akaid' }) }, [X('eski'), [...P]]);
    await w.waitForSelector('.kt-k'); await yerImleri(w); bak('eski zararlı kayıtta kod çalışmaz', [await w.evaluate(() => window.__xss || null), dis.filter(u => u.includes('example.invalid'))], [null, []]); await c.close() }
  /* sağlam yedek */
  { const { c, w } = await ac(), kit = { id: 'kabc1', ilim: 'akaid', ilimAd: 'Akaid', ad: 'Şerhu’l-Akâid', boyut: P.length, eklendi: 1766000000000, sayfa: 2, son: 1766000001000, toplam: 2, kapak: KAPAK }, not = { id: 'kabc1', s: { 2: [{ t: 'f', r: '#ffd84a', w: 18, d: [10.5, 20, 200, 20] }] }, n: { 2: [{ x: 5, y: 6, m: 'mühim', z: 1766000000500 }] }, y: [2] };
    await yukle(w, yedek({ v: 1, kitaplar: [{ ...kit, boy: P.length }], notlar: [not], ls: {} }, [P])); let d = await db(w);
    bak('sağlam kitap kayıpsız', Object.keys(kit).every(k => d.k[0][k] === kit[k]) && d.k[0].blob === P.length, true); bak('sağlam notlar kayıpsız', d.n, [not]);
    await yukle(w, yedek({ v: 1, kitaplar: [{ ...kit, boy: P.length }], notlar: [not], ls: {} }, [P])); d = await db(w); bak('ikinci yükleme çoğaltmaz', [d.k.length, d.n], [1, [not]]);
    bak('kapak görünür', await w.getAttribute('.kt-k img', 'src'), KAPAK); await c.close() }
  /* bozuk dosyalar */
  { const { c, w } = await ac(); for (const [ad, y] of [['yarım', yedek({ kitaplar: [{ id: 'a', boy: P.length }] }, [P], 20)], ['eksi boy', yedek({ kitaplar: [{ id: 'a', boy: -5 }] }, [P])], ['uydurma boy', yedek({ kitaplar: [{ id: 'a', boy: 1e12 }] }, [P])], ['başka dosya', P]]) bak('bozuk yedek reddedilir: ' + ad, [/yüklenemedi/.test(await yukle(w, y)), (await db(w)).k.length], [true, 0]); await c.close() }
  await b.close(); console.log(hata ? hata + ' test BOZUK' : 'bütün yedek testleri geçti'); process.exit(hata ? 1 : 0) });
