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
const BAS = { 'access-control-allow-origin': '*', 'access-control-expose-headers': 'content-length, content-range, accept-ranges, x-kaynak, x-hata' };
const hata = (d, m) => new Response(JSON.stringify({ hata: m }), { status: d, headers: { ...BAS, 'content-type': 'application/json', 'cache-control': 'no-store' } });

export async function onRequestOptions() {
  return new Response(null, { headers: { ...BAS, 'access-control-allow-methods': 'GET, OPTIONS', 'access-control-allow-headers': 'range', 'access-control-max-age': '86400' } });
}

const SUNUCU = new Map();
const saklaH = (l) => { const h = { 'content-type': 'application/pdf', 'cache-control': 'public, max-age=2592000' }; if (l) h['content-length'] = l; return h; };
async function adres(ia, yol) {
  let s = SUNUCU.get(ia);
  if (!s || Date.now() - s.z > 864e5) {
    try { const m = await (await fetch('https://archive.org/metadata/' + ia, { cf: { cacheTtl: 86400, cacheEverything: true } })).json();
      if (m && m.d1 && m.dir) { s = { u: 'https://' + m.d1 + m.dir + '/', z: Date.now() }; SUNUCU.set(ia, s); } } catch (e) {}
  }
  return s ? s.u + yol : 'https://archive.org/download/' + ia + '/' + yol;
}

export async function onRequestGet({ request, env, waitUntil }) {
  const ctx = { waitUntil };
  const u = new URL(request.url), ia = u.searchParams.get('ia') || '', f = u.searchParams.get('f') || '';
  if (!/^[A-Za-z0-9._-]{1,150}$/.test(ia) || !f || f.length > 400 || f.includes('..') || !/\.pdf$/i.test(f)) return hata(400, 'parametre');
  let izin;
  try { izin = await izinler(env, request.url); } catch (e) { return hata(503, 'liste'); }
  const s = izin.get(ia);
  if (!s || !s.has(f)) return hata(403, 'kayitli-degil');
  /* Hız: archive.org/download yönlendirmesi atlanır, dosya doğrudan saklandığı sunucudan alınır (adres 1 gün hatırlanır).
     İlk açılışta dosyanın tamamı arkada Cloudflare önbelleğine alınır; sonraki her açılış ve her sayfa parçası önbellekten gelir. */
  const yol = f.split('/').map(encodeURIComponent).join('/');
  const anahtar = new Request('https://el-mihrab.com/__pdf/' + ia + '/' + yol);
  const onb = caches.default, rg = request.headers.get('range');
  const cevap = (r, nr) => { const h = { ...BAS, 'x-kaynak': nr || 'ia', 'content-type': 'application/pdf', 'cache-control': 'public, max-age=2592000', 'accept-ranges': 'bytes' };
    for (const k of ['content-length', 'content-range']) { const v = r.headers.get(k); if (v) h[k] = v; }
    return new Response(r.body, { status: r.status === 206 ? 206 : 200, headers: h }); };
  try {
    const var_ = await onb.match(rg ? new Request(anahtar.url, { headers: { range: rg } }) : anahtar);
    if (var_) return cevap(var_, 'onbellek');
    const kaynak = await adres(ia, yol);
    const hd = { 'user-agent': 'el-Mihrab/1.0 (+https://el-mihrab.com)' };
    if (rg) hd.range = rg;
    const r = await fetch(kaynak, { redirect: 'follow', headers: hd });
    if (!r.ok) return hata(502, 'kaynak ' + r.status);
    if (rg && ctx && ctx.waitUntil) ctx.waitUntil(fetch(kaynak, { redirect: 'follow', headers: { 'user-agent': hd['user-agent'] } }).then(t => t.ok ? onb.put(anahtar, new Response(t.body, { headers: saklaH(t.headers.get('content-length')) })) : null).catch(() => {}));
    else if (!rg && ctx && ctx.waitUntil) { const [a, b] = r.body.tee(); ctx.waitUntil(onb.put(anahtar, new Response(b, { headers: saklaH(r.headers.get('content-length')) })).catch(() => {})); return cevap(new Response(a, { status: 200, headers: r.headers })); }
    return cevap(r);
  } catch (e) { return hata(502, 'baglanti'); }
}
