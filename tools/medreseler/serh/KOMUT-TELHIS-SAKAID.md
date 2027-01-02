muhibbimnz-ctrl/el-mihrab deposunda arka arkaya iki kitap hazırla:
1. Telhîsü'l-Miftâh (Hatîb el-Kazvînî, ö. 739/1338; belâgat). Kısa açıklamalı.
2. Şerhu'l-Akāid: Ömer en-Nesefî'nin metni ile Teftâzânî'nin (ö. 792/1390) şerhi. GENİŞ AÇIKLAMALI.

Birincisi bitince ikincisine kendiliğinden geç. Oturumun izin verdiği dalda çalış; dal son main'den açılır, iki kitap ayrı kayıtlarla yapılır. Devam notu varsa oku, kaldığı yerden sürdür. Bu komutu olduğu gibi `tools/medreseler/serh/KOMUT-TELHIS-SAKAID.md` olarak, ilerlemeyi `DEVAM-TELHIS.md` ve `DEVAM-SAKAID.md`'de tut.

# A. DURMADAN ÇALIŞ
Ben başında olmayacağım; "devam" diyemem.
- Örnek gösterip bekleme, onay isteme, soru sorma. İki kitap da bitene kadar durma. Ara rapor verip mesajı bitirme; söyleyeceğini devam notuna yaz.
- Mesajın iş bitmeden kapanacaksa önce `send_later` ile kendine 2 dakika sonrasına "kaldığın yerden devam et" mesajı kur. Buna bu komutla izin veriyorum. İş bitince kurulu mesaj kalmasın.
- Karar gereken yerde bu komuta en yakın ve en az değiştiren yolu tut; ne yaptığını devam notunda "Sabah bakılacaklar" başlığına yaz.
- Ağ izni isteme. Aşağıdaki nüshalar izinli sunuculardadır. İnmeyen kaynak "ulaşılamadı" diye yazılır, geçilir.
- Yayın (main) yapma. Birinci kitabın onayını beklemeden ikinciye geç.
- Alt çalışan kullanma. Sık kaydet ve push et; ara kayıtlar `[CF-Pages-Skip]` ile başlar.

# B. ÖNCE OKU
`CLAUDE.md`, `SERH-DILI.md`, `KOMUT-RUMUZLU.md`, `KOMUT-VARAKAT.md`, `DEVAM-VARAKAT.md`, `KOMUT-KATR-SIRACI.md` (E ve F bölümleri), `DEVAM-KATR.md`, `DEVAM-SIRACI.md`, `DEVAM-MEANI.md`, `DEVAM-ISARAT.md`.
Örnek: düzen için `varakat`; metin ile şerhin iki rengi için `katr`; geniş kelâm izahı için `isarat` ve `tuhfemurid`. Araçları yeni adla kopyala, asıllarını değiştirme. Bu komut o dosyalardan ayrılırsa bu komut geçerlidir.

# C. BİRİNCİ KİTAP: TELHÎSÜ'L-MİFTÂH

## C1. Elde olan (baştan yazılmaz)
- `data/medreseler/metin/telhis.json`: metin, 34 bölüm. Harekesizdir; bölüm adlarının bir kısmı cümlenin başından kesilmiştir.
- `tools/medreseler/kaynak/meani-telhis.txt`: harekeli Telhîs, yaklaşık 14.600 kelime. Âyetler ve beyitler içinde yoktur; `telhis.json`'dan, mushaftan ve şâhid kitaplarından yerine konur.
- `meani` (Muhtasaru'l-Meânî, 229 ünite, yayında): tercümede `{…}` içi Telhîs'in karşılığıdır. Beyitlerin tercümesi, sahipleri ve dipnotları da oradadır. `meani-notlar.txt`: nüsha farkları.

## C2. Yapılacak
- İş `telhis` kaydında yapılır. Metin tamdır; hiçbir cümle, misal, âyet ve beyit atlanmaz. Hareke ve noktalama tamdır.
- Tercüme Muhtasar'daki `{…}` parçalarından alınır, kendi başına okunan düzgün cümleler hâline getirilir ve Arapçasıyla yeniden karşılaştırılır. Terimler `meani` ile aynı kalır.
- Her parçanın sırası: harekeli metin, tercümesi, kısa izah, dipnot.
- İzah en çok 3–4 cümledir: kaideyi açık söyler, misalin kaideye nasıl uyduğunu gösterir. Teftâzânî'nin uzun tartışmaları buraya taşınmaz; gereken yerde "Muhtasaru'l-Meânî, şu ünite" diye gösterilir.
- Beyit: iki mısra hâlinde, harekeli, vezni denetlenmiş; tercümesi, sahibi ve neye şâhid olduğu. Âyet: yeri; yarım anılmışsa tamamı ve meâli.
- Kazvînî'nin "ve fîhi nazar" dediği yerde itirazın ne olduğu, Sekkâkî'den ayrıldığı yerde iki görüş kısaca verilir.
- Üniteler konu sınırından bölünür; uzun bahisler (müsnedün ileyh, teşbih, bedî‘) ayrılır. Her fennin sonunda bir sayfalık şema veya terim cetveli bulunur.

## C3. Nüsha ve kaynaklar
- Karşılaştırma nüshası: archive.org `talkhis_al-miftah` (`ia903104`), Mektebetü'l-Medîne, Karaçi; `TMU_01.pdf`, 220 sayfa. Sayfanın altındaki muasır şerh siteye konmaz.
- Şerhler: Desûkî hâşiyesi (Şâmile 147062); Sübkî, Arûsü'l-efrâh (11151); İsâmüddîn, el-Atvel (13680); Kazvînî, el-Îzâh (7380; bu neşrin başında muasır şerh vardır, yalnız Kazvînî'nin sözü alınır); İbn Ya‘kūb, Mevâhibü'l-fettâh `02_20200113_202001` (`ia802802`, 2 cilt).
- Şâhidler: Abbâsî, Me‘âhidü't-tansîs (Şâmile 6951).
- OpenITI metinlerini kurmak için `meani-kur.sh`.

# D. İKİNCİ KİTAP: ŞERHU'L-AKĀİD (GENİŞ AÇIKLAMALI)

## D1. Elde olan
Depoda metni yoktur, yalnız `sakaid` kaydı ve taranmış PDF bağlantısı vardır. Metin nüshadan kurulur. `ramazanef` ve `kesteli` kayıtlarına dokunulmaz.

## D2. Metin ve tercüme
- Nesefî'nin metni ile Teftâzânî'nin şerhi iki ayrı renkte gösterilir; tercümede de aynı renkler kullanılır.
- Şerhin tamamı verilir: hiçbir cümle atlanmaz, özetlenmez. Hareke ve noktalama tamdır.
- Parçalar mânâca bütün ve kısadır; her parçanın tam tercümesi hemen altındadır.
- Başta ayrıca Nesefî'nin metni tek parça hâlinde, harekeli ve tercümeli bulunur.

## D3. Geniş açıklama (bu kitabın asıl işi)
Hedef: kelâm okumamış biri, hocasız okuduğunda Teftâzânî'nin ne dediğini ve niçin dediğini anlasın. Her parçada, gerektiği kadar, şunlar bulunur:
1. **Mesele:** Burada ne soruluyor, niçin mühim?
2. **Terimler:** İlk geçtiği yerde sade tarif ve günlük hayattan misal (cevher, araz, vâcib, mümkin, hudûs, teselsül, devir, zâid sıfat, kesb, tekvîn gibi).
3. **Delilin açılması:** Delil basamak basamak yazılır: birinci öncül, ikinci öncül, netice. Teftâzânî'nin atladığı öncül de söylenir.
4. **İtiraz ve cevap:** "Fe in kīle… kulnâ" yerlerinde itirazı kimin yaptığı, neye dayandığı ve cevabın onu nasıl karşıladığı ayrı ayrı gösterilir. Teftâzânî'nin zayıf bulduğu yahut cevapsız bıraktığı delil açıkça belirtilir.
5. **Görüşler:** Mâtürîdî, Eş‘arî, Mu‘tezile, felâsife, Kerrâmiyye ve başkaları; her görüş kendi kitabından, kaynağı bulunursa. Dört ve daha çok görüş varsa cetvel yapılır.
6. **Hâşiyelerden:** Hayâlî, Kestelî, Ramazan Efendi ve Ferhârî'nin burayı açan sözü, sahibinin adıyla.
7. **Netice:** Bölüm sonunda bir iki cümleyle akılda kalacak hüküm.
- Uzunluk sınırı yoktur, fakat dolgu da yoktur: aynı şey iki defa söylenmez, açık yere izah yazılmaz. Başlıkların hepsi her parçada zorunlu değildir.
- İzah bizimdir, şerhle karışmaz; rengi ve yeri ayrıdır. Uzun izah küçük başlıklarla bölünür, telefonda duvar gibi durmaz.
- Her ünitenin başında "Bu ünitede ne var" (3–4 cümle), sonunda özet (en çok 7 madde), isteğe bağlı Ezber · Alıştır · Sına.
- Kitabın başında: Nesefî ile Teftâzânî'nin kısa hâl tercümesi, kitabın medresedeki yeri, okuma yolu, Mâtürîdî–Eş‘arî ihtilaflarının cetveli. Sonunda: terimler sözlüğü ve fırkalar cetveli. Hepsi kaynaklıdır.
- Terimler `tahavi`, `isarat`, `tuhfemurid` ve `cem` ile aynı kalır; farklıysa devam notuna yazılır.

## D4. Dipnot
- Âyet: yeri, tamamı, meâli. Hadis: kaynağı, numarası, kaynakta yazılı hükmü; zayıf yahut mevzû denilmişse kimin dediği. Kaynağı bulunamayan "bulunamadı" diye yazılır.
- "Ba‘zuhum, kīle, el-muhakkıkūn" gibi kapalı sözün sahibi hâşiyelerden bulunur; bulunmazsa söylenir.
- Teftâzânî'nin Şerhu'l-Makāsıd'da başka türlü söylediği mühim yer gösterilir.
- Nüsha farkı, mânâyı değiştiriyorsa.

## D5. Nazik yerler
Zât ve sıfatlar, kelâm-ı ilâhî ve halku'l-Kur'ân, müteşâbihler, rü'yet, kulların fiilleri, büyük günah ve tekfir, imamet, sahâbe arasındaki ihtilaflar, Yezîd bahsi, kerâmet, isrâ ve mi‘rac.
- Teftâzânî'nin sözü değiştirilmez, yumuşatılmaz; kimin sözü olduğu belli edilir. Tercih yapılmaz, hüküm verilmez, kimse tekfir edilmez. Bugünkü kişi ve gruplara gönderme yapılmaz.
- Muhalif görüş alay edilmeden, kendi deliliyle anlatılır. Teftâzânî'nin nisbet ettiği görüş sahibinin kitabında başka türlü ise dipnotta söylenir.

## D6. Nüsha ve kaynaklar
- Ana nüsha: archive.org `sharh_al-aqeedah_al-nasafiyyah_201910` (`ia903107`), İdâretü's-Sıddîk, Dâbhel 1439/2018, 542 sayfa. Harekelidir; hareke olduğu gibi alınmaz, denetlenir. Başındaki ve altındaki muasır yazılar siteye konmaz.
- İkinci nüsha: `sharh_al-aqeedah_al-nasafiyyah` (`ia903107`), Mektebetü'l-Medîne, Karaçi 1433/2012, `SANMHJF_01.pdf`, 386 sayfa. İki nüsha baştan sona karşılaştırılır.
- Ferhârî, en-Nibrâs: `20200324_20200324_0926` (`ia803209`), Ûkān Kadîr Yılmaz neşri, 801 sayfa. Esas şerh kaynağı budur.
- Hayâlî hâşiyesi: `20190710_20190710_2154` (`ia801501`), Dersaâdet 1322 taş baskısı, 112 sayfa. Molla İlyâs el-Kûrânî (ö. 1138) hâşiyesi: `kouraniAqaied` (`ia801806`), Beyrut 1438/2017, 640 sayfa.
- el-Mecmûatü's-seniyye (Ramazan Efendi, Kestelî, Hayâlî birlikte): `maturidi_sharhalaqoid_majmuasaniyyah` (`ia600105`); yavaş iner, arka planda indir. Siyâlkûtî'nin Hayâlî hâşiyesi: `20200123_20200123_0325` (`ia802808`). Bu ikisinin kapağına bakılmadı; kullanmadan önce kapağından doğrula.
- Şâmile'de: Mâtürîdî, Kitâbü't-Tevhîd (6365); Bâkıllânî, Temhîd (6389); Tehânevî, Keşşâf (2573); Cürcânî, Ta‘rîfât (7312); Ali el-Kārî'nin Şerhu'l-Akāid hadislerini tahrîci (Ferâidü'l-kalâid) ile Şerhu'l-Makāsıd, Şerhu'l-Mevâkıf, Tebsıratü'l-edille aranır; bulunmayan "ulaşılamadı" diye yazılır.
- Muasır şerhler ve internetteki tercümeler kaynak olmaz.

# E. İKİ KİTAPTA ORTAK
- Kaynak açılıp okunmadan atıf yazılmaz. Bulunamayan "bulunamadı" diye yazılır, yerine başka şey konmaz. Hazır tercümelerden metin alınmaz. Tercih yapılmaz, fetva verilmez.
- Türkçe sade ve akıcıdır; Arapça cümle düzeni taşınmaz. Terim korunur, ilk yerde açıklanır. Latin harfli okunuş yazılmaz.
- PDF'te rumuz dairesi cetvele binmez, tablo ve âyet sayfada kesilmez, Arapça ile tercümesi aynı sayfada başlar. Dosya 25 MB'ı geçmez; geçecekse cilde bölünür.
- Sorularda doğru şıkkın yeri üniteden üniteye aynı sırayla gitmez; boş ve iki doğrulu şık kalmaz.
- Öbür kitaplara, sayfalara ve `CLAUDE.md`'ye dokunulmaz.

# F. HER KİTAP BİTİNCE
1. Arapça ile tercümeyi cümle cümle karşılaştır.
2. Yalnız Türkçeyi baştan sona oku; anlaşılmayan yeri düzelt. Şerhu'l-Akāid'de ayrıca her izaha "kelâm bilmeyen bunu anlar mı" diye bak.
3. Hareke, âyet, hadis, beyit ve dipnotları denetle.
4. PDF'in her sayfasına bak.
5. 390, 820 ve 1440 genişlikte, açık ve gece görünümünde bak; taşma olmasın. `varakat`, `katr` ve `meani` bozulmamış olsun. `kontrol.py` temiz çıksın.
6. Arama, raf, medrese listeleri, tanıtım yazısı ve sürüm numaralarını güncelle (`node tools/medrese/ana-veri.mjs` dahil), son main'i dala al. Yayın yapma.

# G. RAPOR
İki kitap bitince kısa rapor ver: ünite, dipnot ve soru sayısı; bulunamayanlar; sabah bakılacaklar. Her kitaptan iki telefon görüntüsü ile PDF'leri gönder. Sonra yayın onayı iste.
Onaydan sonra yayınla. Yeni `?v=` adreslerini canlıda geçiş bitmeden sorgulama. Yayından sonra her kitap için iki tanıtım görseli hazırla.
