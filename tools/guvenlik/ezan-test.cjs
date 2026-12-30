/* Açılış ekranı (Ezan Vakti) ve iki yer testi.  KOK=dist node tools/guvenlik/ezan-test.cjs   (RESIM=klasör: ekran görüntüsü alır)
   Vakitler uydurmadır: her ilçenin öğlesi farklıdır ki iki yerin vakti karışırsa görülsün. */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const KOK = path.resolve(process.env.KOK || '.'), RESIM = process.env.RESIM;
const TUR = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.png': 'image/png', '.svg': 'image/svg+xml', '.webp': 'image/webp' };
const p2 = n => String(n).padStart(2, '0');
const ILCE = { 572: [['9879', 'TEKİRDAĞ'], ['9870', 'ÇORLU']], 539: [['9541', 'İSTANBUL'], ['9535', 'ARNAVUTKÖY']], 850: [['11002', 'BERLİN']] };
const V = { 9879: ['06:55', '08:27', '13:16', '15:35', '17:56', '19:22'], 9541: ['06:49', '08:21', '13:10', '15:29', '17:50', '19:16'], 9870: ['06:53', '08:25', '13:14', '15:33', '17:54', '19:20'], 11002: ['06:14', '08:16', '12:12', '13:51', '15:58', '17:51'] };
const vakitler = id => Array.from({ length: 31 }, (_, i) => { const d = new Date(Date.UTC(2026, 11, 27 + i)), v = V[id]; return { MiladiTarihKisa: `${p2(d.getUTCDate())}.${p2(d.getUTCMonth() + 1)}.${d.getUTCFullYear()}`, HicriTarihUzun: `${18 + i} Recep 1448`, Imsak: v[0], Gunes: v[1], Ogle: v[2], Ikindi: v[3], Aksam: v[4], Yatsi: v[5] } });
let hata = 0; const bak = (k, m) => { if (!k) { hata++; console.log('HATA', m) } };
(async () => {
  const s = http.createServer((q, r) => { const f = path.join(KOK, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, b) => { if (e) { r.writeHead(404); return r.end() } r.writeHead(200, { 'Content-Type': TUR[path.extname(f)] || 'application/octet-stream' }); r.end(b) }) }).listen(0);
  const O = 'http://localhost:' + s.address().port, b = await chromium.launch();
  async function ac(o) {
    o = Object.assign({ w: 390, h: 844, saat: '2026-12-28T10:00:00+03:00', tz: 'Europe/Istanbul', ls: {} }, o);
    const c = await b.newContext({ viewport: { width: o.w, height: o.h }, deviceScaleFactor: RESIM ? 2 : 1, hasTouch: true, isMobile: true, serviceWorkers: 'block', timezoneId: o.tz, locale: 'tr-TR' });
    const D = { cevrimdisi: false, bekle: {} , istek: [] };
    await c.route(u => u.hostname !== 'localhost', r => r.abort());
    await c.route(/hesap(-ayar)?\.js/, r => r.fulfill({ contentType: 'text/javascript', body: '' }));
    await c.route(/\/api\//, async r => {
      const m = r.request().url().match(/api\/namaz\/(\w+)\/?(\d*)/); if (!m || D.cevrimdisi) return r.abort(); D.istek.push(m[1] + m[2]); if (D.bekle[m[2]]) await D.bekle[m[2]];
      const J = m[1] === 'ulkeler' ? [{ UlkeAdi: 'TÜRKİYE', UlkeID: '2' }, { UlkeAdi: 'ALMANYA', UlkeID: '13' }] : m[1] === 'sehirler' ? (m[2] === '13' ? [{ SehirAdi: 'BERLİN', SehirID: '850' }] : [{ SehirAdi: 'İSTANBUL', SehirID: '539' }, { SehirAdi: 'TEKİRDAĞ', SehirID: '572' }]) : m[1] === 'ilceler' ? ILCE[m[2]].map(x => ({ IlceAdi: x[1], IlceID: x[0] })) : vakitler(m[2]);
      return r.fulfill({ contentType: 'application/json', body: JSON.stringify(J) }).catch(() => { });
    });
    await c.addInitScript(ls => { if (!localStorage.getItem('__t')) { localStorage.setItem('__t', '1'); localStorage.setItem('mihrab.tanitim', '1'); localStorage.setItem('mihrab.nasil.app', '1'); for (const k in ls) localStorage.setItem(k, JSON.stringify(ls[k])) } }, o.ls);
    const p = await c.newPage(); await p.clock.install({ time: new Date(o.saat) }); p.on('pageerror', e => { hata++; console.log('SAYFA HATASI', e.message) });
    await p.goto(O + '/index.html'); await p.clock.runFor(1500); await p.waitForFunction(() => document.querySelectorAll('#slv .e-pr').length === 6);
    const ileri = async ms => { await p.clock.runFor(ms || 1200); await p.waitForTimeout(80) };
    const oku = () => p.evaluate(() => { const q = x => (document.querySelector('#slv ' + x) || {}).textContent || ''; return { yer: q('.e-sc b'), ogle: (document.querySelectorAll('#slv .e-pr b')[2] || {}).textContent, imsak: (document.querySelectorAll('#slv .e-pr b')[0] || {}).textContent, on: q('.e-pr.on span'), bas: q('.e-nl'), say: q('.e-cd'), tar: q('.e-tr'), ker: q('.e-kr') } });
    const resim = async ad => { if (RESIM) { await ileri(400); await p.waitForTimeout(350); await p.screenshot({ path: path.join(RESIM, ad + '.png') }) } };
    return { p, c, D, ileri, oku, resim };
  }
  const TEK = { k: 'd9879', ilce: '9879', sehir: '572', ulke: '2', name: 'Tekirdağ', il: 'Tekirdağ', ilceAd: 'Tekirdağ', ulkeAd: 'Türkiye', lat: 40.978, lng: 27.511 };
  const secYap = async (t, yol) => { for (const y of yol) { await t.p.locator('.mvs-l button', { hasText: new RegExp('^' + y) }).first().click(); await t.ileri(200) } };

  const isler = {
    /* Tekirdağ → İstanbul ekle → geç → internetsiz geri dön → sil */
    ikiYer: async () => {
      const t = await ac({ ls: { 'mihrab.loc': TEK } }); let o = await t.oku();
      bak(o.yer === 'Tekirdağ' && o.ogle === '13:16' && o.on === 'Öğle', 'ilk yer ' + JSON.stringify(o)); bak(/^03:1[56]:\d\d$/.test(o.say), 'sayaç ' + o.say); await t.resim('ezan-1');
      await t.p.click('#slv .e-sc'); await t.ileri(200); await t.p.click('.yr-e'); await t.ileri(200); await secYap(t, ['İstanbul', 'İstanbul']); await t.ileri();
      bak((await t.p.locator('.yr').count()) === 2, 'iki yer görünmüyor'); bak(/13:10/.test(await t.p.locator('.yr').nth(1).innerText()), 'ikinci yerin vakti hazır değil'); o = await t.oku(); bak(o.yer === 'Tekirdağ' && o.ogle === '13:16', 'ekleyince yer değişti'); await t.resim('ezan-2-yerler');
      t.D.cevrimdisi = true;
      await t.p.locator('.yr-s').nth(1).click(); await t.ileri(); o = await t.oku(); bak(o.yer === 'İstanbul' && o.ogle === '13:10' && o.imsak === '06:49', 'İstanbul’a geçiş ' + JSON.stringify(o)); bak(!(await t.p.locator('.vks').count()), 'pencere kapanmadı'); await t.resim('ezan-3-istanbul');
      const l = await t.p.evaluate(() => [JSON.parse(localStorage.getItem('mihrab.loc')), JSON.parse(localStorage.getItem('mihrab.pt2'))]); bak(l[0].lat == null, 'eski yerin koordinatı taşındı'); bak(Object.keys(l[1]).every(k => k.startsWith('d9541|')), 'başka yerin vakti karıştı');
      await t.p.click('#slv .e-sc'); await t.ileri(200); await t.p.locator('.yr-s').nth(0).click(); await t.ileri(); o = await t.oku(); bak(o.yer === 'Tekirdağ' && o.ogle === '13:16', 'geri dönüş ' + JSON.stringify(o));
      await t.p.reload(); await t.p.clock.runFor(1500); bak(await t.p.evaluate(() => MV.yerler().L.length === 2 && MV.gun().Dhuhr === '13:16'), 'yeniden açılınca yerler kayboldu');
      await t.p.evaluate(() => MV.yerSil(0)); bak(await t.p.evaluate(() => MV.konum().ilce === '9541' && MV.yerler().L.length === 1 && MV.gun().Dhuhr === '13:10'), 'silme');
      await t.c.close();
    },
    /* İndirme sürerken yer değişirse vakitler karışmaz; aynı yer iki kez eklenmez */
    yaris: async () => {
      const t = await ac({ ls: { 'mihrab.loc': TEK } }); let birak; t.D.bekle['9870'] = new Promise(r => birak = r);
      await t.p.evaluate(() => { MV.konumKaydet({ k: 'd9870', ilce: '9870', sehir: '572', ulke: '2', name: 'Çorlu', il: 'Tekirdağ', ilceAd: 'Çorlu' }); MV.hazirla().catch(() => { }) }); await t.ileri();
      bak(/iniyor/.test(await t.p.innerText('#slv .e-hi')), 'inerken eski vakit göründü');
      await t.p.evaluate(() => { MV.konumKaydet({ k: 'd9541', ilce: '9541', sehir: '539', ulke: '2', name: 'İstanbul', il: 'İstanbul', ilceAd: 'İstanbul' }); MV.hazirla() }); await t.ileri(); birak(); await t.p.waitForTimeout(200); await t.ileri();
      const o = await t.oku(); bak(o.yer === 'İstanbul' && o.ogle === '13:10', 'yarış ' + JSON.stringify(o)); bak(await t.p.evaluate(() => MV.ham().id === '9541' && MV.yerEkle(MV.konum()) === false), 'yarış kaydı');
      await t.c.close();
    },
    /* Gece yarısı: tarih, sıradaki imsak ve sayaç; vakit girince sıradakine geçiş */
    geceYarisi: async () => {
      const t = await ac({ saat: '2026-12-28T23:59:50+03:00', ls: { 'mihrab.loc': TEK } }); let o = await t.oku(); bak(o.on === 'İmsak' && /^06:55:/.test(o.say) && /28 Aralık/.test(o.tar), 'gece ' + JSON.stringify(o));
      await t.ileri(15000); o = await t.oku(); bak(/29 Aralık 2026 Salı/.test(o.tar) && /20 Recep/.test(o.tar) && /^06:5[45]:/.test(o.say), 'gece yarısından sonra ' + JSON.stringify(o)); await t.c.close();
      const u = await ac({ saat: '2026-12-28T13:15:50+03:00', ls: { 'mihrab.loc': TEK } }); o = await u.oku(); bak(o.on === 'Öğle' && /Kerahat/.test(o.ker), 'istivâ ' + JSON.stringify(o)); await u.ileri(12000); o = await u.oku(); bak(o.on === 'İkindi' && /^02:1[89]:/.test(o.say) && !o.ker, 'öğle girince ' + JSON.stringify(o)); await u.c.close();
    },
    /* Türkiye’deyken Berlin: geri sayım Berlin saatine göre; Berlin’deki telefonda fark yok; bildirim anı doğru */
    yurtDisi: async () => {
      const B = { k: 'd11002', ilce: '11002', sehir: '850', ulke: '13', name: 'Berlin', il: 'Berlin', ilceAd: 'Berlin', ulkeAd: 'Almanya' }, bil = { acik: 1, Dhuhr: { v: 1, o: [] } };
      for (const tz of ['Europe/Istanbul', 'Europe/Berlin']) { const t = await ac({ tz, ls: { 'mihrab.loc': B, 'mihrab.vk.bil': bil } }), o = await t.oku(); bak(o.on === 'Güneş' && /^00:1[56]:/.test(o.say), tz + ' ' + JSON.stringify(o)); bak(await t.p.evaluate(() => new Date(MV.plan(1)[0].z).toISOString()) === '2026-12-28T11:12:00.000Z', tz + ' bildirim anı'); await t.c.close() }
      const t = await ac({ tz: 'Europe/Berlin', ls: { 'mihrab.loc': TEK } }), o = await t.oku(); bak(/^03:1[56]:/.test(o.say), 'Almanya’dan Tekirdağ ' + o.say); await t.c.close();
    },
    /* Her vakte ayrı süre (yazılan süre dahil), kısa sesler; vakit girmeden tekbir çalmaz */
    sureSes: async () => {
      const t = await ac({ ls: { 'mihrab.loc': TEK } }), p = t.p; await p.evaluate(() => { Object.defineProperty(Notification, 'permission', { get: () => 'granted' }) });
      await p.evaluate(() => { window.__cal = []; const A = window.Audio; window.Audio = function (u) { window.__cal.push(u); return new A(u) }; const y = yumCal; yumCal = () => { window.__cal.push('yum'); y() }; const b = { acik: 1 }; MV.VK.forEach(k => b[k] = { v: 1, o: [10] }); MV.bilKaydet(b); vkAyarlar() }); await t.ileri(300);
      const sat = async v => { await p.click(`.vb-b[data-v=${v}]`); await t.ileri(100) }, ekle = async n => { await p.fill('#vsL .vks-sr input', String(n)); await p.click('#vsL .vks-sr button'); await t.ileri(100) };
      await sat('Fajr'); await p.click('#vsL [data-n="10"]'); await t.ileri(100); await p.click('#vsL [data-n="15"]'); await t.ileri(100); await ekle(12); bak(await p.locator('#vsL [data-n="12"].on').count() === 1, 'yazılan süre düğme oldu'); await t.resim('ezan-sure');
      await ekle(500); bak(JSON.stringify(await p.evaluate(() => MV.bil().Fajr.o)) === '[15,12]', 'sınır dışı süre alınmaz'); await sat('Maghrib'); await ekle(7);
      const P = await p.evaluate(() => MV.plan(2).filter(x => x.tag.startsWith('2026-12-29')).map(x => x.b + '|' + new Date(x.z + 108e5).toISOString().slice(11, 16)));
      for (const x of ['İmsak vaktine 15 dakika kaldı|06:40', 'İmsak vaktine 12 dakika kaldı|06:43', 'İmsak vakti girdi|06:55', 'Akşam vaktine 10 dakika kaldı|17:46', 'Akşam vaktine 7 dakika kaldı|17:49', 'Öğle vaktine 10 dakika kaldı|13:06']) bak(P.includes(x), 'plan: ' + x); bak(!P.some(x => /İmsak vaktine 10/.test(x)), 'kapatılan süre planda yok');
      for (const k of ['tekbir', 'ney-hicaz', 'ney-saba']) { bak(await p.evaluate(async k => { const a = new Audio('ses/' + k + '.mp3'); return new Promise(r => { a.onloadedmetadata = () => r(a.duration > 4 && a.duration < 7); a.onerror = () => r(false) }) }, k), k + ' açılır'); await p.click(`[data-z="${k}"]`); bak(await p.evaluate(k => __cal[__cal.length - 1] === 'ses/' + k + '.mp3', k), k + ' dinle') }
      const zil = (k, tag) => p.evaluate(([k, tag]) => { LS.set('mihrab.zil2', k); __cal.length = 0; dispatchEvent(new CustomEvent('mihrab-vakit-bildirim', { detail: { tag, b: 'x' } })); const r = __cal.join(); ezanDur(); return r }, [k, tag]);
      bak(await zil('tekbir', 'd-Dhuhr') === 'ses/tekbir.mp3', 'vakitte tekbir'); bak(await zil('tekbir', 'd-Dhuhr-o12') === 'yum', 'hatırlatmada tekbir çalmaz'); bak(await zil('ney-saba', 'd-Fajr-o15') === 'ses/ney-saba.mp3', 'hatırlatmada ney'); bak(await zil('ezan', 'd-Fajr') === 'ses/ezan.mp3', 'ezan'); bak(await zil('tel', 'd-Fajr') === '', 'telefon sesi');
      await p.locator('#vsEz').scrollIntoViewIfNeeded(); await t.resim('ezan-ses'); await t.c.close();
    },
    /* Ayarlar, zil, koyu görünüm, menü, geri tuşu */
    ayarlar: async () => {
      const t = await ac({ ls: { 'mihrab.loc': TEK, 'mihrab.vk.bil': { acik: 1 } } }); await t.p.evaluate(() => { Object.defineProperty(Notification, 'permission', { get: () => 'granted' }) }); await t.p.click('#slv .e-ay'); await t.ileri(300); await t.p.evaluate(() => { const a = document.querySelector('#vsA'); if (!a.checked) a.click() }); await t.ileri(300);
      await t.p.click('.vb-b[data-v=Asr]'); await t.p.click('#vsL [data-n="15"]'); bak(await t.p.evaluate(() => MV.bil().Asr.o.includes(15)), '15 dk seçilmedi');
      await t.resim('ezan-4-ayarlar'); await t.p.click('[data-g="1"]'); bak(await t.p.evaluate(() => document.documentElement.classList.contains('slv-gece')), 'koyu görünüm'); await t.resim('ezan-5-ayarlar-koyu');
      await t.p.goBack(); await t.ileri(300); bak(!(await t.p.locator('.vks').count()) && await t.p.locator('#slv').count(), 'geri tuşu ayarları kapatmalı, ekranda kalmalı'); await t.resim('ezan-6-koyu');
      await t.p.click('#slv .e-gc'); bak(!await t.p.evaluate(() => document.documentElement.classList.contains('slv-gece')), 'ay düğmesi'); await t.p.click('#slv .e-zl'); await t.ileri(200); bak((await t.p.innerText('.vks-h b')) === 'Bildirimler', 'zil'); await t.p.click('.vks-x'); await t.ileri(200);
      await t.p.click('#slv .e-mn'); await t.ileri(300); await t.resim('ezan-7-menu'); await t.p.click('[data-k=imsakiye]'); await t.p.click('#slv .e-nb'); await t.ileri(100); bak((await t.p.locator('.e-nf div').count()) === 4, 'nafile'); await t.resim('ezan-8-nafile'); await t.p.goBack(); await t.ileri(100); await t.p.click('[data-k=imsakiye]'); bak((await t.p.locator('.e-im tbody tr').count()) === 30 - 0, 'imsakiye ' + await t.p.locator('.e-im tbody tr').count()); await t.resim('ezan-9-imsakiye');
      await t.p.goBack(); await t.ileri(100); await t.p.goBack(); await t.ileri(400); await t.p.click('#slv .e-git'); await t.ileri(600); bak(!(await t.p.locator('#slv').count()), 'giriş'); await t.c.close();
    },
    /* Ekran boyları: taşma ve kayma yok, düğmeler en az 44 px */
    boylar: async () => {
      for (const [w, h] of [[320, 568], [360, 640], [360, 740], [390, 844], [430, 932], [768, 1024]]) {
        const t = await ac({ w, h, ls: { 'mihrab.loc': Object.assign({}, TEK, { name: 'Marmaraereğlisi, Tekirdağ' }) } });
        const r = await t.p.evaluate(() => { const i = document.querySelector('#slv .e-ic'), k = [...document.querySelectorAll('#slv .e-ic button')].map(x => x.getBoundingClientRect()), g = document.querySelector('.e-git').getBoundingClientRect(), pl = document.querySelector('.e-pl').getBoundingClientRect(); return { kay: i.scrollHeight - i.clientHeight, yan: i.scrollWidth - i.clientWidth, kucuk: k.filter(x => x.height < 43.5 || x.width < 43.5).length, dis: k.filter(x => x.left < 0 || x.right > innerWidth).length, bas: pl.bottom > g.top } });
        bak(r.kay <= 0 && r.yan <= 0 && !r.kucuk && !r.dis && !r.bas, w + 'x' + h + ' ' + JSON.stringify(r)); if (h < 700 || w > 700) await t.resim('ezan-boy-' + w); await t.c.close();
      }
    }
  };
  const sec = process.argv[2]; await Promise.all(Object.entries(isler).filter(x => !sec || x[0] === sec).map(async ([k, f]) => { try { await f() } catch (e) { hata++; console.log('HATA', k, String(e.message).split('\n').slice(0, 4).join(' | ')) } }));
  await b.close(); s.close(); console.log(hata ? hata + ' hata' : 'ezan vakti testleri geçti'); process.exit(hata ? 1 : 0);
})();
