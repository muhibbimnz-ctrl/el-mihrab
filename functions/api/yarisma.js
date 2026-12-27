/* el-Mihrâb · İlim Yarışması sıralaması (D1: VAKIT_DB, tablolar yarisma, yarisma_bildirim, yarisma_engel).
   Puanı sunucu yazar. Telefon yalnız ilerlemesinin toplamını bildirir; sunucu önceki toplamla farkı alır ve
   her alana günlük üst sınır (SINIR, GENEL) uygular. Kodla istek gönderen biri de bir günde sınırdan çok puan alamaz.
   Kullanılmayan hak en çok BIRIK gün birikir (internetsiz çalışan kaybetmesin); sınırı aşan kısım sayılmaz.
   GET  ?don=tum|ay|hafta&tur=puan|kur|…&kid=…  → {liste:[{kid,ad,puan,d}], sira, ben}
   POST {jeton, islem:'kaydet'|'ayril'|'bildir'|'sil'|'engelle', …}   jeton: Firebase kimlik jetonu
   Listede Firebase kimliği ve e-posta bulunmaz; kid rastgeledir. E-posta hiç kaydedilmez. */
import { json, govde, gunlukSay, ipAnahtar } from '../_ortak/guvenlik.js';
const PROJE = 'el-mihrab', JWK = 'https://www.googleapis.com/service_accounts/v1/jwk/securetoken@system.gserviceaccount.com';
export const SINIR = { kur: 180, kit: 150, dil: 200, med: 200, iht: 150, kad: 150, gun: 5 }, GENEL = 500, BIRIK = 3;
const KAT = ['kur', 'kit', 'dil', 'med', 'iht', 'kad'], TUM = ['puan', ...KAT], GUN = 864e5, YENI_IP = 20;
export const YASAK=['amk','orospu','yarrak','yarak','siktir','sikerim','sikik','pezevenk','kahpe','gavat','ibne','piç','pickurusu','göt','gotveren','fuck','shit','bitch','admin','yonetici','yönetici','mihrab','moderat'];

const haftaNo = t => Math.floor((t + 108e5 - 3456e5) / 6048e5);
const ayNo = t => { const d = new Date(t + 108e5); return d.getUTCFullYear() * 100 + d.getUTCMonth() + 1; };
const adAnahtar = ad => ad.toLocaleLowerCase('tr').replace(/[._\-\s]/g, '');
export function adUygun(ad, enCok = 20) {
  return typeof ad === 'string' && ad.length >= 2 && ad.length <= enCok && ad === ad.trim().replace(/\s+/g, ' ') && /^[\p{L}\p{N} ._\-]+$/u.test(ad)
    && adAnahtar(ad).length >= 2 && !YASAK.some(y => adAnahtar(ad).includes(y));
}

let hazir = false;
async function kur(db) {
  if (hazir) return;
  const s = k => TUM.map(a => `${k}${a} INTEGER NOT NULL DEFAULT 0`).join(', ');
  await db.batch([
    db.prepare(`CREATE TABLE IF NOT EXISTS yarisma (uid TEXT PRIMARY KEY, kid TEXT UNIQUE NOT NULL, ad TEXT NOT NULL, adk TEXT UNIQUE NOT NULL, guncel INTEGER NOT NULL, ham TEXT NOT NULL, kredi TEXT NOT NULL, W INTEGER NOT NULL, M INTEGER NOT NULL, ${s('t_')}, ${s('h_')}, ${s('a_')})`),
    db.prepare('CREATE TABLE IF NOT EXISTS yarisma_bildirim (kid TEXT, bildiren TEXT, ad TEXT, zaman INTEGER, PRIMARY KEY (kid, bildiren))'),
    db.prepare('CREATE TABLE IF NOT EXISTS yarisma_engel (uid TEXT PRIMARY KEY, zaman INTEGER)')]);
  hazir = true;
}

/* Firebase jetonu: imza Google'ın yayımladığı anahtarla doğrulanır */
let ANAHTAR = null, ANAHTAR_SON = 0;
async function anahtarlar(kid) {
  if (!ANAHTAR || Date.now() > ANAHTAR_SON || (!ANAHTAR[kid] && Date.now() > ANAHTAR_SON - 33e5)) {
    const r = await fetch(JWK); if (!r.ok) throw new Error('jwk ' + r.status);
    ANAHTAR = Object.fromEntries((await r.json()).keys.map(k => [k.kid, k])); ANAHTAR_SON = Date.now() + 36e5;
  }
  return Object.hasOwn(ANAHTAR, kid) ? ANAHTAR[kid] : null;
}
const coz = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
export async function kimlik(jeton) {
  if (typeof jeton !== 'string' || jeton.length > 4096) return null;
  const p = jeton.split('.'); if (p.length !== 3) return null;
  let b, y, imza; try { b = JSON.parse(new TextDecoder().decode(coz(p[0]))); y = JSON.parse(new TextDecoder().decode(coz(p[1]))); imza = coz(p[2]); } catch (e) { return null; }
  if (!b || !y || b.alg !== 'RS256' || typeof b.kid !== 'string') return null;
  const sn = Date.now() / 1000;
  if (y.aud !== PROJE || y.iss !== 'https://securetoken.google.com/' + PROJE || !(y.exp > sn) || !(y.iat < sn + 300) || typeof y.sub !== 'string' || !y.sub || y.sub.length > 128 || y.email_verified !== true) return null;
  const j = await anahtarlar(b.kid); if (!j) return null;
  const k = await crypto.subtle.importKey('jwk', { kty: j.kty, n: j.n, e: j.e, alg: 'RS256', ext: true }, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
  return await crypto.subtle.verify('RSASSA-PKCS1-v1_5', k, imza, new TextEncoder().encode(p[0] + '.' + p[1])) ? { uid: y.sub, eposta: String(y.email || '').toLowerCase() } : null;
}
/* Yönetici listesi Firestore'da durur; kişi kendi jetonuyla yalnız kendi kaydını okuyabilir */
async function yoneticiMi(k, jeton) {
  if (!k.eposta) return false;
  const r = await fetch(`https://firestore.googleapis.com/v1/projects/${PROJE}/databases/(default)/documents/yoneticiler/${encodeURIComponent(k.eposta)}`, { headers: { Authorization: 'Bearer ' + jeton } });
  return r.ok;
}

/* Yeni toplamdan verilecek puan. Eski kayıt yoksa bir günlük hakla başlanır. */
export function puanla(eski, t, simdi) {
  const ham = eski ? JSON.parse(eski.ham) : {}, kr = eski ? JSON.parse(eski.kredi) : null, gecen = eski ? Math.max(0, simdi - eski.guncel) / GUN : 0;
  const hak = (a, s) => kr ? Math.min(BIRIK * s, (kr[a] ?? s) + s * gecen) : s;
  const kredi = { puan: hak('puan', GENEL) }, ver = {}, yHam = {};
  for (const a of Object.keys(SINIR)) {
    const h = hak(a, SINIR[a]), v = Math.floor(Math.min(Math.max(0, t[a] - (ham[a] || 0)), h, kredi.puan));
    ver[a] = v; kredi[a] = h - v; kredi.puan -= v; yHam[a] = Math.max(ham[a] || 0, t[a]);
  }
  ver.puan = Object.keys(SINIR).reduce((n, a) => n + ver[a], 0);
  return { ver, kredi, ham: yHam };
}

export async function onRequestGet({ request, env }) {
  const db = env.VAKIT_DB; if (!db) return json({ hata: 'kurulmadi' }, 503);
  await kur(db);
  const q = new URL(request.url).searchParams, don = q.get('don') || 'tum', tur = q.get('tur') || 'puan', kid = q.get('kid') || '';
  if (!['tum', 'ay', 'hafta'].includes(don) || !TUM.includes(tur)) return json({ hata: 'istek' }, 400);
  const s = { tum: 't_', ay: 'a_', hafta: 'h_' }[don] + tur, kos = don === 'hafta' ? 'W = ?' : don === 'ay' ? 'M = ?' : '? = 0', no = don === 'hafta' ? haftaNo(Date.now()) : don === 'ay' ? ayNo(Date.now()) : 0;
  const L = (await db.prepare(`SELECT kid, ad, t_puan AS puan, ${s} AS d FROM yarisma WHERE ${kos} AND ${s} > 0 ORDER BY ${s} DESC, guncel, kid LIMIT 100`).bind(no).all()).results;
  let ben = null, sira = null;
  if (/^[0-9a-f-]{36}$/.test(kid)) {
    const i = L.findIndex(x => x.kid === kid);
    if (i >= 0) { sira = i + 1; ben = L[i]; }
    else {
      ben = await db.prepare(`SELECT kid, ad, t_puan AS puan, CASE WHEN ${kos} THEN ${s} ELSE 0 END AS d FROM yarisma WHERE kid = ?`).bind(no, kid).first();
      if (ben && ben.d > 0) sira = (await db.prepare(`SELECT COUNT(*) AS n FROM yarisma WHERE ${kos} AND ${s} > ?`).bind(no, ben.d).first()).n + 1;
    }
  }
  return json({ liste: L, ben, sira });
}

export async function onRequestPost({ request, env }) {
  const db = env.VAKIT_DB; if (!db) return json({ hata: 'kurulmadi' }, 503);
  const g = await govde(request, 8192); if (g.cevap) return g.cevap;
  const v = g.veri, k = await kimlik(v.jeton); if (!k) return json({ hata: 'giris' }, 401);
  await kur(db);
  if (v.islem === 'ayril') { await db.prepare('DELETE FROM yarisma WHERE uid = ?').bind(k.uid).run(); return json({ tamam: true }); }
  if (v.islem === 'bildir') {
    const x = await db.prepare('SELECT ad FROM yarisma WHERE kid = ?').bind(String(v.kid)).first(); if (!x) return json({ hata: 'yok' }, 404);
    const r = await db.prepare('INSERT INTO yarisma_bildirim (kid, bildiren, ad, zaman) VALUES (?, ?, ?, ?) ON CONFLICT DO NOTHING RETURNING kid').bind(String(v.kid), k.uid, x.ad, Date.now()).first();
    return r ? json({ tamam: true }) : json({ hata: 'zaten' }, 409);
  }
  if (v.islem === 'yonetim' || v.islem === 'sil' || v.islem === 'engelle') {
    if (!await yoneticiMi(k, v.jeton)) return json({ hata: 'yetki' }, 403);
    if (v.islem === 'yonetim') return json({ bildirim: (await db.prepare('SELECT b.kid, COUNT(*) AS n FROM yarisma_bildirim b JOIN yarisma y ON y.kid = b.kid GROUP BY b.kid').all()).results });
    if (v.islem === 'engelle') await db.prepare('INSERT OR IGNORE INTO yarisma_engel (uid, zaman) SELECT uid, ? FROM yarisma WHERE kid = ?').bind(Date.now(), String(v.kid)).run();
    await db.batch([db.prepare('DELETE FROM yarisma WHERE kid = ?').bind(String(v.kid)), db.prepare('DELETE FROM yarisma_bildirim WHERE kid = ?').bind(String(v.kid))]);
    return json({ tamam: true });
  }
  if (v.islem !== 'kaydet') return json({ hata: 'istek' }, 400);
  if (!adUygun(v.ad)) return json({ hata: 'ad' }, 400);
  const t = {}; for (const a of Object.keys(SINIR)) { const n = v.t && v.t[a]; if (!Number.isSafeInteger(n) || n < 0 || n > 1e7) return json({ hata: 'istek' }, 400); t[a] = n; }
  if (await db.prepare('SELECT 1 AS x FROM yarisma_engel WHERE uid = ?').bind(k.uid).first()) return json({ hata: 'engel' }, 403);
  const adk = adAnahtar(v.ad), simdi = Date.now(), W = haftaNo(simdi), M = ayNo(simdi);
  const o = await db.prepare('SELECT * FROM yarisma WHERE uid = ?').bind(k.uid).first();
  const p = puanla(o, t, simdi), S = [];
  for (const [on, ayni] of [['t_', true], ['h_', !!o && o.W === W], ['a_', !!o && o.M === M]]) for (const a of TUM) S.push([on + a, (o && ayni ? o[on + a] : 0) + p.ver[a]]);
  const kid = o ? o.kid : crypto.randomUUID();
  if (await db.prepare('SELECT 1 AS x FROM yarisma WHERE adk = ? AND uid <> ?').bind(adk, k.uid).first()) return json({ hata: 'ad-alinmis' }, 409);
  if (!o && await gunlukSay(db, 'yarisma', ipAnahtar(request), YENI_IP)) return json({ hata: 'cok-istek' }, 429);
  const alan = [['ad', v.ad], ['adk', adk], ['guncel', simdi], ['ham', JSON.stringify(p.ham)], ['kredi', JSON.stringify(p.kredi)], ['W', W], ['M', M], ...S];
  /* guncel koşulu: aynı anda gelen iki istek aynı hakkı iki kez kullanamaz */
  const r = o ? await db.prepare(`UPDATE yarisma SET ${alan.map(x => x[0] + ' = ?').join(', ')} WHERE uid = ? AND guncel = ? RETURNING kid`).bind(...alan.map(x => x[1]), k.uid, o.guncel).first()
    : await db.prepare(`INSERT INTO yarisma (uid, kid, ${alan.map(x => x[0]).join(', ')}) VALUES (?, ?, ${alan.map(() => '?').join(', ')}) ON CONFLICT DO NOTHING RETURNING kid`).bind(k.uid, kid, ...alan.map(x => x[1])).first();
  return r ? json({ tamam: true, kid: r.kid }) : json({ hata: 'mesgul' }, 409);
}
