# Âmûzeş — Farsça ders kitabı · çalışma notları

Yeni bir sohbette Farsça ünite yazmaya devam etmek için önce bu dosyayı oku.

## Nerede ne var
- **Sayfa:** `farsca-unite.html` (Diller › Farsça › Âmûzeş). Elle düzenleme: `tools/farsca/_govde.html`'i değiştir, sonra `python3 tools/farsca/sayfa_kur.py` çalıştır (CSS'i `ingilizce-unite.html`'den alır, görünüm İngilizceyle aynı kalır).
- **Harita:** `data/farsca-ders/harita.json`, `tools/farsca/harita.py` ile kurulur. 8 seviye, 174 ünite: Elifbâ (6), A1, A2, B1, B2, B2+, C1, C2 (her biri 24). Ünite adları ve dilbilgisi konuları `harita.py` içindeki listede.
- **Ünite verisi:** `data/farsca-ders/<id>.json` (ör. `b1-01.json`). Kaynağı `tools/farsca/<id>.py` (ör. `b1_01.py`). Çalıştırınca denetler, JSON'u yazar ve haritada üniteyi açar.
- **Denetim:** `tools/farsca/denetle.py`, seviye ölçüleri `OLCU` içinde.
- **Örnek ünite:** `tools/farsca/a1_01.py`. Yeni üniteyi bunun biçiminde yaz.
- **Ses:** Cihazda Farsça ses varsa o kullanılır; yoksa internet sesi (`api/ses?v=f|m`: Dilara / Farid). Diyalogda `kisiler` değeri çiftse kadın, tekse erkek sesi.

## Sıra (kullanıcının isteği)
**Önce B1 yazılacak:** b1-01'den b1-24'e. Sonra B2, B2+, C1, C2 ve en son Elifbâ, A1 (a1-02'den itibaren) ve A2.
Hazır olan: Elifbâ 1–6, A1 1–24, A2 1–24, B1 1–24, B2 1–24, B2+ 1–6.
**Kaldığım yer:** sıradaki ünite **b2p-07 (B2+ · Medeniyet / تمدن — Arapça ikilemeler ve terkipler)**. B2+ ölçüleri: hikâye 500–650, okuma en az 240 kelime (denetim sayımı tahminden ~%25 düşük: hikâyeyi 8 paragraf × ~80 kelime, okumayı 3 × ~100 kelime yaz).

## Her ünitede olması gerekenler (denetim bunları zorunlu tutar)
- Giriş: en az 5 cümle `[farsça, okunuş, türkçe]`.
- Dilbilgisi: açıklama (HTML, Türkçe), 1–3 tablo, isteğe bağlı kartlar ve notlar, 10 örnek cümle `[fa, ok, tr]`.
- Alıştırma A (boşluk doldurma): 8 soru, `___` ile. Alıştırma B (hangisi doğru): 8 soru, `neden` alanı dolu.
- 2 diyalog: her biri en az 14 satır `[kişi, fa, ok, tr]`, başlık ve durum açıklaması.
- Eşleştirme: 6 çift `[ifade, cevap]`.
- Okuma: 3 paragraf `[fa, tr]` ve 5 soru. B1'de en az 200 kelime.
- Kurma: 4 cümle (`parca` doğru sırada, `sahte` 2 yanlış blok).
- 20 kelime: `k, ok, t, tr, tanim (Farsça), tanimTr, ornek, ornekOk, ornekTr`, gerekirse `bicim` (hikâyede geçen ekli biçimler, ör. `["کتاب","کتاب~ها","کتابم"]`). Kelime önceki ünitelerde geçmemeli.
- Hikâye: 6–8 paragraf. B1'de 430–560 kelime. 20 hedef kelimenin hepsi geçmeli. 7 soru ve özet kurucu.
- Yazım: yarım boşluk için `~` yaz (`می~روم`, `کتاب~ها`). Arapça ي/ك otomatik ی/ک yapılır. Sorularda ve şıklarda doğru cevap her zaman `d` ile gösterilir; sayfa şıkları kendisi karıştırır.

## Okunuş işaretleri (her yerde aynı)
â (آ, uzun a) · a (kısa ـَ) · e (kısa ـِ ve izafe: `ketâb-e man`; ünlüden sonra `-ye`: `dâneşcu-ye`) · o (kısa ـُ) · i · u · ey · ow · ş ش · ç چ · c ج · j ژ · ḫ خ · q ق ve غ · ' ع/ء · h ح/ه · s ث/س/ص · z ذ/ز/ض/ظ · t ت/ط

## İçerik ilkeleri
- Konu sırası Farsçanın kendi akışına göre (`harita.py`). İngilizce ünitelerin konuları kopyalanmaz.
- El-Mustafa'nın **Pârsâ** dizisi (alfabe cildi + Fârsî-yi Umûmî 1–3; toplam 13 cilt) yön gösterir. Metinler, diyaloglar ve hikâyeler **özgün yazılır**; kitaplardan metin kopyalanmaz (telif). Kullanıcı PDF yüklerse yalnız konu ve dilbilgisi sırası alınır.
- Dil İran Farsçası (Tahran). Konuşma dili B1-10/11'de öğretilir; ondan önce yazı dili esastır.
- Karakterler ve mekânlar İran'dan; arada Türk öğrenci (Emre) ve Türkiye bağlantısı olabilir. İçerik el-Mihrâb'ın İslami çizgisine uygun.
- B1'de 1–2 cümlelik Hâfız/Sa'dî alıntısı olabilir (klasik metin, telifsiz).

## Yayın
`tools/farsca/yayin.sh "mesaj"`: sw.js sürümünü +1 yapar, commit eder, main ve kadem dallarına push eder.
Bir ünite eklemek için: `python3 tools/farsca/b1_01.py && tools/farsca/yayin.sh "Farsça B1 Ünite 1"`.

## Yapılanlar
- 2026-12-04: Sayfa motoru, 174 ünitelik harita, denetim aracı, a1-01, Diller sayfası bağlantısı.
- 2026-12-04: B1-01 Kişilik, B1-02 Arkadaşlık, B1-03 Haberler, B1-04 Teknoloji yazıldı ve yayınlandı.
- 2026-12-04: Sayfa sadeleştirildi (üst bölmede alt yazı/rozet/XP/ilerleme çubuğu gizli, yazılar küçüldü, okuma alanı 1200px); harita açılır-kapanır seviye listesi oldu (seviyeye dokununca yalnız onun üniteleri açılır). CSS ekleri `sayfa_kur.py` içinde.

- 2026-12-04: B1-05 İş Başvurusu (ماضی التزامی) yazıldı ve yayınlandı. Hikâyede Hamid Tebriz'deki halı şirketinden mülakat daveti alıyor; b1-06 (Mülakat) bu hikâyeyi sürdürebilir.
- 2026-12-04: B1-06 Mülakat (gerçek dışı koşul, کاش) yazıldı ve yayınlandı. Hamid'in hikâyesi bitti: işe alındı.
- 2026-12-04: B1-07 Şiraz (ilgi cümlesi, را'nın yeri, geri dönüş zamiri) yazıldı ve yayınlandı. Şah Çerağ'ın ayna işçiliği geçti; b1-08'de آینه~کاری, کاشی, گنبد hedef kelime olabilir.
- 2026-12-04: B1-08 İran Mimarisi (جایی که، روزی که، همان … که، آنچه) yazıldı ve yayınlandı. Hikâye: Meryem restorasyon stajında çininin arkasında eski bir mimarın adını buluyor.
- 2026-12-04: B1-09 Taarof (فرمودن، تشریف آوردن، میل کردن، عرض کردن، بنده) yazıldı ve yayınlandı. Karakterler: Kerimî Hoca ve eşi, Emre'nin ev sahibi Rezaî Bey.
- 2026-12-04: B1-10 Misafirlik (konuşma dili 1: ân→un, kısalan fiiller, -ad→-e, -id→-in, -and→-an, یک→یه) yazıldı ve yayınlandı. Diyaloglar konuşma dilinde, hikâye anlatımı yazı dilinde (alıntılar konuşma dilinde). Konuşma dilinde kısa fiiller bitişik: میرم، میاد، میگه، میشه.
- 2026-12-04: B1-11 Sokakta Konuşma Dili (را→رو/ـو، است→ـه، ek zamirler -un, اگه، برا، باهم، منم) yazıldı ve yayınlandı. Hikâye: Zeynep Tahran sokaklarında.
- 2026-12-04: B1-12 Çayhanede (deyimler 1: سر زدن، سر درآوردن، دست به کار شدن، جا خوردن، گرم گرفتن، ek zamirli deyimler) yazıldı ve yayınlandı. Deyimler hedef kelime yapıldı; çekimli biçimleri `bicim`de tam yazılmalı (ör. «سر می~زند»).
- 2026-12-04: B1-13 Eğitim Sistemi (چون، زیرا، به خاطرِ، به دلیلِ، از آنجا که، برای اینکه) yazıldı ve yayınlandı. Hikâye: Kirmanlı Nergis öğretmenliği seçiyor.
- 2026-12-04: B1-14 Sınav Dönemi (بنابراین، پس، در نتیجه، به همین دلیل، برای همین، لذا، آن‌قدر … که) yazıldı ve yayınlandı. Hikâye: Emre'nin oda arkadaşı Emir kopyayı reddediyor.
- 2026-12-04: B1-15 Çevre Sorunları (باید/نباید + sürekli geçmiş, edilgen باید … می‌شد، بهتر بود، می‌بایست، مجبور شدن) yazıldı ve yayınlandı. Hikâye: Urmiye Gölü ve Ariş.
- 2026-12-04: B1-16 Sağlık Sistemi (dolaylı anlatım; Farsçada zaman kaymaz, şahıs ve zaman/yer kelimeleri değişir) yazıldı ve yayınlandı. Hikâye: Emre apandisit ameliyatı oluyor; Dr. Musevî kadın doktor.
- 2026-12-04: B1-17 Bilim Dünyası (dolaylı soru آیا / soru kelimesi, dolaylı emir → istek kipi, خواستن/دستور دادن/پیشنهاد کردن که) yazıldı ve yayınlandı. Okuma: Bîrûnî; hikâye: Sara ve kardeşi Kiyan Merağa rasathanesinde.
- 2026-12-04: B1-18 Ünlüler (biyografi dili, takvimler, در … سالگی, ماضی نقلی + بعید) yazıldı ve yayınlandı. Okuma: Mevlânâ; hikâye: Nergis köyde Meryem Mirzahani'yi anlatıyor. Not: b1-21 Hâfız ünitesi için دیوان, غزل, بیت hedef kelime yapılmadı (bu ünitede yalnız metinde geçti).
- 2026-12-04: B1-19 Hat ve Minyatür (ـان hâl sıfat-fiili, در حالی که, در حالِ) yazıldı ve yayınlandı. Hikâye b1-04'ün devamı: Sina dedesi Hacı Ekber'den hat öğreniyor.
- 2026-12-04: B1-20 Musiki (belgisiz zamirler: کسی/چیزی, هیچ کس + olumsuz, هر کس/هر چه + istek kipi, هر کدام) yazıldı ve yayınlandı. Hikâye: Emre rahmetli dedesinin neyini Üstat Nevayî'den öğreniyor. Mesnevi'nin ilk beyti alıntılandı.
- 2026-12-04: B1-21 Hâfız'a Giriş (eski/yeni Farsça, beyit okuma, gazel terimleri) yazıldı ve yayınlandı. Hâfız beyitleri: «یوسف گم‌گشته…», «دوش وقت سحر…», «صبا به لطف…». Fal, kehanet değil öğüt/umut olarak sunuldu.
- 2026-12-07: Elifbâ 1–6 (e-01 … e-06) yazıldı; e-01 ve e-02 baştan yeniden yazıldı (önceki deneme eksikti). Denetim ölçüleri değiştirilmedi (Elifbâ'da da 20 kelime).
- 2026-12-07: A2 1–24 (a2-01 … a2-24) yazıldı ve yayınlandı. Karakterler: Emre (Tahran'da Türk öğrenci), Ali ve ailesi (Rıza Bey, Ferişte Hanım, Zehrâ), Hacı İbrahim (köydeki dede), Meryem (Şiraz), Sârâ, Kerimî Hoca, Nurî Hanım. Kaynaktan kontrol edilen bilgiler: a2-13 Nevruz, a2-14 Ramazan (Kadir geceleri İran 19/21/23 – Türkiye 27, fitre namazdan önce), a2-19 Zagros meşesi / 15 Esfend Ağaç Dikme Günü, a2-24 İsfahan (1598 başkent, Si-o-se Pol 1599–1602 ve 33 göz, Nakş-ı Cihan UNESCO 1979, Çehel Sütun II. Şah Abbas, 20 sütun + yansıma). Doğrulanamayan söz/beyit alıntıları (ör. «تو نیکی می‌کن…» beyti, «نظافت نیمی از سلامتی است») metinden çıkarıldı.

- 2026-12-07: B1-22 Sa'dî ve Gülistan (آورده‌اند که، «را» ile sahiplik, geçmişte -ی (گفتی)، mastar + گرفت، به که) yazıldı ve yayınlandı. Gülistan dibacesi, 1. bâbın ilk hikâyesi (esir ve vezirler) ve 4. bâbdaki Sincar müezzini hikâyesi Foroughi metninden (fa.wikisource) kontrol edildi. Hikâye: yurtta sesi kötü Cevad tecvid öğreniyor.
- 2026-12-07: B1-23 Ekonomi (yüzde, kesir, büyük sayılar, grafik fiilleri) yazıldı ve yayınlandı. Faizsiz bankacılık kanunu 1362/06/08 (1983) kaynaktan kontrol edildi; Bakara 275 ve 245. Hikâye: Ali'nin amcası Hasan'ın Refsencan'daki fıstık bahçesi (rakamlar uydurma).
- 2026-12-07: B1-24 Yezd'de Bir Hafta (B1 tekrar) yazıldı ve yayınlandı. UNESCO 2017, Devletâbâd bâdgîri 33,8 m, Cuma Camii minareleri, Zarç kanatı, Marco Polo «beautiful and noble city» kaynaktan kontrol edildi. Emre'nin annesi-babası (babası fizik öğretmeni) Nevruz'da geldi.

- 2026-12-07: B2-01 Aile ve Toplum (با اینکه، اگرچه، هرچند، با وجودِ، علی‌رغمِ، حتی اگر، با این حال) yazıldı ve yayınlandı. İsrâ 23. Hikâye: Hacı Mahmud düşüp bacağını kırıyor; Leyla (Meryem Hanım'ın kızı) Said'le evleniyor ve dedesinin evine yerleşiyor; Kanada'daki Mehdi dayı ile Meryem barışıyor.
- 2026-12-07: B2-02 Kuşaklar (نه تنها … بلکه، هم … هم، نه … نه، چه … چه، هر چه … ـتر) yazıldı ve yayınlandı. Lokman suresi «یا بُنَیَّ». Hikâye: Ali'nin kız kardeşi Zehra (15) sözlü tarih ödevi için Hacı İbrahim'le ve babası Rıza Bey'le konuşuyor; perşembe «telefonsuz gece».

- 2026-12-07: B2-03 Göç (اگر + ماضی بعید، کاش + ماضی بعید، وگرنه، اگر … نبود) yazıldı ve yayınlandı. Hicret 622, Haşr 9, Buhârî «إنما الأعمال بالنيات». Hikâye: Mehdi dayı (Montreal'de mühendis) ve Heratlı usta Rahim; Mehdi her yaz çocuklarıyla gelmeye karar veriyor; Hacı Mahmud tekerlekli sandalyede.
- 2026-12-07: B2-04 Şehirleşme (شاید/باید/بعید است/امیدوارم + ماضی التزامی، تا …، اگر + ماضی التزامی) yazıldı ve yayınlandı. Tahran 1786 başkent, 1796'da <15.000, 2016 sayımı 8.693.706 kaynaktan kontrol edildi. Hikâye: Hacı İbrahim Tahran'da kayboluyor, Ali onu Emirabad'daki eski çınarın altında buluyor.

- 2026-12-07: B2-05 Kadın ve Çalışma (در حالِ + mastar, birleşik fiiller کردن↔شدن, دادن↔گرفتن, edatlı birleşik fiiller) yazıldı ve yayınlandı. USIP (2000'den beri öğrencilerin ~yarısı kadın), Dünya Bankası (kadın işgücüne katılımı <%15) kaynaktan; Hz. Hatice'nin ticareti. Hikâye: Meryem (Şiraz, restorasyon mühendisi) Kaçar evini onarıyor, Usta Cafer'in güvenini kazanıyor; eşi Kâve; kızları Hatice doğuyor.
- 2026-12-07: B2-06 Gençlik (yazı dili ↔ konuşma dili sistemli dönüşüm; باحال، ایول، دمت گرم، پایه، حله) yazıldı ve yayınlandı. «هر سخن جایی و هر نکته مکانی دارد» atasözü olarak verildi (şair ataması doğrulanamadı). Hikâye: Ali, Emre, Hamid, Rıza, Cevad Hacı İbrahim'in köyünde cihadî kamp; Emre resmî rapor + konuşma dilinde grup mesajı yazıyor.

- 2026-12-07: B2-07 Basın (haber dili: edilgen شد/گردید/صورت گرفت/به عمل آمد، به گزارشِ، به نقل از، قرار است، انتظار می‌رود، fiilsiz manşet) yazıldı ve yayınlandı. Kâğaz-ı Ahbâr 1837 (Mirza Salih), Vekâyi-i İttifâkiyye 7 Şubat 1851 (Emîr Kebîr) Iranica'dan kontrol edildi. Hikâye: stajyer gazeteci Sara Rahimî Emirabad çınarını haberleştiriyor; genel yayın yönetmeni Tevekkülî Bey, belediye sözcüsü Ahmedî Bey (kurgu); çınar kurtuluyor.
- 2026-12-07: B2-08 Sosyal Medya (aktarma fiilleri: اظهار کرد، افزود، تأکید کرد، تصریح کرد، خاطرنشان کرد، ابراز … کرد، مدعی شد، هشدار داد، انتقاد کرد) yazıldı ve yayınlandı. Hucurât 6; Müslim Mukaddime 5 / Ebû Dâvûd 4992 «كفى بالمرء كذبا…» kontrol edildi. Hikâye: aile grubunda sahte deprem mesajı; Ali ve Sara teyit ediyor; Zehra'nın resim sayfası. Not: «حریم خصوصی» b1-04'te hedef kelime.

- 2026-12-07: B2-09 Eski İran (tarih anlatımında zamanlar: ماضی ساده/استمراری/بعید/نقلی, tarihî şimdiki zaman, پیش از آنکه/پس از آنکه/تا اینکه/از آن پس) yazıldı ve yayınlandı. Kiros ~MÖ 550, Persepolis ~MÖ 518 (I. Darius), MÖ 330 İskender, UNESCO 1979, Sâsânîler 224–651, Nakş-ı Rüstem (I. Darius mezarı, I. Şapur–Valerianus 260), Rûm 42 kontrol edildi. Hikâye: sınıf gezisi, arkeolog Dr. Nikpur (kurgu). Not: b2-10 hikâyesi Arap fethi sonrası dönemi anlatabilir (651 sonrası).

- 2026-12-07: B2-10 İslam'la Gelen (Arapça çoğullar: ـات، ـین/ikil، kırık çoğul vezinleri; hemzesiz علما/علمای; tenvin ـاً) yazıldı ve yayınlandı. Kadisiye 636, Nihavend 642 «fethu'l-fütûh», Sâmânîler/Rûdekî, Sîbeveyh (okuma), Buhârî 4897/Müslim 2546 Süreyya hadisi kontrol edildi. Yeni karakter: Bâbek (sade Farsça taraftarı sınıf arkadaşı). Not: okunuşta ج = c, ژ = j (B2-05…09'da ج için j kullanılmış, sonradan düzeltilebilir — kontrol edilecek).
- 2026-12-07: B2-11 Türk ve Fars (Türkçedeki Farsça ekler ـخانه/ـدار/ـستان/ـنامه/بی/نا/هم, yanlış dostlar خسته/تخت/زور/بلکه/شاید/هنوز/شیشه…, Farsçadaki Türkçe kelimeler) yazıldı ve yayınlandı. Selçuklu sarayında Farsça, Yavuz'un «Selîmî» Farsça divanı, Şehriyâr «Haydar Babaya Selam» 1954 Tebriz (alıntı yok, telif) kontrol edildi. Yeni karakterler: Mert (Emre'nin İstanbullu arkadaşı), Bahrâm Bey (Tebrizli kitapçı).
- 2026-12-07: B2-12 Safevîler ve İsfahan (uzun izafe zincirleri: isim → sıfat → sahip; üstünlük/işaret/sayı önde; belirsizlik ـی sonda) yazıldı ve yayınlandı. Safevî 1501, Çaldıran 1514, başkentler, Şah Abbas 1587–1629, Şeyh Lütfullah 1603–1619 (minaresiz), Şah Camii 1611–1629, Yeni Culfa 1606 (zorunlu göç), 1722 Afgan kuşatması kontrol edildi. Yeni karakterler: rehber Golnâr Hâşimî, Culfalı halıcı Aram Bey, turist Kemal Bey.
- 2026-12-07: B2-13 Felsefeye Giriş (soyut isim ekleri ـی/ـگی/ـش/ـیت, ـار/ـا, چیستی/چرایی/چگونگی) yazıldı ve yayınlandı. İbn Sînâ (980 Afşana–1037 Hemedan, Dânişnâme-i Alâî Farsça, «muallak insan»), Gazâlî Tehâfüt (yirmi mesele, mantığı reddetmedi), Zâriyât 56 kontrol edildi. Yeni karakter: Dr. Ferzâne Sobhânî (felsefe hocası). Zehra (15) felsefeyle tanıştı.
- 2026-12-07: B2-14 Ahlak (öğüt/ikna: بهتر است، بهتر نیست؟، اگر جای تو بودم، پیشنهاد/توصیه می‌کنم، حواست باشد، مبادا/نکند + olumlu fiil، مگر نه اینکه؟، klasik مـ yasak emri) yazıldı ve yayınlandı. Ahmed 8952 «صالح الأخلاق», Gülistan 1/10 «بنی آدم» ve 8. bâb sır/düşman sözü, Ahlâk-ı Nâsırî (üç bölüm, Miskeveyh) kontrol edildi. Hikâye: Ali cüzdan buluyor; sahibi terzi Pervin Eşrefî (kurgu); Hamid ayartılıp pişman oluyor.
- 2026-12-07: B2-15 Hukuka Giriş (موظف/مکلف است، ممنوع/مجاز، مقرر است، لازم‌الاجرا، نافذ، مگر آنکه، در صورتی که، به موجبِ، نمودن/گردیدن/می‌باشد، کلیه، اعم از، تبصره) yazıldı ve yayınlandı. Medenî Kanun md. 1, 2, 3, 4, 5, 10 ve Anayasa md. 30 metinleri kaynaktan aynen alındı; Mâide 1. Kira sözleşmesi maddeleri kurgu (kira kanunu hakkında hüküm yok). Yeni karakterler: Sepîde (Ali'nin amca kızı, hukuk 3. sınıf), ev sahibi Tehrânî Bey. Emre artık yurtta değil, kiralık dairede.
- 2026-12-07: B2-16 İş Dünyası (sunum dili: موضوع گزارش، به … می‌پردازیم، ملاحظه می‌فرمایید، شایان/لازم به ذکر است، حال برسیم به، در جمع‌بندی، پیشنهاد می‌شود + istek kipi, soru-cevap kalıpları) yazıldı ve yayınlandı. Tebriz Çarşısı UNESCO 2010 (1975'ten beri koruma), Mutaffifîn 1, Tirmizî 1209 (isnad tartışması notta) kontrol edildi. Hikâye: Hamid (Sehend halı şirketi, Tebriz) sunum yapıyor; genel müdür Bâqerî Bey, Hacı Rasûlî, dokuyucu Gülbânû Hanım (kurgu; rakamlar kurgu).
- 2026-12-07: B2-17 Tıp (Arapça vezinler: fâil ناقل/مزمن/مسری، mef'ûl مسموم/مصدوم/مبتلا، masdar تفعیل/مفاعله/افعال/افتعال/استفعال/تفعّل + Farsça yardımcı fiil) yazıldı ve yayınlandı. Râzî (~865–925 Rey, çiçek/kızamık, Men lâ yahduruhu't-tabîb), Cürcânî Zahîre ~1110, Buhârî 5678 ve Müslim (Câbir) kontrol edildi. Hikâye: Sara'nın kardeşi Kiyan gıda zehirlenmesi; Dr. Âraş Nâderî (kurgu); Sara Râzî yazısı yazıyor. Not: «مسکن» b2-04'te «maskan» (konut) olarak hedef; «müsekkin» için kullanılamaz.
- 2026-12-07: B2-18 İklim (neden-sonuç: باعث/موجب/سبب، منجر به، انجامیدن، ناشی از، در نتیجهٔ، به دنبالِ، در پی داشتن، پیامد; varsayım: فرض کنیم، چنانچه، در صورت ادامهٔ، پیش‌بینی می‌شود، چه بسا) yazıldı ve yayınlandı. İran ortalama yağışı ~250 mm (dünya ortalamasının 1/3'ünden az), %82+ kurak/yarı kurak, Hazar 600–2000 mm; Rûm 41; Ahmed 12902/Edebü'l-Müfred 479 fidan hadisi kontrol edildi. Hikâye: Hacı İbrahim'in köyünde pınar kuruyor; Behruz (hidroloji öğrencisi), Kerim Ağa (kurgu).
- 2026-12-07: B2-19 İran Sineması (eleştiri dili: نقطهٔ قوت/ضعف، از … برخوردار، جای کار دارد، نه چندان، گرچه … اما، اگر … بود … می‌شد، بیش از آنکه، به تصویر کشیدن) yazıldı ve yayınlandı. «به نظر من / از دیدگاه» B2+ 1'e bırakıldı. Cennetin Çocukları ilk Oscar adayı (Hayat Güzeldir'e kaybetti), Bir Ayrılık 2012 ilk Oscar (+senaryo adaylığı), Satıcı, Kirazın Tadı 1997 Altın Palmiye kontrol edildi. Hikâye: Zehra okul dergisine eleştiri yazıyor, Sara düzeltiyor.
- 2026-12-07: B2-20 Mesnevî'den Hikâyeler (beyitten nesre: fiili bul, sırayı düzelt, bitişik zamiri çöz; همی=می، klasik شدن=رفتن، بُدی/شدی şart ـی، بُدست، eski را) yazıldı ve yayınlandı. 3. defter «Fil» bölümü beyitleri ganjoor/masnavi.net (Nicholson) metniyle karşılaştırıldı; beyit numarası verilmedi. Hikâye: Üstat Nevâyî'nin perşembe Mesnevî halkası; Emre, Bâbek, Sepîde; Emre'nin ailesi Bursa'da (A1-03); annesi o hafta Konya'yı ziyaret ediyor.
- 2026-12-07: B2-21 Şehnâme (destan dili: بـ + geçmiş, همی، ز/چو/ابا/اوی/کزین، مر … را; رزم/بزم، یل، گرز، کمند، دیو، سیمرغ، یزدان، گیتی، برنا) yazıldı ve yayınlandı. Firdevsî ~940 Tûs, Şehnâme ~977–1010, ~50.000 beyit, mütekârib, Gazneli Mahmud (ilişki efsanevi) kontrol edildi; ganjoor: «به نام خداوند جان و خرد» (ilk mısra), «توانا بود هر که دانا بود / ز دانش دل پیر برنا بود». Rüstem-Sührab kendi cümlelerimizle. «نوشدارو پس از مرگ سهراب» B2-22'de tekrar kullanılabilir (hedef kelime olarak değil). Firdevsî'nin türbesi B2-24'e bırakıldı.
- 2026-12-07: B2-22 Atasözleri (atasözü yapısı: fiilsiz cümle, genel «sen», هر که … ، … ، eski biçimler گردد/وانگهی/به; به قول معروف، قدیمی‌ها گفته‌اند، مثل معروف است که; yerinde/yersiz kullanım) yazıldı ve yayınlandı. Yalnızca sahibi belirsiz halk atasözleri kullanıldı (şair/hadis ataması yok); «her güzel söz hadis değildir» uyarısı genel olarak verildi. Hikâye: Emre Farsça-Türkçe atasözü sözlüğü yapıyor; Rezaî Bey'e «کاچی به از هیچی» gafı.
- 2026-12-07: B2-23 Deyim ve Kinaye yazıldı (köy düğünü, Kerim Ağa'nın oğlu; Kerimî Hoca belâgat: kinaye/istiare/ta'rîz; örnekler كثير الرماد، طويل النجاد). Yeni karakter yok.
- 2026-12-07: B2-24 Meşhed ve Tûs (B2 tekrarı) yazıldı ve yayınlandı. Kaynaklar dosya başında: İmam Rıza 818 Senâbâd, Hârûn'un yanına defin; İbn Hibbân es-Sikât 8/456; Gevherşad Camii 1418; Firdevsî türbesi 1928–1934 (bin yıl), 1969 düzenleme; Hâruniye'nin Gazâlî'ye nispeti tartışmalı. Vefat sebebinde hüküm verilmedi. Yeni karakter: rehber Rızvânî Hanım. **B2 tamamlandı.**

- 2026-12-07: B2+-01 Görüş Bildirme (به نظر من/به نظرم، به عقیدهٔ، از دیدگاهِ/از نظرِ، به باورِ، معتقدم که، فکر نمی‌کنم/بعید می‌دانم + istek kipi, katılma-katılmama, kesinlik dereceleri, görüş isteme; not: به نظر می‌رسد, به زعمِ) yazıldı ve yayınlandı. Şûrâ 38, Âl-i İmrân 159, Zümer 18 ve Uhud öncesi istişare (Peygamber'in görüşü Medine'de kalmak, çoğunluğa uydu) kaynaktan kontrol edildi. Hikâye: Hacı İbrahim'in köyünde meclis ceviz ağacının altında ekoturizm pansiyonunu (Behruz'un teklifi) tartışıyor; Kerim Ağa karşı, şartlı kabul (su sınırı, köylülerin yönetimi). Yeni karakter: Golnesâ Hanım (köy öğretmeni). Pansiyon B2+'da sonraki ünitelerde açılabilir.
- 2026-12-07: B2+-02 Karşı Görüş (از یک سو … از سوی دیگر، در مقابل، در حالی که (oysa)، برعکس، در عوض، بر خلافِ، درست است که … اما، çürütme kalıpları) yazıldı ve yayınlandı. Nahl 125 kontrol edildi. Hikâye: üniversite münazara kulübü finali «kâğıt mı ekran mı» — Emre+Sepîde (kâğıt) Bâbek+Nilufer'e (ekran) kaybetti; Kerimî Hoca hakem; Bahrâm Bey (Tebrizli kitapçı) izleyici. Yeni karakter: Nilufer (münazara kulübü).
- 2026-12-07: B2+-03 Makale Yazmak (مقدمه/بدنه/نتیجه‌گیری, جملهٔ موضوعی, نخست/دوم آنکه، افزون بر این، برای نمونه، به عبارت دیگر، در مجموع، در یک کلام) yazıldı ve yayınlandı. Asr 1–3 ve Buhârî 6412 «نعمتان مغبون فيهما…» kontrol edildi. Hikâye: Zehra öğrenci makale yarışmasına «Zamanın Değeri» yazıyor, erteliyor; Sara (artık gazetede editör) yapıyı öğretiyor; makale «سرمایه‌ای که برنمی‌گردد» ikincilik ödülü alıyor. Okunuşta š/ž yerine ş/j düzeltildi (b2p-01…03).
- 2026-12-07: B2+-04 Özet Çıkarmak (به … می‌پردازد، … را بررسی می‌کند، به گفتهٔ نویسنده، بر این باور است که; yeniden ifade: eş anlamlı, edilgen, isimleştirme, genelleme; حاصل سخن آنکه، خلاصه آنکه) yazıldı ve yayınlandı. Okuma: UNESCO «Persian Qanat» (2016, 11 kanat, مادرچاه/میله/مظهر, ortak yönetim) kaynaktan. Hikâye: Emre seminer için 280 kelimelik «makas işi» özeti yüz kelimeye indiriyor; Bâbek'in üç renk yöntemi; Hacı İbrahim annesinin köyündeki karizi anlatıyor.
- 2026-12-07: B2+-05 Psikoloji (düşünce fiilleri فکر/گمان/تصور/خیال کردن، پنداشتن، به نظر رسیدن; duygu fiilleri + از; kişisiz yapılar دلم گرفت، حوصله‌ام سر رفت، خوشم آمد، یادم رفت، خنده‌ام گرفت) yazıldı ve yayınlandı. Ra'd 28 ve Râzî «et-Tıbbü'r-rûhânî» (akıl/delille nefsin tedavisi, akıl–hevâ) kontrol edildi. Hikâye: Sepîde'nin sınav kaygısı ve mükemmeliyetçiliği; yeni karakter üniversite psikoloğu/danışmanı Dr. Mehtâb Rehnümâ; Sepîde 18,5 alıyor. Klinik tanı verilmedi.
- 2026-12-07: B2+-06 Eğitim Felsefesi (mastar özne, «mastar + لازم/دشوار است», edat + mastar, kısaltılmış mastar باید دانست / نمی‌توان گفت / چه باید کرد) yazıldı ve yayınlandı. Alak 4–5 (اقرأ ilk inen), Gülistan 7. bâb «در تأثیر تربیت»: 7/1 «چون بود اصل گوهری قابل…/هیچ صیقل…», «هر که در خردیش ادب نکنند…», «هنر چشمهٔ زاینده است و دولت پاینده» kontrol edildi. Hikâye: Golnesâ Hanım'ın köy okulu; Kerim Ağa'nın torunu Yâser (sorgulayıcı), sessiz Dâvud (budama hüneri) — yeni karakterler.

## Yazarken dikkat
- Okuma metni ilk taslakta ~180 kelime çıkıyor; 230 hedefle yaz. Hikâyeyi ~480 hedefle.
- Denetim kelimeyi ekli biçimde bulamaz (ZWNJ ve ـٔ harf sayılır): `کنجکاوی`, `خاطرهٔ`, `رسانه‌های` gibi biçimleri `bicim`e ekle.
- Daha sonraki ünitelerin konusu olan kelimeleri (ör. musiki için `دستگاه`) hedef kelime yapma.
