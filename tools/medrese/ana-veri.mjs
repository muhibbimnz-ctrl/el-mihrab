/* Medrese ana sayfasının küçük verileri. Kitaplar medreseler-veri.js'ten, "Günün dersi" hazır kitaplarımızın metin ve tercümesinden alınır; elle metin yazılmaz.
   node tools/medrese/ana-veri.mjs [klasör]   → medrese-ana-veri.js, data/medrese-gunun.json   (yayin.sh her yayında dist içinde yeniden üretir) */
import fs from 'node:fs'; import vm from 'node:vm'; import p from 'node:path';
const R = p.resolve(import.meta.dirname, '../..'), H = p.resolve(process.argv[2] || R), oku = f => fs.readFileSync(p.join(R, f), 'utf8');
const c = {}; vm.createContext(c); vm.runInContext(oku('medreseler-veri.js') + ';this.v={ILIM,K,M,OKU}', c); const { ILIM, K, M, OKU } = c.v;
const IL = Object.keys(ILIM), satir = Object.entries(K).map(([k, b]) => [k, b[0], b[1], IL.indexOf(b[4]), OKU[k] || 0].join('|')).join('\n');
fs.writeFileSync(p.join(H, 'medrese-ana-veri.js'), `/* tools/medrese/ana-veri.mjs üretir; elle değiştirme. Satır: kimlik|ad|Arapça ad|ilim|ünite */\nwindow.MDV={M:${M.length},I:${JSON.stringify(Object.entries(ILIM))},K:{}};\n${JSON.stringify(satir)}.split('\\n').forEach(function(s){s=s.split('|');MDV.K[s[0]]=[s[1],s[2],+s[3],+s[4]]});\n`);
/* Günün dersi: ünite.parça. Kısa, kendi başına anlaşılan ve ihtilafı ayrıca açıklama istemeyen yerler seçildi. */
const SEC = {
  erbain: '1 3 5 7 9 11 12 13 15 16 17 18 20 21 22 23 26 30 31 32 33 34 35 38 39 40 41 42'.split(' ').map(x => x + '.0'),
  acur: '0.0 0.3 1.0 1.1 2.0 2.1 2.3 3.0 3.5 5.1 5.2 5.4 5.6 5.7'.split(' '),
  tahavi: '0.2 0.3 1.0 1.5 2.0 3.1 3.3 9.1 10.2 10.5 12.3 14.5 15.0 16.3'.split(' '),
  h: 'nurizah:0.0 kuduri:0.1 nurizah:7.1 kuduri:3.0 kuduri:4.1 kuduri:19.0 kuduri:22.0 kuduri:23.1 kuduri:25.0 kuduri:30.0 kuduri:45.1 kuduri:50.0 kuduri:55.1 kuduri:86.0'.split(' '),
  s: 'sefine:2.0 sefine:2.1 sefine:2.2 sefine:3.1 sefine:5.3 sefine:8.0 sefine:8.1 sefine:10.2 sefine:11.1 sefine:12.1 sefine:13.1 sefine:18.0 sefine:19.1 sefine:20.1'.split(' ')
}, S = {}, temiz = s => s.replace(/\*\*/g, '').replace(/\[\^\d+\]/g, '').trim();
const al = (k, yer) => { const [u, j] = yer.split('.').map(Number), U = (S[k] = S[k] || JSON.parse(oku(`data/medreseler/serh/${k}.json`)))[u], o = U && U.o[j]; if (!o || !o.t || !o.p) throw Error(`metin yok: ${k} ${yer}`);
  return { k, u, b: temiz(U.t), a: o.p.map(temiz).join(' ').replace(/~/g, ' '), t: temiz(o.t) } }, ic = x => al(...x.split(':'));
const G = []; for (let i = 0; i < 14; i++) G.push(['Hadis', al('erbain', SEC.erbain[2 * i])], ['Fıkıh', ic(SEC.h[i]), ic(SEC.s[i])], ['Nahiv', al('acur', SEC.acur[i])], ['Hadis', al('erbain', SEC.erbain[2 * i + 1])], ['Akaid', al('tahavi', SEC.tahavi[i])]);
fs.writeFileSync(p.join(H, 'data/medrese-gunun.json'), '[\n' + G.map(x => JSON.stringify(x)).join(',\n') + '\n]\n');
console.log(`ana veri: ${Object.keys(K).length} kitap, ${M.length} medrese, ${G.length} günlük ders`);
