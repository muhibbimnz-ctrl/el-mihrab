/* Bozuk ve uydurma adres testi: sayfalar yerelde açılır; hata fırlatmamalı, adresten gelen kod çalışmamalı, "yükleniyor"da kalmamalı.
   Çalıştırma: node tools/guvenlik/adres-test.cjs [--csp] [--parca=1/2]   (playwright gerekir). Dış adreslere istek gitmez. */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), p = require('path');
const R = p.resolve(__dirname, '../..'), T = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.json': 'application/json', '.css': 'text/css', '.wasm': 'application/wasm' };
const CSP = process.argv.includes('--csp') && fs.readFileSync(R + '/_headers', 'utf8').match(/Content-Security-Policy-Report-Only: (.*)/)[1];
const sunucu = http.createServer((q, r) => { let u; try { u = decodeURIComponent(q.url.split('?')[0]) } catch (e) { r.writeHead(400); return r.end() }
  const f = p.join(R, u === '/' ? 'index.html' : u); if (!f.startsWith(R) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { r.writeHead(404); return r.end() }
  r.writeHead(200, { 'content-type': T[p.extname(f)] || 'application/octet-stream', ...(CSP ? { 'content-security-policy-report-only': CSP } : {}) }); fs.createReadStream(f).pipe(r) });
const X = '<img src=x onerror=window.__xss=1>', E = encodeURIComponent(X), KOTU = ['%', '__proto__', 'constructor', E, X];
/* {} yerine kötü değerler konur; ilk adres sayfanın normal hâlidir */
const YOL = { 'index.html': ['#{}', '?b={}', '#kuran/{}', '?s={}&a={}'], 'medrese.html': ['#/{}', '#/kitap/{}', '#/oku/{}/{}', '#/calisma/{}/{}', '#/yds/{}/{}', '#/modern/{}', '#/kuran/{}/{}', '#/kk/s/{}/{}', '#/kk/sozluk/k/{}', '#/kk/kavram/{}', '#/yol/{}', '#/calismalar/{}'],
  'medreseler.html': ['#{}', '#k-{}', '#o-{}-0', '#o-nurizah-{}', '#s-{}-{}', '#m-{}-{}', '#deneme-{}', '#plan-{}'], 'kadem.html': ['#{}', '#s={}', '#s=mbsts&k={}', '#s=mbsts&t={}', '#s=mbsts&t=sonuc&r={}'],
  'ihtisas.html': ['#{}', '#tefsir/{}'], 'hadis.html': ['#ara={}', '#k={}', '#uk={}', '#ara={}&kap={}'], 'safvet.html': ['#{}', '?s={}&a={}'], 'sesli.html': ['?k={}', '?bolum={}', '#{}'],
  'fikih.html': ['#{}', '?q={}'], 'siyer.html': ['#{}'], 'akaid.html': ['#{}', '#m={}'], 'ahlak.html': ['#{}', '#k={}'], 'roman.html': ['#{}'], 'ales.html': ['#{}'], 'cocuk.html': ['#{}', '#ders/{}', '#kissa/{}/{}', '#oyun/{}', '#ar/{}', '#namaz/{}'],
  'arapca-unite.html': ['?u={}', '#{}'], 'farsca-unite.html': ['?u={}', '#{}'], 'ingilizce-unite.html': ['?u={}', '#{}'], 'osmanlica-unite.html': ['?u={}', '#{}'], 'arapca-kelime.html': ['?u={}', '#{}'], 'vaaz.html': ['#{}', '?v={}'], 'soru.html': ['?q={}'], 'ucaylar.html': ['#{}'], 'yarisma.html': ['?pano={}'], 'sozluk.html': ['#{}', '?q={}'], 'diller.html': ['#{}'] };
sunucu.listen(0, '127.0.0.1', async () => {
  for (const f of fs.readdirSync(R)) if (f.endsWith('.html') && !YOL[f]) YOL[f] = []; /* öbür sayfalar yalnız normal açılır (hata ve CSP için) */
  const kok = 'http://127.0.0.1:' + sunucu.address().port + '/', b = await chromium.launch(), is = [], ihlal = new Map(); let n = 0, bozuk = 0;
  const [pa, pb] = ((process.argv.find(x => x.startsWith('--parca=')) || '=1/1').split('=')[1]).split('/').map(Number);
  for (const s of Object.keys(YOL).filter((_, i) => i % pb === pa - 1)) { is.push([s, '', 1]); for (const y of YOL[s]) for (const k of KOTU) is.push([s, y.replaceAll('{}', k)]) }
  await Promise.all(Array.from({ length: 4 }, async () => { while (is.length) {
    const [s, y, temel] = is.shift(), c = await b.newContext({ serviceWorkers: 'block' }); await c.route(u => u.hostname !== '127.0.0.1', r => r.abort());
    await c.addInitScript(() => { window.__h = []; window.__c = []; addEventListener('error', e => { if (e.message) __h.push(e.message) }); addEventListener('unhandledrejection', e => { const m = String(e.reason && e.reason.message || e.reason); if (!/fetch|abort|network/i.test(m)) __h.push('söz: ' + m) }); addEventListener('securitypolicyviolation', e => __c.push(e.effectiveDirective + ' ' + e.blockedURI.slice(0, 80))) });
    const w = await c.newPage(); let o;
    try { await w.goto(kok + s + y, { timeout: 15000 }); await w.waitForTimeout(500);
      const oku = () => w.evaluate(() => ({ h: __h.slice(0, 2), c: __c, x: !!window.__xss, m: (document.body.innerText || '').replace(/\s+/g, ' ').trim() }));
      o = await oku(); const takili = m => m.length < 60 || (m.length < 600 && /yüklenemedi|bir sorun oluştu/i.test(m)) || (m.length < 300 && /yükleniyor/i.test(m)); if (takili(o.m)) { await w.waitForTimeout(2500); o = await oku() }
      o.t = takili(o.m) } catch (e) { o = { h: ['TEST ' + e.message.split('\n')[0]], c: [], m: '' } }
    o.c.forEach(v => ihlal.set(v, (ihlal.get(v) || new Set()).add(s))); n++;
    if (o.h.length || o.x || o.t) { bozuk++; console.log((o.x ? 'KOD ÇALIŞTI ' : 'BOZUK ') + (temel ? '(normal açılış) ' : '') + s + y + ' | ' + o.h.join(' ; ').slice(0, 160) + (o.t ? ' | ekran: ' + o.m.slice(0, 110) : '')) }
    await c.close() } }));
  if (CSP) for (const [v, s] of ihlal) console.log('CSP', v, [...s].slice(0, 5).join(' '));
  console.log(n + ' adres denendi, ' + bozuk + ' bozuk'); await b.close(); process.exit(bozuk ? 1 : 0) });
