/* Çalışma Alanım, ilim kutucukları ve geri düğmesi. KOK=dist node tools/guvenlik/medrese-alan.cjs */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), p = require('path'), R = p.resolve(process.env.KOK || 'dist');
const TIP = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.css': 'text/css' };
let hata = 0; const bak = (ad, o, b = true) => { const t = JSON.stringify(o) === JSON.stringify(b); if (!t) hata++; console.log((t ? 'tamam ' : 'BOZUK ') + ad + (t ? '' : ` → ${JSON.stringify(o)}, beklenen ${JSON.stringify(b)}`)) };
const s = http.createServer((q, r) => { const f = p.join(R, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end() } r.writeHead(200, { 'content-type': TIP[p.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r) });
s.listen(0, '127.0.0.1', async () => { const b = await chromium.launch();
  try { const c = await b.newContext({ serviceWorkers: 'block', viewport: { width: 390, height: 844 } }), w = await c.newPage(), H = []; w.setDefaultTimeout(8000); w.on('pageerror', e => H.push(e.message));
    const yol = () => w.evaluate(() => location.hash), D = () => w.evaluate(() => JSON.parse(localStorage.getItem('medreseler') || '{}')), tik = async q => { await w.locator(q).first().click(); await w.waitForTimeout(350) };
    await w.goto(`http://127.0.0.1:${s.address().port}/medreseler.html#calismam`); await w.waitForSelector('.kus');
    bak('on iki ilim kutucuğu', await w.locator('.ku').count(), 12);
    await tik('a[href="#ekle"]'); await w.fill('#ea', 'kuduri'); await tik('[data-e=kuduri]'); bak('kitap masaya eklendi', (await D()).cm, ['emsile', 'kuduri']); await tik('.bbt'); bak('masada görünür', await w.locator('.rf a[href="#k-kuduri"]').count(), 1);
    await tik('.ku[href="#i-fikih"]'); bak('altı fıkıh kutucuğu', await w.locator('.ku').count(), 6);
    await tik('.ku[href="#i-fikih-s"]'); bak('Şâfiî seçildi', await yol(), '#i-fikih-s'); await tik('[data-bt=sefine]'); bak('Sefîne bitti', (await D()).d.sefine, 2);
    await tik('.sls a[href="#k-gaye"]'); await tik('#msa'); bak('kitap sayfasından eklendi', (await D()).cm, ['emsile', 'kuduri', 'gaye']); await tik('#msa'); bak('geri çıkarıldı', (await D()).cm, ['emsile', 'kuduri']);
    await tik('#geri'); bak('geri ilim sayfasına döner', await yol(), '#i-fikih-s'); await tik('#geri'); bak('geri çalışma alanına döner', await yol(), '#calismam');
    bak('fıkıh kutucuğu ilerledi', (await w.locator('.ku[href="#i-fikih"] small').innerText()).startsWith('1 / '));
    await w.evaluate(() => { location.hash = 'm-terim-2' }); await tik('.ku[href="#i-fikih-terim"]'); await tik('.sls li:nth-child(2) a'); await tik('#geri'); bak('kitaptan medresenin ilmine döner', await yol(), '#i-fikih-terim'); await tik('#geri'); bak('oradan sınıfa döner', await yol(), '#m-terim-2');
    /* bütün medrese × ilim ve ilim × bölüm sayfaları çizilir; her kitap ilminde tam bir kez geçer */
    const t = await w.evaluate(async () => { const bos = [], g = {}, tasan = []; for (const x of M) for (const a of (location.hash = 'm-' + x.id + '-1', await new Promise(r => setTimeout(r, 25)), [...document.querySelectorAll('.ku')].map(a => a.hash))) { location.hash = a; await new Promise(r => setTimeout(r, 12)); if (!document.querySelector('.sls li')) bos.push(a) }
      for (const i in ILIM) for (const z of SILSILE[i]) { location.hash = 'i-' + i + (z[0] ? '-' + z[0] : ''); await new Promise(r => setTimeout(r, 25)); document.querySelectorAll('.sls [data-bt]').forEach(b => g[b.dataset.bt] = (g[b.dataset.bt] || 0) + 1); if (document.documentElement.scrollWidth > 390) tasan.push(location.hash) }
      return { bos, tasan, fark: Object.keys(K).filter(k => g[k] !== 1) } });
    bak('boş, taşan ve eksik/çift yok', t, { bos: [], tasan: [], fark: [] }); bak('hata yok', H, []) } catch (e) { bak(e.message.split('\n')[0], false) }
  await b.close(); console.log(hata ? hata + ' test BOZUK' : 'çalışma alanı testleri geçti'); process.exit(hata ? 1 : 0) });
