/* Bütün /api/* işlevlerinin ortak koruması. functions/api/_middleware.js her istekte koru() çağırır.
   - Kaynak: başka bir sitenin sayfasından gelen istek reddedilir. (Betikler kaynağını uydurabilir; onlara karşı asıl koruma hız sınırıdır.)
   - Hız: IP başına dakikalık sınır sunucu belleğinde tutulur. Cloudflare'in her sunucusu ayrı sayar, yani sınır yaklaşıktır;
     kota harcayan hizmetler (fetva, bildirim) ayrıca D1'de günlük sayılır (gunlukSay).
   - Hata ayrıntısı kullanıcıya gitmez, yalnız günlüğe yazılır. */
const SITELER = ['https://el-mihrab.com', 'https://www.el-mihrab.com', 'https://el-mihrab.pages.dev', 'https://muhibbimnz-ctrl.github.io'];

/* yontem: izinli yöntemler · dk: IP başına dakikada istek */
export const KURAL = {
  fetva:    { yontem: ['GET', 'POST'], dk: 5 },
  ceviri:   { yontem: ['GET', 'POST'], dk: 30 },
  bildirim: { yontem: ['GET', 'POST', 'DELETE'], dk: 10 },
  ses:      { yontem: ['GET'], dk: 60 },
  vahiy:    { yontem: ['GET'], dk: 60 },
  namaz:    { yontem: ['GET'], dk: 60 },
  hava:     { yontem: ['GET'], dk: 60 },
  sapma:    { yontem: ['GET'], dk: 60 },
  pdf:      { yontem: ['GET'], dk: 300 },
  yarisma:  { yontem: ['GET', 'POST'], dk: 40 },
  halka:    { yontem: ['POST'], dk: 30 }
};

export function json(o, durum, ek) {
  return new Response(JSON.stringify(o), { status: durum || 200, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store', ...ek } });
}
const cokIstek = sn => json({ hata: 'cok-istek', bekle: sn }, 429, { 'Retry-After': String(sn) });

export function siteIzinli(kaynak, istekKaynagi) {
  return kaynak === istekKaynagi || SITELER.includes(kaynak) || /^https:\/\/[a-z0-9-]+\.el-mihrab\.pages\.dev$/.test(kaynak);
}
function kaynakUygun(request, url) {
  const o = request.headers.get('Origin');
  if (o) return siteIzinli(o, url.origin);
  /* Origin göndermeyen istek (ses etiketi, sayfa açma): tarayıcı başka siteden geldiğini söylüyorsa sayfa açma dışında reddedilir */
  if (request.headers.get('Sec-Fetch-Site') !== 'cross-site' || request.headers.get('Sec-Fetch-Mode') === 'navigate') return true;
  try { return siteIzinli(new URL(request.headers.get('Referer')).origin, url.origin); } catch (e) { return false; }
}

/* IPv6'da bir ev/telefon koca bir /64 bloğuna sahiptir; tek adres saysak sınır kolayca aşılır */
export function ipAnahtar(request) {
  const ip = request.headers.get('CF-Connecting-IP') || 'bilinmiyor';
  if (!ip.includes(':')) return ip;
  const [bas, son] = ip.toLowerCase().split('::'), b = bas ? bas.split(':') : [], s = son ? son.split(':') : [];
  const tam = son === undefined ? b : [...b, ...Array(Math.max(0, 8 - b.length - s.length)).fill('0'), ...s];
  return tam.slice(0, 4).map(x => x.replace(/^0+(?=.)/, '')).join(':');
}

const PENCERE = 60000, SAYAC = new Map();
/* Sınır aşıldıysa kaç saniye bekleneceğini, aşılmadıysa 0 döndürür */
export function hizSay(anahtar, enCok, simdi = Date.now()) {
  let s = SAYAC.get(anahtar);
  if (!s || simdi - s.t >= PENCERE) {
    if (SAYAC.size > 5000) for (const [k, v] of SAYAC) if (simdi - v.t >= PENCERE) SAYAC.delete(k);
    if (SAYAC.size > 20000) SAYAC.clear();
    SAYAC.set(anahtar, s = { t: simdi, n: 0 });
  }
  if (s.n >= enCok) return Math.max(1, Math.ceil((s.t + PENCERE - simdi) / 1000));
  s.n++; return 0;
}

/* Günlük sayaç (D1). Gün Türkiye saatiyle döner. IP açık yazılmaz: rastgele tuzla özetlenir, Worker iki gün sonra siler.
   Sınır dolunca satır artık değişmez; saldırı D1 yazma kotasını da harcayamaz.
   Döner: 0 (geçebilir) ya da beklenecek saniye. D1 hatası çağırana fırlatılır. */
let tablo = false, TUZ = null;
async function sayacKur(db) {
  if (tablo && TUZ) return;
  await db.batch([db.prepare('CREATE TABLE IF NOT EXISTS ayar (k TEXT PRIMARY KEY, v TEXT)'),
    db.prepare('CREATE TABLE IF NOT EXISTS sayac (k TEXT PRIMARY KEY, n INTEGER, gun INTEGER)')]);
  await db.prepare("INSERT OR IGNORE INTO ayar (k, v) VALUES ('sayac-tuz', ?)").bind(crypto.randomUUID()).run();
  TUZ = (await db.prepare("SELECT v FROM ayar WHERE k='sayac-tuz'").first()).v; tablo = true;
}
export async function gunlukSay(db, tur, ip, enCok) {
  await sayacKur(db);
  const t = Date.now() + 108e5, gun = Math.floor(t / 864e5);
  let kim = 'toplam';
  if (ip) kim = [...new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(TUZ + gun + ip)))].slice(0, 12).map(x => x.toString(16).padStart(2, '0')).join('');
  const r = await db.prepare('INSERT INTO sayac (k, n, gun) VALUES (?, 1, ?) ON CONFLICT(k) DO UPDATE SET n = n + 1 WHERE n < ? RETURNING n').bind(`${tur}:${gun}:${kim}`, gun, enCok).first();
  return r ? 0 : Math.ceil(((gun + 1) * 864e5 - t) / 1000);
}
export { cokIstek };

/* JSON gövdeyi en çok `sinir` bayt okur. Olmazsa hazır hata cevabı döndürür: {veri} ya da {cevap} */
export async function govde(request, sinir) {
  if (!/^application\/json\b/i.test(request.headers.get('Content-Type') || '')) return { cevap: json({ hata: 'tur' }, 415) };
  if (+request.headers.get('Content-Length') > sinir) return { cevap: json({ hata: 'buyuk' }, 413) };
  if (!request.body) return { cevap: json({ hata: 'istek' }, 400) };
  const o = request.body.getReader(), parca = []; let top = 0;
  for (;;) {
    const { done, value } = await o.read(); if (done) break;
    top += value.length; if (top > sinir) { o.cancel().catch(() => {}); return { cevap: json({ hata: 'buyuk' }, 413) }; }
    parca.push(value);
  }
  const u = new Uint8Array(top); let i = 0; for (const p of parca) { u.set(p, i); i += p.length; }
  try { const v = JSON.parse(new TextDecoder().decode(u)); if (v && typeof v === 'object' && !Array.isArray(v)) return { veri: v }; } catch (e) {}
  return { cevap: json({ hata: 'istek' }, 400) };
}

export async function koru({ request, next }) {
  const url = new URL(request.url), ad = url.pathname.split('/')[2] || '', kural = Object.hasOwn(KURAL, ad) ? KURAL[ad] : null;
  const origin = request.headers.get('Origin');
  const bitir = r => {
    const c = new Response(r.body, r);
    c.headers.delete('Access-Control-Allow-Origin'); c.headers.append('Vary', 'Origin');
    c.headers.set('X-Content-Type-Options', 'nosniff');
    if (origin && siteIzinli(origin, url.origin)) c.headers.set('Access-Control-Allow-Origin', origin);
    return c;
  };
  if (!kural) return bitir(json({ hata: 'yok' }, 404));
  if (!kaynakUygun(request, url)) return bitir(json({ hata: 'kaynak-izinsiz' }, 403));
  if (request.method === 'OPTIONS') return bitir(new Response(null, { status: 204, headers: {
    'Access-Control-Allow-Methods': [...kural.yontem, 'OPTIONS'].join(', '), 'Access-Control-Allow-Headers': 'content-type, range', 'Access-Control-Max-Age': '86400' } }));
  if (!kural.yontem.includes(request.method)) return bitir(json({ hata: 'yontem' }, 405, { Allow: kural.yontem.join(', ') }));
  const bekle = hizSay(ad + '|' + ipAnahtar(request), kural.dk);
  if (bekle) return bitir(cokIstek(bekle));
  try { return bitir(await next()); }
  catch (e) { console.error('api', ad, e && e.stack || e); return bitir(json({ hata: 'sunucu' }, 500)); }
}
