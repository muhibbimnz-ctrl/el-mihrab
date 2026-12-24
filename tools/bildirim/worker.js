/* el-Mihrâb namaz vakti bildirim gönderici — Cloudflare Worker (her dakika çalışır)
   Pages projesiyle aynı D1 veritabanını (VAKIT_DB) kullanır. O dakikaya planlanmış her telefona içeriksiz bir Web Push
   uyarısı gönderir; telefondaki sw.js bildirimin metnini kendi planından bulur. Kurulum: HESAP-KURULUM.md → "Namaz vakti bildirimleri".
   Cron tetikleyici: "* * * * *"   Bağlantı: D1 → VAKIT_DB
   Kurulum: Cloudflare Workers Builds bu klasörü (kök /tools/bildirim, main dalı) her gönderimde kendisi yayımlar. */
function b64u(buf) { let s = ''; new Uint8Array(buf).forEach(b => s += String.fromCharCode(b)); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); }
const enc = new TextEncoder();
let anahtar = null;
async function vapid(db) {
  if (anahtar) return anahtar;
  const r = await db.prepare("SELECT v FROM ayar WHERE k='vapid'").first();
  if (!r) return null;
  const v = JSON.parse(r.v);
  anahtar = { acik: v.acik, imza: await crypto.subtle.importKey('jwk', v.gizli, { name: 'ECDSA', namedCurve: 'P-256' }, false, ['sign']) };
  return anahtar;
}
const jwtOnbellek = new Map();
async function jwt(aud, k) {
  const o = jwtOnbellek.get(aud); if (o && o.exp > Date.now() / 1000 + 600) return o.t;
  const exp = Math.floor(Date.now() / 1000) + 12 * 3600;
  const govde = b64u(enc.encode(JSON.stringify({ typ: 'JWT', alg: 'ES256' }))) + '.' + b64u(enc.encode(JSON.stringify({ aud, exp, sub: 'https://el-mihrab.com' })));
  const imza = await crypto.subtle.sign({ name: 'ECDSA', hash: 'SHA-256' }, k.imza, enc.encode(govde));
  const t = govde + '.' + b64u(imza); jwtOnbellek.set(aud, { t, exp }); return t;
}
/* Yalnız tarayıcıların gerçek bildirim sunucuları (Chrome/Android, Firefox, Safari, Windows). Aynı liste functions/api/bildirim.js ve
   tools/bildirim/worker.js içinde durur (Worker ayrı yayımlanır); tools/guvenlik/api-test.mjs ikisinin aynı olduğunu denetler. */
function gecerli(ep) {
  try {
    const u = new URL(ep), h = u.hostname;
    return typeof ep === 'string' && ep.length < 1200 && u.protocol === 'https:' && !u.port && !u.username && !u.password &&
      (h === 'fcm.googleapis.com' || h === 'android.googleapis.com' || /^([a-z0-9-]+\.)*push\.services\.mozilla\.com$/.test(h) || /^([a-z0-9-]+\.)*push\.apple\.com$/.test(h) || /^([a-z0-9-]+\.)+notify\.windows\.com$/.test(h));
  } catch (e) { return false; }
}
async function gonder(ep, k) {
  const t = await jwt(new URL(ep).origin, k);
  const r = await fetch(ep, { method: 'POST', redirect: 'manual', signal: AbortSignal.timeout(10000), headers: { 'Authorization': `vapid t=${t}, k=${k.acik}`, 'TTL': '600', 'Urgency': 'high', 'Content-Length': '0' } });
  return r.status;
}
async function calis(env) {
  const db = env.VAKIT_DB; if (!db) return;
  const k = await vapid(db); if (!k) return;
  const dk = Math.floor(Date.now() / 60000);
  const { results } = await db.prepare('SELECT DISTINCT endpoint FROM plan WHERE dakika <= ? AND dakika >= ?').bind(dk, dk - 3).all();
  const olu = [];
  await Promise.all((results || []).map(async x => {
    if (!gecerli(x.endpoint)) { console.warn('geçersiz abonelik adresi, gönderilmedi'); return; }
    try { const s = await gonder(x.endpoint, k); if (s === 404 || s === 410) olu.push(x.endpoint); } catch (e) { }
  }));
  const is = [db.prepare('DELETE FROM plan WHERE dakika <= ?').bind(dk)];
  olu.forEach(ep => { is.push(db.prepare('DELETE FROM plan WHERE endpoint = ?').bind(ep)); is.push(db.prepare('DELETE FROM abone WHERE endpoint = ?').bind(ep)); });
  /* 40 günden uzun süredir güncellenmeyen abonelikler silinir */
  is.push(db.prepare('DELETE FROM abone WHERE guncel < ?').bind(Date.now() - 40 * 864e5));
  await db.batch(is);
  /* /api hız sayaçları: iki günden eskiler saatte bir silinir (tablo ilk istekte kurulur, henüz yoksa geç) */
  if (dk % 60 === 0) try { await db.prepare('DELETE FROM sayac WHERE gun < ?').bind(Math.floor((Date.now() + 108e5) / 864e5) - 1).run(); } catch (e) { }
}
export default {
  async scheduled(olay, env, ctx) { ctx.waitUntil(calis(env)); },
  async fetch() { return new Response('el-Mihrâb bildirim gönderici çalışıyor.', { headers: { 'Content-Type': 'text/plain; charset=utf-8' } }); }
};
