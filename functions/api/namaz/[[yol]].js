/* Diyanet namaz vakitleri — Cloudflare Pages Function (GET /api/namaz).
   Diyanet İşleri Başkanlığı'nın ilçe ilçe yayımladığı vakitleri aynen verir (Ezan Vakti Pro, Semerkand vb. ile aynı kaynak).
     /api/namaz?t=ulkeler
     /api/namaz?t=sehirler&id=2        (2 = Türkiye)
     /api/namaz?t=ilceler&id=539       (539 = İstanbul)
     /api/namaz?t=vakitler&id=9541     (ilçe kimliği; bugünden itibaren ~30 gün)
   Kaynak: ezanvakti.emushaf.net (Diyanet verisinin aynası). O olmazsa vakitler doğrudan
   namazvakitleri.diyanet.gov.tr sayfasından okunur. Cevaplar Cloudflare önbelleğinde tutulur. */
const KAYNAK = 'https://ezanvakti.emushaf.net';
const SURE = { ulkeler: 2592000, sehirler: 2592000, ilceler: 2592000, vakitler: 21600 };

function cevap(veri, durum, sure) {
  return new Response(typeof veri === 'string' ? veri : JSON.stringify(veri), {
    status: durum || 200,
    headers: {
      'Content-Type': 'application/json; charset=utf-8',
      'Access-Control-Allow-Origin': '*',
      'Cache-Control': durum && durum !== 200 ? 'no-store' : `public, max-age=${Math.min(sure || 3600, 21600)}`
    }
  });
}

/* Diyanet sitesindeki aylık tablodan vakitleri okur (yedek yol). */
const AYLAR = { ocak: 1, şubat: 2, mart: 3, nisan: 4, mayıs: 5, haziran: 6, temmuz: 7, ağustos: 8, eylül: 9, ekim: 10, kasım: 11, aralık: 12 };
async function diyanettenOku(id) {
  const r = await fetch(`https://namazvakitleri.diyanet.gov.tr/tr-TR/${id}`, {
    headers: { 'User-Agent': 'Mozilla/5.0 (Linux; Android 14) el-Mihrab', 'Accept-Language': 'tr-TR' },
    cf: { cacheTtl: 21600, cacheEverything: true }, signal: AbortSignal.timeout(8000)
  });
  if (!r.ok) throw new Error('diyanet ' + r.status);
  const html = await r.text(), gunler = [];
  const satir = /<tr[^>]*>([\s\S]*?)<\/tr>/gi; let m;
  while ((m = satir.exec(html))) {
    const hucre = [...m[1].matchAll(/<td[^>]*>([\s\S]*?)<\/td>/gi)].map(x => x[1].replace(/<[^>]+>/g, '').trim());
    if (hucre.length < 8) continue;
    const t = hucre[0].match(/(\d{1,2})\s+([A-Za-zÇĞİÖŞÜçğıöşü]+)\s+(\d{4})/);
    const saat = hucre.filter(h => /^\d{2}:\d{2}$/.test(h));
    if (!t || saat.length < 6) continue;
    const ay = AYLAR[t[2].toLocaleLowerCase('tr')]; if (!ay) continue;
    const hicri = hucre.find(h => /\d{4}$/.test(h) && h !== hucre[0] && !/^\d{2}:\d{2}$/.test(h)) || '';
    gunler.push({
      MiladiTarihKisa: `${t[1].padStart(2, '0')}.${String(ay).padStart(2, '0')}.${t[3]}`,
      HicriTarihUzun: hicri,
      Imsak: saat[0], Gunes: saat[1], Ogle: saat[2], Ikindi: saat[3], Aksam: saat[4], Yatsi: saat[5]
    });
  }
  if (gunler.length < 7) throw new Error('diyanet tablo');
  return gunler;
}

export async function onRequestGet({ request, params }) {
  const u = new URL(request.url), y = [].concat(params && params.yol || []);
  const t = y[0] || u.searchParams.get('t') || '', id = String(y[1] || u.searchParams.get('id') || '').replace(/\D/g, '');
  if (t === 'ping') return cevap({ tamam: 1 });
  if (!SURE[t]) return cevap({ hata: 'tur', t }, 200);
  if (t !== 'ulkeler' && !id) return cevap({ hata: 'id' }, 400);
  const yol = t === 'ulkeler' ? '/ulkeler' : `/${t}/${id}`;
  try {
    const r = await fetch(KAYNAK + yol, { headers: { 'Accept': 'application/json', 'User-Agent': 'Mozilla/5.0 (Linux; Android 14) el-Mihrab' }, cf: { cacheTtl: SURE[t], cacheEverything: true }, signal: AbortSignal.timeout(8000) });
    if (!r.ok) throw new Error('kaynak ' + r.status);
    const j = await r.json();
    if (!Array.isArray(j) || !j.length) throw new Error('bos');
    return cevap(j, 200, SURE[t]);
  } catch (e) {
    if (t === 'vakitler') {
      try { return cevap(await diyanettenOku(id), 200, SURE[t]); } catch (e2) { globalThis.__son = e2 && e2.message; }
    }
    /* 200 + no-store: uygulama dizi olmayan cevabı hata sayar; ayrıntı tarayıcıdan okunabilsin */
    return new Response(JSON.stringify({ hata: 'kaynak', ayrinti: String(e && e.message || e), ikinci: String(globalThis.__son || '') }), { headers: { 'Content-Type': 'application/json; charset=utf-8', 'Access-Control-Allow-Origin': '*', 'Cache-Control': 'no-store' } });
  }
}

export async function onRequestOptions() {
  return new Response(null, { headers: { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Methods': 'GET, OPTIONS' } });
}
