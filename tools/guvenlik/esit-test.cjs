/* İki telefon testi: aynı hesaba iki ayrı tarayıcı bağlanır, ortak sahte bulut kullanılır; hiçbir ilerleme kaybolmamalı.
   Çalıştırma: node tools/guvenlik/esit-test.cjs  (canlı Firebase'e bağlanmaz) */
const { chromium } = require('playwright'), fs = require('fs'), p = require('path'), R = p.resolve(__dirname, '../..');
let bozuk = 0; const bak = (ad, t, ek) => { if (!t) bozuk++; console.log((t ? 'tamam ' : 'BOZUK ') + ad + (t ? '' : ' ' + JSON.stringify(ek))) };
const FB = `export const initializeApp=()=>({}),getFirestore=()=>({}),getRedirectResult=async()=>{},onAuthStateChanged=(a,f)=>setTimeout(()=>f({uid:'u1',email:'a@x.co'}),0),serverTimestamp=()=>1,doc=(...a)=>a.slice(1).join('/'),getDoc=async d=>{const v=await window.__al(d);return{exists:()=>!!v,data:()=>v}},setDoc=async(d,v)=>{await window.__koy(d,v);window.__say=(window.__say||0)+1};export function getAuth(){return{currentUser:{uid:'u1'}}};export class GoogleAuthProvider{}`;
(async () => { const b = await chromium.launch(), B = {};
  const tel = async () => { const c = await b.newContext({ serviceWorkers: 'block' }); await c.exposeFunction('__al', d => B[d] || null); await c.exposeFunction('__koy', (d, v) => { B[d] = v });
    await c.route('**', r => { const u = new URL(r.request().url()), f = p.join(R, u.pathname); if (/gstatic/.test(u.host) && /firebase/.test(u.pathname)) return r.fulfill({ contentType: 'text/javascript', headers: { 'access-control-allow-origin': '*' }, body: FB }); return u.host === 'el-mihrab.com' && fs.existsSync(f) && fs.statSync(f).isFile() ? r.fulfill({ path: f }) : r.abort() }); return c.newPage() };
  const ac = async (w, once) => { await w.goto('https://el-mihrab.com/gizlilik.html'); await w.evaluate(o => { if (o) sessionStorage.removeItem('hesap.yenilendi'); }, 1); if (once) await w.evaluate(o => { for (const k in o) o[k] === null ? localStorage.removeItem(k) : localStorage.setItem(k, typeof o[k] === 'string' ? o[k] : JSON.stringify(o[k])) }, once);
    let n = 0; w.on('framenavigated', () => n++); await w.goto('https://el-mihrab.com/yarisma.html'); await w.waitForTimeout(1500); await w.waitForFunction(() => window.__say); return n };
  const oku = (w, k) => w.evaluate(k => JSON.parse(localStorage.getItem(k)), k), A = await tel(), C = await tel();
  /* 1: iki telefon da hesapsız çalışmış, sonra aynı hesaba girmiş */
  await ac(A, { 'medrese.okundu': { a1: 1, ortak: 1 }, 'kadem.v1': { 'p.mbsts.x': 80, 'dn.mbsts': [{ t: 1, d: 5 }] }, 'ar.ders.v1': { xp: 5, d: { u1: { _bitti: 2e12 } } } });
  await ac(C, { 'medrese.okundu': { b1: 1, ortak: 1 }, 'kadem.v1': { 'p.mbsts.y': 60, 'dn.mbsts': [{ t: 2, d: 7 }] }, 'ar.ders.v1': { xp: 9, d: { u2: { _bitti: 2e12 } } }, 'hesap.esitUid': null });
  let x = await oku(C, 'medrese.okundu'), y = await oku(C, 'kadem.v1'), z = await oku(C, 'ar.ders.v1');
  bak('ilk giriş: iki telefonun bölümleri birleşti', x.a1 && x.b1 && x.ortak, x); bak('ilk giriş: testler ve denemeler birleşti', y['p.mbsts.x'] === 80 && y['p.mbsts.y'] === 60 && y['dn.mbsts'].length === 2, y); bak('ilk giriş: üniteler birleşti', z.d.u1 && z.d.u2, z);
  await ac(A); x = await oku(A, 'medrese.okundu'); bak('öbür telefon da aynı duruma geldi', x.a1 && x.b1, x);
  /* 2: ikisi de internetsiz ilerlemiş */
  await ac(A, { 'medrese.okundu': { a1: 1, b1: 1, ortak: 1, a2: 1 } }); x = JSON.parse(B['kullanicilar/u1'].veri).d['medrese.okundu']; bak('tek taraflı değişiklik buluta gitti', x.includes('a2'), x);
  await ac(C, { 'medrese.okundu': { a1: 1, b1: 1, ortak: 1, b2: 1 } }); x = await oku(C, 'medrese.okundu'); bak('ayrı ayrı ilerleme birleşti', x.a2 && x.b2, x);
  await ac(A); x = await oku(A, 'medrese.okundu'); bak('ilk telefona da geldi', x.a2 && x.b2, x);
  /* 3: işareti kaldırma geri dirilmez */
  await ac(A, { 'medrese.okundu': { a1: 1, b1: 1, a2: 1, b2: 1 } }); await ac(C); x = await oku(C, 'medrese.okundu'); bak('kaldırılan işaret geri dirilmedi', !x.ortak && x.b2, x);
  /* 4: sayfa açıkken öbür telefondan gelen değişiklik altından yazılmaz, bulutta da ezilmez */
  await ac(A, { 'medrese.okundu': { a1: 1, b1: 1, a2: 1, b2: 1, a3: 1 } });
  await C.evaluate(async () => { localStorage.setItem('medrese.okundu', '{"a1":1,"b1":1,"a2":1,"b2":1,"b3":1}'); await Hesap.esitle() });
  x = await oku(C, 'medrese.okundu'); y = JSON.parse(B['kullanicilar/u1'].veri).d['medrese.okundu']; bak('açık sayfada kayıt altından değişmedi, bulut ezilmedi', !x.a3 && x.b3 && y.includes('a3'), [x, y]);
  await ac(C); x = await oku(C, 'medrese.okundu'); bak('sonraki açılışta birleşti', x.a3 && x.b3, x);
  /* 5: sakinlik: değişiklik yokken yenileme ve oynama yok */
  await ac(A); const once = B['kullanicilar/u1'].veri, n = await ac(A); bak('değişiklik yokken sayfa yenilenmez', n <= 1, n); bak('değişiklik yokken veri aynı', JSON.stringify(JSON.parse(once).d) === JSON.stringify(JSON.parse(B['kullanicilar/u1'].veri).d));
  console.log(bozuk ? bozuk + ' test BOZUK' : 'bütün eşitleme testleri geçti'); await b.close(); process.exit(bozuk ? 1 : 0) })();
