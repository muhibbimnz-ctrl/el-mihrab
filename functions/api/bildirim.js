/* Namaz vakti bildirimleri — Cloudflare Pages Function (/api/bildirim)
   Uygulama kapalıyken bildirim gelebilmesi için telefonun Web Push aboneliği ve önümüzdeki günlerin bildirim zamanları
   burada saklanır. Zamanı gelince tools/bildirim/worker.js (her dakika çalışan Cloudflare Worker) telefona içeriksiz bir
   uyarı yollar; telefondaki sw.js hangi vaktin bildirimi olduğunu kendi planından bulup gösterir.
   Gerekenler (HESAP-KURULUM.md → "Namaz vakti bildirimleri"): D1 veritabanı, Pages projesinde VAKIT_DB bağlantısı.
     GET    /api/bildirim?anahtar=1     → {anahtar}  (VAPID açık anahtarı; ilk çağrıda üretilir)
     POST   /api/bildirim  {abonelik, zamanlar:[unix saniye]}
     DELETE /api/bildirim  {endpoint, auth}
   Bildirimler girişsiz de çalışır; bu yüzden aboneliğin sahibi Google hesabıyla değil, aboneliğin gizli anahtarıyla (keys.auth) tanınır.
   Bu anahtarı yalnız o telefon bilir: adresi öğrenen biri aboneliği silemez, planını da değiştiremez. */
import { json as cevap, govde, gunlukSay, cokIstek, ipAnahtar } from '../_ortak/guvenlik.js';
const GOVDE = 32768, GUNLUK = 200; /* IP başına günde en çok 200 kayıt: her kayıt D1'e yüzlerce satır yazar. Mobil operatörde çok kişi aynı IP'yi paylaşır. */
let hazir = false;
async function kur(db) {
  if (hazir) return;
  await db.batch([
    db.prepare('CREATE TABLE IF NOT EXISTS ayar (k TEXT PRIMARY KEY, v TEXT)'),
    db.prepare('CREATE TABLE IF NOT EXISTS abone (endpoint TEXT PRIMARY KEY, abonelik TEXT, guncel INTEGER)'),
    db.prepare('CREATE TABLE IF NOT EXISTS plan (endpoint TEXT, dakika INTEGER, PRIMARY KEY (endpoint, dakika))'),
    db.prepare('CREATE INDEX IF NOT EXISTS plan_dakika ON plan (dakika)')
  ]);
  hazir = true;
}
function b64u(buf) { let s = ''; new Uint8Array(buf).forEach(b => s += String.fromCharCode(b)); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
export async function vapid(db) {
  const r = await db.prepare("SELECT v FROM ayar WHERE k='vapid'").first();
  if (r) return JSON.parse(r.v);
  const kp = await crypto.subtle.generateKey({ name: 'ECDSA', namedCurve: 'P-256' }, true, ['sign', 'verify']);
  const v = { acik: b64u(await crypto.subtle.exportKey('raw', kp.publicKey)), gizli: await crypto.subtle.exportKey('jwk', kp.privateKey) };
  await db.prepare("INSERT OR IGNORE INTO ayar (k, v) VALUES ('vapid', ?)").bind(JSON.stringify(v)).run();
  const r2 = await db.prepare("SELECT v FROM ayar WHERE k='vapid'").first();
  return JSON.parse(r2.v);
}
/* Yalnız tarayıcıların gerçek bildirim sunucuları (Chrome/Android, Firefox, Safari, Windows). Aynı liste functions/api/bildirim.js ve
   tools/bildirim/worker.js içinde durur (Worker ayrı yayımlanır); tools/guvenlik/api-test.mjs ikisinin aynı olduğunu denetler. */
export function gecerli(ep) {
  try {
    const u = new URL(ep), h = u.hostname;
    return typeof ep === 'string' && ep.length < 1200 && u.protocol === 'https:' && !u.port && !u.username && !u.password &&
      (h === 'fcm.googleapis.com' || h === 'android.googleapis.com' || /^([a-z0-9-]+\.)*push\.services\.mozilla\.com$/.test(h) || /^([a-z0-9-]+\.)*push\.apple\.com$/.test(h) || /^([a-z0-9-]+\.)+notify\.windows\.com$/.test(h));
  } catch (e) { return false; }
}

/* Tarayıcının ürettiği gerçek anahtarlar: p256dh 65 baytlık P-256 noktası (0x04 ile başlar), auth 16 bayt */
function anahtarlar(k) {
  const al = (s, n) => { if (typeof s !== 'string' || !/^[A-Za-z0-9_-]+={0,2}$/.test(s) || s.length > 100) return null;
    s = s.replace(/=+$/, ''); try { const b = atob(s.replace(/-/g, '+').replace(/_/g, '/')); return b.length === n ? [s, b] : null; } catch (e) { return null; } };
  const p = al(k && k.p256dh, 65), a = al(k && k.auth, 16);
  return p && a && p[1].charCodeAt(0) === 4 ? { p256dh: p[0], auth: a[0] } : null;
}
/* Kayıtlı aboneliğin gizli anahtarı: kayıt yoksa undefined, eski kayıtta anahtar yoksa null */
async function kayitliAuth(db, ep) {
  const r = await db.prepare('SELECT abonelik FROM abone WHERE endpoint = ?').bind(ep).first();
  if (!r) return undefined;
  try { const a = JSON.parse(r.abonelik).keys.auth; return typeof a === 'string' ? a.replace(/=+$/, '') : null; } catch (e) { return null; }
}

export async function onRequestGet({ request, env }) {
  if (!env.VAKIT_DB) return cevap({ hata: 'kurulmadi' }, 503);
  await kur(env.VAKIT_DB);
  if (new URL(request.url).searchParams.get('anahtar')) return cevap({ anahtar: (await vapid(env.VAKIT_DB)).acik });
  return cevap({ durum: 'hazir' });
}

export async function onRequestPost({ request, env }) {
  if (!env.VAKIT_DB) return cevap({ hata: 'kurulmadi' }, 503);
  const { veri: g, cevap: olmaz } = await govde(request, GOVDE); if (olmaz) return olmaz;
  const ab = g.abonelik, ep = ab && ab.endpoint;
  if (!ep || !gecerli(ep)) return cevap({ hata: 'abonelik' }, 400);
  const keys = anahtarlar(ab.keys); if (!keys) return cevap({ hata: 'anahtar' }, 400);
  if (!Array.isArray(g.zamanlar) || g.zamanlar.length > 1000 || !g.zamanlar.every(z => Number.isFinite(z))) return cevap({ hata: 'zamanlar' }, 400);
  const db = env.VAKIT_DB; await kur(db);
  const bekle = await gunlukSay(db, 'bildirim', ipAnahtar(request), GUNLUK); if (bekle) return cokIstek(bekle);
  const eski = await kayitliAuth(db, ep); if (eski && eski !== keys.auth) return cevap({ hata: 'sahip' }, 403);
  const simdi = Math.floor(Date.now() / 60000), ust = simdi + 15 * 1440; /* telefon en çok 14 günlük plan yollar */
  const dk = [...new Set(g.zamanlar.map(z => Math.floor(z / 60)).filter(d => d > simdi && d < ust))].slice(0, 400);
  const is = [
    db.prepare('INSERT INTO abone (endpoint, abonelik, guncel) VALUES (?, ?, ?) ON CONFLICT(endpoint) DO UPDATE SET abonelik = excluded.abonelik, guncel = excluded.guncel').bind(ep, JSON.stringify({ endpoint: ep, keys }), Date.now()),
    db.prepare('DELETE FROM plan WHERE endpoint = ?').bind(ep)
  ];
  dk.forEach(d => is.push(db.prepare('INSERT OR IGNORE INTO plan (endpoint, dakika) VALUES (?, ?)').bind(ep, d)));
  await db.batch(is);
  return cevap({ tamam: 1, sayi: dk.length });
}

export async function onRequestDelete({ request, env }) {
  if (!env.VAKIT_DB) return cevap({ hata: 'kurulmadi' }, 503);
  const { veri: g, cevap: olmaz } = await govde(request, GOVDE); if (olmaz) return olmaz;
  if (typeof g.endpoint !== 'string' || !g.endpoint || g.endpoint.length > 1200) return cevap({ hata: 'endpoint' }, 400);
  const db = env.VAKIT_DB; await kur(db);
  /* Cevap her durumda aynıdır: adresin kayıtlı olup olmadığı anlaşılmaz. Anahtarı yollamayan eski sürümde telefon aboneliği
     kendisi kapatır; bildirim sunucusu 410 döndürünce Worker kaydı siler. */
  const auth = await kayitliAuth(db, g.endpoint);
  if (auth && (typeof g.auth !== 'string' || g.auth.replace(/=+$/, '') !== auth)) return cevap({ tamam: 1 });
  await db.batch([db.prepare('DELETE FROM plan WHERE endpoint = ?').bind(g.endpoint), db.prepare('DELETE FROM abone WHERE endpoint = ?').bind(g.endpoint)]);
  return cevap({ tamam: 1 });
}
