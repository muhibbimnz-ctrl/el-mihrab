/* Tercüman yayın dosyaları: tools/tercuman/.ara/*.json → data/tercuman/
   {d}.json                 k: konular, s: kalıplar (telefonda hazır durur)
   a/{d}/m.json             parça sayıları ve sık kökler (y0: Türkçe, y1: öteki dil)
   a/{d}/{y}-{no}.json      büyük arşivin parçaları: cümle, en seyrek iki kökünün parçasına yazılır; tek kelimeler (üçüncü alan 1) kendi kökünde
   Kök ve yalınlaştırma tercuman.js'teki kodun kendisidir; o kod değişirse bu da yeniden çalıştırılır. */
import fs from 'fs'; import path from 'path'; import vm from 'vm'; import { fileURLToPath } from 'url';
process.chdir(path.join(path.dirname(fileURLToPath(import.meta.url)), '../..'));
const js = fs.readFileSync('tercuman.js', 'utf8'), kod = js.slice(js.indexOf('/* ---- Cümle arama ---- */'), js.indexOf('/* ---- Ses:'));
const T = vm.runInNewContext(kod + ';({kokleri,parcaNo})', { SURUM: 0, fetch: () => { }, setTimeout, performance });
const J = f => JSON.parse(fs.readFileSync(f, 'utf8')), PARCA = { ar: 96, fa: 96, en: 320 }, SIK = 4000;
fs.rmSync('data/tercuman', { recursive: true, force: true }); let dosya = 0;
for (const d of ['ar', 'fa', 'en']) {
  const A = J(`tools/tercuman/.ara/${d}.json`), E = J(`tools/tercuman/.ara/ek-${d}.json`), dir = `data/tercuman/a/${d}`; fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(`data/tercuman/${d}.json`, JSON.stringify({ k: A.k, s: A.s })); fs.copyFileSync(`tools/tercuman/.ara/diyalog-${d}.json`, `data/tercuman/diyalog-${d}.json`);
  const L = [...A.c, ...E.h, ...E.t], W = [...A.w, ...E.s], P = PARCA[d], m = { p: P }; let en = 0, top = 0;
  for (const y of [0, 1]) {
    const l = y ? d : 'tr', K = L.map(c => T.kokleri(c[y], l)), F = new Map(); K.forEach(k => k.forEach(w => F.set(w, (F.get(w) || 0) + 1)));
    const sik = [...F].sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1)).slice(0, SIK).map(x => x[0]), S = new Map(sik.map((w, i) => [w, i])); m['y' + y] = sik.join(' ');
    const sira = (a, b) => (S.has(b) ? SIK - S.get(b) : 0) - (S.has(a) ? SIK - S.get(a) : 0) || (a < b ? -1 : 1), B = Array.from({ length: P }, () => []);
    K.forEach((k, i) => { new Set([...k].sort((a, b) => -sira(a, b)).slice(0, 2).map(w => T.parcaNo(w, P))).forEach(n => B[n].push(L[i])) });
    W.forEach(c => { const k = T.kokleri(c[y], l); if (k.length === 1) B[T.parcaNo(k[0], P)].push([c[0], c[1], 1]) });
    B.forEach((b, n) => { const s = JSON.stringify(b); en = Math.max(en, s.length); top += s.length; dosya++; fs.writeFileSync(`${dir}/${y}-${n}.json`, s) });
  }
  fs.writeFileSync(`${dir}/m.json`, JSON.stringify(m)); console.log(d, 'arşiv', L.length, 'cümle', W.length, 'kelime · parça en çok', Math.round(en / 1024), 'KB harf, toplam', Math.round(top / 1048576), 'M harf');
}
console.log('dosya', dosya);
