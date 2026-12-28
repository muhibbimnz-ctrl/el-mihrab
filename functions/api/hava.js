/* Hava durumu — Cloudflare Pages Function (GET /api/hava?lat=41.02&lon=28.97).
   Kaynak: MET Norway (Norveç Meteoroloji Enstitüsü) Locationforecast 2.0, api.met.no. Şartları: kendini tanıtan
   User-Agent, en çok 4 haneli koordinat, önbellek. Cevap yarım saat Cloudflare önbelleğinde kalır; telefondan
   gelen istek kaynağa kimlik ya da IP taşımaz.
   Cevap: { t: tahminin güncellendiği an (sn), h: rakım (m), r: [satır, ...] }
   satır: [an (sn), kaç saatlik (1 | 6), sıcaklık, nem, rüzgâr m/sn, yön°, hamle m/sn, bulut %, basınç, çiy noktası, UV, sis %,
           işaret, yağış mm, yağış olasılığı %, 6 saatlik en düşük, 6 saatlik en yüksek, 12 saatlik işaret]   (bilinmeyen: null) */
const KAYNAK = 'https://api.met.no/weatherapi/locationforecast/2.0/complete';
const cevap = (o, durum, sure) => new Response(JSON.stringify(o), { status: durum || 200, headers: {
  'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': sure ? `public, max-age=${sure}` : 'no-store' } });
const sayi = x => typeof x === 'number' && isFinite(x) ? Math.round(x * 10) / 10 : null;
const isaret = x => /^[a-z_]{3,48}$/.test(x || '') ? x : null;

export function derle(j) {
  const p = j && j.properties, S = p && p.timeseries;
  if (!Array.isArray(S) || S.length < 8) throw new Error('bicim');
  const r = [];
  for (const s of S) {
    const d = s.data || {}, a = d.instant && d.instant.details, z = Date.parse(s.time) / 1000;
    const b = d.next_1_hours || d.next_6_hours; if (!a || !z || !b || sayi(a.air_temperature) === null) continue;
    const saat = d.next_1_hours ? 1 : 6, bd = b.details || {}, alti = (d.next_6_hours && d.next_6_hours.details) || {};
    r.push([z, saat, sayi(a.air_temperature), sayi(a.relative_humidity), sayi(a.wind_speed), sayi(a.wind_from_direction), sayi(a.wind_speed_of_gust),
      sayi(a.cloud_area_fraction), sayi(a.air_pressure_at_sea_level), sayi(a.dew_point_temperature), sayi(a.ultraviolet_index_clear_sky), sayi(a.fog_area_fraction),
      isaret(b.summary && b.summary.symbol_code), sayi(bd.precipitation_amount), sayi(bd.probability_of_precipitation),
      sayi(alti.air_temperature_min), sayi(alti.air_temperature_max), isaret(d.next_12_hours && d.next_12_hours.summary && d.next_12_hours.summary.symbol_code)]);
  }
  if (r.length < 8) throw new Error('bos');
  const k = j.geometry && j.geometry.coordinates;
  return { t: Math.round(Date.parse(p.meta && p.meta.updated_at) / 1000) || null, h: k ? sayi(k[2]) : null, r };
}

export async function onRequestGet({ request }) {
  const q = new URL(request.url).searchParams, al = (ad, sinir) => { const s = q.get(ad) || ''; return /^-?\d{1,3}(\.\d{1,8})?$/.test(s) && Math.abs(+s) <= sinir ? (+s).toFixed(3) : null };
  const lat = al('lat', 90), lon = al('lon', 180);
  if (lat === null || lon === null) return cevap({ hata: 'yer' }, 400);
  try {
    const r = await fetch(`${KAYNAK}?lat=${lat}&lon=${lon}`, { headers: { 'User-Agent': 'el-Mihrab/1.0 https://el-mihrab.com', Accept: 'application/json' },
      cf: { cacheTtlByStatus: { '200-299': 1800, '400-599': 0 }, cacheEverything: true }, signal: AbortSignal.timeout(9000) });
    if (!r.ok) throw new Error('kaynak ' + r.status);
    return cevap(derle(await r.json()), 200, 900);
  } catch (e) { console.error('hava', e); return cevap({ hata: 'kaynak' }, 502); }
}
