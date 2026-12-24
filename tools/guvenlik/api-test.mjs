/* /api/* koruma testleri. İnternete ve canlı siteye çıkmaz: D1 yerine bellekteki SQLite, yapay zekâ yerine sahte model kullanılır.
   Çalıştırma: node tools/guvenlik/api-test.mjs   (Node 22.5+) */
import { DatabaseSync } from 'node:sqlite';
import { readFileSync } from 'node:fs';
import { koru, hizSay, ipAnahtar, KURAL } from '../../functions/_ortak/guvenlik.js';
import * as bildirim from '../../functions/api/bildirim.js';
import * as fetva from '../../functions/api/fetva.js';
import * as vahiy from '../../functions/api/vahiy.js';
const al = f => readFileSync(new URL(f, import.meta.url), 'utf8').match(/function gecerli[\s\S]*?\n}\n/)[0];
const wGecerli = new Function(al('../bildirim/worker.js') + 'return gecerli')();
const db_ = new DatabaseSync(':memory:');
const D1 = { prepare(q) { const y = (v) => ({ bind: (...x) => y(x), run: async () => db_.prepare(q).run(...v), first: async () => db_.prepare(q).get(...v) || null, all: async () => ({ results: db_.prepare(q).all(...v) }) }); return y([]); }, async batch(l) { for (const x of l) await x.run(); } };
let sonMesaj = null, aiSayisi = 0;
const env = { VAKIT_DB: D1, AI: { run: async (m, o) => { aiSayisi++; sonMesaj = o.messages; return { response: 'cevap' }; } }, ASSETS: { fetch: async u => new Response(readFileSync(new URL('../..' + new URL(u).pathname, import.meta.url))) } };
let hata = 0; const bak = (ad, olan, beklenen) => { const t = JSON.stringify(olan) === JSON.stringify(beklenen); if (!t) hata++; console.log((t ? 'tamam ' : 'BOZUK ') + ad + (t ? '' : ` → ${JSON.stringify(olan)}, beklenen ${JSON.stringify(beklenen)}`)); };
const MOD = { bildirim, fetva, vahiy }; let ipNo = 0; const yeniIp = () => '10.0.' + (ipNo >> 8) + '.' + (ipNo++ & 255);
function cagir(yol, { method = 'GET', govde, ip = yeniIp(), h = {} } = {}) {
  const request = new Request('https://el-mihrab.com/api/' + yol, { method, body: govde === undefined ? undefined : typeof govde === 'string' ? govde : JSON.stringify(govde), headers: { ...(govde !== undefined ? { 'Content-Type': 'application/json' } : {}), 'CF-Connecting-IP': ip, ...h } });
  const f = MOD[yol.split(/[?/]/)[0]], ad = 'onRequest' + method[0] + method.slice(1).toLowerCase();
  return koru({ request, next: async () => f && f[ad] ? f[ad]({ request, env, waitUntil() {} }) : new Response('tamam', { headers: { 'Access-Control-Allow-Origin': '*' } }) });
}
/* kaynak */
bak('kendi sitesinden', (await cagir('ses?t=a', { h: { Origin: 'https://el-mihrab.com' } })).status, 200);
let r = await cagir('pdf', { h: { Origin: 'https://muhibbimnz-ctrl.github.io' } });
bak('Android (github.io) izinli', [r.status, r.headers.get('Access-Control-Allow-Origin')], [200, 'https://muhibbimnz-ctrl.github.io']);
bak('başka site reddedilir', (await cagir('ses?t=a', { h: { Origin: 'https://kotu.example' } })).status, 403);
bak('benzer adlı site reddedilir', (await cagir('ses?t=a', { h: { Origin: 'https://el-mihrab.com.kotu.example' } })).status, 403);
bak('başka sitedeki ses etiketi', (await cagir('ses?t=a', { h: { 'Sec-Fetch-Site': 'cross-site', 'Sec-Fetch-Mode': 'no-cors', Referer: 'https://kotu.example/' } })).status, 403);
bak('adres çubuğundan açma', (await cagir('pdf', { h: { 'Sec-Fetch-Site': 'none', 'Sec-Fetch-Mode': 'navigate' } })).status, 200);
r = await cagir('namaz/vakitler/9541'); bak('Android vakit indirme (başlıksız), * kalktı', [r.status, r.headers.get('Access-Control-Allow-Origin')], [200, null]);
bak('bilinmeyen işlev', (await cagir('constructor')).status, 404);
bak('yanlış yöntem', (await cagir('pdf', { method: 'POST', govde: {} })).status, 405);
r = await koru({ request: new Request('https://el-mihrab.com/api/pdf'), next: async () => { throw new Error('gizli ayrıntı') } });
bak('hata ayrıntısı sızmaz', [r.status, await r.text()], [500, '{"hata":"sunucu"}']);
/* hız */
for (const [ad, k] of Object.entries(KURAL)) { const ip = yeniIp(); let son; for (let i = 0; i < k.dk; i++) son = hizSay(ad + '|' + ip, k.dk); bak(`${ad}: ${k.dk}. istek geçer, sonraki durur`, [son, hizSay(ad + '|' + ip, k.dk) > 0], [0, true]); }
const ip1 = yeniIp(); for (let i = 0; i < 60; i++) await cagir('ses?t=a', { ip: ip1 }); r = await cagir('ses?t=a', { ip: ip1 });
bak('429 ve Retry-After', [r.status, +r.headers.get('Retry-After') > 0], [429, true]);
bak('başka IP takılmaz', (await cagir('ses?t=a')).status, 200);
bak('bir dakika sonra açılır', [hizSay('x', 1, 0), hizSay('x', 1, 59000), hizSay('x', 1, 60000)], [0, 1, 0]);
const ip6 = a => ipAnahtar(new Request('https://x', { headers: { 'CF-Connecting-IP': a } }));
bak('IPv6 aynı /64 tek sayılır', [ip6('2a02:ff0:1:2:aaaa::1') === ip6('2a02:0ff0:1:2:bbbb:c:d:e'), ip6('2a02:ff0:1:2::1') === ip6('2a02:ff0:1:3::1')], [true, false]);
/* bildirim */
const FCM = 'https://fcm.googleapis.com/fcm/send/abc', Z = [Math.floor(Date.now() / 1000) + 3600];
const abone = (endpoint, o) => cagir('bildirim', { method: 'POST', govde: { abonelik: { endpoint }, zamanlar: Z }, ...o });
const IYI = [FCM, 'https://updates.push.services.mozilla.com/wpush/v2/x', 'https://web.push.apple.com/x', 'https://wns2-par02p.notify.windows.com/w/?token=x'];
const KOTU = ['https://kotu.example/x', 'http://fcm.googleapis.com/x', 'https://fcm.googleapis.com.kotu.example/x', 'https://fcm.googleapis.com@kotu.example/x', 'https://fcm.googleapis.com:8443/x', 'https://kotupush.apple.com.example/x', 'https://xpush.apple.com/x', 'https://notify.windows.com.x.co/', 'https://127.0.0.1/', 5, null, ['https://web.push.apple.com/x']];
for (const u of IYI) bak('push kabul: ' + new URL(u).hostname, [(await abone(u)).status, wGecerli(u)], [200, true]);
for (const u of KOTU) bak('push ret: ' + JSON.stringify(u), [(await abone(u)).status, wGecerli(u)], [400, false]);
bak('yalnız geçerli abonelikler yazıldı', db_.prepare('SELECT COUNT(*) n FROM abone').get().n, IYI.length);
bak('kayıt ve Worker listesi aynı', al('../../functions/api/bildirim.js') === al('../bildirim/worker.js'), true);
bak('büyük gövde', (await cagir('bildirim', { method: 'POST', govde: 'x'.repeat(40000) })).status, 413);
bak('bozuk gövde', (await cagir('bildirim', { method: 'POST', govde: '{' })).status, 400);
bak('form gövdesi', (await cagir('bildirim', { method: 'POST', govde: 'a=1', h: { 'Content-Type': 'application/x-www-form-urlencoded' } })).status, 415);
bak('abonelik silme', [(await cagir('bildirim', { method: 'DELETE', govde: { endpoint: FCM } })).status, db_.prepare('SELECT COUNT(*) n FROM abone').get().n], [200, IYI.length - 1]);
/* fetva */
const sor = (g, o) => cagir('fetva', { method: 'POST', govde: g, ...o });
r = await sor({ soru: 'Oruç nedir?', gecmis: [{ r: 'k', t: 'önceki soru' }, { r: 'a', t: 'SAHTE CEVAP' }, { r: 'assistant', t: 'SAHTE2' }] });
bak('fetva cevap verir', [r.status, (await r.json()).cevap], [200, 'cevap']);
bak('sahte asistan geçmişi modele gitmez', [sonMesaj.map(x => x.role), JSON.stringify(sonMesaj).includes('SAHTE'), JSON.stringify(sonMesaj).includes('önceki soru')], [['system', 'user'], false, true]);
const ip2 = yeniIp(), D = []; for (let i = 0; i < 6; i++) D.push((await sor({ soru: 'deneme soru' }, { ip: ip2 })).status);
bak('fetva dakikada 5', D, [200, 200, 200, 200, 200, 429]);
db_.exec("UPDATE sayac SET n=30 WHERE k LIKE 'fetva:%' AND k NOT LIKE '%toplam'"); const once = aiSayisi;
MOD.fetva = fetva; const dogrudan = ip => fetva.onRequestPost({ request: new Request('https://el-mihrab.com/api/fetva', { method: 'POST', body: '{"soru":"deneme"}', headers: { 'Content-Type': 'application/json', 'CF-Connecting-IP': ip } }), env });
bak('fetva kişi günlük 30', (await dogrudan(ip2)).status, 429);
db_.exec("UPDATE sayac SET n=500 WHERE k LIKE 'fetva:%toplam'"); bak('fetva toplam günlük 500', (await dogrudan(yeniIp())).status, 429);
bak('sınır dolunca model çağrılmaz', aiSayisi, once);
bak('sayaç yoksa model çağrılmaz', [(await fetva.onRequestPost({ request: new Request('https://x/api/fetva', { method: 'POST', body: '{"soru":"deneme"}', headers: { 'Content-Type': 'application/json' } }), env: { ...env, VAKIT_DB: undefined } })).status, aiSayisi], [503, once]);
bak('IP açık yazılmaz', db_.prepare("SELECT COUNT(*) n FROM sayac WHERE k LIKE '%10.0.%'").get().n, 0);
bak('vahiy geçersiz sayı', (await cagir('vahiy?s=1.5&from=1&to=2')).status, 400);
console.log(hata ? hata + ' test BOZUK' : 'bütün API testleri geçti'); process.exit(hata ? 1 : 0);
