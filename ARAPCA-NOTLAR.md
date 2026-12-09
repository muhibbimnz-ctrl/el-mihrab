# Selîka — Arapça ders kitabı · çalışma notları

Çalışıyor: yok

Yeni bir sohbette Arapça ünite yazmaya devam etmek için önce bu dosyayı oku.

## Nerede ne var
- **Sayfa:** `arapca-unite.html` (Diller › Arapça › Selîka). Elle düzenleme: `tools/arapca/_govde.html`'i değiştir, sonra `python3 tools/arapca/sayfa_kur.py` çalıştır (CSS'i `ingilizce-unite.html`'den alır).
- **Harita:** `data/arapca-ders/harita.json`, `tools/arapca/harita.py` ile kurulur. 8 seviye, 174 ünite: Elifbâ (6), A1, A2, B1, B2, B2+, C1, C2 (her biri 24). Ünite adları (Türkçe + Arapça) ve gramer konuları `harita.py` içinde.
- **Ünite verisi:** `data/arapca-ders/<id>.json`. Kaynağı `tools/arapca/<id>.py` (ör. `e_01.py`, `a1_01.py`). Çalıştırınca denetler, JSON'u yazar, haritada üniteyi açar.
- **Denetim:** `tools/arapca/denetle.py`, seviye ölçüleri `OLCU` içinde.
- **Örnek ünite:** `tools/arapca/e_01.py`.
- **Ses:** Cihazda Arapça ses varsa o; yoksa `api/ses?d=ar&v=f|m` (Zariyah kadın, Hamed erkek). Diyalogda `kisiler` değeri çiftse kadın, tekse erkek sesi.
- **Harekeler:** Elifbâ–B1 her zaman tam harekeli gösterilir. B2'den itibaren üst çubukta "Harekeler: Kısmi/Tam" düğmesi çıkar; Kısmi'de ekranda harekeler kalkar (şedde ve kelime sonu tenvin kalır). Seslendirmeye her zaman verideki metin gider; bu yüzden B2 ve sonrasında da metinleri **tam harekeli** yaz.
- **Okunuş:** Elifbâ–B1 arasında dolu (2026-12-09: kullanıcı «A2'den B1'e kadar okunuşları yaz» dedi; `denetle.py` OKUNUSLU = e, a1, a2, b1). B2'den itibaren okunuş alanları `""` olmalı; sayfa okunuş düğmesini gizler.

## Her ünitede olması gerekenler (denetim bunları zorunlu tutar)
- Giriş: en az 5 cümle `[arapça, okunuş, türkçe]`.
- Dilbilgisi: açıklama (HTML, Türkçe), 1–3 tablo, isteğe bağlı kartlar ve notlar, 10 örnek cümle.
- Alıştırma A (boşluk, `___` ile) ve B (hangisi doğru, `neden` dolu): 8'er soru.
- Diyalog: Elifbâ'da 1 (en az 8 satır), A1'de 2 (en az 12 satır), A2+ 2 (en az 14 satır). `[kişi, ar, ok, tr]`.
- Eşleştirme 6 çift, okuma 3 paragraf + 5 soru, kurma 4 cümle (`parca` doğru sırada, `sahte` 2 blok).
- 20 kelime: `k, kok (ör. "ك ت ب"; edatlarda "—"), ok, t, tr, tanim (Arapça), tanimTr, ornek, ornekOk, ornekTr`, gerekirse `bicim` (ör. müennes biçim). Kelime önceki ünitelerde geçmemeli (harekesiz karşılaştırılır).
- Hikâye: 6–8 paragraf, 20 hedef kelimenin hepsi geçmeli, 7 soru ve özet kurucu. Kelimeler harekesiz aranır; önekler (و ف ب ل ك س ال لل) ve zamir sonekleri, tenvinli elif, tâ merbûta→ت otomatik tanınır.
- Hikâye uzunluğu (kelime): Elifbâ 90–230, A1 330–450, A2 380–500, B1 430–560, B2 470–620, B2+ 500–650, C1 520–700, C2 550–750. Okuma en az: Elifbâ 45, A1 70, A2 100, B1 130, B2 150, B2+ 170, C1 190, C2 210. (2026-12-09: kullanıcı «hikâyeler kısa olmasın, Farsça kadar olsun» dedi; A1 ve sonrası Farsçayla aynı. A1-01…08 eski ölçüyle, 180–320 arası yazıldı; betikleri yeniden çalıştırılırsa denetimden geçmez.) Pratik: 8 paragraf × ~45 Arapça kelime; ilk taslak genelde ~300 çıkıyor, baştan uzun yaz. A2'de taslaklar tahminin ~%20 altında çıktı: her paragrafı 5–6 cümle yaz; okuma parçasını 3 × 4 cümle yaz (yoksa 85–90'da kalıyor).
- **Doğru cevap her zaman ilk şıktır (`d: 0`)**; sayfa şıkları kendisi karıştırır.
- Elifbâ–B1: 2+ harfli her Arapça kelimede en az bir hareke olmalı (denetim yakalar). Farsça ی/ک yasak.

## Okunuş işaretleri
â î û uzun ünlüler · s ث ve ص ve س · z ذ ظ ز · d ض · t ط · h ح ve ه · ḫ خ · ' ع ve ء · ğ غ · q ق · ş ش · c ج. Tam i'râbla okunur (bâbun), harf-i tarifte asimilasyon gösterilir (aş-şamsu, fi'l-bayti).

## İçerik ilkeleri (kullanıcının istekleri)
- Tamamen **fasîh**; lehçe ünitesi yok. B1 sonuna kadar tam hareke.
- Yön gösteren silsileler: **Medine Üniversitesi** (özellikle), el-Arabiyyetü beyne Yedeyk, FSMVÜ. Başka kaynaklar da kullanılabilir. Nahivden sarfa eksiksiz bir sıra.
- Fazla dinî içerik istemiyor; Oxford gibi üniversitelerdeki iletişimsel yöntem esas: konular gündelik hayat, şehir, iş, bilim, kültür. İslami çizgiye aykırı içerik yok.
- Metinler, diyaloglar, hikâyeler özgün yazılır; kitaplardan metin kopyalanmaz.
- **Hikâyeler hep Yusuf olmasın** (kullanıcı, 2026-12-09): diyaloglar kadroyla sürer; hikâyelerin yaklaşık yarısı başka özgün metinler (masal, başka ülkeden kişiler, Cuha gibi halk hikâyesi anlatımları).

## Hikâye kadrosu
- **Yusuf:** İstanbullu genç, Amman'da (Ürdün Üniversitesi) Arapça okuyacak.
- **Ailesi:** babası tüccar, annesi öğretmen, küçük kız kardeşi Zeynep.
- **Selmâ Hoca:** İstanbul'daki kursta Ammanlı Arapça hocası.
- A1-01'de Yusuf Amman'a varır. Amman'daki kişiler A1'de tanıtılıyor (bkz. Yapılanlar).

## Sıra
Elifbâ 1–6 → A1 1–24 → A2 → B1 → B2 → B2+ → C1 → C2. Her yeni oturum 12'şer ünite.

## Yayın
`tools/arapca/yayin.sh "mesaj"`: sw.js sürümünü +1 yapar, commit eder, main ve kadem dallarına push eder.
Bir ünite: `python3 tools/arapca/a1_01.py && tools/arapca/yayin.sh "Selîka A1 Ünite 1"`.

## Yapılanlar
- 2026-12-08: Çatı kuruldu (sayfa, 174 ünitelik harita, denetim, Diller'de Selîka kutusu, sw.js). E-01 (ا ب ت ث, üç hareke), E-02 (ج ح خ د ذ, sükûn; dedesinin evi, dayısı kuyumcu), E-03 (ر ز س ش, uzun ünlüler; çarşı, arkadaşı Ahmet, Zeynep'in mektubu) yazıldı.
- 2026-12-08: E-04 (ص ض ط ظ ع غ, tenvin; uçakta Ammanlı **Ebû Hâlid** ile tanışma, telefon numarası verdi), E-05 (ف ق ك ل م ن, lâm-elif, şedde; Amman'a varış, öğrenci yurdu, oda arkadaşı **Mâzin**: Akabeli, mühendislik öğrencisi) yazıldı. Denetimde `SERBEST` kümesi: لا ال لل الله harekesiz yazılabilir (harf gösterimi).
- 2026-12-08: E-06 (ه و ي, hemze, ة, ى, şemsî-kamerî, vasl; cuma günü şehir merkezi, Roma tiyatrosu, eski kahvehane, annesinin telefonu) yazıldı. **Elifbâ tamam.** Mâzin'in annesi yurda yemek gönderiyor (A1'de kullanılabilir).
- 2026-12-08: A1-01 Selam ve Tanışma (şahıs zamirleri, isim cümlesi, اِسْمِي) yazıldı. Yeni kadro (Ürdün Üniversitesi Dil Merkezi, başlangıç sınıfı): **Hind Hoca** (الأُسْتَاذَةُ هِنْدُ), **Leylâ** (Malezyalı, sonra eczacılık okuyacak; babası doktor, annesi mühendis, kardeşi Ömer), **Dâvûd** (Senegalli, yurtta 3. kat; Yusuf 2. kat), **Maria** (İspanyol), **Kenji** (Japon, emekli mühendis). Yusuf'un sınıfı 2. katta.
- 2026-12-08: A1-02 Nerelisin? (nisbe, soru kelimeleri) yazıldı. Yeni: **Ahmed** (İskenderiyeli Mısırlı, yurtta komşu); Yusuf'un dedesinin kökeni Kafkasya; Maria Granadalı; Kenji Körfez'de 10 yıl mühendis olarak çalışmış. Hind Hoca'nın sınıfı «küçük bir dünya».
- 2026-12-08: A1-03 Sınıfta (işaret zamirleri, belirli/belirsiz, هٰذَا قَامُوسٌ / هٰذَا القَامُوسُ جَدِيدٌ) yazıldı. Hikâye: Kenji gözlüğünü arıyor, başının üstünde çıkıyor; Yusuf silgisini unutuyor. Sınıfta duvarda Arap dünyası haritası ve Petra resmi var; ders 8'de başlar.
- 2026-12-08: A1-04 Ailem (iyelik ekleri, isim tamlaması, أَبُوهُ/أَخُوكَ, künye) yazıldı. **Ebû Hâlid = Mâzin'in amcası** (emekli banka memuru, Amman'da); eşi **Ümmü Hâlid**; oğulları **Hâlid** (evli mühendis, hep meşgul) ve ikiz torunlar **Ömer ve Ali** (6 yaş). Mâzin'in ailesi Akabe'de: babası limanda memur, annesi ev hanımı (maklube ustası), kız kardeşleri **Sâra** (lise) ve **Rîm** (küçük); teyzesi **Suâd** İrbid'de öğretmen. Ebû Hâlid'in sözü: «Ev taş değildir, ev sevgidir.»
- 2026-12-08: A1-05 Meslekler (müzekker-müennes, فَعَّالٌ meslek kalıbı) yazıldı. Yeni: fırıncı **Ebû Sâmî** (oğlu Sâmî doktor, kızı Ranâ avukat), taksici **Mahmûd** (işsiz mühendis), hastanede hemşire **Nûr** (babası Ürdün Vadisi'nde çiftçi, kardeşi İrbid'de marangoz), Dâvûd'un ailesi (babası çiftçi, annesi hemşire, ağabeyi polis, küçük kardeşi marangoz, kız kardeşi Âişe Fransızca gazetede gazeteci; Dâvûd hukuk okuyacak). Leylâ eczacı olmak istiyor. **Yusuf tercüman olmaya karar veriyor** (Ebû Hâlid'in önerisi: «halklar arasında köprü»). Ebû Hâlid 30 yıl bankada çalışmış.
- 2026-12-08: A1-06 Evim (harf-i cer + mecrûr, yer zarfları, فِي الغُرْفَةِ سَرِيرٌ) yazıldı. Yurt: Yusuf ile Mâzin aynı odada (2. kat), Yusuf'un yatağı pencere yanında; aralarında Ümmü Hâlid'in hediyesi kırmızı halı; 1. katta öğrenci salonu; dam Yusuf'un en sevdiği yer. Ebû Hâlid'in evi Cebel Amman'da, beyaz taştan, iki katlı, damlı; önünde zeytin ağacı.
- 2026-12-08: A1-07 Eşyalar ve Renkler (na't uyumu, أَفْعَلُ/فَعْلَاءُ, tenvinsiz renkler) yazıldı. Hikâye: Zeynep'in doğum günü için mavi elbise (20 dinar), beyaz şapka, sarı çorap; Maria'nın kırmızı atkısı (Granada/El Hamra), Leylâ'nın yeşil şemsiyesi, Kenji'nin sakin renkleri. Okuma: Ürdün bayrağı (siyah-beyaz-yeşil, kırmızı üçgende 7 köşeli beyaz yıldız).
- 2026-12-08: A1-08 Sayılar ve Yaş (1–10, كَمْ + tekil mansûb, ters uyuma giriş) yazıldı. İkizlerin 7. yaş günü (Ebû Hâlid'in evinde, 9 çocuk, 7 mum); Yusuf 20 yaşında; Amman'da 1 yıl dil merkezi + 4 yıl üniversite = 5 yıl kalacak. Okuma: rakamların hikâyesi (Hindistan → Araplar → Hârizmî → Avrupa, sıfır).
- 2026-12-09: A1-09…24 yazıldı. **A1 tamam.** Hikâyeler: 09 Kampüs gezisi, banktaki cüzdan Kenji'nin (torununun Fuji fotoğrafı) · 10 *Fener bekçisi Sâlim'in torunu Hâle'ye mektubu* (Kızıldeniz, balıkçı Râşid amca) · 11 *Şamlı saatçi Ebû Nizâr*, kule saati · 12 Yusuf'un menemeni (soğanlı/soğansız), Ümmü Mâzin'in maklubesi, damda yemek · 13 *Cuha: kokunun bedeli sesle* · 14 Yusuf şehir merkezinde kayboluyor, taksici Mahmûd kaleye götürüyor · 15 *Faslı kardeşler Yâsîn ve Emîne, Fes→Tanca treni* · 16 Dil Merkezi–Mühendislik maçı 3–3 (Kenji antrenör, Yusuf son dakika golü) · 17 *Zeytin ağacı ve dört mevsim* (mavi kuş) · 18 Yusuf hasta: hemşire Nûr, **doktor Sâmî** (Ebû Sâmî'nin oğlu), Leylâ eczane · 19 *Unutkan tarih profesörü Nebîl*, asistan Hudâ, kızı Selmâ'nın 10 Nisan düğünü · 20 Yusuf'un Petra günlüğü (bedevi rehber Süleyman; Dâvûd uyuyakaldı; Kenji eşekte) · 21 *Ahmed'in İskenderiyeli denizci dedesi Hasan* (amcaoğlu Mustafa, Kayıtbay) · 22 Yusuf'un aile ziyareti planı (Mâzin araba kiralıyor; Cebel Amman'da otel) · 23 *Deve ile at* masalı · 24 Aile Amman'da: Ebû Hâlid'in evinde mansaf, Yusuf iki baba arasında tercüman, Hind Hoca A1 belgesini veriyor, Zeynep'in Arapça teşekkürü; «Amman ikinci evim». Yusuf'un planı: dil merkezinden sonra Dil ve Çeviri Fakültesi; yazın babasının ofisinde (Arap tüccarlarla) çalışmak.
- 2026-12-09: A2-01…05 yazıldı (okunuşlu). Hikâyeler: 01 *Nûbeli ressam Nâdiye'nin çocukluğu* (Asvan yakınında köy, kerpiç evlere resim, ninenin timsah masalı, Kahire'deki ressamın fırçası) · 02 Ebû Hâlid Yusuf'u Cebel el-Kal'a'daki çocukluk sokağına götürüyor (fırın → telefon dükkânı, sinema → apartman; 85 yaşındaki berber **Ebû Fâris**; Ebû Hâlid Ümmü Hâlid'i o sinemada ilk kez görmüş) · 03 *Sûse'de «Deniz Radyosu» spikeri Lütfî'nin son günü*, kayıp kedi İnci stüdyoda çıkıyor · 04 Sınıf Vâdi Rum gezisini planlıyor (Yusuf bütçe 30 dinar, Leylâ yemek, Kenji fotoğraf, Maria program; Maria Granada'dan döndü; Dâvûd zamanında gelmekten sorumlu; bedevi kamp **Ebû Sâlih**, «Rum Yıldızları Kampı»; zerb yemeği; dönüşte Akabe) · 05 *Trablus'ta (Lübnan) Kerîm, ninesi Zehra'nın lokantası, burger teklifini reddediyor; yaşlı adam meğer yemek eleştirmeni, 40 yıl önceki hesabı ödüyor*. Diyaloglar: Yusuf–Mâzin dam anıları; Ebû Hâlid ikizlere çocukluğunu anlatıyor; Leylâ artık Ürdünlü bir aileyle kalıyor, Dâvûd futbol takımı kaptanı; Mâzin'in teyzesi Suâd'a İrbid ziyareti (otogar anonsları, Mâzin'in mavi çantası); Kenji künefe sınavı.
- **Sıradaki: A2-06 Otelde** (harita.py: لَمْ + meczum muzâri · لَمَّا · beş fiilde nûnun düşmesi). Plan: Yusuf'un hikâyesi; Vâdi Rum gezisinin dönüşünde Akabe'de otel rezervasyonu kaydedilmemiş, gece Mâzin'in Akabe'deki ailesinde kalıyorlar. Hikâye sırası dönüşümlü: tek numaralı üniteler başka metinler, çift numaralılar Yusuf (A2-07 başka metin: ör. Sudan'da bir köy doktoru). Okunuş A2 ve B1'de dolu.
