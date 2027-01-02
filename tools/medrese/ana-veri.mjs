/* Medrese ana sayfasının küçük verisi: kitap adları ve sayılar medreseler-veri.js'ten alınır.
   node tools/medrese/ana-veri.mjs [klasör]   → medrese-ana-veri.js   (yayin.sh her yayında dist içinde yeniden üretir) */
import fs from 'node:fs'; import vm from 'node:vm'; import p from 'node:path';
const R = p.resolve(import.meta.dirname, '../..'), H = p.resolve(process.argv[2] || R), oku = f => fs.readFileSync(p.join(R, f), 'utf8');
const c = {}; vm.createContext(c); vm.runInContext(oku('medreseler-veri.js') + ';this.v={ILIM,K,M,OKU,SERH,DIS}', c); const { ILIM, K, M, OKU, SERH, DIS } = c.v;
/* hâl: 1 şerhli · 2 metni okunur · 3 PDF · 4 dış bağlantı · 5 metni yok */
const hal = k => { const g = K[k][6] || {}; return SERH[k] ? 1 : OKU[k] || g.c || g.f || g.u ? 2 : g.p ? 3 : DIS[k] ? 4 : 5 };
const IL = Object.keys(ILIM), satir = Object.entries(K).map(([k, b]) => [k, b[0], b[1], IL.indexOf(b[4]), OKU[k] || 0, hal(k), b[2] || ''].join('|')).join('\n');
fs.writeFileSync(p.join(H, 'medrese-ana-veri.js'), `/* tools/medrese/ana-veri.mjs üretir; elle değiştirme. Satır: kimlik|ad|Arapça ad|ilim|ünite|hâl|müellif */\nwindow.MDV={M:${M.length},I:${JSON.stringify(Object.entries(ILIM))},K:{}};\n${JSON.stringify(satir)}.split('\\n').forEach(function(s){s=s.split('|');MDV.K[s[0]]=[s[1],s[2],+s[3],+s[4],+s[5],s[6]]});\n`);
console.log(`ana veri: ${Object.keys(K).length} kitap, ${M.length} medrese`);
