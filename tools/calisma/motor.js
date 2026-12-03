// Emsile motorunu medrese.js'ten okuyup Python betiklerine verir.
// Kullanım: node motor.js '[["كتب",1],["ضرب",2]]'  → {"كتب|1":[{key,tr,rows:[{si,f,lbl}]}], ...}
const fs = require('fs'), path = require('path'), vm = require('vm');
const src = fs.readFileSync(path.join(__dirname, '../../medrese.js'), 'utf8').split('\n');
const a = src.findIndex(l => l.includes('EMSİLE MOTORU')) - 1, b = src.findIndex(l => l.startsWith('function makeQ'));
const kod = src.slice(a, b).join('\n').replace(/^const /gm, 'var ') + '\n;this.emsile=emsile;this.muhtelife=muhtelife;this.SIGA=SIGA;this.BAB=BAB;';
const ctx = { LS: { get: (k, d) => d, set(){} }, today: () => 0 }; vm.createContext(ctx); vm.runInContext(kod, ctx);
const out = {};
for(const [r, bb] of JSON.parse(process.argv[2])){ const sec = ctx.emsile(r, bb); out[r + '|' + bb] = { sec: sec.map(s => ({ key: s.key, tr: s.tr, ar: s.ar, kip: s.kip, rows: s.rows.map(x => ({ si: x.si, f: x.f, lbl: x.lbl, t: x.t })) })), mh: ctx.muhtelife(r, bb, sec) } }
process.stdout.write(JSON.stringify(out));
