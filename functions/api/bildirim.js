/* Namaz vakti bildirimleri — Cloudflare Pages Function (/api/bildirim)
   Uygulama kapalıyken bildirim gelebilmesi için telefonun Web Push aboneliği ve önümüzdeki günlerin bildirim zamanları
   burada saklanır. Zamanı gelince tools/bildirim/worker.js (her dakika çalışan Cloudflare Worker) telefona içeriksiz bir
   uyarı yollar; telefondaki sw.js hangi vaktin bildirimi olduğunu kendi planından bulup gösterir.
   Gerekenler (HESAP-KURULUM.md → "Namaz vakti bildirimleri"): D1 veritabanı, Pages projesinde VAKIT_DB bağlantısı.
     GET    /api/bildirim?anahtar=1     → {anahtar}  (VAPID açık anahtarı; ilk çağrıda üretilir)
     POST   /api/bildirim  {abonelik, zamanlar:[unix saniye]}
     DELETE /api/bildirim  {endpoint} */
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
function cevap(o, durum) { return new Response(JSON.stringify(o), { status: durum || 200, headers: { 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } }); }
function gecerli(ep) { try { const u = new URL(ep); return u.protocol === 'https:' && ep.length < 1200; } catch (e) { return false; } }

export async function onRequestGet({ request, env }) {
  if (!env.VAKIT_DB) return cevap({ hata: 'kurulmadi' }, 503);
  await kur(env.VAKIT_DB);
  if (new URL(request.url).searchParams.get('anahtar')) return cevap({ anahtar: (await vapid(env.VAKIT_DB)).acik });
  return cevap({ durum: 'hazir' });
}

export async function onRequestPost({ request, env }) {
  if (!env.VAKIT_DB) return cevap({ hata: 'kurulmadi' }, 503);
  const db = env.VAKIT_DB; await kur(db);
  let g; try { g = await request.json(); } catch (e) { return cevap({ hata: 'istek' }, 400); }
  const ab = g && g.abonelik, ep = ab && ab.endpoint;
  if (!ep || !gecerli(ep)) return cevap({ hata: 'abonelik' }, 400);
  const simdi = Math.floor(Date.now() / 60000), ust = simdi + 31 * 1440;
  const dk = [...new Set((Array.isArray(g.zamanlar) ? g.zamanlar : []).map(z => Math.floor(+z / 60)).filter(d => d > simdi && d < ust))].slice(0, 400);
  const is = [
    db.prepare('INSERT INTO abone (endpoint, abonelik, guncel) VALUES (?, ?, ?) ON CONFLICT(endpoint) DO UPDATE SET abonelik = excluded.abonelik, guncel = excluded.guncel').bind(ep, JSON.stringify(ab).slice(0, 2000), Date.now()),
    db.prepare('DELETE FROM plan WHERE endpoint = ?').bind(ep)
  ];
  dk.forEach(d => is.push(db.prepare('INSERT OR IGNORE INTO plan (endpoint, dakika) VALUES (?, ?)').bind(ep, d)));
  await db.batch(is);
  return cevap({ tamam: 1, sayi: dk.length });
}

export async function onRequestDelete({ request, env }) {
  if (!env.VAKIT_DB) return cevap({ hata: 'kurulmadi' }, 503);
  const db = env.VAKIT_DB; await kur(db);
  let g; try { g = await request.json(); } catch (e) { return cevap({ hata: 'istek' }, 400); }
  if (!g || !g.endpoint) return cevap({ hata: 'endpoint' }, 400);
  await db.batch([db.prepare('DELETE FROM plan WHERE endpoint = ?').bind(g.endpoint), db.prepare('DELETE FROM abone WHERE endpoint = ?').bind(g.endpoint)]);
  return cevap({ tamam: 1 });
}
