# Katru’n-nedâ ve İbn Hişâm’ın şerhi: kaldığımız yer

**Komut:** `KOMUT-KATR-SIRACI.md` (önce o okunur). **Dal:** oturum yalnız `claude/jolly-gauss-yrs6uh` dalına izin verdiği için iki kitap da bu dalda.
**Safha:** kitap bitti, dalda yayına hazır bekliyor (2 Ocak 2027). Yayın onayı alınmadan main’e gitmez.

- 30 ünite + genel deneme (31), 776 dipnot, 391 i‘râb cetveli, PDF 811 sayfa. Derleme hatası 0.
- F1 (Arapça–tercüme), F2 (yalnız Türkçe), F3 (hareke, 156 beyit, 583 âyet, dipnot ibareleri, i‘râb ikinci okuma), F4 (PDF’in her sayfası), F5 (390, 820, 1440; `varakat`, `cem`, `acur` main’deki hâliyle aynı; `kontrol.py` sorun yok), F6 (arama sayfaları, sürüm v1294, main dala alındı) bitti.

## Derleme (depo kökünden; KAY = Şâmile sayfalarının klasörü, ESKI = katr.json’un eski hâli, `git show` ile alınır)
`katr-kur.py` → `katr-et.py` → `katr-site.py --yaz` → `katr-pdf.py`; deneme için `CIKTI=<klasör>/data/medreseler` ve `katr-site.py <klasör>`. Ünitelerin metni `kaynak/katr-unite/NN.txt`, i‘râb `kaynak/katr-irab.json`.
`tools/medreseler/tek/sade.py` yeniden çalıştırılmasın: katr’ın yeni hâlini bozar.

## Sabah bakılacaklar
Kararlar:
- İki kitap tek dalda yapıldı. Ünite sayısı 31 bırakıldı; uzun şerh ünitenin içinde başlıklara ayrıldı.
- “Şerhu Katri’n-nedâ” satırı duruyor, `katr`a açılıyor.
- Âyet dipnotlarındaki tam meâl sitedeki Elmalılı meâlidir; şerhin içindeki kısa karşılıklar bizim tercümemizdir.
- 8 ve 20. ünitelerde neşirde bulunmayan iki metin parçası sitede vardı; silinmedi, dipnotla belirtildi.
- Açıklama ve kaidelerden şerhin zaten söyledikleri çıkarıldı; kaynağı bulunamayanlar `kaynak/katr-notlar.txt`dedir.
- İ‘râb düzeltmeleri `kaynak/katr-irab-duzeltme.txt`de; alıştırmalarda on bir cevap düzeltildi, üç terim kitabın terimine çevrildi.
- “Yanlış görürsen bildir” ve ezber sayfasındaki “söyle… kontrol et” sitenin umumi yazılarıdır, dokunulmadı.

Bulunamayanlar:
- Fâkihî’nin Mücîbü’n-nidâ nüshasının makine yazısı okunmuyor; ancak sayfa resminden bakılabildi.
- «يا سيدا ما أنت من سيد» beytinin söyleyeni bulunamadı. Söyleyeni bilinmeyen öbür beyitler dipnotta öyle yazıldı.
- Kaynağı bulunmayıp sayfadan alınan beş not: ü8 “in konamıyorsa fâ” ölçüsü; ü16 ortadaki fiilin amelinin biraz kuvvetli oluşu; ü27 «إِنَّ زَيْدًا إِنَّ زَيْدًا» misali; ü28 2:58 ile 7:161’in vâva delil getirilmesi; ü29 sayıda ölçünün müfredin cinsi oluşu.

Hocaya sorulacaklar:
- ü22: «مُفْرَدٌ» okunuşu. ü24: metinde harf-i cerlerin sayısı on dört, şerhteki dağılım on üç; dipnotta söylendi, metin değiştirilmedi.
- ü30: neşirdeki «عَفَا» yerine «قَفَا» okundu (isim bahsidir).
- Mücîbü’n-nidâ’nın sahibini Keşfü’z-zunûn Ahmed, Ziriklî Abdullah diye kaydeder; tercih yapılmadı.
- Esas neşir 1414/1994 Asriyye baskısıdır; Şâmile’deki 1383 baskısıdır, fark görülen yerler notlardadır.
