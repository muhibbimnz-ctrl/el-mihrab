# DEVAM: Muhtasaru'l-meânî (k = meani, dal claude/sira-meani)

**Durum:** 1–57. ünite (mukaddime, isnâd-ı haberî, müsnedün ileyhin hazfi, zikri; zamir, alem, mevsûl, ism-i işaret, lâm ve izafetle ta‘rîfi; tenkîri, vasfı, te’kidi, atf-ı beyanı, bedeli, atfı, faslı, takdîmi, te’hiri; zâhirin gereğine aykırı söz, iltifât, üslûb-i hakîm, kalb) yazıldı, derlendi (hata 0), PDF görüntülerine bakıldı (647 sayfa). Metnin 82.200 kelimesinden 19.700'ü işlendi. Sıradaki yer: müsned, `(أما تركه: فلما مر)` (Desûkî 2/3). Ünitelerin ikinci okuması (yalnız Türkçe) henüz yapılmadı.
**Yayında değil.** Bu dalda `data/medreseler/metin/meani.json` yarım yeni metindir; kitap bitmeden main'e konmaz.

## Kaynakları kurma (her yeni oturumda)
`mkdir -p /home/claude/kay`, sonra OpenITI metadata dosyasından (kitab-metadata-automation, `OpenITI_Github_clone_metadata_light.csv`) url alınıp raw.githubusercontent.com'dan indirilir:
muh1 `Sham19Y0147062BK1` · muh2 `ShamAY0033799` · muh3 `Shia003956` · des `Sham19Y0147062BK2` · telhis `Shamela0042822BK1` (sonuna `.completed`) · idah `JK001001` · arus `Sham19Y0011151` · mea `Shamela0006951` · mif `Shamela0026581` · del `Shamela0012055`.
Desûkî böylece Şâmile'yi sayfa sayfa açmadan okunur: `KAY=… python3 tools/medreseler/kaynak/serh-ara.py "des|s 1/91"`.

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
- 1–57'nin ikinci (yalnız Türkçe) okuması yapılmadı.
- `or:` parçası en çok 9 kelime olur; uzun olursa bulunamaz.
- `تطاول ليلك`: Desûkî babasına mersiye sayar; Me‘âhid sahâbî İmruü’l-Kays el-Kindî'ye verir; ikisi de yazıldı.
