# Rumuzlu kitap komutu: birinci sınıf kitaplarının ortak kalıbı

> **Bağlayıcı:** Mukaddimeye "hoca görmedi, hocaya danışın, yapay zekâ ile yapıldı" gibi sözler ve açık sorular yazılmaz; açık yer kendi dipnotunda belirtilir. Kural: `KOMUT-MUKADDIME.md`.

Kullanıcının isteği (26 Aralık 2026): her medresenin birinci sınıf kitapları bitirilsin; dil ve kaynak her şeyden önemlidir, hikâye ve şaka dili olmaz, “kafana göre yazma”; bölümlerin adı yerine rumuz konsun ve mukaddimede açıklansın; mukaddimede kitap, müellif, hangi medresede kaçıncı sınıfta okunduğu yazılsın; mukaddime el-Mihrâb’ın ağzından ve güzel bir üslupla olsun; mizanpaj güzel olsun; kitaba göre misal verilsin; el-Mihrâb da kendi kısa izahını ekleyebilsin.

**Örnek kitap: Muhtasarü’l-Ahdarî.** Başlamadan `kaynak/ahdari-unite/00.txt`, `06.txt`, `08.txt` okunur; düzen, dil ve ölçü odur.
Birlikte okunacaklar: `SERH-DILI.md` (dil), `KOMUT.md` (satır biçimi), fıkıhta `KOMUT-FIKIH.md`.

## Dosyalar
| Dosya | İçinde |
|---|---|
| `kaynak/<k>.txt` | Harekeli tam metin. Nesir: düz satır; manzume: `~sadr~acz`; `#` açıklama veya fasıl başlığı |
| `kaynak/<k>-unite/kaynak.json` | Ad, bir dosyadaki ünite sayısı, kaynakların rumuzları |
| `kaynak/<k>-unite/00.txt` | Mukaddime (`mk:`, `mt:`) |
| `kaynak/<k>-unite/NN.txt` | Üniteler |
| `kaynak/<k>-notlar.txt` | Nüshalar, farklar, düzeltmeler, kaynakların baskı ve adresleri |
| `serh/DEVAM-<K>.md` | Nerede kalındı |

Araçlar: `serh-ara.py` (kaynaklarda arama ve sayfa okuma), `serh-kur.py <k>` (derleme ve dipnot denetimi, “hata 0” olmalı), sonra `serh.py <k> --fark` (fark 0 olmalı). İkisi de `KAY=<kaynak klasörü>` ister; kaynak metinler depoya konmaz.

## Kaynak
- Açılıp okunmayan sayfadan hüküm, tarif, i‘râb veya haber yazılmaz. Hafızadan bilgi eklenmez.
- Her `k:`, `kd:`, `dk:`, `ms:` satırı en az bir `[[…]]` dipnotu taşır; öbek sonunda `N anahtar sayfa | ne alındı | o sayfadaki Arapça ibare`.
- Önce kitabın kendi şerhi baştan sona okunur; en az bir ikinci kitapla karşılaştırılır.
- Kaynak yerleri: OpenITI (raw.githubusercontent.com), `https://shamela.ws/book/<id>/<sayfa>` (curl), `https://archive.org/stream/…`, Şâmile araçları (çıktısı çok uzundur, seyrek kullanılır). Erişilemeyen kaynak uydurulmaz, rapora yazılır.
- `mh:` satırı dipnot istemez: el-Mihrâb’ın kendi kısa izahıdır. Yeni hüküm, rivayet veya nisbet bildirmez; söylenmiş hükmü bir iki cümleyle zihne yaklaştırır. Ünitede en çok bir iki tane.

## Mukaddime (00.txt)
Sıra: hamdele ve salvele → bu kitabın niçin seçildiği (el-Mihrâb’ın ağzından) → `# Kitap` → `# Müellif` → `# Hangi medreselerde okunur?` (medrese adı ve sınıfı; okuma sırası tablosu) → `# Bu çalışmada tutulan yol` → `# Rumuzlar` (iki cetvel: “Bölümlerin rumuzları”, “Kaynakların rumuzları”; ilk sütunun adı tam olarak `Rumuz` olmalı) → `# Hakları` → `mk: — el-Mihrâb`. Üslup vakarlı ve akıcıdır. Müellifin hayatı ve medrese bilgisi kaynağıyla yazılır (Ziriklî, Kehhâle, tabakat kitapları; medreseler için `medreseler-veri.js` M listesi ve `kaynak/mukaddime-kaynaklari.md`). Kitabın kendisine uymayan cümle Ahdarî’den kopyalanmaz. Hamdele ve giriş her kitapta o ilme göre yeniden yazılır.

## Bölüm rumuzları (bütün kitaplarda aynı)
ص metin · ت tercüme · ش şerh (`k:`) · مح el-Mihrâb’ın izahı (`mh:`) · مث misal (`ms:`) · ق kaide, istisna, ihtilaf (`kd:`) · ن tenbih (`dk:`) · آ âyet (`or:`) · ح hadis (`hd:`) · حا dipnotlar.
Kelime listesi (`w:`, ل) konmaz: kullanıcının kararı, 26 Aralık 2026. Tercümede açıklanmadan anlaşılmayan terim, tercümenin içinde parantezle açıklanır. Kitap `medreseler.js`deki `KELSIZ`e eklenir.
Kaynak rumuzu iki harftir, bölüm rumuzlarıyla karışmaz: هد, عم, ثم, صا, در, فو, دس, قو, هن, مر Ahdarî’de kullanılmıştır; aynı eser başka kitapta da aynı rumuzu alır.

## İlme göre şerh
- **Fıkıh:** `KOMUT-FIKIH.md` §2–3. Misal bir vak‘adır.
- **Nahiv:** Sıra şöyledir: lafzın mânâsı → tarifin kelimeleri ve kayıtları (hangi kayıt neyi dışarıda bırakır) → kaide → misal cümle → misalin i‘râbı → istisna ve ihtilaf. Misal harekeli yazılır, tercümesi verilir, i‘râbı `tb: Misalin i‘râbı` tablosunda gösterilir (Kelime | Görevi | İ‘râbı | Alâmeti). Âyetten misal `or:` ile verilir. Misaller kitabın kendisinden, şerhinden veya Kur’an’dan alınır.
- **Akaid ve tasavvuf:** Terim önce lugat, sonra ıstılah mânâsıyla; delil şerhten; ihtilaf sahibinin adıyla.

## Dil
Ağırbaşlı, üçüncü şahıs, tam cümle; `SERH-DILI.md` ölçüdür. Hikâye, şaka, slogan, okura soru, “sen” hitabı, süslü benzetme yoktur. Terim kitap boyunca tek karşılıkla verilir ve ilk geçtiği yerde açıklanır. Cümle, hiç Arapça bilmeyen fakat ciddi okuyan bir talebenin bir okuyuşta anlayacağı kadar açıktır.

## Denetim
Ünite sonunda `oz:` 3–6, `al:` ≥ 3, `s:` ≥ 4. İki okuma yapılır: Arapça ile tercüme cümle cümle; sonra yalnız Türkçe. Her birkaç ünitede kendi dalına commit ve push.
