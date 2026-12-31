# Nûru'l-envâr + Menâr: durum

Yeni oturumda önce `KOMUT-ENVAR.md` okunur, sonra burası. Dal: `claude/sira-envar`. Yayın ikisi bitince, aynı gün.

## Sıra
- Plan: `kaynak/envar-plan.txt` (araç okur), `envar-plan.md` (okunacak hâli). 120 ünite; ikisi aynı numarada yürür. Uzun ünite bölünebilir.
- **Biten:** 1–120. üniteler (ikisi). Ünite numarası için `ls tools/medreseler/kaynak/envar-unite` esastır.
- **Yazım bitti.** Birinci okuma (Arapça–tercüme): ikisinde 1–120 bitti. Şâfiî görüşleri el-Bahrü’l-muhît’ten doğrulandı (29 dipnot satırı). İkinci okuma (yalnız Türkçe) başlıyor. Okuma dosyaları scratchpad `bol.py` ile üretilir. Sıra: okumanın kalanı → Şâfiî görüşlerinin `bah`tan doğrulanması → ikinci okuma (Türkçe) → PDF → yayın (KOMUT §11).

## Araçlar (depo kökünden)
1. `KAY=/home/user/envar-kaynak python3 tools/medreseler/kaynak/envar-ara.py "kam|s 13-18"` kaynak okur (anahtarlar: kaynak.json).
2. `envar-metin.py` → `envar.txt` (ham metin; düzeltmeler `envar-duzelt.txt`'ye, ünitenin ilk kelimeleri `envar-plan.txt`'ye).
3. `envar-unite/NN.txt` ve `menar-unite/NN.txt` yazılır. Menâr metni Nûr'daki ( ) sözlerin aynısıdır; Nûr'da tekrar edilen parça `menar-atla.txt`'ye `ünite| parça` diye yazılır.
4. `for k in envar menar; do python3 tools/medreseler/kaynak/envar-kur.py $k && python3 tools/medreseler/kaynak/envar-serh.py $k; done` → hata 0 olmalı (metin farkı, hareke, âyet, dipnot sayfası, renk denetlenir).
5. PDF: `CHROME=/opt/pw-browsers/chromium python3 tools/medreseler/kaynak/envar-pdf.py envar` (pip: playwright pikepdf pymupdf; /tmp/amiri'de @fontsource/amiri).
6. Site denemesi/yayın: `envar-site.py` + `kayit.py`. Denemeden sonra medreseler.js, medreseler-veri.js, calismalar.js geri alınır; yayına kadar kaydedilmez.

## Kaynaklar (depo dışında, `/home/user/envar-kaynak/`)
Kap silinirse `kaynak/envar-arac/indir.py` ve `kaynak.py` ile yeniden kurulur (ortam: `el-mihrab`). `fark.txt`: Şâmile ile Ebü'l-Hâc neşrinin 1479 farkı. Tereddütte üç muhakkikli neşrin sayfa resmi: `uc/*.pdf` (PDF sayfası = basılı sayfa).

**Şâmile'de atlanmış cümleler** (Ebü'l-Hâc neşrinden ve `uc` sayfa resminden tamamlanır; bazen eksik parça aynı sayfada `nes`'e kaymıştır): 1/39–40 (tamamlandı, ünite 6), 1/90, 1/328, 1/330, 1/335, 1/340 (iki yer), 1/413, 1/415, 2/419.
Yazarken: `python3 kaynak/envar-getir.py <ünite> m` (metin + farklar), `… <ünite> n 1/44-50` (Nesefî), `envar-der.sh` (derle, denetle).

## Biçim kararları
- Menâr'ın sözü metinde ( ), tercümede { }. «» yalnız hadis içindir; Arapça kelime anılırken metin satırında tırnak konmaz.
- Sahibinin sözü (31 Aralık 2026): “Menarda rumuzlar olacak. Şerh tercüme yazılmasın.” → Menâr'da yalnız ص ت ش rumuzları durur, adları (Metin, Tercüme, Şerh) yazılmaz; açıklama satırı `envar-site.py` ile kaldırılır.
- Sahibinin sözü (31 Aralık 2026): “Uyuyorum bitene kadar yaz. Menar dikkat et açıklama olsun dipnotlar olsun güzel olsun eksik tutma. Komutları baştan sona takip et.” → Menâr'da her öbeğin izahı ve dipnotu olur (Keşfü'l-esrâr'dan).
- Hadis aramak: `python3 tools/medreseler/kaynak/envar-hadis.py "ibare"`.
- Terimler `envar-terim.txt`'de.

## Notlar (rapora girecek)
- Ünite 1: metindeki “sana kötülük edene iyilik et” cümlesi Müsned'deki Ukbe rivayetinde yok; aranan kitaplarda bulunamadı.
