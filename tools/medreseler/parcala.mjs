/* Dünya Medreseleri: kitap dosyalarını yayın klasöründe ünite ünite böler (tools/yayin.sh her yayında çalıştırır; depoya yazılmaz).
   serh/<kitap>/_l.json   ünite listesi (kitap sayfası yalnız bunu indirir)     serh/<kitap>/u<n>.json   tek ünite
   metin/<kitap>/_l.json  bölüm başlıkları                                      metin/<kitap>/u<n>.json  tek bölümün paragrafları
   Asıl dosyalar da yayında kalır: indirme, alıştırma, deneme ve bölünmüş dosyanın bulunmadığı yerler (github.io) onları kullanır.
   Özet alanları medreseler.js'teki ozet() ile aynı olmalıdır; tools/guvenlik/medrese-test.cjs denetler.
   Çalıştırma: node tools/medreseler/parcala.mjs <klasör> */
import { readdirSync, readFileSync, writeFileSync, mkdirSync, existsSync, statSync, rmSync } from 'node:fs';
import { join } from 'node:path';
const kok = join(process.argv[2] || 'dist', 'data/medreseler'), EN_AZ = 60000; /* küçük kitap bölünmez: tek dosyası zaten hızlı iner */
export const ozet = (z, i) => ({ t: z.t, gr: z.gr, a: z.a, b: z.b, w: (z.o || []).reduce((n, o) => n + (o.w || []).length, 0), s: (z.s || []).length, ...(i ? {} : { pr: z.pr, tn: z.tn, kg: z.kg }) });
/* Pages en çok 20000 dosya yayımlar: önce en büyük kitaplar bölünür, yer kalmayınca durulur (bölünmeyen kitap da çalışır, yalnız daha yavaş iner) */
const say = d => readdirSync(d, { withFileTypes: true }).reduce((n, x) => n + (x.isDirectory() ? say(join(d, x.name)) : 1), 0);
let bos = 18000 - say(process.argv[2] || 'dist'), dosya = 0; const BOLUK = { serh: [], metin: [] }, isler = [];
const boy = y => statSync(y).size, yaz = (d, ad, v) => { writeFileSync(join(d, ad + '.json'), JSON.stringify(v)); dosya++; bos--; };
for (const t of ['serh', 'metin']) for (const f of readdirSync(join(kok, t))) {
  const k = f.slice(0, -5), y = join(kok, t, f), d = join(kok, t, k); if (!f.endsWith('.json') || f.includes('-et-') || existsSync(d)) continue; /* klasörü olan (Celâleyn) zaten ünite ünitedir */
  const A = JSON.parse(readFileSync(y, 'utf8')); if (!Array.isArray(A) || !A[0] || (t === 'serh' && !A[0].o)) continue; /* <kitap>-<parça>.json */
  const pr = t === 'metin' ? [...new Set(A.map(x => x[1]).filter(x => typeof x === 'number'))].map(c => join(kok, t, `${k}-${c}.json`)) : [];
  const b = boy(y) + (pr.length ? boy(pr[0]) : 0); if (b >= EN_AZ) isler.push({ t, k, d, A, b });
}
for (const { t, k, d, A } of isler.sort((a, b) => b.b - a.b)) {
  if (A.length + 1 > bos) continue; const P = {}; mkdirSync(d);
  if (t === 'serh') { yaz(d, '_l', A.map(ozet)); A.forEach((z, i) => yaz(d, 'u' + i, z)); }
  else { const al = c => P[c] || (P[c] = JSON.parse(readFileSync(join(kok, t, k + '-' + c + '.json'), 'utf8'))); yaz(d, '_l', A.map(x => [x[0]]));
    A.forEach((x, i) => { const v = Array.isArray(x[1]) ? x[1] : al(x[1])[i]; if (!Array.isArray(v)) throw new Error('bölüm yok: ' + k + ' ' + i); yaz(d, 'u' + i, v); }); }
  BOLUK[t].push(k);
}
/* bölünen kitapların listesi sayfaya buradan bildirilir. Yayın klasörü depoya sabit bağ olabilir: önce bağ koparılır, depodaki dosya değişmez */
const v = join(process.argv[2] || 'dist', 'medreseler-veri.js'), ic = readFileSync(v, 'utf8'); rmSync(v); writeFileSync(v, ic + '\nwindow.BOLUK=' + JSON.stringify(BOLUK) + ';\n');
console.log(`medrese kitapları bölündü: şerh ${BOLUK.serh.length}, metin ${BOLUK.metin.length} kitap, ${dosya} dosya; kalan yer ${bos}`);
