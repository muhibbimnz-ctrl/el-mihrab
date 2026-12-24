# Sıradaki iş: kitaplar tek tek (Dünya Medreseleri)

el-Mihrâb (GitHub: muhibbimnz-ctrl/el-mihrab). **Her sohbette yalnız bir kitap.** Alt çalışan açılmaz; limit çabuk bitmesin.
Örnek düzey: Penc Genc, İlmü's-sîga, Teysîrü'l-mantık, Mîzân.

## Önce oku (yalnız bunlar)
1. Bu dosya ve `BES-DEVAM.md`. 2. `KOMUT.md`. 3. Üslup için `penc1.txt` veya `tmantik1.txt`'nin başı.
Depo baştan incelenmez. Biten iş yeniden yapılmaz.

## Sıra
| | Anahtar | Kitap | Yapılacak |
|---|---|---|---|
| 1 | hnahv | Hidâyetü'n-nahv | Yazıldı (87 ünite). Baştan sona bir kere okunacak, düzeltilecek, kaydedilip yayınlanacak |
| 2 | mirkat | el-Mirkāt (Fazl-ı İmâm el-Hayrâbâdî) | Asıl metin hazır (`kaynak/mirkat.txt`). Şerh yazılacak, en az 14.000 kelime |
| 3 | sarfmir | Sarf-ı Mîr (Seyyid Şerîf, ö. 816/1413, Farsça) | Baştan, en az 12.000 kelime |
| 4 | fusulekb | Fusûl-i Ekberî (Farsça sarf) | Baştan; müellif ve vefat doğrulanır |
| 5 | ahdari | Muhtasarü'l-Ahdarî (Mâlikî fıkhı) | Metin uygulamada hazır; şerh yazılacak |

Nûru'l-îzâh ayrı işte: `KOMUT-AKAID-FIKIH.md`. Başlamadan `medreseler-veri.js` > `SERH` listesine bak; kitap oradaysa atla.

## hnahv
- `serh/hnahv1–9.txt` okunur; yazma yoktur. Sırayla yaklaşık 20 ünite oku, düzelt, kaydet, `BES-DEVAM.md`'ye “okundu 1–20” diye yaz. Limit dolarsa sonraki sohbet oradan sürer.
- Bakılacaklar: hareke, tercüme, kaide, i‘râb tabloları, soruların tek doğru cevabı. Müellif ihtilafı kesin yazılmasın.

## mirkat
- Teysîr'i ve Îsâgūcî'yi tekrar etme, bağla; terim farklarını tabloyla göster. Kıyas şekilleri ve müveccihât tabloyla; geçerli ve geçersiz misal ayrı. Her aks ve kıyas tek tek denetlenir.
- Şerhler: Kutbî ve Seyyid Şerîf hâşiyesi, Habîsî, Îsâgūcî'nin eski şerhleri (Şâmile). Okunan yerlerin listesi `kaynak/tmantik-serh-notlar.txt`. Müellifin vefatı doğrulanır.

## Kurallar
- Asıl metin eksiksiz; hâşiye, dipnot, naşir önsözü alınmaz. archive.org kabuktan kapalıysa bulut tarayıcıyla `https://archive.org/download/KİMLİK/page/n5_w1500.jpg`. Hazır OCR'a güvenilmez.
- **Dipnot şartı (kullanıcı, 24 Aralık 2026):** Yeni eser şerhlere göre yazılır, kafadan yazılmaz. Şerhten alınan her bilgi `[^n]` ile işaretlenir, yeri öbek sonunda `ky: Müellif, Eser, cilt, sayfa | ne alındı` ile verilir. Şerhte bulunmayan izah yazılmaz; yalnız sade misal ve i‘râb tablosu bizdendir. Türkçe güzel ve açıklayıcı olur.
- hnahv'de dipnot: `python3 tools/medreseler/dipnot_hnahv.py serh/hnahvN.txt yerler.txt` parantezli atıfları çevirir. Molla Câmî sayfası, `metin/cami.json` içinde sözden **sonra** gelen ilk `[c/ s]` işaretidir.
- Yalnız gözle okunan şerhe atıf. Latin harfli okunuş hiçbir yerde yok. “Sen” hitabı.
- Çekimler `cekim.py`/`hint.py` ile. Şerh dosyaları `<kitap>0–9.txt` (tek rakam).
- Yazan bir kere baştan sona okur; ikinci kontrol yok. Okunmayan ünite “okundu” denmez.
- Birkaç ünitede bir derle (`serh.py <kitap> --fark`), kaydet, `bes-kitap` dalına gönder, `BES-DEVAM.md`'yi işaretle.

## Kitap bitince
1. `python3 tools/medreseler/kayit.py <kitap> <raf> <dil> "<ad>" "<Arapça ad>"`; `pdf_serh.py`; `dene.py <kitap>`.
2. Son `main`'i birleştir; `medreseler.html` ve `sw.js` içindeki `?v=` numaralarını ve `sw.js` sürümünü yükselt; README'ye not düş.
3. Kullanıcı onay sorulmadan `main`'e yayınlanmasını istedi (24 Aralık 2026).
4. Kısa özet: ünite, şerh kelimesi, âyet, temrin, soru, PDF sayfası; kullanılan şerhler; hocaya sorulacaklar. Sıradaki kitabın komutunu ver.

## Hocaya sorulacaklar (biten kitaplar)
Ayrıntı `kaynak/<kitap>-notlar.txt`.
- **penc:** mechûl mâzîde «قُلْنَ» / «قِلْنَ»; ظ ذ ث ile ط د ت mahreçlerinin Şâfiye'ye ters verilmesi; «بَارِعٌ»in imâleye engel misali sayılması; «الموءودة»nin «الوائدة» diye yorumlanması; müellif nisbeti.
- **tmantik:** muttasıla sâlibe misalinin aslında mûcibe olması; kuyuya düşen farede yirmi / otuz kova; “Hintli insan” hâssa mı araz-ı âm mı; Urduca harekeyi bilen biri görmeli.
- **siga:** «رَهِبَ يَرْهَبُ»nün fetaha bâbından sayılması; şemsî harflerde ت ve ث eksikliği; s. 66, 74, 85, 103, 104'teki kıyasla yapılan tashihler; «أَئِمَّة» kıraati.
