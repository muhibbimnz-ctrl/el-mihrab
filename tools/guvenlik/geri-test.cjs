/* Ezan vakti ekranının Menü'sünden açılan her bölüm, sayfadaki geri düğmesiyle, telefonun geri tuşuyla ve sayfa yenilendikten sonra yine ezan ekranına dönmeli.
   node tools/guvenlik/geri-test.cjs   (CHROME=tarayıcı yolu) */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), P = require('path'), R = P.resolve(__dirname, '../..');
const T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.png': 'image/png', '.svg': 'image/svg+xml', '.webp': 'image/webp' };
const s = http.createServer((q, r) => { let u = decodeURIComponent(q.url.split('?')[0]); if (u === '/') u = '/index.html'; let f = P.join(R, u); if (!P.extname(f) && fs.existsSync(f + '.html')) f += '.html'; fs.readFile(f, (e, b) => { if (e) { r.writeHead(404); return r.end() } r.writeHead(200, { 'Content-Type': T[P.extname(f)] || 'application/octet-stream' }); r.end(b) }) }).listen(0);
(async () => {
  const O = 'http://localhost:' + s.address().port, b = await chromium.launch({ executablePath: process.env.CHROME || undefined }); let kotu = 0;
  const bak = (ok, ad, e) => { if (!ok) kotu++; console.log((ok ? 'tamam ' : 'HATA  ') + ad + (ok ? '' : ' → ' + e)) };
  const yeni = async () => { const c = await b.newContext({ viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true, serviceWorkers: 'block', locale: 'tr-TR', userAgent: 'Mozilla/5.0 (Linux; Android 14; Pixel) AppleWebKit/537.36 Chrome/143 Mobile Safari/537.36' }); await c.route(u => u.hostname !== 'localhost', r => r.abort()); await c.route(/hesap(-ayar)?\.js/, r => r.fulfill({ contentType: 'text/javascript', body: '' })); await c.addInitScript(() => { localStorage.setItem('mihrab.tanitim', '1'); localStorage.setItem('mihrab.nasil.app', '1') }); const p = await c.newPage(); await p.goto(O + '/'); await p.waitForSelector('#slv.ac .e-mn'); await p.waitForTimeout(500); return p };
  const ezan = p => p.evaluate(() => !!document.getElementById('slv')), nerede = async p => (await ezan(p) ? 'EZAN ' : 'ana ') + new URL(p.url()).pathname;
  const menu = async (p, k) => { await p.click('#slv .e-mn'); await p.waitForTimeout(350); await p.click(`#slv [data-k=${k}]`); await p.waitForTimeout(k === 'sesli' ? 7500 : 1500) };
  const geri = async p => { const e = (await p.evaluateHandle(() => { const v = e => { if (!e.getClientRects().length || getComputedStyle(e).visibility === 'hidden') return false; const r = e.getBoundingClientRect(), t = document.elementFromPoint(r.x + r.width / 2, r.y + r.height / 2); return t && (t === e || e.contains(t)) }; for (const q of ['#okX', '#izX', '.mx-geri', 'a.geri', '#geri', '#bk', '.gyv']) { const e = [...document.querySelectorAll(q)].find(v); if (e) return e } return null })).asElement(); if (e) await e.click(); await p.waitForTimeout(1500); return !!e };
  for (const k of 'kuran dinle kible zikir kaza hava hatim hac tercuman hutbe vaaz canli sesli ucaylar delail nasihat cami'.split(' ')) {
    let p = await yeni(); await menu(p, k); const v = await geri(p); bak(v && await ezan(p), k + ' geri düğmesi', await nerede(p)); await p.context().close();
    p = await yeni(); await menu(p, k); await p.goBack(); await p.waitForTimeout(1500); bak(await ezan(p), k + ' geri tuşu', await nerede(p)); await p.context().close();
    p = await yeni(); await menu(p, k); await p.reload(); await p.waitForTimeout(k === 'sesli' ? 7500 : 1500); if (!await ezan(p)) await geri(p); bak(await ezan(p), k + ' yenilenince', await nerede(p)); await p.context().close();
  }
  /* art arda bölümler */
  let p = await yeni(); for (const k of ['dinle', 'hac', 'dinle', 'kible']) { await menu(p, k); await geri(p); bak(await ezan(p), 'art arda ' + k, await nerede(p)) }
  /* bölümden başka sayfaya geçip iki kez geri */
  await menu(p, 'dinle'); await p.evaluate(() => { location.href = 'kible.html' }); await p.waitForTimeout(1500); await geri(p); bak(/dinle/.test(p.url()), 'önce geldiği bölüm', p.url()); await geri(p); bak(await ezan(p), 'sonra ezan ekranı', await nerede(p));
  /* ana sayfadan açılan bölüm ana sayfaya döner */
  await p.click('#slv .e-git'); await p.waitForTimeout(900); bak(!await ezan(p), 'ana sayfaya geçiş', await nerede(p)); await p.evaluate(() => document.getElementById('hDinle').click()); await p.waitForTimeout(1500); await geri(p); bak(!await ezan(p) && await p.locator('#home').isVisible(), 'ana sayfadan açılan ana sayfaya döner', await nerede(p));
  console.log(kotu ? kotu + ' HATA' : 'HEPSİ TAMAM'); await b.close(); s.close(); process.exit(kotu ? 1 : 0);
})();
