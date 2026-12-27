/* Medrese ana sayfasının küçük verisi: kitap adları ve sayılar medreseler-veri.js'ten alınır.
   node tools/medrese/ana-veri.mjs [klasör]   → medrese-ana-veri.js   (yayin.sh her yayında dist içinde yeniden üretir) */
import fs from 'node:fs'; import vm from 'node:vm'; import p from 'node:path';
const R = p.resolve(import.meta.dirname, '../..'), H = p.resolve(process.argv[2] || R), oku = f => fs.readFileSync(p.join(R, f), 'utf8');
const c = {}; vm.createContext(c); vm.runInContext(oku('medreseler-veri.js') + ';this.v={ILIM,K,M,OKU}', c); const { ILIM, K, M, OKU } = c.v;
const IL = Object.keys(ILIM), satir = Object.entries(K).map(([k, b]) => [k, b[0], b[1], IL.indexOf(b[4]), OKU[k] || 0].join('|')).join('\n');
fs.writeFileSync(p.join(H, 'medrese-ana-veri.js'), `/* tools/medrese/ana-veri.mjs üretir; elle değiştirme. Satır: kimlik|ad|Arapça ad|ilim|ünite */\nwindow.MDV={M:${M.length},I:${JSON.stringify(Object.entries(ILIM))},K:{}};\n${JSON.stringify(satir)}.split('\\n').forEach(function(s){s=s.split('|');MDV.K[s[0]]=[s[1],s[2],+s[3],+s[4]]});\n`);
console.log(`ana veri: ${Object.keys(K).length} kitap, ${M.length} medrese`);
