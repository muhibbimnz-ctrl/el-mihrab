/* Dünya Medreseleri hız ve geri dönüş ölçümü: 6 kat yavaş işlemci, 4G hızı (1,6 Mbit/sn, 150 ms).
   Her kitapta: kitap sayfası → ünite → geri → listeye geri. Bakılan: içeriğin görünme süresi, en uzun iş (donma), inen KB, geri dönünce kaydırma yeri.
   Yayındaki hâli ölçmek için önce: bash tools/yayin.sh, sonra KOK=dist ile çalıştırılır.
   Çalıştırma: KOK=dist node tools/guvenlik/medrese-hiz.cjs [kitap ...]   (playwright gerekir) */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), p = require('path'), zlib = require('zlib'), R = p.resolve(process.env.KOK || p.join(__dirname, '../..'));
const TIP = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.woff2': 'font/woff2', '.webp': 'image/webp', '.svg': 'image/svg+xml' };
const s = http.createServer((q, r) => { const f = p.join(R, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end() } const z = /\.(html|js|json|css|svg)$/.test(f), b = fs.readFileSync(f); r.writeHead(200, { 'content-type': TIP[p.extname(f)] || 'application/octet-stream', ...(z ? { 'content-encoding': 'gzip' } : {}) }); r.end(z ? zlib.gzipSync(b, { level: 5 }) : b) });
const L = process.argv.slice(2).length ? process.argv.slice(2) : ['bulug', 'izhar', 'kafiye', 'nurizah', 'celaleyn', 'bina', 'mugni'];
s.listen(0, '127.0.0.1', async () => { const K = 'http://127.0.0.1:' + s.address().port + '/medreseler.html', b = await chromium.launch(); let kotu = 0;
  console.log('kitap | kitap sayfası ms / donma / KB | ünite ms / donma / KB | sonraki ünite ms / donma | kitaba geri ms / donma / yer | listeye geri ms / yer');
  for (const k of L) { const c = await b.newContext({ serviceWorkers: 'block', viewport: { width: 390, height: 844 }, hasTouch: true }); await c.route(u => u.hostname !== '127.0.0.1', r => r.abort());
    await c.addInitScript(() => { window.__o = []; new PerformanceObserver(l => l.getEntries().forEach(e => __o.push(Math.round(e.duration)))).observe({ type: 'longtask' }) });
    const w = await c.newPage(), d = await c.newCDPSession(w); let kb = 0; await d.send('Network.enable'); d.on('Network.loadingFinished', e => kb += e.encodedDataLength / 1024);
    await w.goto(K + '#oku'); await w.waitForTimeout(1500); await d.send('Emulation.setCPUThrottlingRate', { rate: 6 }); await d.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 2e5, uploadThroughput: 1e5 });
    const olc = async (is, bek) => { kb = 0; await w.evaluate(() => { __o.length = 0 }); const t = Date.now(); await w.evaluate(is); await w.waitForFunction(bek, null, { timeout: 60000, polling: 50 }); const ms = Date.now() - t; await w.waitForTimeout(900); return [ms, await w.evaluate(() => Math.max(0, ...__o)), Math.round(kb)] };
    const git = h => `location.hash=${JSON.stringify(h)}`, yer = () => w.evaluate(() => Math.round(scrollY)), kay = y => w.evaluate(async y => { scrollTo(0, y); await new Promise(r => setTimeout(r, 700)) }, y);
    const metin = `document.querySelector('#ic .mt p,#ic .mt h2')&&document.querySelectorAll('#ic .mt').length`;
    try { const serh = await w.evaluate(k => { try { return !!SERH[k] } catch (e) { return false } }, k); await kay(600); const y0 = await yer(); const kapak = `document.querySelector('#ust h1')&&location.hash==='#k-${k}'&&(${serh ? `document.querySelectorAll('#unt .un2').length>0` : `document.querySelector('#dgk')`})`;
      const a = await olc(git('k-' + k), kapak); await kay(900); const y1 = await yer(); const u = await olc(git(`o-${k}-2`), metin); await kay(1500); const u2 = await olc(git(`o-${k}-3`), `location.hash==='#o-${k}-3'&&` + metin + `&&document.querySelector('#blm').value==='3'`);
      await w.evaluate(() => history.back()); await w.waitForFunction(`document.querySelector('#blm')&&document.querySelector('#blm').value==='2'&&` + metin); await w.waitForTimeout(600); const yu = await yer();
      const g = await olc('history.back()', kapak), y2 = await yer(), l = await olc('history.back()', `document.querySelector('#snc .ck')&&!document.querySelector('#ust h1')`), y3 = await yer();
      const ok = Math.abs(y2 - y1) < 60 && Math.abs(y3 - y0) < 60 && Math.abs(yu - 1500) < 80; if (!ok || Math.max(a[1], u[1], u2[1], g[1], l[1]) > 400) kotu++;
      console.log(`${k} | ${a.join(' / ')} | ${u.join(' / ')} | ${u2.slice(0, 2).join(' / ')} | ${g.slice(0, 2).join(' / ')} / ${y1}→${y2} | ${l[0]} / ${y0}→${y3} | üniteye geri 1500→${yu}${ok ? '' : '  YER KAYIP'}`) } catch (e) { kotu++; console.log(k + ' HATA ' + e.message.split('\n')[0]) } await c.close() }
  console.log(kotu ? kotu + ' kitapta sorun' : 'hepsi iyi'); await b.close(); process.exit(kotu ? 1 : 0) });
