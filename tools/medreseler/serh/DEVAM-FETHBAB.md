# Fethu bâbi'l-inâye (fethbab) — nerede kalındı

Dal: `claude/sira-fethbab`. Üç cilt; cilt bitip iki defa okununca `main`'e yayınlanır, yarım cilt yayınlanmaz.

## Dosyalar (`tools/medreseler/kaynak/fethbab/`)
- `metin-<cilt>.txt`: Şâmile 1141'den kurulan Arapça (`metin-kur.py`); `%%` en-Nukāye, öbür satırlar şerh. Elle değiştirilmez; düzeltme `metin-duzelt.txt`'ye yazılır.
- `unite/C-NNN.txt`: üniteler (biçim `kur.py` başında). Arapça `a: > son kelimeler` ile gelir.
- `kur.py` (derleme; şerh parantezleri en-Nukāye ile kelime kelime karşılaştırılır, her dipnot ibaresi sayfasında aranır) → `fark.py` (OpenITI kopyasıyla fark; açıklanmayan 0 olmalı) → `../../fethbab_pdf.py`.
- `terimler.txt`, `notlar.txt` (nüsha farkları, sorular), `kaynak.json` (dipnot adları).

## Metin alma
`shamela_open_many` book 1141, sayfa no = basılı sayfa − 5 (1. cilt); iki orta sayfa, `context:3` ile 14'erli, `_save_result_to_file:true`; sonra `al.py` benzeri betikle `$KAY/sm/NNNN.json`. Neşrin dipnotları `field:"footnotes"`.

## Nüshalar
Şâmile 1141, OpenITI ShamAY0033181, archive.org `fathbab3inaya` ve `fath_bab_inayah`: dördü de aynı neşirdir (Dârü'l-Erkam, Beyrut 1418/1997). Bağımsız şahit: neşrin dipnotlarındaki yazma ve eski baskı farkları; hutbe için Kefevî, Ketâib 3/391–392.

## Durum

| Ünite | Konu | Sayfa | Yazıldı | Birinci okuma | İkinci okuma |
|---|---|---|---|---|---|
| 1-001 | Ali el-Kārî'nin mukaddimesi | 1/31–35 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-002 | en-Nukāye'nin hutbesi | 1/35–40 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-003 | Abdestin farzları | 1/41–46 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-004 | Sünnetler: besmele, eller, misvak | 1/46–49 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-005 | Mazmaza, hilâlleme, teslîs | 1/50–53 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-006 | Mesh, niyet, tertip, vilâ, müstehaplar | 1/53–57 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-007 | Edepler, mekruhlar, abdesti bozan çıkışlar | 1/58–62 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-008 | Kusma, uyku, bayılma | 1/62–68 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-009 | Kahkaha, dokunma | 1/68–71 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-010 | Guslün farzları ve sünnetleri | 1/71–75 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-011 | Guslü gerektirenler, sünnet gusüller | 1/75–81 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-012 | Suların kısımları | 1/81–87 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-013 | Suda ölen canlı, sıkılmış ve kullanılmış su | 1/87–90 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-014 | Tabaklama; ölü hayvanın parçaları | 1/90–94 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-015 | Kuyunun boşaltılması | 1/95–98 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-016 | Kuyuya düşenler, necis sayılma vakti | 1/98–101 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-017 | Temiz ve necis artık | 1/101–104 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-018 | Mekruh ve şüpheli artık, ter | 1/104–108 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-019 | Teyemmüm: mahiyeti ve özürler | 1/108–112 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-020 | Teyemmümün yapılışı, neyle ve niyeti | 1/112–116 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-021 | Teyemmümün vakti, bozulması, suyun aranması | 1/116–121 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-022 | Mestler üzerine mesh | 1/121–124 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-023 | Meshin şartı, sargı, sarık | 1/124–128 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-024 | Meshin süresi, bozulması, yırtık | 1/128–132 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-025 | Hayız: tarif, süre, temizlik | 1/132–138 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-026 | Hayızlının sakınacakları | 1/138–143 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-027 | Hayzın kesilmesi, nifas | 1/143–146 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-028 | İstihâza ve özür sahipleri | 1/146–150 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-029 | Necâsetin giderilmesi, meni | 1/151–155 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-030 | Mest, yer; hafif ve ağır necâset | 1/156–162 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-031 | Affedilen miktar, öteki temizlenmeler | 1/162–165 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-032 | İstincâ | 1/165–170 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-033 | Kıble ve helâ âdâbı | 1/170–174 | evet | yapıldı (26.12) | yapıldı (26.12) |
| 1-034 | Namaz vakitleri: sabah ve öğle | 1/175–179 | evet | yapılmadı | yapılmadı |
| 1-035 | İkindi, akşam, yatsı, vitir; cem | 1/179–184 | evet | yapılmadı | yapılmadı |
| 1-036 | Müstehap vakitler | 1/184–188 | evet | yapılmadı | yapılmadı |
| 1-037 | Üç vakit; hutbe sırasında namaz | 1/188–192 | evet | yapılmadı | yapılmadı |
| 1-038 | Nâfilenin mekruh olduğu vakitler; vaktin sonunda ehil olan | 1/192–197 | evet | yapılmadı | yapılmadı |
| 1-039 | Ezan: meşruiyeti, hükmü, vakti | 1/198–202 | evet | yapılmadı | yapılmadı |
| 1-040 | Ezan ve kāmetin okunuşu | 1/202–206 | evet | yapılmadı | yapılmadı |
| 1-041 | İcabet, tesvîb, geçmiş namaz, mekruhlar | 1/206–211 | evet | yapılmadı | yapılmadı |
| 1-042 | Namazın şartları | 1/212–215 | evet | yapılmadı | yapılmadı |
| 1-043 | Avretin sınırları | 1/215–219 | evet | yapılmadı | yapılmadı |
| 1-044 | Kıble, elbise bulamayan, niyet | 1/220–224 | evet | yapılmadı | yapılmadı |


**Yayın:** 1. PDF cildi (Tahâret, 33 ünite, 1/31–174) iki defa okundu, bütün PDF sayfalarına ve telefon ekranına bakıldı, 26 Aralık 2026'da `main`'e yayınlandı.

**Sıradaki:** 1-045, namazın kılınışı (`بابُ صِفَةِ الصَّلَاةِ`), 1/225'ten. Metin 1/260'a kadar indirildi (page_id 255); sonraki indirme page_id 256'dan. 1-034–1-044 yalnız yazıldı ve derlendi (hata 0, açıklanmayan fark 0); iki okuması yapılmadı, yayınlanmadı. 2. PDF cildi `pdf-cilt.txt`'de geçici olarak 1-070'te bitiyor; asıl bitiş yazım oraya gelince belirlenir.

## Yeni oturumda kurulum
`yardimci/` klasörü: `sm-1.tar.gz` (1/6–260 sayfaları) `$KAY` içine açılır; **açmadan `metin-kur.py` çalıştırma**, metni eksik sayfalarla yeniden kurar. `al.py` Şâmile çıktılarını `sm`'ye alır, `hq.py` hadis arar (`kitap|ibare` satırları), `sa` fıkıh kitaplarında arar, `met.py cilt ilk son` metni döker, `kurf` derleyip farka bakar, `oku.py` okuma dökümü, `ek.py` neşrin yazma farkları, `sayfa.sh`/`kirpik.py` PDF, `tel.py` telefon görüntüsü. Betiklerde yollar `/home/claude/kay` ve `/home/claude/el-mihrab`dır.

Bir ünite yaklaşık 700–1700 Arapça kelimedir; kitabın tamamı 537 bin kelime (nâşir başlıkları dahil).

## Yeni cilt yayını
Son `main` alınır; `medreseler-veri.js` (OKU, SERH = derlenmiş kelime/47, KEL = Arapça kelime, `TEF.fethbab` listesine cilt adı, kitap açıklaması), `medrese.js` rafındaki ünite sayısı ve "(1. cilt)" yazısı, `medreseler.html` ve `sw.js` `?v=`, `node tools/arama/uret.js`, README; `kontrol.py`, `dene.py fethbab`.
Kaynak klasörü (KAY) her yeni oturumda yeniden indirilir: OpenITI adresleri `kaynak-adres.txt`.
Test sorusu: bu düzende (`TEF`) zaten yoktur; derleyicide kapatma gerekmedi, öbür kitaplar etkilenmedi.
