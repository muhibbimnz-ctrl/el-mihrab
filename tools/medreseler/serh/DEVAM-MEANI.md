# DEVAM: Muhtasaru'l-meânî (k = meani, dal claude/sira-meani)

**Durum:** KİTAP BİTTİ: 229 ünite, 2567 dipnot, 965 soru, hata 0, `--fark` 0. İki okuma 1–229 yapıldı; mukaddime (`00.txt`), nüsha farkları (`meani-notlar.txt`, 1–229) ve terim cetvelleri (125 meânî, 188 beyân, 216 bedî‘) yazıldı. Bütün PDF sayfalarına ve 229 ünitenin telefon görünümüne bakıldı. Kitabı bir hoca görmedi.
**Yayın:** 27 Aralık 2026, sw v1182 (`medreseler-veri.js?v=53`, `medreseler.js?v=50`). PDF yeniden üretilince `medreseler.js` > `PDFS` içine `meani:2` yazılır.
**92 sonrası yenilikler:** `meani-ayet.txt` (`s:a | metindeki ibare`, metin sırasıyla; meani-metin.py harekeli âyetle değiştirir). Harekeli Telhîs (`meani-telhis.txt`) hâl bahsinde “دون الحصول لكونه منفيا”ya kadar hazır; Kur’an kelimeleri ve beyitler oraya yazılmaz. Her öbekte en az bir `k:` bulunur. `p:` satırında harekesiz yazılır, ة→ه, ى→ي; ؤ ve ئ kalır. `or:` satırında ة kalır. Sayfa okumak: `python3 /tmp/yaz.py 2 513-526` → /tmp/d1.txt, Read aracıyla açılır.

## Son biçim kuralları
- Bir öbekte ikinci ve sonraki `p:` parçasının tercümesi `t: ¶…` ile başlar; sayfada her parça kendi tercümesiyle durur.
- Beytin tercümesi kendi `t:` satırında “… / …” olur (ortalanır); düzyazıyla aynı satırda ` / ` kullanılmaz.
- `serh.py` > `dengele`: parçaya bölünen Telhîs parantezini iki yanda tamamlar (yalnız `meani`).
- `pdf_serh.py`: künye notu mukaddimenin sonundadır; uzun cetveller dışında tablo bölünmez; çıktı `pikepdf` ile sıkıştırılır (25 MB sınırı).
- Beyit sahipleri için eklenen kaynaklar: has, nef, tem, env, fut (rumuzları mukaddimededir).

## Kapanmayanlar
- Sahibi bulunamayan 10 beyit: شربنا شرابا طيبا · لاح أنوار الهدى · واعلم فعلم المرء · إلهي عبدك العاصي · قال لي كيف أنت · وتظن سلمى · أقول له ارحل · زعم العواذل · صدغ الحبيب · سعدت بغرة وجهك الأيام.
- el-Mutavvel ve Şürûhu’t-Telhîs Şâmile’de ve OpenITI’de bulunamadı. “بيد أني من قريش” sözünün isnadı bilinmez. Deobend’de okutulduğu yer ikinci elden kaynağa dayanır.

## Kaynakları kurma (her yeni oturumda, bir defa)
`bash tools/medreseler/kaynak/meani-kur.sh` — OpenITI metinlerini `/home/claude/kay`’a indirir, Şâmile alıntılarını (hiz, yak, teb, mun) yazar, betikleri `/tmp`’ye koyar. Yeni bir Şâmile alıntısı eklenince bu dosyaya da eklenir. Kontrol: `bash /tmp/der.sh` → hata 0.
- `python3 /tmp/yaz.py 2 363-373 374-384` → Desûkî sayfaları `/tmp/d1.txt`, `/tmp/d2.txt` (bir parça 27 KB’ı geçmesin, çıktı kesilir).
- `bash /tmp/der.sh` metin + üniteler + JSON. `bash /tmp/pdf.sh <ilk sayfa>` PDF ve doluluk. `CHROME=… python3 /tmp/ayrik.py | grep uzun` → [] olmalı.
- `CHROME=… python3 /tmp/cek.py 32,34 <toplam ünite> /tmp/ek [gece]` telefon ekranı.
- Arama: `KAY=/home/claude/kay python3 tools/medreseler/kaynak/serh-ara.py "des|s 1/91" "mea|ibare|adet|önce|sonra"`.
- Ara kayıt: `git add -A . ':!data/medreseler/pdf/meani.pdf'`, ileti `[CF-Pages-Skip] meani: …`. Birleştirmeden önce `git fetch --unshallow origin main`.

## Sıra
1. `des` sayfaları okunur. 2. `meani-telhis.txt`'ye o bölümün harekeli Telhîs'i eklenir (Hindâvî lafzıyla). 3. Beyit, tırnak ve nüsha düzeltmesi `meani-duzelt.txt`'ye (her satır metinde tam bir yerde geçmeli). 4. `python3 tools/medreseler/kaynak/meani-metin.py`. 5. `meani-unite/NN.txt`. 6. `KAY=… python3 tools/medreseler/kaynak/serh-kur.py meani && python3 tools/medreseler/serh.py meani`.

## Biçim (KOMUT-RUMUZLU.md'ye ek)
- Metinde ( ) Telhîs, dışı Teftâzânî; `{sadr ~ acz}` beyit. Tercümede `{…}` Telhîs'in karşılığı; beytin tercümesi ayrı `t:` satırında “… / …”.
- Öbek 35–75 kelime, tercümesi 90 kelimeyi geçmesin (geçerse PDF'te taşar): PDF'te Arapça ile tercüme aynı sayfada durur (`.cift`).
- Tahlil tablosu: Söz | Sanat | Sebep. Mukaddime (`00.txt`) şimdilik yalnız rumuzlar; kitap bitince yazılır, kullanılan her kaynağın rumuzu oraya eklenir.
- Latin harfli okunuş yok; dipnot açıklamasında da Arapça kelime Arap harfiyle.
- `meani-ham.txt`'de 80 kadar `%~%` (satır içi beyit) kaldı; yeri gelince `duzelt` ile beyte çevrilir.
- `kaynak.json` > `basi` 20: en çok 200 ünite.

## Terimler (tek karşılık)
te’kîd = pekiştirme · istiare · mecâz-ı aklî · iktibas · telmih · tıbâk · mürâat-ı nazîr · berâat-i istihlâl · ta‘zîm = yüceltme · mevrid = çıktığı yer · taalluk = karşılığında yapıldığı şey · hazif

Terim ekleri: müsnedün ileyh · müsned · müteallak · taalluk (fiilin mef‘ûle bağlanması) · itibâr-ı münâsib · muktezâ-yı hâl · muktezâ-yı zâhir · darb (ibtidâî, talebî, inkârî) · aklî hakikat / aklî mecâz · mülâbis = ilgili · te’evvül · istiâre-i mekniyye · müşebbeh / müşebbehün bih · hazif · zikir · alem · melzûm = gerektiren, lâzım = gereken · kasîm = karşısına konan bölüm.
İlk öbek uzunsa ünite başlığı sayfada yalnız kalır: ünitenin ilk `p:` parçası 45 kelimeyi geçmesin. Boş sayfa ölçüsü: sayfaların doluluk oranı görüntüden hesaplanır.

## Açık sorular
- `شربنا شرابا` beyitlerinin sahibi bulunamadı: Desûkî “birinin sözü” der; Şâmile'de Ravzu'l-ahyâr (s. 286) da ad vermez. Rapora girer.
- Kapandı: `يوما بحزوى` beyti Ebû Muhammed el-Hâzin'indir (el-Müntahal, s. 218; Şâmile 21105). O sayfa `KAY/mun.txt` olarak kaydedilir (metnin sonuna `PageV01P218`).
- `إن التي ضربت بيتا مهاجرة`: Abde b. et-Tabîb (Mu‘cemü'l-büldân 4/491, Şâmile'de açıldı). Yeni küçük kaynaklar: `yak.txt`, `hiz.txt` (Şâmile'den bir sayfalık alıntı; ibareler ünitelerin N satırlarında).
- `ولقد أمر على اللئيم يسبني`: Arûs (s. 178) Umeyre b. Câbir el-Hanefî'ye verir.
- Uzun öbek denetimi: Arapça + tercüme bir PDF sayfasını (yaklaşık 665 px) geçerse sayfa ortasından bölünür; böyle öbek ikiye ayrılır. 1–35'te kalmadı.
- Beyit `ms:` satırında dipnot beyitten ÖNCE yazılır (`… nindir:[[mea 1/9]] {sadr ~ acz}`), yoksa numara tek başına alta düşer.
- `or:` satırında ة olduğu gibi yazılır (`المدينة`), hemze ve elif önemli değildir.
- `والمؤمن العائذات الطير`: Nâbiga ez-Zübyânî (Hizânetü'l-edeb 5/183).
- `or:` parçası en çok 9 kelime olur; uzun olursa bulunamaz.
- `تطاول ليلك`: Desûkî babasına mersiye sayar; Me‘âhid sahâbî İmruü’l-Kays el-Kindî'ye verir; ikisi de yazıldı.

## Biçim dersleri (58–91)
- `p:` satırı metindeki son kelimelerdir: harekesiz, ة→ه, ى→ي, hemzeli elif→ا; başa bitişik و varsa ya onunla yazılır ya ilk kelime atlanır.
- Her öbekte en az bir `k:` bulunur; `N` satırının ibaresi o sayfadan kopyalanır (nz’li).
- `meani-duzelt.txt`: `eski => yeni # sebep`; ham metindeki # burada ⌗; âyet ﴿ ﴾, beyit {… ~ …}. Ayraç dışındaki gramer ayraçları «» yapılır.
- `meani-telhis.txt` harekeli Telhîs “وَالتَّحْقِيرِ نَحْوُ مَنْ هَذَا”ya kadar; “والتهويل كقراءة ابن عباس”dan devam edilir.
- Kaynakta sahibi bulunamayan: «سعدت بغرة وجهك الأيام» (rapora).
- `سأغسل عني العار`: Sa‘d b. Nâşib el-Mâzinî (Hizâne 8/141).
- Kullanıcı ara rapor, bildirim ve durma istemiyor; alt çalışan açılmaz.
