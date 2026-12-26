# IslamHouse geniş listesi (29. tur, 26 Aralık 2026)

`data/sesli/ih-genis.json` (katalog) ve `data/sesli/ihb/<0-63>.json` (bölümler) buradaki betiklerle üretilir.

1. **Ham veri** (depoda tutulmaz; `ih.json` ve `tam.json` bu klasöre konur). IslamHouse GitHub'dan ve bazı sunuculardan erişimi kapattığı için veri bir tarayıcıda, `el-mihrab.com` açıkken alındı:
   - `ih.json` = `{items:[…], cat:{kategori:[id…]}}`: `main/audios/ar/ar/<sayfa>/50/json` (77 sayfa, 3.840 kayıt) ve `sesli.js`'teki 9 kategori (`get-category-items/<kategori>/audios/ar/ar/<sayfa>/50/json`). Her kayıt `{id,t:title,d:description,z:add_date,o:importance_level,y:[[ad,kind]…],a:[[order,size,extension_type,description,url]…]}`.
   - Liste uç noktası ekleri 10'da keser. `tam.json` = `{id:[ekler]}`: 10 eki görünen 699 kayıt `get-item/<id>/ar/json` ile tek tek okundu.
2. `python3 sec.py` → `sec.json` (alınacaklar) ve `miaw.json` (ayıklananlar). Alınan: kitap okuması, şerh/ta‘lîk dersi, tefsir ve IslamHouse'un kitap/mütûn kategorilerindekiler. Alınmayan: hutbe, tek konferans, fetva programı, tilavet.
   **Muhammed b. Abdülvehhâb'ın kitapları ve onların şerhleri alınmaz** (`MIAW`: adı, Kitâbü't-Tevhîd, Usûl-i Selâse, Kavâid-i Erbaa, Keşfü'ş-Şübühât, Nevâkız, Mesâilü'l-Câhiliyye, Fethu'l-Mecîd vb.; başlıkta, açıklamada ya da hazırlayanlarda geçmesi yeter).
3. `python3 kur.py` → `k0.json` (ekler tamamlanır).
4. `python3 yap.py` → `son.json`: `[ 01 ]` numaralı meclisler tek kitapta toplanır, raf seçilir, katalogda zaten olanlar (aynı ses adresi) atılır.
5. `python3 yaz.py` → `ih-genis.json` + `ihb/`. Sonra `katalog.json`'a aynı kayıtlar eklenir (ya da `node tools/sesli/katalog.js`), `KSURUM` ve `KATALOG_V` artırılır.
