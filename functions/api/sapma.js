/* Manyetik sapma (declination) — Cloudflare Pages Function (GET /api/sapma?lat=41&lng=29)
   Telefon pusulası manyetik kuzeyi gösterir; kıble açısı coğrafi kuzeye göredir. Aradaki fark (Türkiye'de ~5–6,5°)
   NOAA'nın WMM-2025 modelinden alınır ve kıble pusulasında düzeltilir. Cevap 30 gün önbellekte tutulur. */
export async function onRequestGet({ request }) {
  const u = new URL(request.url), lat = +u.searchParams.get('lat'), lng = +u.searchParams.get('lng');
  const h = { 'Content-Type': 'application/json; charset=utf-8', 'Access-Control-Allow-Origin': '*' };
  if (!isFinite(lat) || !isFinite(lng) || Math.abs(lat) > 90 || Math.abs(lng) > 180) return new Response('{"hata":"konum"}', { status: 400, headers: h });
  const d = new Date(), la = lat.toFixed(1), lo = lng.toFixed(1);
  const url = `https://www.ngdc.noaa.gov/geomag-web/calculators/calculateDeclination?lat1=${la}&lon1=${lo}&key=zNEw7&resultFormat=json&startYear=${d.getUTCFullYear()}&startMonth=${d.getUTCMonth() + 1}&startDay=1`;
  try {
    const r = await fetch(url, { cf: { cacheTtl: 2592000, cacheEverything: true } });
    if (!r.ok) throw new Error('noaa ' + r.status);
    const j = await r.json(), x = j && j.result && j.result[0];
    const s = x && +x.declination;
    if (!isFinite(s)) throw new Error('veri');
    return new Response(JSON.stringify({ sapma: Math.round(s * 100) / 100, model: j.model || 'WMM' }), { headers: { ...h, 'Cache-Control': 'public, max-age=2592000' } });
  } catch (e) {
    return new Response(JSON.stringify({ hata: 'kaynak' }), { status: 502, headers: { ...h, 'Cache-Control': 'no-store' } });
  }
}
