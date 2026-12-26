# Fusûl-i Ekberî (fusulekb) — nerede kalındı

Dal: `claude/sira-fusulekb`. Metin: `kaynak/fusulekb.txt`, farklar ve kaynaklar: `kaynak/fusulekb-notlar.txt`, üniteler: `kaynak/fusulekb-unite/NN.txt`.
Metin, `kaynak/fusulekb-ham.txt` ile `fusulekb-soz.txt` (Farsça hareke sözlüğü) dosyalarından `kaynak/fusulekb-metin.py` ile kurulur. Metin düzeltmesi bu iki dosyada yapılır; `fusulekb.txt` elle değiştirilmez. Çekimler: `kaynak/fusulekb-cekim.py`.

## Durum
**Yazımı bitti:** 51 ünite + mukaddime (00.txt), metnin tamamı (9675 kelime), 506 dipnot, 254 âyet, 253 soru, 197 temrin. `serh-kur.py fusulekb` hata 0, `serh.py fusulekb --fark` fark 0. İki okuma (Farsça–tercüme, yalnız Türkçe) bütün ünitelerde yapıldı. Dipnot açıklamalarındaki kelimeler Arap harfiyle yazıldı.
**Yayında:** v1166 (26 Aralık 2026).

## Kayıtta düzeltilen (v1166)
- `medreseler-veri.js` `fusulekb` kaydında müellif "Ali Ekber el-Hüseynî", tarih "XI/XVII. yy" yazılıdır. Doğrusu: **Ali el-Ekber el-Hüseynî el-İlâhâbâdî (ö. 1090/1679)**. Kaynak: Abdülhay el-Hasenî, Nüzhetü'l-havâtır, 5/590.

## Ulaşılamayan kaynaklar
- Nevâdirü'l-vusûl'ün müstakil baskısı ve müellifin Usûl-i Ekberî şerhi baştan sona okunmadı; Büşrâ hâşiyesindeki nakilleri kullanıldı.
- Radî şerhinin Şâmile kopyası 3/316'da biter; yazı bahsi Rükneddîn'den okundu.
- Deobend program listesi ikinci elden bir kaynağa dayanır.

## Hocaya sorulacaklar
1. Hûglî baskısının fazla cümleleri (hamdele, emir lâmının meçhûlü, şâz zarflar) metne alınmalı mı? Şimdilik metne alınmadı.
2. Masdar vezinleri (Büşrâ s. 21–22): üç veznin harekesi baskıda belirsizdir; فَعَلٌ, فَعِلٌ, فَعَلَةٌ tutuldu.
3. 42. ünite: احرنجام misalinin yeri (Büşrâ s. 107–108) iki nüshada da böyledir; hâşiye yanlış sayar. Olduğu gibi kalsın mı?
4. 49. ünite: temrîn şekilleri إِيءٍ، إِيوٍ، إِيٍّ، اِيئَيَّا، اِيوَيَّا doğru harekelendi mi?
5. 11. ünite: dört harfli mücerred ismin altıncı vezni (جُخْدَب) hakkındaki ihtilafın anlatılışı yeterli mi?
6. 45. ünite: شِيَةٌ nisbetinde وِشَوِيٌّ harekesi.
7. 50. ünite: بیفگنند yerine نیفگنند, حبائي yerine حِنَّائِيٍّ düzeltmesi (Hûglî s. 176).

## Ünite planı (öbek sayısı)
01 Hutbe ve kelimenin kısımları (3) · 02 Fiilin kısımları: mâzî, muzâri‘, emir; ma‘lûm ve meçhûl (2) · 03 Vezin, aslî ve zâid harf, sîgaların sayısı (3) · 04 Mâzî: ma‘lûmu, nefyi ve meçhûlü (3) · 05 Muzâri‘: alâmetleri, meçhûlü ve başına gelen harfler (4) · 06 Te’kid nûnları, nehiy ve emir lâmı (4) · 07 Emir; mebnî ve mu‘reb kelimeler (3) · 08 Masdar, müştak ve câmid; sülâsî masdarların vezinleri (5) · 09 İsm-i fâil, mübâlağa ve ism-i mef‘ûl (3) · 10 İsm-i tafdîl, âlet ismi, zarf ismi ve sıfat-ı müşebbehe (4) · 11 Zâidsiz isimlerin vezinleri (3) · 12 Sülâsî mücerredin altı bâbı (5) · 13 Rubâî bâblar (5) · 14 Vasıl hemzeli yedi bâb (4) · 15 Vasıl hemzesiz beş bâb (6) · 16 Mülhak bâblar (4) · 17 Sülâsî mücerred bâbların hususiyetleri (5) · 18 If‘âl bâbının hususiyetleri (5) · 19 Tef‘îl bâbının hususiyetleri (4) · 20 Tefa‘‘ul bâbının hususiyetleri (4) · 21 Müfâale ve tefâul bâblarının hususiyetleri (3) · 22 İftiâl ve istif‘âl bâblarının hususiyetleri (5) · 23 Öbür bâbların hususiyetleri (4) · 24 Kelimenin dört kısmı ve bâbları (5) · 25 Hafifletme yolları ve hemzenin kaideleri (5) · 26 İki hemzenin birleşmesi (7) · 27 Mu‘telin kaideleri: baştaki illet harfi (6) · 28 Ortadaki illet harfi: elife dönme ve nakil (6) · 29 Ortadaki illet harfi: masdar, cemi ve ism-i fâil (5) · 30 Sondaki illet harfi (10) · 31 Muzâ‘afın kaideleri: aynı cinsten iki harfin idgamı (7) · 32 Harflerin mahreçleri ve sıfatları (5) · 33 Yakın harflerin idgamı (5) · 34 İftiâl tâsı, lâm ve nûnun idgamı (6) · 35 İki sâkinin birleşmesi (7) · 36 Vakıf (12) · 37 İmâle (6) · 38 Tesniye, cemi ve azlık cemisi (5) · 39 Çokluk cemisinin vezinleri (birinci kısım) (7) · 40 Çokluk cemisinin vezinleri (ikinci kısım) (7) · 41 Sahih cemi, cins ismi ve topluluk ismi (5) · 42 Tasğîr: vezinler ve zâid harflerin düşmesi (8) · 43 Tasğîr: geri gelen harf, cemi ve mebnî isimler (9) · 44 Nisbet: düşen ekler ve sondaki yâ (8) · 45 Nisbet: elif, hemze, iki harfliler ve mürekkepler (9) · 46 İbdâl (8) · 47 İşitmeye bağlı hazif ve zâid harfi tanıma yolları (5) · 48 İştikāk bulunmayınca zâid harfin belirlenmesi (8) · 49 Temrîn: kaideleri denemek için kelime kurma (8) · 50 Yazı: genel kaide ve hemzenin yazılışı (6) · 51 Yazı: düşürme, katma ve bitiştirme (5)

## Kaynakların indirilişi (KAY klasörü; depoya konmaz)
- bus = archive.org fusool_e_akbari_al_bushra, hug = in.ernet.dli.2015.351953: sayfa görüntüsünden okundu.
- rad = Şâmile 21567, ruk = Şâmile 11750.

**Açık sorular araştırıldı:** sonuç `tools/medreseler/serh/SORULAR-COZUM.md` (sw v1168).
