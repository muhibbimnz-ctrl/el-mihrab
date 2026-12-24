/* Bozuk ve zararlı localStorage testi: önce sayfanın okuduğu anahtarlar öğrenilir, sonra hepsine kötü değer konur.
   Sayfa boş kalmamalı, hata vermemeli, kayıttaki kod çalışmamalı, kötü değer dışındaki ilerleme silinmemeli.
   Çalıştırma: node tools/guvenlik/kayit-test.cjs [--parca=1/2] */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), p = require('path'), R = p.resolve(__dirname, '../..');
const TIP = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css' }, X = '"><img src=x onerror=window.__xss=1>';
const KOTU = { bozukJson: '{"a":', kod: JSON.stringify(X), kodDizi: JSON.stringify([X, [X, X], { ad: X, t: X, k: X, id: X }]), kodNesne: JSON.stringify({ [X]: X, ad: X, t: X, son: X, d: { [X]: { t: X } }, k: { [X]: { son: 1, ad: X } } }), bos: 'null', sayi: '5' };
const s = http.createServer((q, r) => { const f = p.join(R, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end() } r.writeHead(200, { 'content-type': TIP[p.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r) });
s.listen(0, '127.0.0.1', async () => { const K = 'http://127.0.0.1:' + s.address().port + '/', b = await chromium.launch(); let n = 0, bozuk = 0;
  const [pa, pb] = ((process.argv.find(x => x.startsWith('--parca=')) || '=1/1').split('=')[1]).split('/').map(Number), L = fs.readdirSync(R).filter(f => f.endsWith('.html')).filter((_, i) => i % pb === pa - 1);
  const ac = async (f, d) => { const c = await b.newContext({ serviceWorkers: 'block' }); await c.route(u => u.hostname !== '127.0.0.1', r => r.abort());
    await c.addInitScript(d => { window.__h = []; window.__k = new Set(); if (d && !sessionStorage.__t) { sessionStorage.__t = 1; for (const k of d.k) localStorage.setItem(k, d.v) }
      const g = Storage.prototype.getItem; Storage.prototype.getItem = function (k) { if (this === localStorage) __k.add(String(k)); return g.call(this, k) };
      addEventListener('error', e => { if (e.message) __h.push(e.message) }); addEventListener('unhandledrejection', e => { const m = String(e.reason && e.reason.message || e.reason); if (!/fetch|abort|network/i.test(m)) __h.push('söz: ' + m) }) }, d);
    const w = await c.newPage(); let o; try { await w.goto(K + f, { timeout: 15000 }); await w.waitForTimeout(600); o = await w.evaluate(() => ({ h: [...new Set(__h)].slice(0, 2), k: [...__k], x: !!window.__xss, m: document.body.innerText.replace(/\s+/g, ' ').trim() })) } catch (e) { o = { h: ['TEST ' + e.message.split('\n')[0]], k: [], m: '' } } await c.close(); return o };
  await Promise.all(Array.from({ length: 4 }, async () => { while (L.length) { const f = L.shift(), t = await ac(f), k = t.k.filter(x => !/^(__|firebase|mihrab\.sonhata)/.test(x));
    for (const a in KOTU) { const o = await ac(f, { k, v: KOTU[a] }); n++; const cok = /bir sorun oluştu|yüklenemedi/i.test(o.m) && !/bir sorun oluştu|yüklenemedi/i.test(t.m);
      if (o.h.length || o.x || cok || o.m.length < Math.min(60, t.m.length)) { bozuk++; console.log((o.x ? 'KOD ÇALIŞTI ' : 'BOZUK ') + f + ' [' + a + '] ' + o.h.join(' ; ').slice(0, 170) + (cok ? ' | ' + o.m.slice(0, 90) : '') + ' | metin ' + o.m.length + '/' + t.m.length) } } } }));
  console.log(n + ' deneme, ' + bozuk + ' bozuk'); await b.close(); process.exit(bozuk ? 1 : 0) });
