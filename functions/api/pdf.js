/* İhtisas kitap PDF aracı — Cloudflare Pages Function (GET /api/pdf?ia=<archive.org kimliği>&f=<dosya adı>).
   archive.org PDF'leri tarayıcıdan doğrudan okunamaz (CORS izni yok); uygulamanın kendi PDF okuyucusu kitabı
   buradan alır. Yalnız data/ihtisas/kitap-pdf.json'da kayıtlı kitapların kayıtlı dosyaları verilir (açık vekil değildir).
   Dosya Cloudflare önbelleğinde 30 gün tutulur; aynı kitap ikinci kez archive.org'a gitmez. */
let IZIN = null, IZIN_Z = 0;
async function izinler(env, url) {
  if (IZIN && Date.now() - IZIN_Z < 3600e3) return IZIN;
  const r = await (env.ASSETS ? env.ASSETS.fetch(new URL('/data/ihtisas/kitap-pdf.json', url)) : fetch(new URL('/data/ihtisas/kitap-pdf.json', url)));
  const j = await r.json(), m = new Map();
  for (const v of Object.values(j.k || {})) if (v.k === 'ia') v.c.forEach(c => { const id = c[3] || v.ia, s = m.get(id) || new Set(); s.add(c[1]); m.set(id, s); });
  IZIN = m; IZIN_Z = Date.now(); return m;
}
const BAS = { 'access-control-allow-origin': '*', 'access-control-expose-headers': 'content-length' };
const hata = (d, m) => new Response(JSON.stringify({ hata: m }), { status: d, headers: { ...BAS, 'content-type': 'application/json', 'cache-control': 'no-store' } });

export async function onRequestOptions() {
  return new Response(null, { headers: { ...BAS, 'access-control-allow-methods': 'GET, OPTIONS', 'access-control-max-age': '86400' } });
}

export async function onRequestGet({ request, env }) {
  const u = new URL(request.url), ia = u.searchParams.get('ia') || '', f = u.searchParams.get('f') || '';
  if (!/^[A-Za-z0-9._-]{1,150}$/.test(ia) || !f || f.length > 400 || f.includes('..') || !/\.pdf$/i.test(f)) return hata(400, 'parametre');
  let izin;
  try { izin = await izinler(env, request.url); } catch (e) { return hata(503, 'liste'); }
  const s = izin.get(ia);
  if (!s || !s.has(f)) return hata(403, 'kayitli-degil');
  const kaynak = 'https://archive.org/download/' + ia + '/' + f.split('/').map(encodeURIComponent).join('/');
  try {
    const r = await fetch(kaynak, { redirect: 'follow', headers: { 'user-agent': 'el-Mihrab/1.0 (+https://el-mihrab.com)' }, cf: { cacheTtl: 2592000, cacheEverything: true } });
    if (!r.ok) return hata(502, 'kaynak ' + r.status);
    const h = { ...BAS, 'content-type': 'application/pdf', 'cache-control': 'public, max-age=2592000' };
    const l = r.headers.get('content-length'); if (l) h['content-length'] = l;
    return new Response(r.body, { headers: h });
  } catch (e) { return hata(502, 'baglanti'); }
}
