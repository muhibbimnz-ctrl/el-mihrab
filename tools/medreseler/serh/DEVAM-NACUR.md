# Nazmü'l-Âcurrûmiyye (nacur) — nerede kalındı

Dal: `claude/1sinif-nacur`. Metin: `kaynak/nacur.txt` (154 beyit), farklar ve nâzım: `kaynak/nacur-notlar.txt`, üniteler: `kaynak/nacur-unite/NN.txt`.

## Durum
**Bitti:** 33 ünite + mukaddime (00.txt), 154 beytin tamamı, 396 dipnot. `serh-kur.py nacur` hata 0, `serh.py nacur --fark` fark 0. İki okuma (Arapça–tercüme, yalnız Türkçe) yapıldı. Kayıt, PDF ve yayın ana oturumda yapılacak.
Kullanıcı kararı (26 Aralık 2026): kelime listesi (`w:`, ل) kaldırıldı ve konmayacak; yayında `nacur` `KELSIZ` kümesine eklenir. Listesiz hâliyle bir okuma daha yapıldı.

## Ana oturuma: kayıttaki yanlış
- `medreseler-veri.js` `nacur` kaydında nâzım "İbn Übbe el-Kallâvî eş-Şinkîtî" yazılıdır. Doğrusu: **Muhammed b. Übbe el-Müzemmirî et-Tevâtî (ö. 1160/1747)**. Kendi imzasında Müzemmirî ve Tevâtî nisbetleri vardır; "eş-Şinkîtî" nisbetini Ahmed Sâlim eş-Şinkîtî vehim sayar. Vefat yılı doğrudur. "Ubeydü Rabbih" ayrı bir kişi değildir. Ayrıntı: 00.txt "Müellif" ve nacur-notlar.txt.

## Ulaşılamayan kaynaklar
- Muhammed b. Ahmed Ceddû eş-Şinkîtî tahkiki (Hakemî baskısı, on kadar nüsha): OCR'ı okunamıyor, PDF indirilemedi.
- et-Tuhfetü's-seniyye ve el-Kevâkibü'd-dürriyye: temin edilip okunmadı, kullanılmadı.

## Hocaya sorulacaklar
1. 1. beyit: "ابن أُبَّ" (hemze ötreli) mi, "ابن آبَّ" mı okunmalı? Metinde birincisi tutuldu.
2. 24. beyit: Hakemî baskısında bu beytin yerine iki beyit bulunduğu bildirilir; tahkik görülmeden metin değiştirilmedi.
3. 146. beyit: "أكرم بأبي قحافه" tutuldu; öbür okunuş "زرت ابن أبي قحافه".
4. 153. beyit: nâzımın aslı "بجاه أحمد" korundu; birçok baskı "بحب أحمد" yazar. Yayında böyle kalması uygun mudur?
5. Hâlid el-Ezherî ve Kefrâvî OCR'dan okundu; basılı nüsha varsa خا ve كف sayfa numaraları yoklanmalı.

## Ünite planı (beyit sayısı)
01 Mukaddime 5 · 02 Kelâm 2 · 03 Alâmetler 5 · 04 İ‘râb 5 · 05 Ref‘ 7 · 06 Nasb 6 · 07 Cer 4 · 08 Cezm 3 · 09 Fiiller 4 · 10 Nevâsıb 2 · 11 Cevâzım 4 · 12 Fâil 2 · 13 Nâib-i fâil 5 · 14 Mübteda–haber 7 · 15 Kâne 4 · 16 İnne 4 · 17 Zanne 3 · 18 Na‘t 2 · 19 Ma‘rife–nekre 7 · 20 Atf 4 · 21 Tevkîd 5 · 22 Bedel 6 · 23 Mef‘ûlün bih 4 · 24 Masdar 4 · 25 Zarf 6 · 26 Hâl 5 · 27 Temyiz 3 · 28 İstisna 12 · 29 Lâ 6 · 30 Münâdâ 5 · 31 Mef‘ûlün leh ve mef‘ûlün maah 4 · 32 Mecrûrlar 4 · 33 Hâtime 5

## Kaynakların indirilişi (KAY klasörü; depoya konmaz)
- feth = shamela 36087 (649 s.), muht = 36106 (187 kayıt, cN - sM), akil = 9904 (4 cilt), katr = 6970: shamela.ws/book/<id>/<n>; sayfa numarası <title>'dan ("جN - صM"), her sayfanın sonuna PageV0NP0MM.
- ezhe = archive.org/stream/a549n (Hâlid el-Ezherî, OCR; sayfa başlıklarından sayfalandı), kefr = archive.org/stream/hm4348 (Kefrâvî, Bâvezîr neşri 1418, OCR). OCR'da sayfa numarası okunamayan yerlerde sayfa komşularından hesaplandı; bir iki sayfa kayabilir.
