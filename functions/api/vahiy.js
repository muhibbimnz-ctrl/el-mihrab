/* Vahiy kelime verisi aracı — Cloudflare Pages Function (GET /api/vahiy?s=2&from=30&to=40 veya ?sayfa=187).
   safvet.html kelime kartı (Anlam · Sarf · İ‘râb) önce web.wahy.net’e doğrudan bağlanır; tarayıcı izin vermezse buraya gelir.
   Cevap: {"<kelime no>": [kıraat, i‘râb, anlam, sarf]} — Vahiy’in cevabı aynen; 7 gün önbellekte tutulur. */
export async function onRequestGet({ request }) {
  const u = new URL(request.url), s = +u.searchParams.get('s'), f = +u.searchParams.get('from'), t = +u.searchParams.get('to'), p = +u.searchParams.get('sayfa');
  const h = { 'content-type': 'application/json; charset=utf-8', 'access-control-allow-origin': '*', 'cache-control': 'public, max-age=604800' };
  if (p) {
    if (!(p >= 1 && p <= 604)) return new Response('{"hata":"parametre"}', { status: 400, headers: h });
    try { const r = await fetch(`https://web.wahy.net/api/mushaf/hafs1441/${p}`, { headers: { accept: 'application/json' }, cf: { cacheTtl: 604800, cacheEverything: true } });
      return r.ok ? new Response(await r.text(), { headers: h }) : new Response(`{"hata":"kaynak ${r.status}"}`, { status: 502, headers: h }) }
    catch (e) { return new Response('{"hata":"baglanti"}', { status: 502, headers: h }) }
  }
  if (!(s >= 1 && s <= 114 && f >= 1 && t >= f && t - f <= 2000 && t <= 77429)) return new Response('{"hata":"parametre"}', { status: 400, headers: h });
  try {
    const r = await fetch(`https://web.wahy.net/api/words/${s}?from=${f}&to=${t}`, { headers: { accept: 'application/json', 'user-agent': 'el-Mihrab/1.0' }, cf: { cacheTtl: 604800, cacheEverything: true } });
    if (!r.ok) return new Response(`{"hata":"kaynak ${r.status}"}`, { status: 502, headers: h });
    return new Response(await r.text(), { headers: h });
  } catch (e) { return new Response('{"hata":"baglanti"}', { status: 502, headers: h }) }
}
