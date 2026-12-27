# Sıradaki iş: kitaplar tek tek (Dünya Medreseleri)

> **Bağlayıcı:** Mukaddimeye "hoca görmedi, hocaya danışın, yapay zekâ ile yapıldı" gibi sözler ve açık sorular yazılmaz; açık yer kendi dipnotunda belirtilir. Kural: `KOMUT-MUKADDIME.md`.

el-Mihrâb (GitHub: muhibbimnz-ctrl/el-mihrab). **Her sohbette yalnız bir kitap.** Alt çalışan açılmaz; limit çabuk bitmesin.
Örnek düzey: Penc Genc, İlmü's-sîga, Teysîrü'l-mantık, Mîzân.

## Önce oku (yalnız bunlar)
1. Bu dosya ve `BES-DEVAM.md`. 2. `KOMUT.md`. 3. Üslup için `penc1.txt` veya `tmantik1.txt`'nin başı.
Depo baştan incelenmez. Biten iş yeniden yapılmaz.

## Sıra
| | Anahtar | Kitap | Yapılacak |
|---|---|---|---|
| 1 | hnahv | Hidâyetü'n-nahv | **Bitti, yayında** (24 Aralık 2026); dokunma |
| 2 | mirkat | el-Mirkāt (Fazl-ı İmâm el-Hayrâbâdî) | **Bitti, yayında** (24 Aralık 2026); dokunma |
| 2b | nuhbe | Nüzhetü'n-nazar (İbn Hacer) | **Bitti, yayında** (24 Aralık 2026); dokunma |
| 3 | sarfmir | Sarf-ı Mîr (Seyyid Şerîf, ö. 816/1413, Farsça) | **Bitti, yayında** (24 Aralık 2026); dokunma |
| 4 (sıradaki) | fusulekb | Fusûl-i Ekberî (Farsça sarf) | Baştan; müellif ve vefat doğrulanır |
| 5 | ahdari | Muhtasarü'l-Ahdarî (Mâlikî fıkhı) | **Bitti, yayında** (26 Aralık 2026); dokunma. Düzen: `KOMUT-RUMUZLU.md`, durum: `DEVAM-AHDARI.md` |

Nûru'l-îzâh ayrı işte: `KOMUT-AKAID-FIKIH.md`. Başlamadan `medreseler-veri.js` > `SERH` listesine bak; kitap oradaysa atla.

## fusulekb
- Fusûl-i Ekberî, Farsça sarf. Müellif ve vefat tarihi kaynaktan doğrulanır. Asıl metin henüz yok: baştan, eksiksiz yazılır; en az iki nüsha karşılaştırılır. Raf `sarf`, dil `fa`.
- Sarf-ı Mîr, Penc Genc, İlmü's-sîga ve Mîzân'da anlatılanı tekrar etme, bağla. Çekimler `cekim.py`/`hint.py` ile. Şerh en az 12.000 kelime, dipnotlu.
- Kolaylık: `sarfmir_kur.py` Farsça kelimeleri `kaynak/sarfmir-soz.txt` sözlüğünden harekeler, `{tip kök anahtar 1-3}` ile çekim dizer, `{{KISALTMA sayfa|ne alındı}}` ile dipnot kurar; yeni kitaba kopyalanıp uyarlanabilir. Radî ve İbn Cinnî'nin sayfalı metni OpenITI'nin raw.githubusercontent.com adresinden okunabilir.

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
- **mirkat:** «الغيم والغيث»in müterâdif misali oluşu; «المركب التقييدي كـ في الدار»da «غير» düşmüş olabilir; munfasıla neticesinde «كل د ز» yerine «كل ج ز»; «قتل السارق» yerine «قطع» ihtimali; iki Farsça beytin yeri; dijital sayfa numaralarının basılı nüshayla karşılaştırılması.
- **hnahv:** Molla Câmî sayfa numaraları uygulamadaki dijital metinden, basılı nüshayla karşılaştırılmalı; s. 30 “ilk dokuz” fiil; s. 56 «مَا أَنْتَ إِلَّا قَائِمًا»; s. 77 ism-i mef‘ûl misalinde «أَمْسِ»; s. 90 nefy misalinin nehy oluşu; s. 113–114 olumsuzdan sonra «بَلْ»; s. 124 «لَا أَفْعَلُ هَذَا قَطُّ».
- **nuhbe:** kötü hâfıza tarifinde «كإصابته» / «أن لا يكون غلطه أقل من إصابته»; «أعراض» / «أغراض الدنيا»; İsrâ bahsinde «من جانبه» / «في حياته»; özel isimlerin harekesi; 20. ünitede bulaşma bahsinin kürsüde anlatılışı; dijital sayfa numaralarının basılı nüshayla karşılaştırılması.
- **sarfmir:** s. 29 «وَسُمَ يَوْسُمُ» damga misalinin aslında «الوسامة» olması ihtimali; mechûlde ötreli «قُلْنَ»; s. 32 hafif nûnda «لِيَبِيعِنْ»; s. 35 “yedi lafız” / “beş lafız”; s. 40 «اُرْخُونَ», s. 43 «وأي»de “mefrûk”, s. 45 «مَجْزِر» ve s. 66 «يَحْيَى» tashihleri; s. 43 «زَأَرَ يَزْئِرُ»; s. 68 Meryem 25'in Hamza okuyuşuyla ve mâzî gibi açıklanması; s. 72 «ذَهَبَ بِهِ» / «ذُهِبَ بِهِ»; Farsça harekelere Farsça bilen biri bakmalı; Radî ve İbn Cinnî sayfa numaraları dijital metinden.
