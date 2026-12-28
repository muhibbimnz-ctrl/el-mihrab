/* el-Mihrâb · Ders halkası (D1: VAKIT_DB, tablolar halka, halka_uye, halka_engel).
   Birkaç kişi aynı kitabı aynı günde bitirecek planla okur; halkayı yalnız üyeleri görür. Girmek için kod gerekir.
   Okunan bölüm sayısını telefon bildirir: halka güvene dayanır, puan ve sıralama yoktur.
   POST {jeton, islem, …}
     listem {okunan:{KOD:n}}            kendi ilerlemesini yazar, halkalarını üyeleriyle döndürür
     bak {kod}                          katılmadan önce: ad, kitap, üye sayısı
     kur {ad, rumuz, kitap, bolum, gun, bas} · katil {kod, rumuz} · ayril {kod} · cikar {kod, mid} · sil {kod} · hepsi (hesap silinirken)
   Üyeler birbirinin yalnız takma adını ve ilerlemesini görür; uid ve e-posta hiç dönmez, e-posta kaydedilmez. */
import { json, govde, gunlukSay, ipAnahtar } from '../_ortak/guvenlik.js';
import { kimlik, adUygun } from './yarisma.js';
export const UYE_SINIR = 30, HALKA_SINIR = 10;
const HARF = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789', KOD = /^[A-HJKMNP-Z2-9]{8}$/, YENI_IP = 20, tam = (n, a, b) => Number.isSafeInteger(n) && n >= a && n <= b;
/* 31 harf: 248'den büyük bayt atılır ki bütün harfler eşit çıksın */
function kodUret() { let s = ''; while (s.length < 8) for (const b of crypto.getRandomValues(new Uint8Array(16))) if (b < 248 && s.length < 8) s += HARF[b % 31]; return s; }

let hazir = false;
async function kur(db) {
  if (hazir) return;
  await db.batch([
    db.prepare('CREATE TABLE IF NOT EXISTS halka (kod TEXT PRIMARY KEY, ad TEXT NOT NULL, kitap TEXT NOT NULL, bolum INTEGER NOT NULL, bas TEXT NOT NULL, gun INTEGER NOT NULL, kuran TEXT NOT NULL, zaman INTEGER NOT NULL)'),
    db.prepare('CREATE TABLE IF NOT EXISTS halka_uye (kod TEXT NOT NULL, uid TEXT NOT NULL, mid TEXT NOT NULL, ad TEXT NOT NULL, okunan INTEGER NOT NULL DEFAULT 0, son INTEGER NOT NULL DEFAULT 0, zaman INTEGER NOT NULL, PRIMARY KEY (kod, uid))'),
    db.prepare('CREATE INDEX IF NOT EXISTS halka_uye_uid ON halka_uye (uid)'),
    db.prepare('CREATE TABLE IF NOT EXISTS halka_engel (kod TEXT NOT NULL, uid TEXT NOT NULL, PRIMARY KEY (kod, uid))')]);
  hazir = true;
}
const silHepsi = (db, kod) => db.batch(['halka', 'halka_uye', 'halka_engel'].map(t => db.prepare(`DELETE FROM ${t} WHERE kod = ?`).bind(kod)));
/* Kuran ayrılırsa halka en eski üyeye geçer; kimse kalmadıysa silinir */
async function ayril(db, kod, uid) {
  await db.prepare('DELETE FROM halka_uye WHERE kod = ? AND uid = ?').bind(kod, uid).run();
  const y = await db.prepare('SELECT uid FROM halka_uye WHERE kod = ? ORDER BY zaman, mid LIMIT 1').bind(kod).first();
  if (!y) return silHepsi(db, kod);
  await db.prepare('UPDATE halka SET kuran = ? WHERE kod = ? AND kuran = ?').bind(y.uid, kod, uid).run();
}
async function listem(db, uid) {
  const H = (await db.prepare('SELECT h.kod, h.ad, h.kitap, h.bolum, h.bas, h.gun, h.kuran FROM halka h JOIN halka_uye u ON u.kod = h.kod WHERE u.uid = ? ORDER BY u.zaman').bind(uid).all()).results;
  const U = (await db.prepare('SELECT kod, uid, mid, ad, okunan, son FROM halka_uye WHERE kod IN (SELECT kod FROM halka_uye WHERE uid = ?) ORDER BY zaman, mid').bind(uid).all()).results;
  return H.map(h => ({ kod: h.kod, ad: h.ad, kitap: h.kitap, bolum: h.bolum, bas: h.bas, gun: h.gun, kuran: h.kuran === uid,
    uye: U.filter(u => u.kod === h.kod).map(u => ({ mid: u.mid, ad: u.ad, okunan: u.okunan, son: u.son, ben: u.uid === uid, kuran: u.uid === h.kuran })) }));
}

export async function onRequestPost({ request, env }) {
  const db = env.VAKIT_DB; if (!db) return json({ hata: 'kurulmadi' }, 503);
  const g = await govde(request, 8192); if (g.cevap) return g.cevap;
  const v = g.veri, k = await kimlik(v.jeton); if (!k) return json({ hata: 'giris' }, 401);
  await kur(db);
  const uid = k.uid, simdi = Date.now(), don = async ek => json({ halka: await listem(db, uid), ...ek });
  if (v.islem === 'hepsi') {
    for (const x of (await db.prepare('SELECT kod FROM halka_uye WHERE uid = ?').bind(uid).all()).results) await ayril(db, x.kod, uid);
    await db.prepare('DELETE FROM halka_engel WHERE uid = ?').bind(uid).run();
    return json({ tamam: true });
  }
  if (v.islem === 'listem') {
    const o = v.okunan && typeof v.okunan === 'object' && !Array.isArray(v.okunan) ? Object.entries(v.okunan).slice(0, HALKA_SINIR) : [];
    for (const [kod, n] of o) if (KOD.test(kod) && tam(n, 0, 5000))
      await db.prepare('UPDATE halka_uye SET okunan = MIN(?, (SELECT bolum FROM halka WHERE kod = ?)), son = ? WHERE kod = ? AND uid = ? AND okunan <> MIN(?, (SELECT bolum FROM halka WHERE kod = ?))').bind(n, kod, simdi, kod, uid, n, kod).run();
    return don();
  }
  if (v.islem === 'kur') {
    if (!adUygun(v.ad, 40)) return json({ hata: 'halka-ad' }, 400);
    if (!adUygun(v.rumuz)) return json({ hata: 'ad' }, 400);
    if (typeof v.kitap !== 'string' || !/^[a-z0-9]{2,24}$/.test(v.kitap) || !tam(v.bolum, 1, 5000) || !tam(v.gun, 1, 1500)
      || typeof v.bas !== 'string' || !/^\d{4}-\d\d-\d\d$/.test(v.bas) || !(Math.abs(Date.parse(v.bas) - simdi) < 1728e5)) return json({ hata: 'istek' }, 400);
    if ((await db.prepare('SELECT COUNT(*) AS n FROM halka_uye WHERE uid = ?').bind(uid).first()).n >= HALKA_SINIR) return json({ hata: 'cok-halka' }, 409);
    if (await gunlukSay(db, 'halka', ipAnahtar(request), YENI_IP)) return json({ hata: 'cok-istek' }, 429);
    const kod = kodUret();
    await db.batch([db.prepare('INSERT INTO halka (kod, ad, kitap, bolum, bas, gun, kuran, zaman) VALUES (?, ?, ?, ?, ?, ?, ?, ?)').bind(kod, v.ad, v.kitap, v.bolum, v.bas, v.gun, uid, simdi),
      db.prepare('INSERT INTO halka_uye (kod, uid, mid, ad, zaman) VALUES (?, ?, ?, ?, ?)').bind(kod, uid, crypto.randomUUID(), v.rumuz, simdi)]);
    return don({ kod });
  }
  if (typeof v.kod !== 'string' || !KOD.test(v.kod)) return json({ hata: 'yok' }, 404);
  const h = await db.prepare('SELECT * FROM halka WHERE kod = ?').bind(v.kod).first(); if (!h) return json({ hata: 'yok' }, 404);
  if (v.islem === 'bak') return json({ ad: h.ad, kitap: h.kitap, bolum: h.bolum, bas: h.bas, gun: h.gun, n: (await db.prepare('SELECT COUNT(*) AS n FROM halka_uye WHERE kod = ?').bind(v.kod).first()).n });
  if (v.islem === 'katil') {
    if (!adUygun(v.rumuz)) return json({ hata: 'ad' }, 400);
    if (await db.prepare('SELECT 1 AS x FROM halka_engel WHERE kod = ? AND uid = ?').bind(v.kod, uid).first()) return json({ hata: 'engel' }, 403);
    if (await db.prepare('SELECT 1 AS x FROM halka_uye WHERE kod = ? AND uid = ?').bind(v.kod, uid).first()) return don({ kod: v.kod });
    if ((await db.prepare('SELECT COUNT(*) AS n FROM halka_uye WHERE uid = ?').bind(uid).first()).n >= HALKA_SINIR) return json({ hata: 'cok-halka' }, 409);
    /* sayı koşulu yazarken de bakılır: aynı anda gelenler sınırı aşamaz */
    const r = await db.prepare('INSERT INTO halka_uye (kod, uid, mid, ad, zaman) SELECT ?, ?, ?, ?, ? WHERE (SELECT COUNT(*) FROM halka_uye WHERE kod = ?) < ? ON CONFLICT DO NOTHING RETURNING mid').bind(v.kod, uid, crypto.randomUUID(), v.rumuz, simdi, v.kod, UYE_SINIR).first();
    return r ? don({ kod: v.kod }) : json({ hata: 'dolu' }, 409);
  }
  if (v.islem === 'ayril') { await ayril(db, v.kod, uid); return don(); }
  if (v.islem !== 'cikar' && v.islem !== 'sil') return json({ hata: 'istek' }, 400);
  if (h.kuran !== uid) return json({ hata: 'yetki' }, 403);
  if (v.islem === 'sil') { await silHepsi(db, v.kod); return don(); }
  const x = await db.prepare('SELECT uid FROM halka_uye WHERE kod = ? AND mid = ?').bind(v.kod, String(v.mid)).first();
  if (!x || x.uid === uid) return json({ hata: 'yok' }, 404);
  await db.batch([db.prepare('INSERT OR IGNORE INTO halka_engel (kod, uid) VALUES (?, ?)').bind(v.kod, x.uid), db.prepare('DELETE FROM halka_uye WHERE kod = ? AND uid = ?').bind(v.kod, x.uid)]);
  return don();
}
