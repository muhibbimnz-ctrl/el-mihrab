# el-İhtiyâr li-ta'lîli'l-Muhtâr — devam dosyası

Dal: `claude/sira-ihtiyar`. Anahtar `ihtiyar`, raf `fikih`. Düzen: RUMUZLU, KELSIZ, iki renk (meani gibi). Beş basılı cüz = beş cilt (ünite adları `1-001` … `5-0xx`). Komut: SERH-DILI, KOMUT-FIKIH, KOMUT-RUMUZLU + kullanıcının ilk mesajı (aşağıda özet).

## Durum
| Cüz | Öbek | Yazılan | 1. okuma | 2. okuma | PDF/telefon | Yayın |
|---|---|---|---|---|---|---|
| 1 | 1105 | 95 ünite | bitti | bitti | bitti (1104 sayfa) | v1188 |
| 2 | 1224 | 112 ünite, öbek 1224 (tamam) | bitti | bitti | bitti (1068 sayfa) | v1199 |
| 3 | 1289 | 109 ünite, öbek 1289 (tamam) | bitti | bitti | bitti (1061 sayfa) | v1204 |
| 4 | 1315 | 104 ünite, öbek 1315 (bitti) | bitti | bitti | bitti (1070 sayfa) | v1206 |
| 5 | 927 | 107 ünite, öbek 927 (bitti) | bitti | bitti | bitti (868 sayfa) | v1207 |

Kaldığı yer: kitap bitti; beş cüz yayında (v1207). Not: telefon görüntüsü ve ölçümü `kayit.py` ders sayısını güncelledikten sonra alınır; önce alınırsa yeni ünitelerin yerine son kayıtlı ünite açılır.

## Kurallar (değişmez)
- Hiçbir yer kısaltılmaz; ünite başına ≈450–650 Arapça kelime (9–12 öbek). Onay sorulmaz, ara rapor verilmez, bildirim/zamanlanmış görev/alt çalışan yok.
- Okunmayan sayfadan hüküm yazılmaz; her izahın cilt/sayfası `N` satırındadır ve makine ibareyi sayfada arar.
- İzah tercümeyi tekrar etmez. Üç imam ayrı yazılır. Harfler `hr:` satırında açıklanır. et-Ta'rîf'in “bulamadım”/“zayıf” dedikleri `dk:` ile söylenir. Metin fetvadan ayrılıyorsa `kd:` ile söylenir.
- Cilt bitince: Arapça–tercüme karşılaştırması, baştan sona Türkçe okuma, bütün PDF sayfaları, telefon görüntüsü, (1. ciltte mukaddime), kayıt, dene.py, kontrol.py, README, arama; son main alınır, sürümler artırılır, main'e yayın, canlı site denetimi. Yarım cilt yayınlanmaz.
- Ara kayıt mesajı `[CF-Pages-Skip] ` ile başlar.

## Kurulum (yeni kapta)
1. `mkdir -p /home/claude/kay; ln -s /home/user/el-mihrab /home/claude/el-mihrab`
2. `python3 tools/medreseler/kaynak/ihtiyar-indir.py /home/claude/kay` (arka planda; Şâmile 1066, 30086, 985 + OpenITI) → `ihtiyar-sam.py`
3. `ihtiyar-metin.py <c>` → `ihtiyar-fark.py <c>` → `ihtiyar-bol.py <c>` (1. cüzün .obek dosyası depodadır; yeniden bölmek öbek numaralarını kaydırır, yapılmaz).
4. Okuma: `ihtiyar-paket.py 1 <ilk> <son> 'tar 1/7 1/24' 'hid 1/15 1/20' 'red 1/95 1/130 <düzenli ifade>'`; yalnız kaynak için ilk değişken `-`.
5. Derleme: `ihtiyar-kur.py 1` (hata 0) → `python3 tools/medreseler/serh.py ihtiyar --dene`, `--fark`.

## Sayfalı plan
Sayfalar el-İhtiyâr'ın Halebî baskısıdır (Şâmile 1066). `T` = et-Ta'rîf'te bâbın sayfası.

### 1. cüz (1–178)
Mukaddime 5–6 · **Tahâret** 7 (T 1/7): abdestin farzları 7, sünnetleri 7, abdesti bozanlar 9 (T 1/24), gusül 11, abdestsiz ve cünübe haram olanlar 13, sular 13 (T 1/50), kuyular 17 (T 1/56), artıklar 18, teyemmüm 19 (T 1/66), mestlere mesh 23, hayız 26 (T 1/78), istihâza ve özür 29, nifas 30 (T 1/88), necâsetler 31 (T 1/95), istincâ 36 · **Salât** 37 (T 1/99): vakitler 37, ezan 42 (T 1/121), şartlar 44 (T 1/137), namazın kılınışı 48 (T 1/147), vitir 54, kıraat 56, cemaat 57, mekruhlar 61 (T 1/238), hades 63, kazâ 63 (T 1/249), nâfileler 65 (T 1/255), terâvih 68 (T 1/275), küsûf 70 (T 1/283), istiskâ 71 (T 1/294), sehiv 72 (T 1/300), tilâvet 75 (T 1/308), hasta 76 (T 1/312), yolcu 78 (T 1/316), cuma 81 (T 1/321), bayramlar 85, korku 88 (T 1/353), Kâbe'de namaz 90 (T 1/361), cenâiz 90 (T 1/363), şehîd 97 (T 1/415) · **Zekât** 99 (T 2/5): sâime 105 (T 2/27), altın-gümüş 110 (T 2/40), ekin ve meyve 112 (T 2/51), âşir 115, maden 117 (T 2/65), masârif 118 (T 2/68), fitre 123 (T 2/80) · **Savm** 124 (T 2/99), itikâf 136 (T 2/136) · **Hac** 139 (T 2/142): umre 157, temettû 157 (T 2/218), kırân 159 (T 2/224), cinâyetler 161 (T 2/231), ihsâr 168 (T 2/244), bedel 170 (T 2/248), hedy ve ziyaret 172–178 (T 2/252)

### 2. cüz (3–175)
**Büyû'** 3 (T 2/269): satışın sıhhat şartları 7, ikâle 11, muhayyerlikler 12, şart 13, görme 15, ayıp 18, fâsit satış 22, tevliye–murâbaha–vadîa 28, ribâ 30, selem 33, istısnâ' 38, sarf 39 · **Şüf'a** 42: ne zaman gerekir 42, düşüren hâller 47 · **İcâre** 50: ecîr kısımları 53, ücretin hak edilişi 55, fâsit icârede gereken 57, fesih 61 · **Rehin** 62: para rehni 67, râhinin satışı 69 · **Kısmet** 72: ortağın talebi 75, taksimcinin işi 78, mühâyee 79 · **Edebü'l-kādî** 82: kadının hükmü 84, tayinden sonra 84, başka kadının hükmü 87, borçta hapis 89, kadının kadıya mektubu 91, tahkîm 93 · **Hacr** 94 · **Me'zûn** 100 · **İkrâh** 104 · **Da'vâ** 109: şartları 110, beyyinelerin tercihi 116, bey'de ihtilâf 119, câriyenin çocuğu 124 · **İkrâr** 127: istisna 132, hastanın ikrarı 136 · **Şehâdât** 139: işitme ve görmeyle şahitlik 143, reddedilen şahitlik 146, şahitliğe şahitlik 150, şahitlikten dönme 153 · **Vekâlet** 156: hukukun kime döndüğü 159 · **Kefâlet** 166

### 3. cüz (3–180)
**Havâle** 3 · **Sulh** 5 · **Şirket** 11 · **Mudârebe** 19 · **Vedîa** 25 · **Lakīt** 29 · **Lukata** 32 · **Âbık** 35 · **Mefkūd** 37 · **Hünsâ** 38 · **Vakıf** 40 · **Hibe** 48: dönme 51, umrâ ve rukbâ 53 · **Âriyet** 55 · **Gasb** 58: gasbın artışı 64 · **İhyâü'l-mevât** 66 · **Şirb** 69: nehirlerin temizlenmesi 72 · **Müzâraa** 74 · **Müsâkāt** 79 · **Nikâh** 81 (T 3/5): şahitler 83, haram kılınanlar 84, müt'a 89, velîler 95, kefâet 98, mehir 101, mehr-i misil 104, köle ve câriyenin nikâhı 109, zimmî ve mecûsî 111, ayıplar 115, eşler arasında adalet 116 · **Radâ'** 117 · **Talâk** 121 (T 3/42): zorlanan, sarhoş, dilsiz 124, sarih 125, vasıflar 129, duhûlden önce 131, kinâyeler 132, ta'lîk 140, meşîet 142, hastanın talâkı 143, ric'at 147, îlâ 151, hul' 156, zıhâr 161, liân 167, iddet 172, ihdâd 177, hamlin süresi 179

### 4. cüz (3–180)
**Nafaka** 3: boşananın 8, hadâne 14 · **Itk** 17: tedbîr 28, istîlâd 30 · **Mükâteb** 35 · **Velâ** 42 · **Eymân** 45: yemin harfleri 49, çıkma 54, yemin çeşitleri 57–72, nezir 76 · **Hudûd** 79: zinâ 84, kazif 93, ta'zîr 96, içki 97 · **Eşribe** 99 · **Serika** 102: kesilmeyenler 107, kesmenin yeri 109, yol kesme 114 · **Siyer** 117: muvâdaa 120, emân 122, fetih 124, ganîmet 126, taksim 128, istîlâ 133, cizye 136, harac 142, mürted 145, kâfir ve müslüman olmayı gösteren hâller 150, bâğîler 151 · **Kerâhiyye** 153: bakma 154, ipek ve altın 157, ihtikâr 160, çeşitli meseleler 163, âdâb 167, yarış 168, kazanç 170, giyim 177, söz 178

### 5. cüz (3–132)
**Sayd** 3 · **Zebâih** 9: eti yenen ve yenmeyen 13 · **Udhiye** 16 · **Cinâyât** 22: kısas 26, uzuvlarda kısas 30 · **Diyât** 35: tam diyetler 37, baş yaraları 41, cenin 44, yola yapılanlar 45, kölenin cinayeti 50, kasâme 53, meâkıl 58 · **Vesâyâ** 62: vasiyet edilen 70, üçte bir vasiyetler 73, komşu ve akrabaya 77 · **Ferâiz** 84: farz sehimler 86, asabe 92, hacb 94, avl 96, red 99, zevi'l-erhâm 105, boğulanlar 112, mecûsî ve haml 113, münâsaha 117, hesap 119, tashih 124, tehâruc 126–132

## Bitiş komutları
- Kurulum: `pip install playwright pikepdf pymupdf`; Amiri: npm `@fontsource/amiri` → `/tmp/amiri`; `export CHROME=/opt/pw-browsers/chromium KAY=/home/claude/kay`.
- PDF: `python3 -W ignore tools/medreseler/pdf_serh.py ihtiyar "el-Muhtâr ve el-İhtiyâr" "الاختيار لتعليل المختار" "Abdullah b. Mahmûd el-Mevsılî (ö. 683/1284)" <cüz>`
- Kayıt: `python3 tools/medreseler/kayit.py ihtiyar fikih ar "el-Muhtâr ve el-İhtiyâr (…)" "الاختيار لتعليل المختار"`; `node tools/arama/uret.js`; medreseler-veri.js içinde `CLT.ihtiyar` başlığı ve kayıt açıklaması.
- Telefon tam sayfa görüntüsünde önce `*{content-visibility:visible!important}` eklenir, yoksa bölümler boş çıkar. Tablolar 390 px'te kaymadan sığmalı (`.sr.dar`, medreseler.html).
- Telefon görüntüsünden ÖNCE `kayit.py` çalıştırılır: `OKU.ihtiyar` eski kalırsa yeni cüzün adresleri son eski üniteyi açar ve denetim boşuna “temiz” çıkar. Görüntülerin birbirinden farklı olduğu denetlenir.
