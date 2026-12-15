# Osmanlıca dersleri — çalışma notları
Çalışıyor: yok. Sayfa `osmanlica-unite.html` (Diller › Osmanlıca). Üretmek için `python3 tools/osmanlica/kur.py`.

## 2026-12-15: baştan kuruldu
Eski A1 üniteleri (a1-01…03, Sonnet ile yazılmıştı) kullanıcı isteğiyle tamamen silindi. Yeni düzen A1/A2 değil, **sıfırdan metin okumaya 6 bölüm, 50 ünite** (harita: `tools/osmanlica/harita.py`):
I Harfler ve Yazı (1–9) · II Türkçe Ekler (10–22) · III Arapça Unsurlar (23–33) · IV Farsça Unsurlar (34–38) · V Metin Okuma (39–46) · VI Rik'a Yazısı (47–50, 15 Ara 2026'da eklendi).
Sıra: MEB Osmanlı Türkçesi programı ve İÜ AUZEF «Osmanlı Türkçesi» ders kitabının düzeni (yazı → Türkçe ekler → Arapça → Farsça → ebced/metin).

## Biçim (Selîka ile aynı sayfa, aynı veri)
- Ünite betiği `tools/osmanlica/u_NN.py` → `data/osmanlica-ders/u-NN.json`. Yardımcılar ve denetim `ortak.py` (satır biçimleri dosyanın başında).
- Cümle = `[osmanlıca, okunuş, bugünkü Türkçesi]`; Türkçesi okunuşla aynıysa boş bırakılır. Ses: okunuş tarayıcının Türkçe sesiyle okunur, bu yüzden **okunuştaki kelime sayısı Osmanlıca ile aynı olmalı** (denetim yakalar).
- Her ünite: giriş 5+, kaide açıklaması + 1–3 tablo + kartlar + notlar + 10 örnek, boşluk 8, seçim 8, diyalog 1–2 (12 satır), eşleştirme 6, okuma 3 paragraf + 5 soru, kurma 4, 20 kelime (köken: Türkçe/Arapça/Farsça), hikâye 7 paragraf + 7 soru + özet. Doğru şık hep ilk.
- Yazım usulü: ye `ی`, kef `ك`; sağır kef `ڭ` metinlerde gösterilir, gef `گ` gösterilmez (ك). Soru eki şimdilik ayrı (`وار می`); 9. ünitede bitişik yazılışı da (`وارمی`) öğretilecek — tanıklarda ikisi de var.
- Hikâye kadrosu: Sahaf Ahmed Efendi (İstanbul), eşi Fatma Hanım, oğlu Ali (7 yaşında, mektebe yeni başladı), kızı Ayşe, Dede (köyde), Nine (tepedeki evde), Hoca Efendi (mektep).

## Doğrulama (kullanıcı kuralı: hiçbir şey hafızadan yazılmaz)
- Kaideler her ünitenin başındaki yorumda adı geçen kaynaktan alındı: İÜ AUZEF ders kitabı (kevserhavuzu.com/documents/1-osmanli-turkcesi-185.pdf), Ankara Üniv. açık ders «Osmanlı Alfabesi» (acikders.ankara.edu.tr/mod/resource/view.php?id=88514, 88515, 88544), Anadolu Üniv. «Osmanlı Türkçesi» 1. ünite.
- **Yazım tanığı:** `tools/osmanlica/kaynak/tanik.json` — gerçek Osmanlıca metinlerde geçen ~33.000 yazım (UD_Ottoman_Turkish-BOUN iki yazılı treebank + OpenITI Osmanlıca baskı satırları). `python3 tools/osmanlica/ara.py kelime` Latin okunuştan tanıklı yazımı, `ara.py -o یازیم` bir yazımın tanığını gösterir. Yeniden kurmak: `kaynak/kur_tanik.py`.
- Her ünite çalışınca `tools/osmanlica/kontrol/u-NN.txt` yazılır: tanıklarda **geçmeyen** yazımlar (yanlış şıklar hariç). Bunların çoğu tanıklı bir köke düzenli ek almış biçimlerdir; geri kalanı **kontrol edilecek** (ör. قیز، قارداش، ننه، ایپ، شیشه).

## Durum
- Açık: Ünite 1–9 = **Bölüm I tamam** (alfabe, bitişme, elif, he, vav, ye, kalın-ince ünsüzler, kef çeşitleri, kalıp yazılışlar + sayılar + soru eki).
  - 7 kaynak: Ankara 88544 (ق/ك، غ/ك، ط/ت çiftleri, طاغ، صرچه/سرچه) + AUZEF (ص، ط، h=ه). 8 kaynak: Keleş, «Osmanlı Türkçesinde Kâf Harfi» (dergipark cuid 865033) — 5 çeşit. 9 kaynak: AUZEF (ناصل، نیچون، كبی، آرتق، قوزی/قوری، sayılar, bitişik soru eki آزمی).
  - Soru eki metinlerde hâlâ ayrı yazılıyor (okunuş kelime sayısı denetimi yüzünden); bitişik biçim 9. ünitede tablo ve okumada öğretildi.
- **Bölüm VI Rik'a:** üniteye `hat="rika"` konunca sayfa Osmanlıca metni Aref Ruqaa (vendor/fonts, SIL OFL) ile gösterir, sol altta «Nesih ile göster» düğmesi çıkar (tercih `os.nesih`). Tabloda hücre `ن:` ile başlarsa nesih gösterilir. Yazı tipinde ڭ yok → rik'a ünitelerinde sağır kef düz ك yazılır. Kaynaklar: TDV «Rik'a (Osmanlı)», Mehmet Kanar 2022 (AJIS 16, doi 10.54614/AJIS.2022.1060122: harf harf notlar — ha/sad, sondaki te/nun, ze kısa eğik çizgi, nun noktası yerine çentik, ye noktası kayar, dal/fe/he ezber, birleşmeyen harfler bağlanır). Açık: 47, 48 (Kanar makalesi dergipark article-file/2201170 — doi adresi kumar sitesine yönleniyor, kullanma — ha/sad, sonda te/nun, ze, nun çentiği, noktalar sola, kaf noktası çizgi, ezber ده/افندی; hikâye: Kemal Bey'in evinde ilk ders). 49 de açık (Kanar: bitişmeyen harflerin bağlanması, بوكون/اولوب tek çekiş, اجرا، باشه، اهمیتی، امكانی; yazı tipi bu bağlamaları gösteremez — notta söylendi). 50 de açık → **Bölüm VI tamam.** 50 kaynak: mektup bölümleri (Derdiyok 1999, Çakır 2005 — dergipark article-file/3711639), TDV «Elkâb»; hikâye: büyük dede Mehmed Efendi'nin Bâbıâli'den babasına mektubu, Ali dedesine rik'a ile yazıyor. سعادتلو tanıksız (kontrol edilecek). Rik'a kelimeleri yazı/hat terimleri seçilsin (Bölüm II ile çakışmasın; çakışırsa kur.py u-47'de durur).
- Bölüm II açık: 10 «Çokluk Eki» (kaynak AUZEF 3. ünite: ekler kendine özgü yazılır, ـلر, he ile biten kelimede ek ayrı).
- Açık: 11 «Hâl Ekleri I» (AUZEF: ـی/ـیی، ـه/ـیه، ـده، ـدن; benzeşme yazılmaz). Hikâye sırası: 9 mektup → 10 bayram çarşısı → 11 köye yolculuk (yaz, köyde).
- Açık: 12 «Hâl Ekleri II» (ilgi ـڭ/ـنڭ — Bölüm II'de sağır kef ڭ ile; vasıta ایله/ـله/ـیله; eşitlik ـجه). 12'nin hikâyesi: köyde Nine'nin mutfağı.
- Açık: 13 «İyelik Ekleri» (AUZEF: ماصه‌م…ماصه‌لری; ünsüzden sonra ünlü yazılmaz; 3. kişiden sonra n, i yazılmaz: قلمنی; bitişmeyen harften sonra ی: دفترینی). Hikâye: köyde Dede'nin bahçesi.
- Açık: 14 «Zamirler ve İşaret Sözleri» (AUZEF; bana/sana/ona Bölüm II usulüyle بڭا، baskı yazılışı بكا notta). Hikâye: köyden veda, İstanbul'a dönüş (yüzük, saat yadigâr). İstanbul = استانبول (tanık 3).
- Açık: 15 «İsimden Yapım Ekleri» (AUZEF; -lu/-lü örneği verilmedi, kaynak yalnız -lı/-li gösteriyor). Hikâye: İstanbul'da mahallenin esnafı. Yazım: ی'den sonra ZWNJ yok (علینڭ، علییه), he'den sonra var (ننه‌یه).
- Açık: 16 «Fiil: Mastar, Emir, Olumsuzluk» (AUZEF). Hikâye: mektebe dönüş, Hoca Efendi; yeni kişi: Ali'nin sınıf arkadaşı Hasan. Tanıkta olmayan yazımlar için Wiktionary (kaikki.org Ottoman Turkish) bakıldı: tebeşir = تباشیر.
- Açık: 17 «Geçmiş Zaman» (AUZEF ـدی/ـمش; kişi ekleri tanıkla: كلدیڭز tanıklı, كلدڭز değil; ـمشم… tanıksız, öğretilmedi). Hikâye: Dede'den mektup (köye kış, buzağı Yıldız, Dede hasta olmuş).
- Açık: 18 «Şimdiki ve Geniş Zaman» (AUZEF; olumsuz geniş tanıkla ـماز/ـمز). Hikâye: sahaf dükkânında bir gün, yazma arayan müşteri. raf = رف (6. ünite).
- Açık: 19 «Gelecek, Şart, Gereklilik» (AUZEF; -malı kişi ekleri öğretilmedi). Hikâye: Dede ile Nine İstanbul'a misafir geliyor. Düzeltme: «eve» = اوه (ایوه yanlıştı; u-15, u-16'da düzeltildi).
- Açık: 20 «Fiilimsiler» (AUZEF). Hikâye: Dede ve Nine ile Boğaz vapur gezisi. dalga = طالغه, doğru = طوغرو (u-13 ve u-48'deki دوغرو düzeltildi).
- Açık: 21 «Ek-fiil ve Soru». AUZEF PDF'inde ek-fiil bölümü yok (0–200.000 tarandı); kaideler yalnız tanık derleminden: ایدی/ایمش/ایسه ayrı, ـدر bitişik (ve ayrı), bitişikte ی (اولسه یدی، میدی), میم/میز/میدر. ایسه‌م، ایسه‌ڭز tanıksız → kontrol edilecek. Hikâye: Dede'nin askerlik hikâyesi, iskelede uğurlama.
- Açık: 22 «Türkçe Metin Okuma» (tekrar: kökü bul, ekleri ayır; masal «Karınca ile Serçe» Nine'nin mektubunda). karınca = قرنجه (Redhouse), ambar = انبار. → **Bölüm II tamam.**
- Açık: 23 «Arapçaya Mahsus Harfler ve Hemze» (AUZEF 1.2: ث=s, ح/خ=h, ذ/ظ=z, ض z/d, ع başta ünlü; Ankara 88514: hemze başta elif, ortada elif/vav/diş, sonda düşer). Tanıkta مامور/مومن ve ابتدا/ابتداء ikişer yazım → notta. Tanıksız ama düzenli: قیمیلدامایان، قاووشور، طات، دیش (kontrol edilecek). Hikâye: mektepte yeni harfler (Hoca, Ali, Hasan), akşam Kemal Bey sahafta.
- Açık: 24 «Hareke, Şedde, Tenvin, Med». Kaynak: AÖF Osmanlı Türkçesi I (yayın 2381) 1. ünite (hareke, tenvin elifi, med, şedde; Türkçede harf iki kez), AÖF TDE103U 5. ünite (iki üstün ء/ة/ى dışında elif üstüne), MEB 10. sınıf (محرّم، مرهم، ملّت), Ankara 88517 (آ), Sakarya S. Yılmaz hafta 7 (اللی، بللی; cezm/şedde imlada yok). Hikâye ve kelimelerde şedde işareti konmadı (vurgu harf işaretini kelime böler). meselâ/dâimâ okunuşu doğrulanmadı → kullanılmadı. Hikâye: harekeli kitap, akşam sahafta harekesiz baskı. Kelime çakışması: دقت (48), صحت (50) alınamadı.
- Durum (15 Ara 2026): açık 1–24 ve 47–50 (28 ünite). Sıradaki: **Ünite 25 «Tâ-yı Merbûta, Elif-i Maksûre, Harf-i Ta'rîf»** (حقیقةً gibi ة'lı tenvin oraya bırakıldı). Hikâye kadrosuna eklenenler: Hasan (Ali'nin sınıf arkadaşı), Kemal Bey (eski Bâbıâli kâtibi, rik'a hocası), büyük dede Mehmed Efendi (Ahmed Efendi'nin dedesi, mektubu 50'de).
- Yeni ünite: `u_NN.py` yaz → `python3 tools/osmanlica/kur.py` → `diller.html`'deki «N ünite açık» yazısını ve `sw.js` sürümünü artır. Mevcut ünite değişirse `kur.py` içindeki `SURUM`'a o ünitenin sayısını artır.
- Kullanılmış 120 kelimenin listesi ünite JSON'larında; denetim önceki ünitelerde geçen kelimeyi yeniden «20 kelime»ye almaz.

- -madan/-meden yazılışı tanıkla: اویانمادن، ویرمه دن، كورولمه‌دن (he düşmez); olumsuz + -dı/-mış'ta he düşer (اوشومدی، اینممش).
- Kelime çakışması: kur.py her üniteyi kendinden küçük numaralılarla karşılaştırır; 48–50 Bölüm II'den sonra çalıştığı için yeni Bölüm II ünitesine kelime seçerken `python3 /tmp/kul.py` benzeri bir kontrolle 47–50'deki kelimeleri de dışarıda tut.
