/* Firestore kural testleri. Yalnız bilgisayardaki sahte veritabanında çalışır, canlı veriye dokunmaz.
   Çalıştırma: cd tools/guvenlik && npm install && npm run kural   (Java gerekir)
   Kural bu testler geçmeden Firebase'de yayınlanmaz. */
import { initializeTestEnvironment } from '@firebase/rules-unit-testing';
import fs from 'node:fs';
import { doc, setDoc, getDoc, getDocs, deleteDoc, addDoc, updateDoc, collection, serverTimestamp as T, setLogLevel } from 'firebase/firestore';
setLogLevel('silent');
const E = await initializeTestEnvironment({ projectId: 'demo-mihrab', firestore: { rules: fs.readFileSync(new URL('../../firestore.rules', import.meta.url), 'utf8'), host: '127.0.0.1', port: 8080 } });
const kisi = (u, eposta) => E.authenticatedContext(u, eposta ? { email: eposta, email_verified: true } : {}).firestore();
const hazirla = (yol, v) => E.withSecurityRulesDisabled(c => setDoc(doc(c.firestore(), yol), v));
let hata = 0;
async function dene(ad, beklenen, f) {
  let olan; try { await f(); olan = 'izin' } catch (e) { olan = e.code === 'permission-denied' ? 'ret' : 'HATA ' + (e.code || e.message) }
  if (olan !== beklenen) hata++;
  console.log((olan === beklenen ? 'tamam ' : 'BOZUK ') + ad + ' → ' + olan);
}
const hesap = (ek) => ({ veri: '{"d":{},"z":{}}', ad: 'Ali', eposta: 'a@x.co', foto: '', sonGiris: T(), cihaz: 'test', ...ek });
const puan = (p, ad) => ({ ad: ad || 'deneme', guncel: T(), puan: p });
await hazirla('siralama/b', puan(1000, 'Ahmet')); await hazirla('siralama/c', puan(10, 'Veli'));
await hazirla('kullanicilar/b', { veri: 'gizli' }); await hazirla('kullanicilar/eski', { veri: '{}', eskiAlan: 1 });
await hazirla('yoneticiler/y@x.co', { ad: 'y' }); await hazirla('kadem/anahtar', { anahtar: 'x' });
await hazirla('uyeler/max@x.co', { bitis: new Date(4e12), paketler: ['max'] }); await hazirla('uyeler/bitti@x.co', { bitis: new Date(1e12) });
const a = kisi('a', 'a@x.co'), b = kisi('b', 'b@x.co'), y = kisi('y', 'y@x.co'), kimsesiz = E.unauthenticatedContext().firestore();

await dene('yarışma: yeni hesap 3.000.000 yazar', 'ret', () => setDoc(doc(a, 'siralama/a'), puan(3e6)));
await dene('yarışma: kendi kaydını 1 puan artırır', 'ret', () => setDoc(doc(b, 'siralama/b'), puan(1001, 'Ahmet')));
await dene('yarışma: başkasının kaydına yazar', 'ret', () => setDoc(doc(a, 'siralama/b'), puan(1)));
await dene('yarışma: başkasının kaydını siler', 'ret', () => deleteDoc(doc(a, 'siralama/b')));
await dene('yarışma: girişsiz tabloyu okur', 'izin', () => getDocs(collection(kimsesiz, 'siralama')));

const bil = (h, ad, ek) => ({ hedef: h, ad, bildiren: 'a', zaman: T(), ...ek });
await dene('bildirim: doğru', 'izin', () => setDoc(doc(a, 'bildirimler/a_b'), bil('b', 'Ahmet')));
await dene('bildirim: aynı kayıt ikinci kez', 'ret', () => setDoc(doc(a, 'bildirimler/a_b'), bil('b', 'Ahmet')));
await dene('bildirim: rastgele kimlik', 'ret', () => addDoc(collection(a, 'bildirimler'), bil('b', 'Ahmet')));
await dene('bildirim: olmayan hedef', 'ret', () => setDoc(doc(a, 'bildirimler/a_yok'), bil('yok', 'Ahmet')));
await dene('bildirim: uydurma ad', 'ret', () => setDoc(doc(a, 'bildirimler/a_c'), bil('c', 'z'.repeat(9e5))));
await dene('bildirim: hedef sayı', 'ret', () => setDoc(doc(a, 'bildirimler/a_5'), bil(5, 'Ahmet')));
await dene('bildirim: fazladan alan', 'ret', () => setDoc(doc(a, 'bildirimler/a_c'), bil('c', 'Veli', { x: 1 })));
await dene('bildirim: başkası adına', 'ret', () => setDoc(doc(a, 'bildirimler/b_c'), bil('c', 'Veli', { bildiren: 'b' })));
await dene('bildirim: normal kişi okur', 'ret', () => getDocs(collection(a, 'bildirimler')));
await dene('bildirim: yönetici okur', 'izin', () => getDocs(collection(y, 'bildirimler')));

await dene('hesap: ilk kayıt (hesap.js alanları)', 'izin', () => setDoc(doc(a, 'kullanicilar/a'), hesap({ kayitTarihi: T() }), { merge: true }));
await dene('hesap: sonraki eşitleme', 'izin', () => setDoc(doc(a, 'kullanicilar/a'), hesap(), { merge: true }));
await dene('hesap: 700.000 harflik Arapça ilerleme', 'izin', () => setDoc(doc(a, 'kullanicilar/a'), hesap({ veri: 'a'.repeat(5e5) + 'ب'.repeat(2e5) }), { merge: true }));
await dene('hesap: fazladan alanlı eski belge eşitlenir', 'izin', () => setDoc(doc(kisi('eski'), 'kullanicilar/eski'), hesap(), { merge: true }));
await dene('hesap: uydurma alan ekler', 'ret', () => setDoc(doc(a, 'kullanicilar/a'), hesap({ uydurma: 1 }), { merge: true }));
await dene('hesap: ad yerine sayı', 'ret', () => updateDoc(doc(a, 'kullanicilar/a'), { ad: 5 }));
await dene('hesap: veri yok', 'ret', () => setDoc(doc(kisi('d'), 'kullanicilar/d'), { ad: 'x' }));
await dene('hesap: başkasınınkini okur', 'ret', () => getDoc(doc(a, 'kullanicilar/b')));
await dene('hesap: başkasınınkine yazar', 'ret', () => setDoc(doc(a, 'kullanicilar/b'), hesap()));
await dene('hesap: kendi belgesini siler', 'izin', () => deleteDoc(doc(a, 'kullanicilar/a')));

await dene('üye: normal kişi kendine üyelik açar', 'ret', () => setDoc(doc(a, 'uyeler/a@x.co'), { bitis: new Date(4e12) }));
await dene('üye: yönetici üyelik açar', 'izin', () => setDoc(doc(y, 'uyeler/a2@x.co'), { bitis: new Date(4e12), paketler: ['yds'] }));
await dene('yönetici: normal kişi kendini yönetici yapar', 'ret', () => setDoc(doc(a, 'yoneticiler/a@x.co'), { ad: 'a' }));
await dene('yönetici: yönetici bile yönetici ekleyemez', 'ret', () => setDoc(doc(y, 'yoneticiler/z@x.co'), { ad: 'z' }));
await dene('yönetici: doğrulanmamış e-posta', 'ret', () => getDocs(collection(E.authenticatedContext('s', { email: 'y@x.co', email_verified: false }).firestore(), 'uyeler')));
await dene('anahtar: üye olmayan okur', 'ret', () => getDoc(doc(a, 'kadem/anahtar')));
await dene('anahtar: süresi bitmiş üye okur', 'ret', () => getDoc(doc(kisi('q', 'bitti@x.co'), 'kadem/anahtar')));
await dene('anahtar: Max üye okur', 'izin', () => getDoc(doc(kisi('m', 'max@x.co'), 'kadem/anahtar')));
await dene('anahtar: Max üye yazar', 'ret', () => setDoc(doc(kisi('m', 'max@x.co'), 'kadem/anahtar'), { anahtar: 'z' }));
await dene('bilinmeyen koleksiyon', 'ret', () => setDoc(doc(a, 'baska/a'), { x: 1 }));
await dene('yarışma: kendi kaydını siler', 'izin', () => deleteDoc(doc(b, 'siralama/b')));
await dene('yarışma: yönetici kayıt siler', 'izin', () => deleteDoc(doc(y, 'siralama/c')));
await dene('yarışma: sildikten sonra yeniden yazar', 'ret', () => setDoc(doc(b, 'siralama/b'), puan(3e6)));
await E.cleanup();
console.log(hata ? hata + ' test BOZUK' : 'bütün kural testleri geçti'); process.exit(hata ? 1 : 0);
