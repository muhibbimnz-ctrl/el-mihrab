/* Donma ölçümü: her sayfa 6 kat yavaşlatılmış işlemciyle açılır; 200 ms'yi aşan uzun işler ve bellek yazılır.
   Çalıştırma: node tools/guvenlik/donma-olc.cjs [sayfa.html ...]  (ağ kapalı; yalnız yerel dosyalar) */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), p = require('path'), R = p.resolve(__dirname, '../..');
const TIP = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css' };
const s = http.createServer((q, r) => { const f = p.join(R, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end() } r.writeHead(200, { 'content-type': TIP[p.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r) });
s.listen(0, '127.0.0.1', async () => { const K = 'http://127.0.0.1:' + s.address().port + '/', b = await chromium.launch(), O = [];
  const A = process.argv.slice(2), L = A.length ? A : fs.readdirSync(R).filter(f => f.endsWith('.html'));
  await Promise.all([1, 2].map(async () => { while (L.length) { const f = L.shift(), c = await b.newContext({ serviceWorkers: 'block', viewport: { width: 390, height: 844 } }), w = await c.newPage(); let top = 0;
    await c.route(u => u.hostname !== '127.0.0.1', r => r.abort()); const d = await c.newCDPSession(w); await d.send('Emulation.setCPUThrottlingRate', { rate: 6 });
    w.on('response', r => { try { top += fs.statSync(p.join(R, decodeURIComponent(new URL(r.url()).pathname))).size } catch (e) {} });
    await w.addInitScript(() => { window.__olc = []; new PerformanceObserver(l => l.getEntries().forEach(e => __olc.push(Math.round(e.duration)))).observe({ type: 'longtask', buffered: true }) });
    try { await w.goto(K + f, { waitUntil: 'load', timeout: 20000 }); await w.waitForTimeout(1200); O.push([f, ...await w.evaluate(() => [Math.max(0, ...__olc), __olc.filter(x => x > 200).length, Math.round(performance.memory.usedJSHeapSize / 1e6), document.getElementsByTagName('*').length]), (top / 1e6).toFixed(1)]) } catch (e) { O.push([f, 99999, 0, 0, 0, e.message.split('\n')[0]]) } await c.close() } }));
  console.log('sayfa | en uzun iş ms | >200ms sayısı | bellek MB | öğe | indirilen MB'); O.sort((a, b) => b[1] - a[1]).forEach(x => console.log(x.join(' | '))); await b.close(); process.exit() });
